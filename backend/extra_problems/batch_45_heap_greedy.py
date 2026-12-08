"""Batch 45: heaps and greedy scheduling."""
import heapq
from fractions import Fraction

from extra_problems import P

# Small binary heap used by several JavaScript solutions (JavaScript has no built-in priority queue).
_JS_HEAP = '''
class BinaryHeap {
    constructor(less) { this.a = []; this.less = less; }
    get size() { return this.a.length; }
    peek() { return this.a[0]; }
    push(v) {
        const a = this.a;
        a.push(v);
        let i = a.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (!this.less(a[i], a[p])) break;
            [a[i], a[p]] = [a[p], a[i]];
            i = p;
        }
    }
    pop() {
        const a = this.a, top = a[0], last = a.pop();
        if (a.length > 0) {
            a[0] = last;
            let i = 0;
            for (;;) {
                const l = 2 * i + 1, r = l + 1;
                let m = i;
                if (l < a.length && this.less(a[l], a[m])) m = l;
                if (r < a.length && this.less(a[r], a[m])) m = r;
                if (m === i) break;
                [a[i], a[m]] = [a[m], a[i]];
                i = m;
            }
        }
        return top;
    }
}
'''

# Generic container/heap adapter for Go: items are []int tuples ordered by a less function.
_GO_HEAP = '''
type prioQueue struct {
    items [][]int
    less  func(a, b []int) bool
}

func (h *prioQueue) Len() int            { return len(h.items) }
func (h *prioQueue) Less(i, j int) bool  { return h.less(h.items[i], h.items[j]) }
func (h *prioQueue) Swap(i, j int)       { h.items[i], h.items[j] = h.items[j], h.items[i] }
func (h *prioQueue) Push(x interface{}) { h.items = append(h.items, x.([]int)) }
func (h *prioQueue) Pop() interface{} {
    old := h.items
    v := old[len(old)-1]
    h.items = old[:len(old)-1]
    return v
}
'''

# Static binary heap of ints for C; the order comes from a less(a, b) callback.
_C_HEAP = '''
typedef struct { int* a; int n; int (*less)(int, int); } IntHeap;

static void heapPush(IntHeap* h, int v) {
    int i = h->n++;
    h->a[i] = v;
    while (i > 0) {
        int p = (i - 1) / 2;
        if (!h->less(h->a[i], h->a[p])) break;
        int t = h->a[i]; h->a[i] = h->a[p]; h->a[p] = t;
        i = p;
    }
}

static int heapPop(IntHeap* h) {
    int top = h->a[0];
    h->a[0] = h->a[--h->n];
    int i = 0;
    for (;;) {
        int l = 2 * i + 1, r = l + 1, m = i;
        if (l < h->n && h->less(h->a[l], h->a[m])) m = l;
        if (r < h->n && h->less(h->a[r], h->a[m])) m = r;
        if (m == i) break;
        int t = h->a[i]; h->a[i] = h->a[m]; h->a[m] = t;
        i = m;
    }
    return top;
}
'''


# ---------------------------------------------------------------------------------------------
# Last Stone Weight
# ---------------------------------------------------------------------------------------------

def _rand_stones(rng):
    if rng.random() < 0.15:
        n = rng.randint(300, 1000)
    else:
        n = rng.randint(1, 30)
    top = rng.choice([10, 100, 1000])
    return ([rng.randint(1, top) for _ in range(n)],)


P(
    "Last Stone Weight",
    difficulty="easy",
    tags=["Array", "Heap (Priority Queue)"],
    companies=["Amazon", "Google"],
    description="""You have a pile of rocks; stones[i] is the weight of rock i.

Repeat the following while at least two rocks remain: pick the two heaviest rocks, with weights a >= b, and smash them together. If a == b both rocks are destroyed; otherwise the lighter one is destroyed and the heavier one now weighs a - b.

Return the weight of the rock that is left at the end, or 0 if no rock is left.

Constraints:
- 1 <= stones.length <= 1000
- 1 <= stones[i] <= 1000""",
    fn="lastStoneWeight",
    params=[("stones", "int[]")],
    returns="int",
    examples=[([5, 9, 3, 3, 2],), ([6, 6],), ([12],)],
    example_notes=["9 and 5 leave 4; 4 and 3 leave 1; 3 and 2 leave 1; 1 and 1 vanish."],
    cases=[([1],), ([1, 1],), ([1000, 1],), ([7, 7, 7],), ([2, 4, 8, 16],), ([1000] * 1000,)],
    gen=_rand_stones,
    hints=[
        "Each step needs the two largest values of a changing collection.",
        "A max-heap gives the largest value in O(log n) and lets you insert the remainder back.",
    ],
    approach={
        "title": "Max-Heap Simulation",
        "pattern": "Heap: repeatedly extract the largest elements of a dynamic multiset.",
        "intuition": "The process is fully determined; the only cost is finding the two heaviest rocks each round, which a max-heap does quickly.",
        "algorithm": "Push every weight into a max-heap. While it holds two or more values, pop a and b; if they differ push a - b. Return the remaining top, or 0 if the heap is empty.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="One rock; two equal rocks (answer 0); all rocks equal.",
    pitfalls="Re-sorting the whole array every round (O(n^2 log n)); forgetting to return 0 when the heap empties.",
    solutions={
        "python": '''
def lastStoneWeight(stones: List[int]) -> int:
    heap = [-s for s in stones]  # max-heap through negation
    heapify(heap)
    while len(heap) > 1:
        a = -heappop(heap)
        b = -heappop(heap)
        if a != b:
            heappush(heap, -(a - b))
    return -heap[0] if heap else 0
''',
        "javascript": _JS_HEAP + '''
function lastStoneWeight(stones) {
    const heap = new BinaryHeap((a, b) => a > b);
    for (const s of stones) heap.push(s);
    while (heap.size > 1) {
        const a = heap.pop(), b = heap.pop();
        if (a !== b) heap.push(a - b);
    }
    return heap.size ? heap.peek() : 0;
}
''',
        "java": '''
class Solution {
    public int lastStoneWeight(int[] stones) {
        PriorityQueue<Integer> heap = new PriorityQueue<>(Collections.reverseOrder());
        for (int s : stones) heap.add(s);
        while (heap.size() > 1) {
            int a = heap.poll(), b = heap.poll();
            if (a != b) heap.add(a - b);
        }
        return heap.isEmpty() ? 0 : heap.peek();
    }
}
''',
        "cpp": '''
class Solution {
public:
    int lastStoneWeight(vector<int>& stones) {
        priority_queue<int> heap(stones.begin(), stones.end());
        while (heap.size() > 1) {
            int a = heap.top(); heap.pop();
            int b = heap.top(); heap.pop();
            if (a != b) heap.push(a - b);
        }
        return heap.empty() ? 0 : heap.top();
    }
};
''',
        "c": _C_HEAP + '''
static int greaterInt(int a, int b) { return a > b; }

int lastStoneWeight(int* stones, int stonesSize) {
    IntHeap h = { malloc(sizeof(int) * stonesSize), 0, greaterInt };
    for (int i = 0; i < stonesSize; i++) heapPush(&h, stones[i]);
    while (h.n > 1) {
        int a = heapPop(&h), b = heapPop(&h);
        if (a != b) heapPush(&h, a - b);
    }
    int res = h.n ? h.a[0] : 0;
    free(h.a);
    return res;
}
''',
        "go": 'import "container/heap"\n' + _GO_HEAP + '''
func lastStoneWeight(stones []int) int {
    h := &prioQueue{less: func(a, b []int) bool { return a[0] > b[0] }}
    for _, s := range stones {
        heap.Push(h, []int{s})
    }
    for h.Len() > 1 {
        a := heap.Pop(h).([]int)[0]
        b := heap.Pop(h).([]int)[0]
        if a != b {
            heap.Push(h, []int{a - b})
        }
    }
    if h.Len() == 0 {
        return 0
    }
    return h.items[0][0]
}
''',
        "csharp": '''
public class Solution {
    public int lastStoneWeight(int[] stones) {
        var heap = new PriorityQueue<int, int>();
        foreach (int s in stones) heap.Enqueue(s, -s);
        while (heap.Count > 1) {
            int a = heap.Dequeue(), b = heap.Dequeue();
            if (a != b) heap.Enqueue(a - b, -(a - b));
        }
        return heap.Count == 0 ? 0 : heap.Peek();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Relative Ranks
# ---------------------------------------------------------------------------------------------

def _rand_ranks(rng):
    n = rng.randint(1000, 2000) if rng.random() < 0.15 else rng.randint(1, 40)
    top = rng.choice([n * 3, 1000, 10**6])
    return (rng.sample(range(0, max(top, n) + 1), n),)


P(
    "Relative Ranks",
    difficulty="easy",
    tags=["Array", "Sorting", "Heap (Priority Queue)"],
    companies=["Amazon", "Google"],
    description="""A contest had n players; score[i] is the score of player i and all scores are different.

Players are placed by score: the highest score takes place 1, the next highest place 2, and so on. Return an array label where label[i] describes player i:
- place 1 -> "Gold"
- place 2 -> "Silver"
- place 3 -> "Bronze"
- any other place p -> the decimal number p written as a string (for example "4").

Constraints:
- 1 <= n <= 2000
- 0 <= score[i] <= 10^6
- All values of score are distinct.""",
    fn="findRelativeRanks",
    params=[("score", "int[]")],
    returns="str[]",
    examples=[([40, 90, 10, 70],), ([3, 8, 5, 1, 9],), ([17],)],
    cases=[([0, 1],), ([1, 0],), ([5, 4, 3, 2, 1],), ([1, 2, 3, 4, 5, 6],), ([1000000, 0, 500000],)],
    gen=_rand_ranks,
    hints=[
        "You need to know each player's place, which is its position in the scores sorted from high to low.",
        "Sort the indices by score (or push them into a max-heap) and hand out labels in that order.",
    ],
    approach={
        "title": "Sort Indices by Score",
        "pattern": "Ranking: order indices by key and write labels back to the original positions.",
        "intuition": "A player's place is one plus the number of players with a higher score, which is exactly the position of its index after sorting by descending score.",
        "algorithm": "Build idx = [0..n-1] and sort it by score descending. For place p (0-based) set label[idx[p]] to Gold/Silver/Bronze for p < 3, else str(p + 1).",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Fewer than three players (not every medal is used); scores already sorted either way.",
    pitfalls="Writing labels in sorted order instead of back at the original index; off-by-one places.",
    solutions={
        "python": '''
def findRelativeRanks(score: List[int]) -> List[str]:
    order = sorted(range(len(score)), key=lambda i: -score[i])
    medals = ["Gold", "Silver", "Bronze"]
    label = [""] * len(score)
    for place, i in enumerate(order):
        label[i] = medals[place] if place < 3 else str(place + 1)
    return label
''',
        "javascript": '''
function findRelativeRanks(score) {
    const order = score.map((_, i) => i).sort((a, b) => score[b] - score[a]);
    const medals = ["Gold", "Silver", "Bronze"];
    const label = new Array(score.length);
    order.forEach((i, place) => {
        label[i] = place < 3 ? medals[place] : String(place + 1);
    });
    return label;
}
''',
        "java": '''
class Solution {
    public String[] findRelativeRanks(int[] score) {
        int n = score.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(score[b], score[a]));
        String[] medals = {"Gold", "Silver", "Bronze"};
        String[] label = new String[n];
        for (int place = 0; place < n; place++) {
            label[order[place]] = place < 3 ? medals[place] : String.valueOf(place + 1);
        }
        return label;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> findRelativeRanks(vector<int>& score) {
        int n = score.size();
        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return score[a] > score[b]; });
        const string medals[3] = {"Gold", "Silver", "Bronze"};
        vector<string> label(n);
        for (int place = 0; place < n; place++) {
            label[order[place]] = place < 3 ? medals[place] : to_string(place + 1);
        }
        return label;
    }
};
''',
        "c": '''
static int* g_score;

static int byScoreDesc(const void* a, const void* b) {
    int x = g_score[*(const int*) a], y = g_score[*(const int*) b];
    return (y > x) - (y < x);
}

char** findRelativeRanks(int* score, int scoreSize, int* returnSize) {
    int* order = malloc(sizeof(int) * scoreSize);
    for (int i = 0; i < scoreSize; i++) order[i] = i;
    g_score = score;
    qsort(order, scoreSize, sizeof(int), byScoreDesc);
    static const char* medals[3] = {"Gold", "Silver", "Bronze"};
    char** label = malloc(sizeof(char*) * scoreSize);
    for (int place = 0; place < scoreSize; place++) {
        char* s = malloc(12);
        if (place < 3) strcpy(s, medals[place]);
        else sprintf(s, "%d", place + 1);
        label[order[place]] = s;
    }
    free(order);
    *returnSize = scoreSize;
    return label;
}
''',
        "go": '''
import (
    "sort"
    "strconv"
)

func findRelativeRanks(score []int) []string {
    n := len(score)
    order := make([]int, n)
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool { return score[order[a]] > score[order[b]] })
    medals := []string{"Gold", "Silver", "Bronze"}
    label := make([]string, n)
    for place, i := range order {
        if place < 3 {
            label[i] = medals[place]
        } else {
            label[i] = strconv.Itoa(place + 1)
        }
    }
    return label
}
''',
        "csharp": '''
public class Solution {
    public string[] findRelativeRanks(int[] score) {
        int n = score.Length;
        int[] order = Enumerable.Range(0, n).ToArray();
        Array.Sort(order, (a, b) => score[b].CompareTo(score[a]));
        string[] medals = { "Gold", "Silver", "Bronze" };
        string[] label = new string[n];
        for (int place = 0; place < n; place++) {
            label[order[place]] = place < 3 ? medals[place] : (place + 1).ToString();
        }
        return label;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Subsequence of Length K With the Largest Sum
# ---------------------------------------------------------------------------------------------

def _rand_max_subseq(rng):
    n = rng.randint(500, 1000) if rng.random() < 0.15 else rng.randint(1, 30)
    lim = rng.choice([5, 100, 10**5])
    nums = [rng.randint(-lim, lim) for _ in range(n)]
    return (nums, rng.randint(1, n))


P(
    "Find Subsequence of Length K With the Largest Sum",
    difficulty="easy",
    tags=["Array", "Hash Table", "Sorting", "Heap (Priority Queue)"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an integer array nums and an integer k. Choose exactly k positions of nums so that the sum of the chosen values is as large as possible, and return the chosen values in the order they appear in nums.

Several choices can reach the same largest sum when values repeat. In that case choose the set of positions that is lexicographically smallest, i.e. prefer earlier positions among equal values, so the answer is unique.

Constraints:
- 1 <= nums.length <= 1000
- -10^5 <= nums[i] <= 10^5
- 1 <= k <= nums.length""",
    fn="maxSubsequence",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int[]",
    examples=[([4, -2, 7, 1], 2), ([-5, 3, -1, 3], 3), ([2, 6, 2, 6, 2], 3)],
    example_notes=["", "", "Both 6s are taken; of the three 2s the earliest one (position 0) is used."],
    cases=[([7], 1), ([-3, -3, -3], 2), ([1, 2, 3], 3), ([0, 0, 1, 0], 2), ([-100000, 100000], 1), ([5, 1, 5, 1, 5], 2)],
    gen=_rand_max_subseq,
    hints=[
        "The k largest values always give the largest sum; the only question is which copies of a repeated value to take.",
        "Sort the positions by value (descending) and, for equal values, by position (ascending); keep the first k.",
        "Finally sort the kept positions so the values come out in their original order.",
    ],
    approach={
        "title": "Select Top-k Positions, Then Restore Order",
        "pattern": "Top-k selection with a deterministic tie-break.",
        "intuition": "Any optimal choice takes all values above the k-th largest value plus some copies of it; taking the earliest copies gives the lexicographically smallest position set.",
        "algorithm": "Sort indices by (-nums[i], i), keep the first k, sort those indices ascending and output nums at them. A size-k heap keyed the same way works too.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="k = n (return the whole array); all values equal; negative values.",
    pitfalls="Returning the k values in sorted order instead of original order; breaking ties by later positions.",
    solutions={
        "python": '''
def maxSubsequence(nums: List[int], k: int) -> List[int]:
    best = sorted(range(len(nums)), key=lambda i: (-nums[i], i))[:k]
    return [nums[i] for i in sorted(best)]
''',
        "javascript": '''
function maxSubsequence(nums, k) {
    const order = nums.map((_, i) => i).sort((a, b) => nums[b] - nums[a] || a - b);
    return order.slice(0, k).sort((a, b) => a - b).map(i => nums[i]);
}
''',
        "java": '''
class Solution {
    public int[] maxSubsequence(int[] nums, int k) {
        int n = nums.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> nums[a] != nums[b] ? Integer.compare(nums[b], nums[a]) : Integer.compare(a, b));
        int[] picked = new int[k];
        for (int i = 0; i < k; i++) picked[i] = order[i];
        Arrays.sort(picked);
        int[] out = new int[k];
        for (int i = 0; i < k; i++) out[i] = nums[picked[i]];
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> maxSubsequence(vector<int>& nums, int k) {
        int n = nums.size();
        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) {
            return nums[a] != nums[b] ? nums[a] > nums[b] : a < b;
        });
        vector<int> picked(order.begin(), order.begin() + k);
        sort(picked.begin(), picked.end());
        vector<int> out;
        for (int i : picked) out.push_back(nums[i]);
        return out;
    }
};
''',
        "c": '''
static int* g_nums;

static int byValueThenIndex(const void* a, const void* b) {
    int i = *(const int*) a, j = *(const int*) b;
    if (g_nums[i] != g_nums[j]) return g_nums[i] > g_nums[j] ? -1 : 1;
    return (i > j) - (i < j);
}

static int ascInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int* maxSubsequence(int* nums, int numsSize, int k, int* returnSize) {
    int* order = malloc(sizeof(int) * numsSize);
    for (int i = 0; i < numsSize; i++) order[i] = i;
    g_nums = nums;
    qsort(order, numsSize, sizeof(int), byValueThenIndex);
    qsort(order, k, sizeof(int), ascInt);
    int* out = malloc(sizeof(int) * k);
    for (int i = 0; i < k; i++) out[i] = nums[order[i]];
    free(order);
    *returnSize = k;
    return out;
}
''',
        "go": '''
import "sort"

func maxSubsequence(nums []int, k int) []int {
    order := make([]int, len(nums))
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool {
        x, y := order[a], order[b]
        if nums[x] != nums[y] {
            return nums[x] > nums[y]
        }
        return x < y
    })
    picked := append([]int(nil), order[:k]...)
    sort.Ints(picked)
    out := make([]int, k)
    for i, idx := range picked {
        out[i] = nums[idx]
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] maxSubsequence(int[] nums, int k) {
        int[] order = Enumerable.Range(0, nums.Length).ToArray();
        Array.Sort(order, (a, b) => nums[a] != nums[b] ? nums[b].CompareTo(nums[a]) : a.CompareTo(b));
        int[] picked = order.Take(k).ToArray();
        Array.Sort(picked);
        return picked.Select(i => nums[i]).ToArray();
    }
}
''',
    },
)

# ---------------------------------------------------------------------------------------------
# Furthest Building You Can Reach
# ---------------------------------------------------------------------------------------------

def _rand_furthest(rng):
    if rng.random() < 0.15:
        n = rng.randint(1000, 3000)
        heights = [rng.randint(1, 10**6) for _ in range(n)]
        return (heights, rng.randint(0, 5 * 10**8), rng.randint(0, 60))
    n = rng.randint(1, 40)
    heights = [rng.randint(1, 30) for _ in range(n)]
    return (heights, rng.randint(0, 60), rng.randint(0, 4))


P(
    "Furthest Building You Can Reach",
    difficulty="medium",
    tags=["Array", "Greedy", "Heap (Priority Queue)"],
    companies=["Google", "Amazon"],
    description="""A row of buildings has heights heights[0..n-1]. You start on building 0 and walk to the right, one building at a time, carrying a number of bricks and a number of ladders.

Moving from building i to building i + 1:
- if heights[i + 1] <= heights[i], the move is free;
- otherwise you must cover the climb d = heights[i + 1] - heights[i] either with one ladder (any height) or with exactly d bricks.

Each ladder and each brick can be used only once. Using them as wisely as possible, return the largest index of a building you can reach.

Constraints:
- 1 <= heights.length <= 3000
- 1 <= heights[i] <= 10^6
- 0 <= bricks <= 10^9
- 0 <= ladders <= heights.length""",
    fn="furthestBuilding",
    params=[("heights", "int[]"), ("bricks", "int"), ("ladders", "int")],
    returns="int",
    examples=[([3, 8, 6, 12, 13, 2, 20], 7, 1), ([5, 10, 15, 20], 4, 2), ([9, 4, 1], 0, 0)],
    example_notes=["Spend 5 bricks on 3->8 (2 left), the ladder on 6->12 and 1 brick on 12->13; the climb 2->20 cannot be paid, so you stop at index 5."],
    cases=[([1], 0, 0), ([1, 2], 0, 0), ([1, 2], 1, 0), ([1, 1000000], 0, 1), ([1, 5, 1, 5, 1, 5], 3, 1),
           ([10, 9, 8, 7], 0, 0), ([1, 3, 6, 10, 15], 1000000000, 0)],
    gen=_rand_furthest,
    hints=[
        "Ladders are worth the most on the biggest climbs. But you only learn which climbs are biggest as you walk.",
        "Tentatively put a ladder on every climb. When you have used more ladders than you own, take back the ladder from the smallest climb so far and pay for it with bricks.",
        "Keep the climbs covered by ladders in a min-heap; stop as soon as the bricks go negative.",
    ],
    approach={
        "title": "Min-Heap of Ladder Climbs",
        "pattern": "Greedy with a heap: keep the k largest items seen so far.",
        "intuition": "To reach building i, the best plan uses ladders on the largest `ladders` climbs among the first i and bricks on the rest. A min-heap of size `ladders` keeps exactly those largest climbs.",
        "algorithm": "For each climb d > 0, push d. If the heap holds more than `ladders` climbs, pop the smallest and subtract it from bricks; if bricks become negative, return the current index. If the walk finishes, return n - 1.",
        "complexity": "Time O(n log L) with L = ladders, space O(L).",
        "time": "O(n log L)",
        "space": "O(L)",
    },
    edge_cases="One building; no climbs at all; zero ladders and zero bricks; enough of everything to reach the end.",
    pitfalls="Spending bricks greedily on each climb as it appears; returning i + 1 instead of i when the bricks run out.",
    solutions={
        "python": '''
def furthestBuilding(heights: List[int], bricks: int, ladders: int) -> int:
    climbs = []  # climbs currently covered by ladders (min-heap)
    for i in range(len(heights) - 1):
        d = heights[i + 1] - heights[i]
        if d <= 0:
            continue
        heappush(climbs, d)
        if len(climbs) > ladders:
            bricks -= heappop(climbs)
            if bricks < 0:
                return i
    return len(heights) - 1
''',
        "javascript": _JS_HEAP + '''
function furthestBuilding(heights, bricks, ladders) {
    const climbs = new BinaryHeap((a, b) => a < b);
    for (let i = 0; i + 1 < heights.length; i++) {
        const d = heights[i + 1] - heights[i];
        if (d <= 0) continue;
        climbs.push(d);
        if (climbs.size > ladders) {
            bricks -= climbs.pop();
            if (bricks < 0) return i;
        }
    }
    return heights.length - 1;
}
''',
        "java": '''
class Solution {
    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        PriorityQueue<Integer> climbs = new PriorityQueue<>();
        for (int i = 0; i + 1 < heights.length; i++) {
            int d = heights[i + 1] - heights[i];
            if (d <= 0) continue;
            climbs.add(d);
            if (climbs.size() > ladders) {
                bricks -= climbs.poll();
                if (bricks < 0) return i;
            }
        }
        return heights.length - 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int furthestBuilding(vector<int>& heights, int bricks, int ladders) {
        priority_queue<int, vector<int>, greater<int>> climbs;
        for (int i = 0; i + 1 < (int) heights.size(); i++) {
            int d = heights[i + 1] - heights[i];
            if (d <= 0) continue;
            climbs.push(d);
            if ((int) climbs.size() > ladders) {
                bricks -= climbs.top();
                climbs.pop();
                if (bricks < 0) return i;
            }
        }
        return heights.size() - 1;
    }
};
''',
        "c": _C_HEAP + '''
static int lessInt(int a, int b) { return a < b; }

int furthestBuilding(int* heights, int heightsSize, int bricks, int ladders) {
    IntHeap climbs = { malloc(sizeof(int) * (heightsSize + 1)), 0, lessInt };
    int res = heightsSize - 1;
    for (int i = 0; i + 1 < heightsSize; i++) {
        int d = heights[i + 1] - heights[i];
        if (d <= 0) continue;
        heapPush(&climbs, d);
        if (climbs.n > ladders) {
            bricks -= heapPop(&climbs);
            if (bricks < 0) { res = i; break; }
        }
    }
    free(climbs.a);
    return res;
}
''',
        "go": 'import "container/heap"\n' + _GO_HEAP + '''
func furthestBuilding(heights []int, bricks int, ladders int) int {
    climbs := &prioQueue{less: func(a, b []int) bool { return a[0] < b[0] }}
    for i := 0; i+1 < len(heights); i++ {
        d := heights[i+1] - heights[i]
        if d <= 0 {
            continue
        }
        heap.Push(climbs, []int{d})
        if climbs.Len() > ladders {
            bricks -= heap.Pop(climbs).([]int)[0]
            if bricks < 0 {
                return i
            }
        }
    }
    return len(heights) - 1
}
''',
        "csharp": '''
public class Solution {
    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        var climbs = new PriorityQueue<int, int>();
        for (int i = 0; i + 1 < heights.Length; i++) {
            int d = heights[i + 1] - heights[i];
            if (d <= 0) continue;
            climbs.Enqueue(d, d);
            if (climbs.Count > ladders) {
                bricks -= climbs.Dequeue();
                if (bricks < 0) return i;
            }
        }
        return heights.Length - 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Performance of a Team
# ---------------------------------------------------------------------------------------------

def _rand_performance(rng):
    n = rng.randint(1000, 2000) if rng.random() < 0.15 else rng.randint(1, 30)
    sl = rng.choice([10, 100, 10**5])
    el = rng.choice([10, 100, 10**7])
    speed = [rng.randint(1, sl) for _ in range(n)]
    eff = [rng.randint(1, el) for _ in range(n)]
    return (speed, eff, rng.randint(1, n))


P(
    "Maximum Performance of a Team",
    difficulty="hard",
    tags=["Array", "Greedy", "Sorting", "Heap (Priority Queue)"],
    companies=["Amazon", "Google"],
    description="""There are n engineers. Engineer i works at speed speed[i] and has efficiency efficiency[i].

Pick a team of at least 1 and at most k engineers. The performance of a team is the sum of its speeds multiplied by the smallest efficiency in the team. Return the largest performance any team can have.

The answer fits in a 64-bit integer (no modulo is applied).

Constraints:
- 1 <= k <= n <= 2000
- speed.length == efficiency.length == n
- 1 <= speed[i] <= 10^5
- 1 <= efficiency[i] <= 10^7""",
    fn="maxPerformance",
    params=[("speed", "int[]"), ("efficiency", "int[]"), ("k", "int")],
    returns="long",
    examples=[([3, 12, 5, 2], [6, 2, 4, 9], 2), ([3, 12, 5, 2], [6, 2, 4, 9], 4), ([7], [3], 1)],
    example_notes=["Engineers 1 and 2: (12 + 5) * min(2, 4) = 34.", "All four: 22 * 2 = 44."],
    cases=[([1], [1], 1), ([100000] * 3, [10000000] * 3, 3), ([1, 1, 1], [5, 4, 3], 1), ([5, 1, 9], [1, 10, 2], 2),
           ([2, 2, 2, 2], [1, 2, 3, 4], 2)],
    gen=_rand_performance,
    hints=[
        "Fix which engineer has the smallest efficiency in the team. Who else should join?",
        "Process engineers by efficiency from high to low; everyone seen so far may join the current minimum.",
        "Among them, keep the k largest speeds with a min-heap and a running sum.",
    ],
    approach={
        "title": "Sort by Efficiency + Min-Heap of Speeds",
        "pattern": "Fix the bottleneck, then pick the best k from a growing pool with a heap.",
        "intuition": "If engineer i is the least efficient member, the others must have efficiency >= efficiency[i], and we want the k - 1 fastest of them. Walking in decreasing efficiency, the candidates only grow.",
        "algorithm": "Sort engineers by efficiency descending. Push each speed into a min-heap and add it to a sum; if the heap has more than k speeds, pop the smallest and subtract it. After each step update best = max(best, sum * efficiency).",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="k = 1 (best single engineer); k = n; equal efficiencies.",
    pitfalls="Overflowing 32-bit integers in sum * efficiency; forcing exactly k members when fewer can be better.",
    solutions={
        "python": '''
def maxPerformance(speed: List[int], efficiency: List[int], k: int) -> int:
    order = sorted(range(len(speed)), key=lambda i: -efficiency[i])
    heap, total, best = [], 0, 0
    for i in order:
        heappush(heap, speed[i])
        total += speed[i]
        if len(heap) > k:
            total -= heappop(heap)
        best = max(best, total * efficiency[i])
    return best
''',
        "javascript": _JS_HEAP + '''
function maxPerformance(speed, efficiency, k) {
    const order = speed.map((_, i) => i).sort((a, b) => efficiency[b] - efficiency[a]);
    const heap = new BinaryHeap((a, b) => a < b);
    let total = 0, best = 0;
    for (const i of order) {
        heap.push(speed[i]);
        total += speed[i];
        if (heap.size > k) total -= heap.pop();
        best = Math.max(best, total * efficiency[i]);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public long maxPerformance(int[] speed, int[] efficiency, int k) {
        int n = speed.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(efficiency[b], efficiency[a]));
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        long total = 0, best = 0;
        for (int i : order) {
            heap.add(speed[i]);
            total += speed[i];
            if (heap.size() > k) total -= heap.poll();
            best = Math.max(best, total * efficiency[i]);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long maxPerformance(vector<int>& speed, vector<int>& efficiency, int k) {
        int n = speed.size();
        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return efficiency[a] > efficiency[b]; });
        priority_queue<int, vector<int>, greater<int>> heap;
        long long total = 0, best = 0;
        for (int i : order) {
            heap.push(speed[i]);
            total += speed[i];
            if ((int) heap.size() > k) { total -= heap.top(); heap.pop(); }
            best = max(best, total * efficiency[i]);
        }
        return best;
    }
};
''',
        "c": _C_HEAP + '''
static int* g_eff;

static int lessInt(int a, int b) { return a < b; }

static int byEffDesc(const void* a, const void* b) {
    int x = g_eff[*(const int*) a], y = g_eff[*(const int*) b];
    return (y > x) - (y < x);
}

long long maxPerformance(int* speed, int speedSize, int* efficiency, int efficiencySize, int k) {
    int n = speedSize;
    int* order = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) order[i] = i;
    g_eff = efficiency;
    qsort(order, n, sizeof(int), byEffDesc);
    IntHeap heap = { malloc(sizeof(int) * (n + 1)), 0, lessInt };
    long long total = 0, best = 0;
    for (int t = 0; t < n; t++) {
        int i = order[t];
        heapPush(&heap, speed[i]);
        total += speed[i];
        if (heap.n > k) total -= heapPop(&heap);
        long long perf = total * efficiency[i];
        if (perf > best) best = perf;
    }
    free(heap.a);
    free(order);
    return best;
}
''',
        "go": '''
import (
    "container/heap"
    "sort"
)
''' + _GO_HEAP + '''
func maxPerformance(speed []int, efficiency []int, k int) int {
    order := make([]int, len(speed))
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool { return efficiency[order[a]] > efficiency[order[b]] })
    h := &prioQueue{less: func(a, b []int) bool { return a[0] < b[0] }}
    total, best := 0, 0
    for _, i := range order {
        heap.Push(h, []int{speed[i]})
        total += speed[i]
        if h.Len() > k {
            total -= heap.Pop(h).([]int)[0]
        }
        if total*efficiency[i] > best {
            best = total * efficiency[i]
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public long maxPerformance(int[] speed, int[] efficiency, int k) {
        int[] order = Enumerable.Range(0, speed.Length).ToArray();
        Array.Sort(order, (a, b) => efficiency[b].CompareTo(efficiency[a]));
        var heap = new PriorityQueue<int, int>();
        long total = 0, best = 0;
        foreach (int i in order) {
            heap.Enqueue(speed[i], speed[i]);
            total += speed[i];
            if (heap.Count > k) total -= heap.Dequeue();
            best = Math.Max(best, total * efficiency[i]);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Subsequence Score
# ---------------------------------------------------------------------------------------------

def _rand_subseq_score(rng):
    n = rng.randint(1000, 2000) if rng.random() < 0.15 else rng.randint(1, 30)
    lim = rng.choice([10, 100, 10**5])
    a = [rng.randint(0, lim) for _ in range(n)]
    b = [rng.randint(0, lim) for _ in range(n)]
    return (a, b, rng.randint(1, n))


P(
    "Maximum Subsequence Score",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting", "Heap (Priority Queue)"],
    companies=["Amazon", "Google"],
    description="""You are given two integer arrays nums1 and nums2 of the same length n and an integer k.

Choose exactly k distinct indices. Their score is (the sum of nums1 at those indices) multiplied by (the minimum of nums2 at those indices). Return the largest possible score.

Constraints:
- 1 <= k <= n <= 2000
- nums1.length == nums2.length == n
- 0 <= nums1[i], nums2[i] <= 10^5""",
    fn="maxScore",
    params=[("nums1", "int[]"), ("nums2", "int[]"), ("k", "int")],
    returns="long",
    examples=[([2, 5, 1, 4], [3, 1, 6, 2], 2), ([6, 0, 3], [2, 8, 4], 1), ([1, 1, 1], [9, 9, 9], 3)],
    example_notes=["Indices 0 and 3: (2 + 4) * min(3, 2) = 12, which beats every other pair."],
    cases=[([0], [0], 1), ([5], [7], 1), ([100000] * 4, [100000] * 4, 4), ([1, 2, 3, 4], [4, 3, 2, 1], 2),
           ([0, 0, 9], [5, 5, 0], 2)],
    gen=_rand_subseq_score,
    hints=[
        "Decide which index supplies the minimum of nums2. Which other indices are then allowed?",
        "Sort indices by nums2 descending. When index i is the minimum, any earlier index may join, and you want the k - 1 largest nums1 among them.",
        "Keep a min-heap of the k largest nums1 values seen so far together with their sum.",
    ],
    approach={
        "title": "Sort by nums2 + Size-k Min-Heap",
        "pattern": "Fix the bottleneck factor, maintain the best k of the other factor with a heap.",
        "intuition": "Walking indices by decreasing nums2, the current nums2 is the minimum of any group drawn from the indices seen so far; to maximise the sum we keep the k largest nums1 among them.",
        "algorithm": "Sort indices by nums2 descending. Push nums1[i] into a min-heap and add to sum; if the heap has more than k values pop the smallest. When it has exactly k values, best = max(best, sum * nums2[i]).",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="k = n (one possible choice); zeros in either array; k = 1.",
    pitfalls="Updating the answer before the heap holds k values; 32-bit overflow of the product.",
    solutions={
        "python": '''
def maxScore(nums1: List[int], nums2: List[int], k: int) -> int:
    order = sorted(range(len(nums1)), key=lambda i: -nums2[i])
    heap, total, best = [], 0, 0
    for i in order:
        heappush(heap, nums1[i])
        total += nums1[i]
        if len(heap) > k:
            total -= heappop(heap)
        if len(heap) == k:
            best = max(best, total * nums2[i])
    return best
''',
        "javascript": _JS_HEAP + '''
function maxScore(nums1, nums2, k) {
    const order = nums1.map((_, i) => i).sort((a, b) => nums2[b] - nums2[a]);
    const heap = new BinaryHeap((a, b) => a < b);
    let total = 0, best = 0;
    for (const i of order) {
        heap.push(nums1[i]);
        total += nums1[i];
        if (heap.size > k) total -= heap.pop();
        if (heap.size === k) best = Math.max(best, total * nums2[i]);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public long maxScore(int[] nums1, int[] nums2, int k) {
        int n = nums1.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(nums2[b], nums2[a]));
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        long total = 0, best = 0;
        for (int i : order) {
            heap.add(nums1[i]);
            total += nums1[i];
            if (heap.size() > k) total -= heap.poll();
            if (heap.size() == k) best = Math.max(best, total * nums2[i]);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long maxScore(vector<int>& nums1, vector<int>& nums2, int k) {
        int n = nums1.size();
        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return nums2[a] > nums2[b]; });
        priority_queue<int, vector<int>, greater<int>> heap;
        long long total = 0, best = 0;
        for (int i : order) {
            heap.push(nums1[i]);
            total += nums1[i];
            if ((int) heap.size() > k) { total -= heap.top(); heap.pop(); }
            if ((int) heap.size() == k) best = max(best, total * nums2[i]);
        }
        return best;
    }
};
''',
        "c": _C_HEAP + '''
static int* g_second;

static int lessInt(int a, int b) { return a < b; }

static int bySecondDesc(const void* a, const void* b) {
    int x = g_second[*(const int*) a], y = g_second[*(const int*) b];
    return (y > x) - (y < x);
}

long long maxScore(int* nums1, int nums1Size, int* nums2, int nums2Size, int k) {
    int n = nums1Size;
    int* order = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) order[i] = i;
    g_second = nums2;
    qsort(order, n, sizeof(int), bySecondDesc);
    IntHeap heap = { malloc(sizeof(int) * (n + 1)), 0, lessInt };
    long long total = 0, best = 0;
    for (int t = 0; t < n; t++) {
        int i = order[t];
        heapPush(&heap, nums1[i]);
        total += nums1[i];
        if (heap.n > k) total -= heapPop(&heap);
        if (heap.n == k && total * nums2[i] > best) best = total * nums2[i];
    }
    free(heap.a);
    free(order);
    return best;
}
''',
        "go": '''
import (
    "container/heap"
    "sort"
)
''' + _GO_HEAP + '''
func maxScore(nums1 []int, nums2 []int, k int) int {
    order := make([]int, len(nums1))
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool { return nums2[order[a]] > nums2[order[b]] })
    h := &prioQueue{less: func(a, b []int) bool { return a[0] < b[0] }}
    total, best := 0, 0
    for _, i := range order {
        heap.Push(h, []int{nums1[i]})
        total += nums1[i]
        if h.Len() > k {
            total -= heap.Pop(h).([]int)[0]
        }
        if h.Len() == k && total*nums2[i] > best {
            best = total * nums2[i]
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public long maxScore(int[] nums1, int[] nums2, int k) {
        int[] order = Enumerable.Range(0, nums1.Length).ToArray();
        Array.Sort(order, (a, b) => nums2[b].CompareTo(nums2[a]));
        var heap = new PriorityQueue<int, int>();
        long total = 0, best = 0;
        foreach (int i in order) {
            heap.Enqueue(nums1[i], nums1[i]);
            total += nums1[i];
            if (heap.Count > k) total -= heap.Dequeue();
            if (heap.Count == k) best = Math.Max(best, total * nums2[i]);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# IPO
# ---------------------------------------------------------------------------------------------

def _rand_ipo(rng):
    if rng.random() < 0.15:
        n = rng.randint(1000, 2000)
        profits = [rng.randint(0, 10**4) for _ in range(n)]
        capital = [rng.randint(0, 10**6) for _ in range(n)]
        return (rng.randint(1, 5000), rng.randint(0, 10**5), profits, capital)
    n = rng.randint(1, 30)
    profits = [rng.randint(0, 20) for _ in range(n)]
    capital = [rng.randint(0, 60) for _ in range(n)]
    return (rng.randint(1, n + 3), rng.randint(0, 20), profits, capital)


P(
    "IPO",
    difficulty="hard",
    tags=["Array", "Greedy", "Sorting", "Heap (Priority Queue)"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""A small company starts with capital w and may complete at most k projects, one after another, each at most once.

Project i can be started only when the current capital is at least capital[i]. Starting it costs nothing; finishing it adds profits[i] to the capital (the required capital is not spent).

Return the largest capital the company can have after finishing at most k projects.

Constraints:
- 1 <= k <= 5000
- 1 <= n <= 2000, where n == profits.length == capital.length
- 0 <= w <= 10^6
- 0 <= profits[i] <= 10^4
- 0 <= capital[i] <= 10^6""",
    fn="findMaximizedCapital",
    params=[("k", "int"), ("w", "int"), ("profits", "int[]"), ("capital", "int[]")],
    returns="int",
    examples=[(2, 1, [4, 2, 7], [1, 0, 5]), (3, 0, [1, 1, 1], [0, 1, 3]), (1, 10, [3, 8], [20, 30])],
    example_notes=["Do project 0 (capital 1 -> 5), then project 2 (5 -> 12).", "", "No project is affordable."],
    cases=[(1, 0, [0], [0]), (5, 0, [1, 2, 3], [0, 0, 0]), (1, 1000000, [10000], [1000000]), (2, 0, [5, 5], [1, 1]),
           (3, 2, [1, 3, 2, 5], [2, 4, 3, 6])],
    gen=_rand_ipo,
    hints=[
        "Capital only grows, so a project that is affordable now stays affordable forever.",
        "At each step, among all affordable projects pick the one with the largest profit.",
        "Sort projects by required capital and move newly affordable ones into a max-heap of profits.",
    ],
    approach={
        "title": "Sorted Unlock + Max-Heap of Profits",
        "pattern": "Greedy with two orderings: unlock by threshold, choose by value.",
        "intuition": "Taking the most profitable affordable project never hurts: it leaves the largest capital, which unlocks a superset of what any other choice would unlock.",
        "algorithm": "Sort indices by capital. Repeat k times: push the profits of all projects whose capital <= w into a max-heap; if the heap is empty stop; otherwise pop the best profit and add it to w.",
        "complexity": "Time O((n + k) log n), space O(n).",
        "time": "O((n + k) log n)",
        "space": "O(n)",
    },
    edge_cases="No affordable project at the start; k larger than n; projects with zero profit.",
    pitfalls="Scanning all projects each round (O(nk)); subtracting the required capital from w.",
    solutions={
        "python": '''
def findMaximizedCapital(k: int, w: int, profits: List[int], capital: List[int]) -> int:
    order = sorted(range(len(profits)), key=lambda i: capital[i])
    heap, p = [], 0  # heap: negated profits of affordable projects
    for _ in range(k):
        while p < len(order) and capital[order[p]] <= w:
            heappush(heap, -profits[order[p]])
            p += 1
        if not heap:
            break
        w -= heappop(heap)
    return w
''',
        "javascript": _JS_HEAP + '''
function findMaximizedCapital(k, w, profits, capital) {
    const order = profits.map((_, i) => i).sort((a, b) => capital[a] - capital[b]);
    const heap = new BinaryHeap((a, b) => a > b);
    let p = 0;
    for (let step = 0; step < k; step++) {
        while (p < order.length && capital[order[p]] <= w) heap.push(profits[order[p++]]);
        if (heap.size === 0) break;
        w += heap.pop();
    }
    return w;
}
''',
        "java": '''
class Solution {
    public int findMaximizedCapital(int k, int w, int[] profits, int[] capital) {
        int n = profits.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(capital[a], capital[b]));
        PriorityQueue<Integer> heap = new PriorityQueue<>(Collections.reverseOrder());
        int p = 0;
        for (int step = 0; step < k; step++) {
            while (p < n && capital[order[p]] <= w) heap.add(profits[order[p++]]);
            if (heap.isEmpty()) break;
            w += heap.poll();
        }
        return w;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findMaximizedCapital(int k, int w, vector<int>& profits, vector<int>& capital) {
        int n = profits.size();
        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return capital[a] < capital[b]; });
        priority_queue<int> heap;
        int p = 0;
        for (int step = 0; step < k; step++) {
            while (p < n && capital[order[p]] <= w) heap.push(profits[order[p++]]);
            if (heap.empty()) break;
            w += heap.top();
            heap.pop();
        }
        return w;
    }
};
''',
        "c": _C_HEAP + '''
static int* g_capital;

static int greaterInt(int a, int b) { return a > b; }

static int byCapital(const void* a, const void* b) {
    int x = g_capital[*(const int*) a], y = g_capital[*(const int*) b];
    return (x > y) - (x < y);
}

int findMaximizedCapital(int k, int w, int* profits, int profitsSize, int* capital, int capitalSize) {
    int n = profitsSize;
    int* order = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) order[i] = i;
    g_capital = capital;
    qsort(order, n, sizeof(int), byCapital);
    IntHeap heap = { malloc(sizeof(int) * (n + 1)), 0, greaterInt };
    int p = 0;
    for (int step = 0; step < k; step++) {
        while (p < n && capital[order[p]] <= w) heapPush(&heap, profits[order[p++]]);
        if (heap.n == 0) break;
        w += heapPop(&heap);
    }
    free(heap.a);
    free(order);
    return w;
}
''',
        "go": '''
import (
    "container/heap"
    "sort"
)
''' + _GO_HEAP + '''
func findMaximizedCapital(k int, w int, profits []int, capital []int) int {
    order := make([]int, len(profits))
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool { return capital[order[a]] < capital[order[b]] })
    h := &prioQueue{less: func(a, b []int) bool { return a[0] > b[0] }}
    p := 0
    for step := 0; step < k; step++ {
        for p < len(order) && capital[order[p]] <= w {
            heap.Push(h, []int{profits[order[p]]})
            p++
        }
        if h.Len() == 0 {
            break
        }
        w += heap.Pop(h).([]int)[0]
    }
    return w
}
''',
        "csharp": '''
public class Solution {
    public int findMaximizedCapital(int k, int w, int[] profits, int[] capital) {
        int[] order = Enumerable.Range(0, profits.Length).ToArray();
        Array.Sort(order, (a, b) => capital[a].CompareTo(capital[b]));
        var heap = new PriorityQueue<int, int>();
        int p = 0;
        for (int step = 0; step < k; step++) {
            while (p < order.Length && capital[order[p]] <= w) {
                heap.Enqueue(profits[order[p]], -profits[order[p]]);
                p++;
            }
            if (heap.Count == 0) break;
            w += heap.Dequeue();
        }
        return w;
    }
}
''',
    },
)

# ---------------------------------------------------------------------------------------------
# Minimum Cost to Hire K Workers
# ---------------------------------------------------------------------------------------------

def _hire_exact(quality, wage, k):
    """Exact optimum as a Fraction (same greedy in exact arithmetic, used only to reject rounding ties)."""

    order = sorted(range(len(quality)), key=lambda i: Fraction(wage[i], quality[i]))
    heap, total, best = [], 0, None
    for i in order:
        heapq.heappush(heap, -quality[i])
        total += quality[i]
        if len(heap) > k:
            total += heapq.heappop(heap)
        if len(heap) == k:
            cost = Fraction(wage[i], quality[i]) * total
            if best is None or cost < best:
                best = cost
    return best


def _no_rounding_tie(quality, wage, k):
    scaled = _hire_exact(quality, wage, k) * 10**5
    return scaled - (scaled.numerator // scaled.denominator) != Fraction(1, 2)


def _rand_hire(rng):
    while True:
        n = rng.randint(300, 1000) if rng.random() < 0.15 else rng.randint(1, 25)
        lim = rng.choice([10, 100])
        quality = [rng.randint(1, lim) for _ in range(n)]
        wage = [rng.randint(1, lim) for _ in range(n)]
        k = rng.randint(1, n)
        if _no_rounding_tie(quality, wage, k):
            return (quality, wage, k)


P(
    "Minimum Cost to Hire K Workers",
    difficulty="hard",
    tags=["Array", "Greedy", "Sorting", "Heap (Priority Queue)"],
    companies=["Google", "Amazon"],
    description="""There are n workers. Worker i has quality quality[i] and will not work for less than wage[i].

You must hire exactly k workers and pay each of them some amount of money (not necessarily an integer) so that:
- every hired worker receives at least their minimum wage, and
- pay is proportional to quality: within the group, each worker's pay divided by their quality is the same number.

Return the smallest total amount of money that hires a valid group. The answer is printed with 5 digits after the decimal point.

Constraints:
- 1 <= k <= n <= 1000
- quality.length == wage.length == n
- 1 <= quality[i], wage[i] <= 100""",
    fn="mincostToHireWorkers",
    params=[("quality", "int[]"), ("wage", "int[]"), ("k", "int")],
    returns="double",
    examples=[([4, 2, 5], [12, 10, 20], 2), ([3, 1, 2, 6], [9, 7, 2, 3], 3), ([8], [5], 1)],
    example_notes=["Hire workers 0 and 1 at 5 per unit of quality: 20 + 10 = 30 (worker 1 sets the rate)."],
    cases=[([1], [1], 1), ([100, 100], [1, 1], 2), ([1, 100], [100, 1], 1), ([3, 3, 3], [7, 7, 7], 2),
           ([5, 10, 4, 7], [20, 25, 30, 10], 4)],
    gen=_rand_hire,
    hints=[
        "In any group, the common pay rate must be at least wage[i] / quality[i] for every member, so the member with the largest such ratio sets the rate.",
        "If worker c sets the rate, the group costs ratio[c] * (total quality), so pick the k - 1 smallest qualities among workers with ratio <= ratio[c].",
        "Sort workers by ratio and keep the k smallest qualities seen so far in a max-heap.",
    ],
    approach={
        "title": "Sort by Wage/Quality Ratio + Max-Heap of Qualities",
        "pattern": "Fix the bottleneck (the highest ratio), minimise the other factor with a heap.",
        "intuition": "The cost of a group is (max ratio in the group) * (sum of qualities). Processing workers by increasing ratio makes the current worker the bottleneck, and we want the smallest total quality of k workers seen so far.",
        "algorithm": "Sort workers by wage / quality. Push each quality into a max-heap and add it to a sum; if the heap has more than k qualities, pop the largest and subtract it. When the heap holds k qualities, candidate = ratio * sum; return the minimum candidate.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="k = 1 (the cheapest single wage); k = n; several workers with the same ratio.",
    pitfalls="Computing the ratio with integer division; removing the smallest quality instead of the largest.",
    solutions={
        "python": '''
def mincostToHireWorkers(quality: List[int], wage: List[int], k: int) -> float:
    order = sorted(range(len(quality)), key=lambda i: wage[i] / quality[i])
    heap, total, best = [], 0, inf  # heap: negated qualities
    for i in order:
        heappush(heap, -quality[i])
        total += quality[i]
        if len(heap) > k:
            total += heappop(heap)
        if len(heap) == k:
            best = min(best, wage[i] / quality[i] * total)
    return best
''',
        "javascript": _JS_HEAP + '''
function mincostToHireWorkers(quality, wage, k) {
    const order = quality.map((_, i) => i).sort((a, b) => wage[a] / quality[a] - wage[b] / quality[b]);
    const heap = new BinaryHeap((a, b) => a > b);
    let total = 0, best = Infinity;
    for (const i of order) {
        heap.push(quality[i]);
        total += quality[i];
        if (heap.size > k) total -= heap.pop();
        if (heap.size === k) best = Math.min(best, wage[i] / quality[i] * total);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public double mincostToHireWorkers(int[] quality, int[] wage, int k) {
        int n = quality.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Double.compare((double) wage[a] / quality[a], (double) wage[b] / quality[b]));
        PriorityQueue<Integer> heap = new PriorityQueue<>(Collections.reverseOrder());
        long total = 0;
        double best = Double.MAX_VALUE;
        for (int i : order) {
            heap.add(quality[i]);
            total += quality[i];
            if (heap.size() > k) total -= heap.poll();
            if (heap.size() == k) best = Math.min(best, (double) wage[i] / quality[i] * total);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    double mincostToHireWorkers(vector<int>& quality, vector<int>& wage, int k) {
        int n = quality.size();
        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) {
            return (double) wage[a] / quality[a] < (double) wage[b] / quality[b];
        });
        priority_queue<int> heap;
        long long total = 0;
        double best = 1e300;
        for (int i : order) {
            heap.push(quality[i]);
            total += quality[i];
            if ((int) heap.size() > k) { total -= heap.top(); heap.pop(); }
            if ((int) heap.size() == k) best = min(best, (double) wage[i] / quality[i] * total);
        }
        return best;
    }
};
''',
        "c": _C_HEAP + '''
static int* g_quality;
static int* g_wage;

static int greaterInt(int a, int b) { return a > b; }

static int byRatio(const void* a, const void* b) {
    int i = *(const int*) a, j = *(const int*) b;
    double x = (double) g_wage[i] / g_quality[i], y = (double) g_wage[j] / g_quality[j];
    return (x > y) - (x < y);
}

double mincostToHireWorkers(int* quality, int qualitySize, int* wage, int wageSize, int k) {
    int n = qualitySize;
    int* order = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) order[i] = i;
    g_quality = quality;
    g_wage = wage;
    qsort(order, n, sizeof(int), byRatio);
    IntHeap heap = { malloc(sizeof(int) * (n + 1)), 0, greaterInt };
    long long total = 0;
    double best = 1e300;
    for (int t = 0; t < n; t++) {
        int i = order[t];
        heapPush(&heap, quality[i]);
        total += quality[i];
        if (heap.n > k) total -= heapPop(&heap);
        if (heap.n == k) {
            double cost = (double) wage[i] / quality[i] * total;
            if (cost < best) best = cost;
        }
    }
    free(heap.a);
    free(order);
    return best;
}
''',
        "go": '''
import (
    "container/heap"
    "sort"
)
''' + _GO_HEAP + '''
func mincostToHireWorkers(quality []int, wage []int, k int) float64 {
    order := make([]int, len(quality))
    for i := range order {
        order[i] = i
    }
    ratio := func(i int) float64 { return float64(wage[i]) / float64(quality[i]) }
    sort.Slice(order, func(a, b int) bool { return ratio(order[a]) < ratio(order[b]) })
    h := &prioQueue{less: func(a, b []int) bool { return a[0] > b[0] }}
    total := 0
    best := 1e300
    for _, i := range order {
        heap.Push(h, []int{quality[i]})
        total += quality[i]
        if h.Len() > k {
            total -= heap.Pop(h).([]int)[0]
        }
        if h.Len() == k {
            if cost := ratio(i) * float64(total); cost < best {
                best = cost
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public double mincostToHireWorkers(int[] quality, int[] wage, int k) {
        int[] order = Enumerable.Range(0, quality.Length).ToArray();
        Array.Sort(order, (a, b) => ((double) wage[a] / quality[a]).CompareTo((double) wage[b] / quality[b]));
        var heap = new PriorityQueue<int, int>();
        long total = 0;
        double best = double.MaxValue;
        foreach (int i in order) {
            heap.Enqueue(quality[i], -quality[i]);
            total += quality[i];
            if (heap.Count > k) total -= heap.Dequeue();
            if (heap.Count == k) best = Math.Min(best, (double) wage[i] / quality[i] * total);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Smallest Range Covering Elements from K Lists
# ---------------------------------------------------------------------------------------------

def _rand_smallest_range(rng):
    if rng.random() < 0.15:
        rows, length, lim = rng.randint(20, 40), 50, 10**5
    else:
        rows, length, lim = rng.randint(1, 6), 8, rng.choice([5, 20, 1000])
    return ([sorted(rng.randint(-lim, lim) for _ in range(rng.randint(1, length))) for _ in range(rows)],)


P(
    "Smallest Range Covering Elements from K Lists",
    difficulty="hard",
    tags=["Array", "Hash Table", "Greedy", "Sliding Window", "Sorting", "Heap (Priority Queue)"],
    companies=["Google", "Amazon", "Snapchat"],
    description="""You are given k lists of integers, one per row of nums; each row is sorted in non-decreasing order.

Find the range [a, b] (a <= b) of the shortest length b - a such that every row contains at least one value x with a <= x <= b. If several ranges have the same length, return the one with the smaller a.

Return the range as an array [a, b].

Constraints:
- 1 <= k <= 40
- 1 <= nums[i].length <= 50
- -10^5 <= nums[i][j] <= 10^5
- Each row is sorted in non-decreasing order.""",
    fn="smallestRange",
    params=[("nums", "int[][]")],
    returns="int[]",
    examples=[([[1, 8, 14, 30], [3, 9, 25], [7, 16, 28]],), ([[4, 4], [4], [4, 5]],), ([[-3, 10], [2, 20]],)],
    example_notes=["[7, 9] holds 8, 9 and 7, one from each row; no shorter range works."],
    cases=[([[5]],), ([[1, 2, 3]],), ([[1], [100000]],), ([[-100000], [100000]],), ([[1, 5], [2, 6], [3, 7]],),
           ([[0, 10], [0, 10], [5]],)],
    gen=_rand_smallest_range,
    hints=[
        "Imagine one pointer into each row. The range covering the pointed-at values is [min, max] of them.",
        "To have any chance of a shorter range you must move the pointer that holds the minimum value forward.",
        "Keep the pointed-at values in a min-heap and track the current maximum; stop when a row runs out.",
    ],
    approach={
        "title": "K-Way Merge with a Min-Heap",
        "pattern": "Heap over k sorted lists (multi-pointer sweep).",
        "intuition": "For a fixed left end equal to the current minimum, the tightest covering range uses the next value of each row at or after it, which is exactly the current pointer set. Advancing the minimum enumerates every useful left end in increasing order.",
        "algorithm": "Push (nums[r][0], r, 0) for every row and track hi = maximum of them. Repeatedly pop (lo, r, i): if hi - lo is strictly smaller than the best length, record [lo, hi]. If row r has no next value, stop; otherwise push its next value and update hi.",
        "complexity": "Time O(N log k) where N is the total number of values, space O(k).",
        "time": "O(N log k)",
        "space": "O(k)",
    },
    edge_cases="A single row (range of length 0); identical values across rows; negative values.",
    pitfalls="Using <= when updating the best range (breaks the smaller-a tie rule); continuing after one row is exhausted.",
    solutions={
        "python": '''
def smallestRange(nums: List[List[int]]) -> List[int]:
    heap = [(row[0], r, 0) for r, row in enumerate(nums)]
    heapify(heap)
    hi = max(row[0] for row in nums)
    best_lo, best_hi = heap[0][0], hi
    while True:
        lo, r, i = heappop(heap)
        if hi - lo < best_hi - best_lo:
            best_lo, best_hi = lo, hi
        if i + 1 == len(nums[r]):
            break
        nxt = nums[r][i + 1]
        heappush(heap, (nxt, r, i + 1))
        hi = max(hi, nxt)
    return [best_lo, best_hi]
''',
        "javascript": _JS_HEAP + '''
function smallestRange(nums) {
    const heap = new BinaryHeap((a, b) => a[0] < b[0]);
    let hi = -Infinity;
    nums.forEach((row, r) => { heap.push([row[0], r, 0]); hi = Math.max(hi, row[0]); });
    let bestLo = heap.peek()[0], bestHi = hi;
    for (;;) {
        const [lo, r, i] = heap.pop();
        if (hi - lo < bestHi - bestLo) { bestLo = lo; bestHi = hi; }
        if (i + 1 === nums[r].length) break;
        const nxt = nums[r][i + 1];
        heap.push([nxt, r, i + 1]);
        hi = Math.max(hi, nxt);
    }
    return [bestLo, bestHi];
}
''',
        "java": '''
class Solution {
    public int[] smallestRange(int[][] nums) {
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        int hi = Integer.MIN_VALUE;
        for (int r = 0; r < nums.length; r++) {
            heap.add(new int[]{nums[r][0], r, 0});
            hi = Math.max(hi, nums[r][0]);
        }
        int bestLo = heap.peek()[0], bestHi = hi;
        while (true) {
            int[] top = heap.poll();
            int lo = top[0], r = top[1], i = top[2];
            if (hi - lo < bestHi - bestLo) { bestLo = lo; bestHi = hi; }
            if (i + 1 == nums[r].length) break;
            int nxt = nums[r][i + 1];
            heap.add(new int[]{nxt, r, i + 1});
            hi = Math.max(hi, nxt);
        }
        return new int[]{bestLo, bestHi};
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> smallestRange(vector<vector<int>>& nums) {
        priority_queue<array<int, 3>, vector<array<int, 3>>, greater<array<int, 3>>> heap;
        int hi = INT_MIN;
        for (int r = 0; r < (int) nums.size(); r++) {
            heap.push({nums[r][0], r, 0});
            hi = max(hi, nums[r][0]);
        }
        int bestLo = heap.top()[0], bestHi = hi;
        while (true) {
            auto [lo, r, i] = heap.top();
            heap.pop();
            if (hi - lo < bestHi - bestLo) { bestLo = lo; bestHi = hi; }
            if (i + 1 == (int) nums[r].size()) break;
            int nxt = nums[r][i + 1];
            heap.push({nxt, r, i + 1});
            hi = max(hi, nxt);
        }
        return {bestLo, bestHi};
    }
};
''',
        "c": _C_HEAP + '''
static int** g_rows;
static int* g_pos;

/* heap entries are row numbers, ordered by the value each row currently points at */
static int rowLess(int a, int b) { return g_rows[a][g_pos[a]] < g_rows[b][g_pos[b]]; }

int* smallestRange(int** nums, int numsSize, int* numsColSize, int* returnSize) {
    g_rows = nums;
    g_pos = calloc(numsSize, sizeof(int));
    IntHeap heap = { malloc(sizeof(int) * (numsSize + 1)), 0, rowLess };
    int hi = INT_MIN;
    for (int r = 0; r < numsSize; r++) {
        heapPush(&heap, r);
        if (nums[r][0] > hi) hi = nums[r][0];
    }
    int bestLo = nums[heap.a[0]][0], bestHi = hi;
    while (1) {
        int r = heapPop(&heap);
        int lo = nums[r][g_pos[r]];
        if (hi - lo < bestHi - bestLo) { bestLo = lo; bestHi = hi; }
        if (g_pos[r] + 1 == numsColSize[r]) break;
        g_pos[r]++;
        int nxt = nums[r][g_pos[r]];
        heapPush(&heap, r);
        if (nxt > hi) hi = nxt;
    }
    free(heap.a);
    free(g_pos);
    int* out = malloc(sizeof(int) * 2);
    out[0] = bestLo;
    out[1] = bestHi;
    *returnSize = 2;
    return out;
}
''',
        "go": 'import "container/heap"\n' + _GO_HEAP + '''
func smallestRange(nums [][]int) []int {
    h := &prioQueue{less: func(a, b []int) bool { return a[0] < b[0] }}
    hi := nums[0][0]
    for r, row := range nums {
        heap.Push(h, []int{row[0], r, 0})
        if row[0] > hi {
            hi = row[0]
        }
    }
    bestLo, bestHi := h.items[0][0], hi
    for {
        top := heap.Pop(h).([]int)
        lo, r, i := top[0], top[1], top[2]
        if hi-lo < bestHi-bestLo {
            bestLo, bestHi = lo, hi
        }
        if i+1 == len(nums[r]) {
            break
        }
        nxt := nums[r][i+1]
        heap.Push(h, []int{nxt, r, i + 1})
        if nxt > hi {
            hi = nxt
        }
    }
    return []int{bestLo, bestHi}
}
''',
        "csharp": '''
public class Solution {
    public int[] smallestRange(int[][] nums) {
        var heap = new PriorityQueue<(int r, int i), int>();
        int hi = int.MinValue;
        for (int r = 0; r < nums.Length; r++) {
            heap.Enqueue((r, 0), nums[r][0]);
            hi = Math.Max(hi, nums[r][0]);
        }
        heap.TryPeek(out _, out int bestLo);
        int bestHi = hi;
        while (true) {
            var (r, i) = heap.Dequeue();
            int lo = nums[r][i];
            if (hi - lo < bestHi - bestLo) { bestLo = lo; bestHi = hi; }
            if (i + 1 == nums[r].Length) break;
            int nxt = nums[r][i + 1];
            heap.Enqueue((r, i + 1), nxt);
            hi = Math.Max(hi, nxt);
        }
        return new[] { bestLo, bestHi };
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find K Pairs with Smallest Sums
# ---------------------------------------------------------------------------------------------

def _rand_k_pairs(rng):
    if rng.random() < 0.12:
        n1, n2, lim = rng.randint(500, 1000), rng.randint(500, 1000), 10**6
    else:
        n1, n2, lim = rng.randint(1, 15), rng.randint(1, 15), rng.choice([3, 20, 1000])
    a = sorted(rng.randint(-lim, lim) for _ in range(n1))
    b = sorted(rng.randint(-lim, lim) for _ in range(n2))
    return (a, b, rng.randint(1, min(n1 * n2, 1000)))


P(
    "Find K Pairs with Smallest Sums",
    difficulty="medium",
    tags=["Array", "Heap (Priority Queue)"],
    companies=["Google", "Amazon", "LinkedIn"],
    description="""You are given two integer arrays nums1 and nums2, each sorted in non-decreasing order, and an integer k.

A pair (i, j) takes one value from each array: nums1[i] and nums2[j]. Order all pairs by the sum nums1[i] + nums2[j]; pairs with equal sums are ordered by i, then by j. Return the first k pairs in this order, each written as the row [nums1[i], nums2[j]].

Constraints:
- 1 <= nums1.length, nums2.length <= 1000
- -10^6 <= nums1[i], nums2[j] <= 10^6
- Both arrays are sorted in non-decreasing order.
- 1 <= k <= min(nums1.length * nums2.length, 1000)""",
    fn="kSmallestPairs",
    params=[("nums1", "int[]"), ("nums2", "int[]"), ("k", "int")],
    returns="int[][]",
    examples=[([1, 4, 9], [2, 3, 10], 4), ([0, 0, 5], [1, 1], 3), ([-2], [7], 1)],
    example_notes=["Sums in order: 1+2, 1+3, 4+2, 4+3."],
    cases=[([1], [1], 1), ([1, 1, 1], [1, 1, 1], 9), ([-5, 0, 5], [-5, 0, 5], 5), ([1, 2], [3], 2), ([1000000], [-1000000, 1000000], 2)],
    gen=_rand_k_pairs,
    hints=[
        "For a fixed i, the pairs (i, 0), (i, 1), ... already come in increasing order.",
        "So this is a merge of sorted sequences: keep the next unused pair of each row in a min-heap keyed by (sum, i, j).",
        "Only the first min(k, nums1.length) rows can ever contribute, and when you pop (i, j) push (i, j + 1).",
    ],
    approach={
        "title": "Heap Merge of Sorted Rows",
        "pattern": "K-way merge with a heap.",
        "intuition": "Row i of the (virtual) sum matrix is sorted, so the next pair in the global order is always the smallest head among the rows; a heap finds it in O(log k).",
        "algorithm": "Push (nums1[i] + nums2[0], i, 0) for i < min(k, n1). Pop k times: output [nums1[i], nums2[j]] and, if j + 1 < n2, push (nums1[i] + nums2[j + 1], i, j + 1).",
        "complexity": "Time O(k log k), space O(k).",
        "time": "O(k log k)",
        "space": "O(k)",
    },
    edge_cases="k equal to all pairs; many equal sums (tie order matters); negative values.",
    pitfalls="Comparing only by sum (ties come out in a different order); pushing (i + 1, j) and (i, j + 1) without de-duplication.",
    solutions={
        "python": '''
def kSmallestPairs(nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
    heap = [(nums1[i] + nums2[0], i, 0) for i in range(min(k, len(nums1)))]
    heapify(heap)
    out = []
    while heap and len(out) < k:
        _, i, j = heappop(heap)
        out.append([nums1[i], nums2[j]])
        if j + 1 < len(nums2):
            heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))
    return out
''',
        "javascript": _JS_HEAP + '''
function kSmallestPairs(nums1, nums2, k) {
    const heap = new BinaryHeap((a, b) => a[0] !== b[0] ? a[0] < b[0] : a[1] !== b[1] ? a[1] < b[1] : a[2] < b[2]);
    for (let i = 0; i < Math.min(k, nums1.length); i++) heap.push([nums1[i] + nums2[0], i, 0]);
    const out = [];
    while (heap.size && out.length < k) {
        const [, i, j] = heap.pop();
        out.push([nums1[i], nums2[j]]);
        if (j + 1 < nums2.length) heap.push([nums1[i] + nums2[j + 1], i, j + 1]);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] kSmallestPairs(int[] nums1, int[] nums2, int k) {
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) ->
            a[0] != b[0] ? Integer.compare(a[0], b[0]) : a[1] != b[1] ? Integer.compare(a[1], b[1]) : Integer.compare(a[2], b[2]));
        for (int i = 0; i < Math.min(k, nums1.length); i++) heap.add(new int[]{nums1[i] + nums2[0], i, 0});
        List<int[]> out = new ArrayList<>();
        while (!heap.isEmpty() && out.size() < k) {
            int[] top = heap.poll();
            int i = top[1], j = top[2];
            out.add(new int[]{nums1[i], nums2[j]});
            if (j + 1 < nums2.length) heap.add(new int[]{nums1[i] + nums2[j + 1], i, j + 1});
        }
        return out.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> kSmallestPairs(vector<int>& nums1, vector<int>& nums2, int k) {
        priority_queue<array<int, 3>, vector<array<int, 3>>, greater<array<int, 3>>> heap;
        for (int i = 0; i < min(k, (int) nums1.size()); i++) heap.push({nums1[i] + nums2[0], i, 0});
        vector<vector<int>> out;
        while (!heap.empty() && (int) out.size() < k) {
            auto [s, i, j] = heap.top();
            heap.pop();
            out.push_back({nums1[i], nums2[j]});
            if (j + 1 < (int) nums2.size()) heap.push({nums1[i] + nums2[j + 1], i, j + 1});
        }
        return out;
    }
};
''',
        "c": _C_HEAP + '''
static int* g_a;
static int* g_b;
static int g_n2;

/* heap entries encode the pair (i, j) as i * n2 + j; order by (sum, i, j) */
static int pairLess(int x, int y) {
    int sx = g_a[x / g_n2] + g_b[x % g_n2], sy = g_a[y / g_n2] + g_b[y % g_n2];
    if (sx != sy) return sx < sy;
    return x < y;
}

int** kSmallestPairs(int* nums1, int nums1Size, int* nums2, int nums2Size, int k, int* returnSize, int** returnColumnSizes) {
    g_a = nums1;
    g_b = nums2;
    g_n2 = nums2Size;
    int rows = k < nums1Size ? k : nums1Size;
    IntHeap heap = { malloc(sizeof(int) * (rows + 1)), 0, pairLess };
    for (int i = 0; i < rows; i++) heapPush(&heap, i * nums2Size);
    int** out = malloc(sizeof(int*) * k);
    int* cols = malloc(sizeof(int) * k);
    int count = 0;
    while (heap.n > 0 && count < k) {
        int e = heapPop(&heap);
        int i = e / nums2Size, j = e % nums2Size;
        out[count] = malloc(sizeof(int) * 2);
        out[count][0] = nums1[i];
        out[count][1] = nums2[j];
        cols[count++] = 2;
        if (j + 1 < nums2Size) heapPush(&heap, e + 1);
    }
    free(heap.a);
    *returnSize = count;
    *returnColumnSizes = cols;
    return out;
}
''',
        "go": 'import "container/heap"\n' + _GO_HEAP + '''
func kSmallestPairs(nums1 []int, nums2 []int, k int) [][]int {
    h := &prioQueue{less: func(a, b []int) bool {
        if a[0] != b[0] {
            return a[0] < b[0]
        }
        if a[1] != b[1] {
            return a[1] < b[1]
        }
        return a[2] < b[2]
    }}
    for i := 0; i < k && i < len(nums1); i++ {
        heap.Push(h, []int{nums1[i] + nums2[0], i, 0})
    }
    out := [][]int{}
    for h.Len() > 0 && len(out) < k {
        top := heap.Pop(h).([]int)
        i, j := top[1], top[2]
        out = append(out, []int{nums1[i], nums2[j]})
        if j+1 < len(nums2) {
            heap.Push(h, []int{nums1[i] + nums2[j+1], i, j + 1})
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] kSmallestPairs(int[] nums1, int[] nums2, int k) {
        var heap = new PriorityQueue<(int i, int j), (int s, int i, int j)>();
        for (int i = 0; i < Math.Min(k, nums1.Length); i++) heap.Enqueue((i, 0), (nums1[i] + nums2[0], i, 0));
        var result = new List<int[]>();
        while (heap.Count > 0 && result.Count < k) {
            var (i, j) = heap.Dequeue();
            result.Add(new[] { nums1[i], nums2[j] });
            if (j + 1 < nums2.Length) heap.Enqueue((i, j + 1), (nums1[i] + nums2[j + 1], i, j + 1));
        }
        return result.ToArray();
    }
}
''',
    },
)

# ---------------------------------------------------------------------------------------------
# Single-Threaded CPU
# ---------------------------------------------------------------------------------------------

def _rand_cpu(rng):
    if rng.random() < 0.15:
        n, lim = rng.randint(1000, 2000), rng.choice([1000, 10**9])
    else:
        n, lim = rng.randint(1, 20), rng.choice([5, 20, 10**9])
    return ([[rng.randint(1, lim), rng.randint(1, lim)] for _ in range(n)],)


P(
    "Single-Threaded CPU",
    difficulty="medium",
    tags=["Array", "Sorting", "Heap (Priority Queue)"],
    companies=["Amazon", "Google"],
    description="""A processor runs one task at a time. Task i is described by tasks[i] = [enqueueTime, processingTime]: it becomes available at time enqueueTime and needs processingTime units of uninterrupted work.

The processor follows these rules:
- If it is idle and no task is available, it waits until the next task becomes available.
- If it is idle and tasks are available, it starts the available task with the shortest processing time; ties go to the smallest index.
- Once started, a task runs to completion; the processor may pick the next task at the very moment the previous one finishes.

Return the indices of the tasks in the order the processor runs them.

Constraints:
- 1 <= tasks.length <= 2000
- tasks[i].length == 2
- 1 <= enqueueTime, processingTime <= 10^9""",
    fn="getOrder",
    params=[("tasks", "int[][]")],
    returns="int[]",
    examples=[([[2, 5], [3, 1], [4, 2], [20, 1]],), ([[6, 3], [6, 3], [6, 1]],), ([[1, 9]],)],
    example_notes=["Task 0 runs 2..7; at 7 tasks 1 and 2 wait and task 1 is shorter; task 3 arrives later."],
    cases=[([[1, 1]],), ([[1, 1], [1, 1]],), ([[1000000000, 1000000000], [1, 1000000000]],), ([[5, 2], [1, 10], [2, 1]],),
           ([[1, 3], [2, 2], [3, 1], [100, 5]],)],
    gen=_rand_cpu,
    hints=[
        "Simulate time. Which tasks can be chosen at the current moment?",
        "Sort tasks by enqueue time and move every task that has arrived into a min-heap keyed by (processing time, index).",
        "When the heap is empty, jump the clock forward to the next enqueue time. Use 64-bit time.",
    ],
    approach={
        "title": "Event Simulation with a Min-Heap",
        "pattern": "Scheduling simulation: sort by arrival, choose by priority with a heap.",
        "intuition": "At each decision point the set of available tasks only grows by arrivals, and the rule picks the minimum (processing time, index) among them, which is a heap operation.",
        "algorithm": "Sort indices by enqueue time. time = 0. Until every task ran: if the heap is empty and the next task arrives after time, set time to its arrival. Push all tasks with enqueue <= time as (processing, index). Pop the minimum, add its processing time to time and append its index.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Idle gaps between tasks; many tasks with the same arrival and processing time (index decides); very large times.",
    pitfalls="32-bit overflow of the clock; advancing time by one unit at a time; choosing by enqueue time instead of processing time.",
    solutions={
        "python": '''
def getOrder(tasks: List[List[int]]) -> List[int]:
    n = len(tasks)
    order = sorted(range(n), key=lambda i: tasks[i][0])
    heap, out, time, p = [], [], 0, 0
    while len(out) < n:
        if not heap and time < tasks[order[p]][0]:
            time = tasks[order[p]][0]
        while p < n and tasks[order[p]][0] <= time:
            heappush(heap, (tasks[order[p]][1], order[p]))
            p += 1
        proc, i = heappop(heap)
        time += proc
        out.append(i)
    return out
''',
        "javascript": _JS_HEAP + '''
function getOrder(tasks) {
    const n = tasks.length;
    const order = tasks.map((_, i) => i).sort((a, b) => tasks[a][0] - tasks[b][0]);
    const heap = new BinaryHeap((a, b) => tasks[a][1] !== tasks[b][1] ? tasks[a][1] < tasks[b][1] : a < b);
    const out = [];
    let time = 0, p = 0;
    while (out.length < n) {
        if (heap.size === 0 && time < tasks[order[p]][0]) time = tasks[order[p]][0];
        while (p < n && tasks[order[p]][0] <= time) heap.push(order[p++]);
        const i = heap.pop();
        time += tasks[i][1];
        out.push(i);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] getOrder(int[][] tasks) {
        int n = tasks.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(tasks[a][0], tasks[b][0]));
        PriorityQueue<Integer> heap = new PriorityQueue<>((a, b) ->
            tasks[a][1] != tasks[b][1] ? Integer.compare(tasks[a][1], tasks[b][1]) : Integer.compare(a, b));
        int[] out = new int[n];
        long time = 0;
        int p = 0;
        for (int done = 0; done < n; done++) {
            if (heap.isEmpty() && time < tasks[order[p]][0]) time = tasks[order[p]][0];
            while (p < n && tasks[order[p]][0] <= time) heap.add(order[p++]);
            int i = heap.poll();
            time += tasks[i][1];
            out[done] = i;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> getOrder(vector<vector<int>>& tasks) {
        int n = tasks.size();
        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return tasks[a][0] < tasks[b][0]; });
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> heap;
        vector<int> out;
        long long time = 0;
        int p = 0;
        while ((int) out.size() < n) {
            if (heap.empty() && time < tasks[order[p]][0]) time = tasks[order[p]][0];
            while (p < n && tasks[order[p]][0] <= time) {
                heap.push({tasks[order[p]][1], order[p]});
                p++;
            }
            auto [proc, i] = heap.top();
            heap.pop();
            time += proc;
            out.push_back(i);
        }
        return out;
    }
};
''',
        "c": _C_HEAP + '''
static int** g_tasks;

static int taskLess(int a, int b) {
    if (g_tasks[a][1] != g_tasks[b][1]) return g_tasks[a][1] < g_tasks[b][1];
    return a < b;
}

static int byEnqueue(const void* a, const void* b) {
    int x = g_tasks[*(const int*) a][0], y = g_tasks[*(const int*) b][0];
    return (x > y) - (x < y);
}

int* getOrder(int** tasks, int tasksSize, int* tasksColSize, int* returnSize) {
    int n = tasksSize;
    g_tasks = tasks;
    int* order = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) order[i] = i;
    qsort(order, n, sizeof(int), byEnqueue);
    IntHeap heap = { malloc(sizeof(int) * (n + 1)), 0, taskLess };
    int* out = malloc(sizeof(int) * n);
    long long time = 0;
    int p = 0;
    for (int done = 0; done < n; done++) {
        if (heap.n == 0 && time < tasks[order[p]][0]) time = tasks[order[p]][0];
        while (p < n && tasks[order[p]][0] <= time) heapPush(&heap, order[p++]);
        int i = heapPop(&heap);
        time += tasks[i][1];
        out[done] = i;
    }
    free(heap.a);
    free(order);
    *returnSize = n;
    return out;
}
''',
        "go": '''
import (
    "container/heap"
    "sort"
)
''' + _GO_HEAP + '''
func getOrder(tasks [][]int) []int {
    n := len(tasks)
    order := make([]int, n)
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool { return tasks[order[a]][0] < tasks[order[b]][0] })
    h := &prioQueue{less: func(a, b []int) bool {
        if a[0] != b[0] {
            return a[0] < b[0]
        }
        return a[1] < b[1]
    }}
    out := make([]int, 0, n)
    time, p := 0, 0
    for len(out) < n {
        if h.Len() == 0 && time < tasks[order[p]][0] {
            time = tasks[order[p]][0]
        }
        for p < n && tasks[order[p]][0] <= time {
            heap.Push(h, []int{tasks[order[p]][1], order[p]})
            p++
        }
        top := heap.Pop(h).([]int)
        time += top[0]
        out = append(out, top[1])
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] getOrder(int[][] tasks) {
        int n = tasks.Length;
        int[] order = Enumerable.Range(0, n).ToArray();
        Array.Sort(order, (a, b) => tasks[a][0].CompareTo(tasks[b][0]));
        var heap = new PriorityQueue<int, (int proc, int idx)>();
        int[] result = new int[n];
        long time = 0;
        int p = 0;
        for (int done = 0; done < n; done++) {
            if (heap.Count == 0 && time < tasks[order[p]][0]) time = tasks[order[p]][0];
            while (p < n && tasks[order[p]][0] <= time) {
                heap.Enqueue(order[p], (tasks[order[p]][1], order[p]));
                p++;
            }
            int i = heap.Dequeue();
            time += tasks[i][1];
            result[done] = i;
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Process Tasks Using Servers
# ---------------------------------------------------------------------------------------------

def _rand_servers(rng):
    if rng.random() < 0.15:
        n, m = rng.randint(1, 2000), rng.randint(1000, 2000)
        wl, dl = 2 * 10**5, rng.choice([10, 2 * 10**5])
    else:
        n, m = rng.randint(1, 8), rng.randint(1, 30)
        wl, dl = rng.choice([3, 10]), rng.choice([3, 15])
    return ([rng.randint(0, wl) for _ in range(n)], [rng.randint(1, dl) for _ in range(m)])


P(
    "Process Tasks Using Servers",
    difficulty="medium",
    tags=["Array", "Heap (Priority Queue)"],
    companies=["Amazon", "Google"],
    description="""You have n servers, where servers[i] is the weight of server i, and m tasks, where tasks[j] is the number of seconds task j takes.

Task j joins a waiting queue at second j (tasks arrive in index order, one per second starting at second 0). Whenever at least one server is free and the queue is not empty, the task at the front of the queue is assigned to the free server with the smallest weight, ties broken by the smaller server index. A server that receives task j at second t is busy until second t + tasks[j] and is free again at that moment. If no server is free, tasks wait until one becomes free; several tasks may be assigned at the same second, in queue order.

Return an array ans of length m where ans[j] is the index of the server that processes task j.

Constraints:
- 1 <= n, m <= 2000
- 0 <= servers[i] <= 2 * 10^5
- 1 <= tasks[j] <= 2 * 10^5""",
    fn="assignTasks",
    params=[("servers", "int[]"), ("tasks", "int[]")],
    returns="int[]",
    examples=[([4, 1, 4], [3, 1, 2, 5, 1]), ([2, 2], [4, 4, 4, 1]), ([7], [2, 1])],
    example_notes=["Second 0: task 0 -> server 1 (weight 1, busy until 3). Second 1: task 1 -> server 0 (busy until 2). Second 2: server 0 is free again and beats server 2 on index. Second 3: server 1 is back and takes task 3. Second 4: server 0 is back and takes task 4."],
    cases=[([0], [1]), ([5, 5, 5], [1, 1, 1]), ([1, 2], [10, 1, 1, 1]), ([3], [5, 5, 5, 5]), ([0, 0], [200000, 200000, 200000])],
    gen=_rand_servers,
    hints=[
        "You need the best free server quickly and the busy server that frees up earliest quickly: two heaps.",
        "Free servers are ordered by (weight, index); busy servers by the second they become free.",
        "If no server is free when a task should start, jump the clock to the earliest finishing time instead of stepping second by second.",
    ],
    approach={
        "title": "Two Heaps: Free and Busy Servers",
        "pattern": "Scheduling simulation with two priority queues.",
        "intuition": "The rules choose a minimum twice: the lightest free server, and the server that becomes free first. Keeping each set in its own heap makes every step logarithmic.",
        "algorithm": "time = 0. For task j: time = max(time, j); move every busy server with freeAt <= time to the free heap. If the free heap is empty, set time to the earliest freeAt and move those servers too. Pop the best free server, record it, and push it to the busy heap with freeAt = time + tasks[j].",
        "complexity": "Time O((n + m) log n), space O(n).",
        "time": "O((n + m) log n)",
        "space": "O(n)",
    },
    edge_cases="One server (tasks queue up); all weights equal (index decides); long tasks that keep every server busy.",
    pitfalls="Advancing the clock one second at a time; forgetting that a waiting task starts later than its arrival, which delays the tasks behind it.",
    solutions={
        "python": '''
def assignTasks(servers: List[int], tasks: List[int]) -> List[int]:
    free = [(w, i) for i, w in enumerate(servers)]
    heapify(free)
    busy = []  # (free_at, weight, index)
    out, time = [], 0
    for j, d in enumerate(tasks):
        time = max(time, j)
        if not free:
            time = max(time, busy[0][0])
        while busy and busy[0][0] <= time:
            _, w, i = heappop(busy)
            heappush(free, (w, i))
        w, i = heappop(free)
        out.append(i)
        heappush(busy, (time + d, w, i))
    return out
''',
        "javascript": _JS_HEAP + '''
function assignTasks(servers, tasks) {
    const freeAt = new Array(servers.length).fill(0);
    const free = new BinaryHeap((a, b) => servers[a] !== servers[b] ? servers[a] < servers[b] : a < b);
    const busy = new BinaryHeap((a, b) => freeAt[a] < freeAt[b]);
    servers.forEach((_, i) => free.push(i));
    const out = [];
    let time = 0;
    tasks.forEach((d, j) => {
        time = Math.max(time, j);
        if (free.size === 0) time = Math.max(time, freeAt[busy.peek()]);
        while (busy.size && freeAt[busy.peek()] <= time) free.push(busy.pop());
        const i = free.pop();
        out.push(i);
        freeAt[i] = time + d;
        busy.push(i);
    });
    return out;
}
''',
        "java": '''
class Solution {
    public int[] assignTasks(int[] servers, int[] tasks) {
        long[] freeAt = new long[servers.length];
        PriorityQueue<Integer> free = new PriorityQueue<>((a, b) ->
            servers[a] != servers[b] ? Integer.compare(servers[a], servers[b]) : Integer.compare(a, b));
        PriorityQueue<Integer> busy = new PriorityQueue<>((a, b) -> Long.compare(freeAt[a], freeAt[b]));
        for (int i = 0; i < servers.length; i++) free.add(i);
        int[] out = new int[tasks.length];
        long time = 0;
        for (int j = 0; j < tasks.length; j++) {
            time = Math.max(time, j);
            if (free.isEmpty()) time = Math.max(time, freeAt[busy.peek()]);
            while (!busy.isEmpty() && freeAt[busy.peek()] <= time) free.add(busy.poll());
            int i = free.poll();
            out[j] = i;
            freeAt[i] = time + tasks[j];
            busy.add(i);
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> assignTasks(vector<int>& servers, vector<int>& tasks) {
        using P2 = pair<int, int>;
        using P3 = tuple<long long, int, int>;
        priority_queue<P2, vector<P2>, greater<P2>> free;
        priority_queue<P3, vector<P3>, greater<P3>> busy;
        for (int i = 0; i < (int) servers.size(); i++) free.push({servers[i], i});
        vector<int> out;
        long long time = 0;
        for (int j = 0; j < (int) tasks.size(); j++) {
            time = max(time, (long long) j);
            if (free.empty()) time = max(time, get<0>(busy.top()));
            while (!busy.empty() && get<0>(busy.top()) <= time) {
                auto [t, w, i] = busy.top();
                busy.pop();
                free.push({w, i});
            }
            auto [w, i] = free.top();
            free.pop();
            out.push_back(i);
            busy.push({time + tasks[j], w, i});
        }
        return out;
    }
};
''',
        "c": _C_HEAP + '''
static int* g_weight;
static long long* g_freeAt;

static int freeLess(int a, int b) {
    if (g_weight[a] != g_weight[b]) return g_weight[a] < g_weight[b];
    return a < b;
}

static int busyLess(int a, int b) { return g_freeAt[a] < g_freeAt[b]; }

int* assignTasks(int* servers, int serversSize, int* tasks, int tasksSize, int* returnSize) {
    g_weight = servers;
    g_freeAt = calloc(serversSize, sizeof(long long));
    IntHeap free_ = { malloc(sizeof(int) * (serversSize + 1)), 0, freeLess };
    IntHeap busy = { malloc(sizeof(int) * (serversSize + 1)), 0, busyLess };
    for (int i = 0; i < serversSize; i++) heapPush(&free_, i);
    int* out = malloc(sizeof(int) * tasksSize);
    long long time = 0;
    for (int j = 0; j < tasksSize; j++) {
        if (time < j) time = j;
        if (free_.n == 0 && time < g_freeAt[busy.a[0]]) time = g_freeAt[busy.a[0]];
        while (busy.n > 0 && g_freeAt[busy.a[0]] <= time) heapPush(&free_, heapPop(&busy));
        int i = heapPop(&free_);
        out[j] = i;
        g_freeAt[i] = time + tasks[j];
        heapPush(&busy, i);
    }
    free(free_.a);
    free(busy.a);
    free(g_freeAt);
    *returnSize = tasksSize;
    return out;
}
''',
        "go": 'import "container/heap"\n' + _GO_HEAP + '''
func assignTasks(servers []int, tasks []int) []int {
    free := &prioQueue{less: func(a, b []int) bool {
        if a[0] != b[0] {
            return a[0] < b[0]
        }
        return a[1] < b[1]
    }}
    busy := &prioQueue{less: func(a, b []int) bool { return a[0] < b[0] }}
    for i, w := range servers {
        heap.Push(free, []int{w, i})
    }
    out := make([]int, len(tasks))
    time := 0
    for j, d := range tasks {
        if time < j {
            time = j
        }
        if free.Len() == 0 && time < busy.items[0][0] {
            time = busy.items[0][0]
        }
        for busy.Len() > 0 && busy.items[0][0] <= time {
            top := heap.Pop(busy).([]int)
            heap.Push(free, []int{top[1], top[2]})
        }
        best := heap.Pop(free).([]int)
        out[j] = best[1]
        heap.Push(busy, []int{time + d, best[0], best[1]})
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] assignTasks(int[] servers, int[] tasks) {
        var free = new PriorityQueue<int, (int w, int i)>();
        var busy = new PriorityQueue<int, long>();
        long[] freeAt = new long[servers.Length];
        for (int i = 0; i < servers.Length; i++) free.Enqueue(i, (servers[i], i));
        int[] result = new int[tasks.Length];
        long time = 0;
        for (int j = 0; j < tasks.Length; j++) {
            time = Math.Max(time, j);
            if (free.Count == 0) time = Math.Max(time, freeAt[busy.Peek()]);
            while (busy.Count > 0 && freeAt[busy.Peek()] <= time) {
                int s = busy.Dequeue();
                free.Enqueue(s, (servers[s], s));
            }
            int i = free.Dequeue();
            result[j] = i;
            freeAt[i] = time + tasks[j];
            busy.Enqueue(i, freeAt[i]);
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Total Cost to Hire K Workers
# ---------------------------------------------------------------------------------------------

def _rand_total_cost(rng):
    if rng.random() < 0.15:
        n, lim = rng.randint(2000, 5000), rng.choice([10, 10**5])
    else:
        n, lim = rng.randint(1, 30), rng.choice([3, 20, 10**5])
    costs = [rng.randint(1, lim) for _ in range(n)]
    return (costs, rng.randint(1, n), rng.randint(1, n))


P(
    "Total Cost to Hire K Workers",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Simulation", "Heap (Priority Queue)"],
    companies=["Amazon", "Google"],
    description="""Workers stand in a line; costs[i] is the price of hiring worker i. You will run k hiring rounds and hire exactly one worker per round, following these rules:
- Look only at the first `candidates` workers and the last `candidates` workers still in the line (if fewer than 2 * candidates workers remain, everyone is visible; a worker is never counted twice).
- Hire the visible worker with the lowest cost; if several share that cost, hire the one with the smallest index in the original line.
- The hired worker leaves the line.

Return the total cost of the k hired workers.

Constraints:
- 1 <= costs.length <= 5000
- 1 <= costs[i] <= 10^5
- 1 <= k, candidates <= costs.length""",
    fn="totalCost",
    params=[("costs", "int[]"), ("k", "int"), ("candidates", "int")],
    returns="long",
    examples=[([9, 3, 8, 7, 6, 2, 5, 4], 3, 2), ([4, 1, 4, 1], 2, 3), ([10, 20], 1, 1)],
    example_notes=["Round 1 sees [9, 3] and [5, 4] and hires 3; round 2 sees [9, 8] and [5, 4] and hires 4; round 3 sees [9, 8] and [2, 5] and hires 2. Total 9."],
    cases=[([1], 1, 1), ([5, 5, 5, 5, 5], 5, 1), ([3, 2, 1], 3, 3), ([1, 9, 9, 9, 9, 9, 1], 2, 1), ([100000] * 10, 7, 2)],
    gen=_rand_total_cost,
    hints=[
        "Only the cheapest worker of each visible group matters in a round.",
        "Keep the front group and the back group in two min-heaps, refilling from the middle of the line after each hire.",
        "When the two heap tops tie, the front group wins because its indices are smaller.",
    ],
    approach={
        "title": "Two Min-Heaps with Two Pointers",
        "pattern": "Two heaps fed from both ends of an array.",
        "intuition": "The visible workers are a prefix and a suffix of the remaining line. Each round removes one of them and the gap is refilled from the inner side, so two heaps plus two pointers model the line exactly.",
        "algorithm": "lo = 0, hi = n - 1. Each round: while the front heap has fewer than `candidates` workers and lo <= hi, push costs[lo++]; likewise fill the back heap from hi--. If the back heap is empty or the front top <= back top, hire from the front heap; otherwise from the back heap. Add the cost to the total.",
        "complexity": "Time O((k + candidates) log candidates), space O(candidates).",
        "time": "O((k + c) log c)",
        "space": "O(c)",
    },
    edge_cases="2 * candidates >= n (everyone visible); k = n; equal costs at both ends.",
    pitfalls="Letting the two groups overlap and counting a worker twice; breaking ties toward the back group.",
    solutions={
        "python": '''
def totalCost(costs: List[int], k: int, candidates: int) -> int:
    front, back = [], []
    lo, hi = 0, len(costs) - 1
    total = 0
    for _ in range(k):
        while len(front) < candidates and lo <= hi:
            heappush(front, costs[lo])
            lo += 1
        while len(back) < candidates and lo <= hi:
            heappush(back, costs[hi])
            hi -= 1
        if not back or (front and front[0] <= back[0]):
            total += heappop(front)
        else:
            total += heappop(back)
    return total
''',
        "javascript": _JS_HEAP + '''
function totalCost(costs, k, candidates) {
    const front = new BinaryHeap((a, b) => a < b), back = new BinaryHeap((a, b) => a < b);
    let lo = 0, hi = costs.length - 1, total = 0;
    for (let round = 0; round < k; round++) {
        while (front.size < candidates && lo <= hi) front.push(costs[lo++]);
        while (back.size < candidates && lo <= hi) back.push(costs[hi--]);
        if (back.size === 0 || (front.size > 0 && front.peek() <= back.peek())) total += front.pop();
        else total += back.pop();
    }
    return total;
}
''',
        "java": '''
class Solution {
    public long totalCost(int[] costs, int k, int candidates) {
        PriorityQueue<Integer> front = new PriorityQueue<>(), back = new PriorityQueue<>();
        int lo = 0, hi = costs.length - 1;
        long total = 0;
        for (int round = 0; round < k; round++) {
            while (front.size() < candidates && lo <= hi) front.add(costs[lo++]);
            while (back.size() < candidates && lo <= hi) back.add(costs[hi--]);
            if (back.isEmpty() || (!front.isEmpty() && front.peek() <= back.peek())) total += front.poll();
            else total += back.poll();
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long totalCost(vector<int>& costs, int k, int candidates) {
        priority_queue<int, vector<int>, greater<int>> front, back;
        int lo = 0, hi = (int) costs.size() - 1;
        long long total = 0;
        for (int round = 0; round < k; round++) {
            while ((int) front.size() < candidates && lo <= hi) front.push(costs[lo++]);
            while ((int) back.size() < candidates && lo <= hi) back.push(costs[hi--]);
            if (back.empty() || (!front.empty() && front.top() <= back.top())) { total += front.top(); front.pop(); }
            else { total += back.top(); back.pop(); }
        }
        return total;
    }
};
''',
        "c": _C_HEAP + '''
static int lessInt(int a, int b) { return a < b; }

long long totalCost(int* costs, int costsSize, int k, int candidates) {
    IntHeap front = { malloc(sizeof(int) * (candidates + 1)), 0, lessInt };
    IntHeap back = { malloc(sizeof(int) * (candidates + 1)), 0, lessInt };
    int lo = 0, hi = costsSize - 1;
    long long total = 0;
    for (int round = 0; round < k; round++) {
        while (front.n < candidates && lo <= hi) heapPush(&front, costs[lo++]);
        while (back.n < candidates && lo <= hi) heapPush(&back, costs[hi--]);
        if (back.n == 0 || (front.n > 0 && front.a[0] <= back.a[0])) total += heapPop(&front);
        else total += heapPop(&back);
    }
    free(front.a);
    free(back.a);
    return total;
}
''',
        "go": 'import "container/heap"\n' + _GO_HEAP + '''
func totalCost(costs []int, k int, candidates int) int {
    less := func(a, b []int) bool { return a[0] < b[0] }
    front, back := &prioQueue{less: less}, &prioQueue{less: less}
    lo, hi, total := 0, len(costs)-1, 0
    for round := 0; round < k; round++ {
        for front.Len() < candidates && lo <= hi {
            heap.Push(front, []int{costs[lo]})
            lo++
        }
        for back.Len() < candidates && lo <= hi {
            heap.Push(back, []int{costs[hi]})
            hi--
        }
        if back.Len() == 0 || (front.Len() > 0 && front.items[0][0] <= back.items[0][0]) {
            total += heap.Pop(front).([]int)[0]
        } else {
            total += heap.Pop(back).([]int)[0]
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public long totalCost(int[] costs, int k, int candidates) {
        var front = new PriorityQueue<int, int>();
        var back = new PriorityQueue<int, int>();
        int lo = 0, hi = costs.Length - 1;
        long total = 0;
        for (int round = 0; round < k; round++) {
            while (front.Count < candidates && lo <= hi) { front.Enqueue(costs[lo], costs[lo]); lo++; }
            while (back.Count < candidates && lo <= hi) { back.Enqueue(costs[hi], costs[hi]); hi--; }
            if (back.Count == 0 || (front.Count > 0 && front.Peek() <= back.Peek())) total += front.Dequeue();
            else total += back.Dequeue();
        }
        return total;
    }
}
''',
    },
)
