"""Batch 48: greedy choices (sorting, counting, exchange arguments)."""
import random

from extra_problems import P


def _fixed(seed, make):
    """Deterministic large hidden case built from its own seeded generator."""
    return make(random.Random(seed))


# ---------------------------------------------------------------------------------------------
# Minimum Cost to Move Chips to The Same Position
# ---------------------------------------------------------------------------------------------

def _rand_chips(rng):
    n = rng.randint(1, 60)
    hi = rng.choice([5, 30, 10**9])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Minimum Cost to Move Chips to The Same Position",
    difficulty="easy",
    tags=["Array", "Math", "Greedy"],
    companies=["Amazon", "Morgan Stanley"],
    description="""Tokens lie on a number line; position[i] is the location of token i (several tokens may share a location).

You want every token to end up on one common location. In a single move you pick one token and shift it:
- by exactly 2 units left or right, which is free, or
- by exactly 1 unit left or right, which costs 1.

Return the smallest total cost needed to gather all tokens on the same location.

Constraints:
- 1 <= position.length <= 3000
- 1 <= position[i] <= 10^9""",
    fn="minCostToMoveChips",
    params=[("position", "int[]")],
    returns="int",
    examples=[([4, 7, 10],), ([3, 3, 6, 6, 6],), ([12, 1000000000],)],
    example_notes=[
        "Gather on 4: token 10 moves there for free, token 7 needs one paid step. Total 1.",
        "Gather on 6: both tokens at 3 need one paid step each. Total 2.",
    ],
    cases=[
        ([1],),
        ([2, 4, 6, 8],),
        ([1, 2],),
        ([5, 5, 5],),
        ([1, 2, 3, 4, 5, 6],),
        ([10**9, 1, 999999999],),
        (_fixed(4801, lambda r: [r.randint(1, 10**9) for _ in range(3000)]),),
    ],
    gen=_rand_chips,
    hints=[
        "Moving a token by 2 is free, so only the parity of each location really matters.",
        "All tokens on even locations can meet for free, and so can all tokens on odd locations.",
        "Then move the smaller parity group by one step each.",
    ],
    approach={
        "title": "Parity Counting",
        "pattern": "Greedy on an invariant: free moves preserve parity, so group by parity.",
        "intuition": "Any token can reach any location of the same parity for free. Gathering costs exactly one per token whose parity differs from the target, so pick the parity held by more tokens.",
        "algorithm": "Count the tokens at odd locations (odd) and the rest (even). Return min(odd, even).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single token (cost 0); all tokens with the same parity (cost 0); equal-size parity groups.",
    pitfalls="Trying to simulate moves or choosing a target among the positions by distance; distance does not matter, only parity.",
    solutions={
        "python": '''
def minCostToMoveChips(position: List[int]) -> int:
    odd = sum(p & 1 for p in position)
    return min(odd, len(position) - odd)
''',
        "javascript": '''
function minCostToMoveChips(position) {
    let odd = 0;
    for (const p of position) odd += p & 1;
    return Math.min(odd, position.length - odd);
}
''',
        "java": '''
class Solution {
    public int minCostToMoveChips(int[] position) {
        int odd = 0;
        for (int p : position) odd += p & 1;
        return Math.min(odd, position.length - odd);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minCostToMoveChips(vector<int>& position) {
        int odd = 0;
        for (int p : position) odd += p & 1;
        return min(odd, (int) position.size() - odd);
    }
};
''',
        "c": '''
int minCostToMoveChips(int* position, int positionSize) {
    int odd = 0;
    for (int i = 0; i < positionSize; i++) odd += position[i] & 1;
    int even = positionSize - odd;
    return odd < even ? odd : even;
}
''',
        "go": '''
func minCostToMoveChips(position []int) int {
    odd := 0
    for _, p := range position {
        odd += p & 1
    }
    even := len(position) - odd
    if odd < even {
        return odd
    }
    return even
}
''',
        "csharp": '''
public class Solution {
    public int minCostToMoveChips(int[] position) {
        int odd = 0;
        foreach (int p in position) odd += p & 1;
        return Math.Min(odd, position.Length - odd);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Operations to Make Array Continuous
# ---------------------------------------------------------------------------------------------

def _rand_continuous(rng):
    n = rng.randint(1, 60)
    hi = rng.choice([n, 2 * n, 100, 10**9])
    return ([rng.randint(1, max(1, hi)) for _ in range(n)],)


P(
    "Minimum Number of Operations to Make Array Continuous",
    difficulty="hard",
    tags=["Array", "Hash Table", "Binary Search", "Sliding Window"],
    companies=["Google", "Amazon", "Meta"],
    description="""Call an array of length n "continuous" when its values are all different and the largest value minus the smallest value equals n - 1 (so the values form a run of n consecutive integers in some order).

You are given an integer array nums. In one operation you may overwrite any single element with any integer you like.

Return the fewest operations needed to make nums continuous.

Constraints:
- 1 <= nums.length <= 3000
- 1 <= nums[i] <= 10^9""",
    fn="minOperations",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([8, 5, 7, 6],), ([2, 9, 3, 3, 20],), ([10, 40, 70],)],
    example_notes=[
        "The values 5, 6, 7, 8 already form a run of four consecutive integers.",
        "At most two distinct values (2 and 3) fit in any run of five consecutive integers, so keep them and rewrite the other three as 4, 5 and 6.",
    ],
    cases=[
        ([1],),
        ([5, 5, 5, 5],),
        ([1, 2, 3, 4, 5],),
        ([1, 1000000000],),
        ([4, 2, 9, 1, 7, 3],),
        ([1, 10, 100, 1000],),
        (_fixed(4802, lambda r: [r.randint(1, 5000) for _ in range(3000)]),),
        (_fixed(4803, lambda r: [r.randint(1, 10**9) for _ in range(2500)]),),
    ],
    gen=_rand_continuous,
    hints=[
        "Instead of counting changes, count how many elements you can keep unchanged.",
        "The kept values must be distinct and fit inside a window [lo, lo + n - 1]. It is enough to try windows whose lower end is an existing value.",
        "Sort the distinct values and slide a window over them with two pointers.",
    ],
    approach={
        "title": "Sort Distinct Values + Sliding Window",
        "pattern": "Complement counting with a two-pointer window over sorted unique values.",
        "intuition": "The final array is some run lo..lo+n-1. Every original value inside that run (counted once) can stay; everything else must be rewritten. The best run can be assumed to start at one of the existing values.",
        "algorithm": "Let u be the sorted distinct values. For each i, advance j while u[j] <= u[i] + n - 1. The window u[i..j-1] can stay, so track the largest j - i. Answer = n - best.",
        "complexity": "Time O(n log n) for sorting, space O(n) for the distinct values.",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="A single element (0 operations); all values equal (n - 1 operations); values far apart.",
    pitfalls="Counting duplicates as keepable; using the number of distinct values as the window length instead of the original n.",
    solutions={
        "python": '''
def minOperations(nums: List[int]) -> int:
    n = len(nums)
    u = sorted(set(nums))
    best, j = 0, 0
    for i in range(len(u)):
        while j < len(u) and u[j] <= u[i] + n - 1:
            j += 1
        best = max(best, j - i)
    return n - best
''',
        "javascript": '''
function minOperations(nums) {
    const n = nums.length;
    const u = [...new Set(nums)].sort((a, b) => a - b);
    let best = 0, j = 0;
    for (let i = 0; i < u.length; i++) {
        while (j < u.length && u[j] <= u[i] + n - 1) j++;
        best = Math.max(best, j - i);
    }
    return n - best;
}
''',
        "java": '''
class Solution {
    public int minOperations(int[] nums) {
        int n = nums.length;
        int[] u = nums.clone();
        Arrays.sort(u);
        int m = 0;
        for (int i = 0; i < n; i++) {
            if (m == 0 || u[i] != u[m - 1]) u[m++] = u[i];
        }
        int best = 0, j = 0;
        for (int i = 0; i < m; i++) {
            while (j < m && (long) u[j] <= (long) u[i] + n - 1) j++;
            best = Math.max(best, j - i);
        }
        return n - best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minOperations(vector<int>& nums) {
        int n = nums.size();
        vector<int> u(nums);
        sort(u.begin(), u.end());
        u.erase(unique(u.begin(), u.end()), u.end());
        int m = u.size(), best = 0, j = 0;
        for (int i = 0; i < m; i++) {
            while (j < m && (long long) u[j] <= (long long) u[i] + n - 1) j++;
            best = max(best, j - i);
        }
        return n - best;
    }
};
''',
        "c": '''
static int cmpContinuous(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int minOperations(int* nums, int numsSize) {
    int n = numsSize;
    int* u = malloc(sizeof(int) * n);
    memcpy(u, nums, sizeof(int) * n);
    qsort(u, n, sizeof(int), cmpContinuous);
    int m = 0;
    for (int i = 0; i < n; i++) {
        if (m == 0 || u[i] != u[m - 1]) u[m++] = u[i];
    }
    int best = 0, j = 0;
    for (int i = 0; i < m; i++) {
        while (j < m && (long long) u[j] <= (long long) u[i] + n - 1) j++;
        if (j - i > best) best = j - i;
    }
    free(u);
    return n - best;
}
''',
        "go": '''
import "sort"

func minOperations(nums []int) int {
    n := len(nums)
    u := append([]int(nil), nums...)
    sort.Ints(u)
    m := 0
    for i := 0; i < n; i++ {
        if m == 0 || u[i] != u[m-1] {
            u[m] = u[i]
            m++
        }
    }
    best, j := 0, 0
    for i := 0; i < m; i++ {
        for j < m && u[j] <= u[i]+n-1 {
            j++
        }
        if j-i > best {
            best = j - i
        }
    }
    return n - best
}
''',
        "csharp": '''
public class Solution {
    public int minOperations(int[] nums) {
        int n = nums.Length;
        int[] u = nums.Distinct().OrderBy(x => x).ToArray();
        int m = u.Length, best = 0, j = 0;
        for (int i = 0; i < m; i++) {
            while (j < m && (long) u[j] <= (long) u[i] + n - 1) j++;
            best = Math.Max(best, j - i);
        }
        return n - best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Earliest Possible Day of Full Bloom
# ---------------------------------------------------------------------------------------------

def _rand_bloom(rng):
    n = rng.randint(1, 40)
    hi = rng.choice([3, 20, 10**4])
    return ([rng.randint(1, hi) for _ in range(n)], [rng.randint(1, hi) for _ in range(n)])


P(
    "Earliest Possible Day of Full Bloom",
    difficulty="hard",
    tags=["Array", "Greedy", "Sorting"],
    companies=["Google", "Amazon"],
    description="""A gardener has n seeds. Seed i needs plantTime[i] full days of the gardener's work to be planted (the days do not need to be consecutive, but the gardener can work on only one seed per day). Once its last planting day is finished, seed i grows on its own for growTime[i] days and blooms at the end of the last of those days. Growing needs no work, so the gardener can plant other seeds meanwhile.

Work starts on day 0. Return the earliest day by the end of which every seed has bloomed.

Formally, if seed i finishes planting at the end of day d (counting from 1 day of work as day 1), it blooms after day d + growTime[i]; return the smallest possible maximum of these values.

Constraints:
- 1 <= n <= 3000
- plantTime.length == growTime.length == n
- 1 <= plantTime[i], growTime[i] <= 10^4""",
    fn="earliestFullBloom",
    params=[("plantTime", "int[]"), ("growTime", "int[]")],
    returns="int",
    examples=[([2, 1, 3], [1, 5, 2]), ([4], [4]), ([1, 1, 1], [3, 3, 3])],
    example_notes=[
        "Plant seed 1 first (done after day 1, blooms after day 6), then seed 2 (done after day 4, blooms after day 6), then seed 0 (done after day 6, blooms after day 7).",
        "Planting takes 4 days and growing 4 more.",
    ],
    cases=[
        ([1], [1]),
        ([10000], [10000]),
        ([5, 5], [1, 1]),
        ([1, 2, 3, 4], [4, 3, 2, 1]),
        ([3, 1, 4, 1, 5], [9, 2, 6, 5, 3]),
        (_fixed(4804, lambda r: [r.randint(1, 10**4) for _ in range(3000)]),
         _fixed(4805, lambda r: [r.randint(1, 10**4) for _ in range(3000)])),
    ],
    gen=_rand_bloom,
    hints=[
        "Planting always takes sum(plantTime) days in total no matter the order; only the growing tails can overlap with work.",
        "A seed with a long growing time should start growing as early as possible.",
        "Sort seeds by growTime in decreasing order and simulate.",
    ],
    approach={
        "title": "Greedy by Growing Time",
        "pattern": "Exchange argument: schedule longer tails first.",
        "intuition": "If two adjacent seeds are planted with the shorter-growing one first, swapping them never makes the later bloom worse, because the long grower starts earlier and the short grower finishes planting at the same time the pair would have.",
        "algorithm": "Sort indices by growTime descending. Keep day = 0. For each seed: day += plantTime[i]; answer = max(answer, day + growTime[i]).",
        "complexity": "Time O(n log n), space O(n) for the index order.",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="One seed; all growing times equal (order does not matter); tiny grow times where planting dominates.",
    pitfalls="Sorting by plantTime or by the sum; forgetting that planting work cannot be done in parallel.",
    solutions={
        "python": '''
def earliestFullBloom(plantTime: List[int], growTime: List[int]) -> int:
    order = sorted(range(len(plantTime)), key=lambda i: -growTime[i])
    day = best = 0
    for i in order:
        day += plantTime[i]
        best = max(best, day + growTime[i])
    return best
''',
        "javascript": '''
function earliestFullBloom(plantTime, growTime) {
    const order = plantTime.map((_, i) => i).sort((a, b) => growTime[b] - growTime[a]);
    let day = 0, best = 0;
    for (const i of order) {
        day += plantTime[i];
        best = Math.max(best, day + growTime[i]);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int earliestFullBloom(int[] plantTime, int[] growTime) {
        int n = plantTime.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> growTime[b] - growTime[a]);
        int day = 0, best = 0;
        for (int i : order) {
            day += plantTime[i];
            best = Math.max(best, day + growTime[i]);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int earliestFullBloom(vector<int>& plantTime, vector<int>& growTime) {
        int n = plantTime.size();
        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return growTime[a] > growTime[b]; });
        int day = 0, best = 0;
        for (int i : order) {
            day += plantTime[i];
            best = max(best, day + growTime[i]);
        }
        return best;
    }
};
''',
        "c": '''
static int cmpBloom(const void* a, const void* b) {
    const int* x = (const int*) a;
    const int* y = (const int*) b;
    return y[0] - x[0];  /* growTime descending */
}

int earliestFullBloom(int* plantTime, int plantTimeSize, int* growTime, int growTimeSize) {
    int n = plantTimeSize;
    int* seeds = malloc(sizeof(int) * 2 * n);  /* pairs (grow, plant) */
    for (int i = 0; i < n; i++) {
        seeds[2 * i] = growTime[i];
        seeds[2 * i + 1] = plantTime[i];
    }
    qsort(seeds, n, 2 * sizeof(int), cmpBloom);
    int day = 0, best = 0;
    for (int i = 0; i < n; i++) {
        day += seeds[2 * i + 1];
        if (day + seeds[2 * i] > best) best = day + seeds[2 * i];
    }
    free(seeds);
    return best;
}
''',
        "go": '''
import "sort"

func earliestFullBloom(plantTime []int, growTime []int) int {
    n := len(plantTime)
    order := make([]int, n)
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool { return growTime[order[a]] > growTime[order[b]] })
    day, best := 0, 0
    for _, i := range order {
        day += plantTime[i]
        if day+growTime[i] > best {
            best = day + growTime[i]
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int earliestFullBloom(int[] plantTime, int[] growTime) {
        int day = 0, best = 0;
        foreach (int i in Enumerable.Range(0, plantTime.Length).OrderByDescending(i => growTime[i])) {
            day += plantTime[i];
            best = Math.Max(best, day + growTime[i]);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Ice Cream Bars
# ---------------------------------------------------------------------------------------------

def _rand_ice(rng):
    n = rng.randint(1, 50)
    hi = rng.choice([10, 100, 10**5])
    costs = [rng.randint(1, hi) for _ in range(n)]
    coins = rng.randint(1, max(1, sum(costs) + rng.randint(0, hi)))
    return (costs, coins)


P(
    "Maximum Ice Cream Bars",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting", "Counting Sort"],
    companies=["Amazon", "Apple"],
    description="""A shop sells n frozen treats; costs[i] is the price of treat i, and each treat can be bought at most once. You have coins coins and may buy the treats in any order.

Return the largest number of treats you can buy without spending more than coins in total.

Constraints:
- 1 <= costs.length <= 5000
- 1 <= costs[i] <= 10^5
- 1 <= coins <= 10^8

Follow-up: solve it in O(n + max(costs)) time with a counting sort.""",
    fn="maxIceCream",
    params=[("costs", "int[]"), ("coins", "int")],
    returns="int",
    examples=[([4, 2, 7, 2, 5], 9), ([8, 9], 5), ([3, 3, 3], 100)],
    example_notes=[
        "Buy the treats costing 2, 2 and 4 for 8 coins; a fourth treat would cost at least 5 more.",
        "Every treat costs more than 5 coins.",
    ],
    cases=[
        ([1], 1),
        ([2], 1),
        ([100000], 100000000),
        ([5, 5, 5, 5], 19),
        ([1, 2, 3, 4, 5], 15),
        ([10, 1, 10, 1], 11),
        (_fixed(4806, lambda r: [r.randint(1, 10**5) for _ in range(5000)]), 60000000),
        (_fixed(4807, lambda r: [r.randint(1, 100) for _ in range(5000)]), 100000),
    ],
    gen=_rand_ice,
    hints=[
        "To buy as many items as possible, which items should you buy first?",
        "Buy in increasing order of price until the next one is unaffordable.",
        "Prices are small, so you can count how many treats have each price instead of sorting.",
    ],
    approach={
        "title": "Greedy with Counting Sort",
        "pattern": "Greedy: cheapest first; counting sort for bounded values.",
        "intuition": "Swapping any bought treat for a cheaper unbought one never hurts, so an optimal purchase is always a prefix of the treats sorted by price.",
        "algorithm": "Count how many treats have each price. Walk prices from 1 upward; at price c buy take = min(count[c], coins / c), subtract take * c from coins, and stop once coins < c.",
        "complexity": "Time O(n + M) with M = max(costs), space O(M).",
        "time": "O(n + M)",
        "space": "O(M)",
    },
    edge_cases="Cannot afford anything (answer 0); can afford everything; many treats with the same price.",
    pitfalls="Stopping at the first unaffordable price group without buying the part of it you can afford.",
    solutions={
        "python": '''
def maxIceCream(costs: List[int], coins: int) -> int:
    top = max(costs)
    count = [0] * (top + 1)
    for c in costs:
        count[c] += 1
    bars = 0
    for price in range(1, top + 1):
        if coins < price:
            break
        if count[price]:
            take = min(count[price], coins // price)
            bars += take
            coins -= take * price
    return bars
''',
        "javascript": '''
function maxIceCream(costs, coins) {
    const top = Math.max(...costs);
    const count = new Array(top + 1).fill(0);
    for (const c of costs) count[c]++;
    let bars = 0;
    for (let price = 1; price <= top && coins >= price; price++) {
        if (count[price] === 0) continue;
        const take = Math.min(count[price], Math.floor(coins / price));
        bars += take;
        coins -= take * price;
    }
    return bars;
}
''',
        "java": '''
class Solution {
    public int maxIceCream(int[] costs, int coins) {
        int top = 0;
        for (int c : costs) top = Math.max(top, c);
        int[] count = new int[top + 1];
        for (int c : costs) count[c]++;
        int bars = 0;
        for (int price = 1; price <= top && coins >= price; price++) {
            if (count[price] == 0) continue;
            int take = Math.min(count[price], coins / price);
            bars += take;
            coins -= take * price;
        }
        return bars;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxIceCream(vector<int>& costs, int coins) {
        int top = *max_element(costs.begin(), costs.end());
        vector<int> count(top + 1, 0);
        for (int c : costs) count[c]++;
        int bars = 0;
        for (int price = 1; price <= top && coins >= price; price++) {
            if (count[price] == 0) continue;
            int take = min(count[price], coins / price);
            bars += take;
            coins -= take * price;
        }
        return bars;
    }
};
''',
        "c": '''
int maxIceCream(int* costs, int costsSize, int coins) {
    int top = 0;
    for (int i = 0; i < costsSize; i++) if (costs[i] > top) top = costs[i];
    int* count = calloc(top + 1, sizeof(int));
    for (int i = 0; i < costsSize; i++) count[costs[i]]++;
    int bars = 0;
    for (int price = 1; price <= top && coins >= price; price++) {
        if (count[price] == 0) continue;
        int take = coins / price;
        if (count[price] < take) take = count[price];
        bars += take;
        coins -= take * price;
    }
    free(count);
    return bars;
}
''',
        "go": '''
func maxIceCream(costs []int, coins int) int {
    top := 0
    for _, c := range costs {
        if c > top {
            top = c
        }
    }
    count := make([]int, top+1)
    for _, c := range costs {
        count[c]++
    }
    bars := 0
    for price := 1; price <= top && coins >= price; price++ {
        if count[price] == 0 {
            continue
        }
        take := coins / price
        if count[price] < take {
            take = count[price]
        }
        bars += take
        coins -= take * price
    }
    return bars
}
''',
        "csharp": '''
public class Solution {
    public int maxIceCream(int[] costs, int coins) {
        int top = costs.Max();
        int[] count = new int[top + 1];
        foreach (int c in costs) count[c]++;
        int bars = 0;
        for (int price = 1; price <= top && coins >= price; price++) {
            if (count[price] == 0) continue;
            int take = Math.Min(count[price], coins / price);
            bars += take;
            coins -= take * price;
        }
        return bars;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Destroying Asteroids
# ---------------------------------------------------------------------------------------------

def _rand_asteroids(rng):
    n = rng.randint(1, 40)
    hi = rng.choice([10, 1000, 10**5])
    rocks = [rng.randint(1, hi) for _ in range(n)]
    mass = rng.randint(1, max(1, min(10**5, max(rocks) // rng.randint(1, 4))))
    return (mass, rocks)


P(
    "Destroying Asteroids",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting"],
    companies=["Amazon", "Google"],
    description="""A planet starts with mass mass. It will be hit by every asteroid in the array asteroids exactly once, and you may choose the order of the impacts.

When the planet is hit by an asteroid of mass a:
- if the planet's current mass is at least a, the asteroid is destroyed and the planet gains a mass;
- otherwise the planet is destroyed.

Return true if some order lets the planet survive all impacts, and false otherwise.

Constraints:
- 1 <= mass <= 10^5
- 1 <= asteroids.length <= 5000
- 1 <= asteroids[i] <= 10^5""",
    fn="asteroidsDestroyed",
    params=[("mass", "int"), ("asteroids", "int[]")],
    returns="bool",
    examples=[(6, [4, 12, 9, 2]), (3, [5, 1, 9]), (7, [7])],
    example_notes=[
        "Order 2, 4, 9, 12: the mass grows 6 -> 8 -> 12 -> 21 -> 33.",
        "After absorbing 1 the mass is 4, which is smaller than both 5 and 9.",
    ],
    cases=[
        (1, [1]),
        (1, [2]),
        (100000, [100000, 100000]),
        (5, [1, 1, 1, 1, 9, 100]),
        (10, [11, 11, 11]),
        (2, [2, 4, 8, 16, 32, 64]),
        (2, [2, 4, 8, 17]),
        (1, [1] * 4999 + [5000]),
        (1, [1] * 4999 + [5001]),
        (50, _fixed(4808, lambda r: [r.randint(1, 10**5) for _ in range(5000)])),
    ],
    gen=_rand_asteroids,
    hints=[
        "Absorbing an asteroid only ever makes the planet heavier.",
        "Which asteroid is the safest to take next?",
        "Sort the asteroids and absorb them from smallest to largest; watch out for overflow of the running mass.",
    ],
    approach={
        "title": "Sort and Absorb Smallest First",
        "pattern": "Greedy: take the easiest item first because every success only increases capacity.",
        "intuition": "If the planet cannot absorb the smallest remaining asteroid, it cannot absorb any of them. And absorbing the smallest one first never hurts, since the mass only grows.",
        "algorithm": "Sort asteroids ascending. Keep m = mass as a 64-bit value. For each a: if m < a return false; otherwise m += a. Return true.",
        "complexity": "Time O(n log n), space O(1) besides sorting.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="An asteroid exactly equal to the current mass (it is absorbed); a single asteroid; mass already larger than all asteroids.",
    pitfalls="Using a strict comparison (mass must be at least a, not greater); overflowing a 32-bit running mass in languages with fixed-width ints.",
    solutions={
        "python": '''
def asteroidsDestroyed(mass: int, asteroids: List[int]) -> bool:
    m = mass
    for a in sorted(asteroids):
        if m < a:
            return False
        m += a
    return True
''',
        "javascript": '''
function asteroidsDestroyed(mass, asteroids) {
    const sorted = [...asteroids].sort((a, b) => a - b);
    let m = mass;
    for (const a of sorted) {
        if (m < a) return false;
        m += a;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean asteroidsDestroyed(int mass, int[] asteroids) {
        int[] sorted = asteroids.clone();
        Arrays.sort(sorted);
        long m = mass;
        for (int a : sorted) {
            if (m < a) return false;
            m += a;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool asteroidsDestroyed(int mass, vector<int>& asteroids) {
        vector<int> sorted(asteroids);
        sort(sorted.begin(), sorted.end());
        long long m = mass;
        for (int a : sorted) {
            if (m < a) return false;
            m += a;
        }
        return true;
    }
};
''',
        "c": '''
static int cmpAsteroid(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

bool asteroidsDestroyed(int mass, int* asteroids, int asteroidsSize) {
    int* sorted = malloc(sizeof(int) * asteroidsSize);
    memcpy(sorted, asteroids, sizeof(int) * asteroidsSize);
    qsort(sorted, asteroidsSize, sizeof(int), cmpAsteroid);
    long long m = mass;
    bool ok = true;
    for (int i = 0; i < asteroidsSize; i++) {
        if (m < sorted[i]) { ok = false; break; }
        m += sorted[i];
    }
    free(sorted);
    return ok;
}
''',
        "go": '''
import "sort"

func asteroidsDestroyed(mass int, asteroids []int) bool {
    sorted := append([]int(nil), asteroids...)
    sort.Ints(sorted)
    m := mass
    for _, a := range sorted {
        if m < a {
            return false
        }
        m += a
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool asteroidsDestroyed(int mass, int[] asteroids) {
        int[] sorted = (int[]) asteroids.Clone();
        Array.Sort(sorted);
        long m = mass;
        foreach (int a in sorted) {
            if (m < a) return false;
            m += a;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Time to Make Rope Colorful
# ---------------------------------------------------------------------------------------------

def _rand_rope(rng):
    n = rng.randint(1, 40)
    alpha = rng.choice(["ab", "abc", "xyz", "abcdefghij"])
    hi = rng.choice([5, 100, 10**4])
    return ("".join(rng.choice(alpha) for _ in range(n)), [rng.randint(1, hi) for _ in range(n)])


P(
    "Minimum Time to Make Rope Colorful",
    difficulty="medium",
    tags=["Array", "String", "Greedy", "Dynamic Programming"],
    companies=["Microsoft", "Amazon", "Google"],
    description="""Beads are threaded on a string in a row. colors[i] is the color (a lowercase letter) of bead i, and taking bead i off the string costs neededTime[i] seconds.

You want no two neighbouring beads to share a color. Removing a bead makes the beads on its two sides neighbours.

Return the minimum total time needed to reach that state.

Constraints:
- 1 <= n == colors.length == neededTime.length <= 5000
- colors contains only lowercase English letters.
- 1 <= neededTime[i] <= 10^4""",
    fn="minCost",
    params=[("colors", "str"), ("neededTime", "int[]")],
    returns="int",
    examples=[("aabbbc", [3, 5, 1, 7, 2, 4]), ("xyz", [9, 9, 9]), ("kkkk", [2, 8, 4, 6])],
    example_notes=[
        "In the run \"aa\" remove the bead costing 3; in the run \"bbb\" keep the bead costing 7 and remove the others (1 + 2). Total 6.",
        "Neighbours already differ.",
        "Keep the bead costing 8 and remove the rest: 2 + 4 + 6 = 12.",
    ],
    cases=[
        ("a", [7]),
        ("aa", [1, 1]),
        ("ab", [3, 4]),
        ("abab", [1, 2, 3, 4]),
        ("zzzzz", [10000, 10000, 10000, 10000, 10000]),
        ("abbbba", [5, 1, 9, 2, 3, 5]),
        _fixed(4809, lambda r: ("".join(r.choice("ab") for _ in range(5000)),
                                [r.randint(1, 10**4) for _ in range(5000)])),
    ],
    gen=_rand_rope,
    hints=[
        "Beads only conflict inside a maximal run of the same color.",
        "In each run exactly one bead can stay. Which one should it be?",
        "Keep the most expensive bead of each run: the cost of a run is its total minus its maximum.",
    ],
    approach={
        "title": "Greedy per Run",
        "pattern": "Group consecutive equal elements; keep the best of each group.",
        "intuition": "Removing beads never joins two different runs of the same color unless a whole run in between is removed, which is never useful. So each run is independent and must shrink to one bead; keeping the costliest one minimizes the removed time.",
        "algorithm": "Walk the string keeping runMax for the current run. When colors[i] == colors[i-1], add min(runMax, neededTime[i]) to the answer and set runMax to the larger one; otherwise reset runMax = neededTime[i].",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single bead; all beads the same color; no adjacent repeats (answer 0).",
    pitfalls="Comparing only pairs of neighbours and removing the cheaper one without carrying the larger value forward through the rest of the run.",
    solutions={
        "python": '''
def minCost(colors: str, neededTime: List[int]) -> int:
    total = 0
    run_max = neededTime[0]
    for i in range(1, len(colors)):
        if colors[i] == colors[i - 1]:
            total += min(run_max, neededTime[i])
            run_max = max(run_max, neededTime[i])
        else:
            run_max = neededTime[i]
    return total
''',
        "javascript": '''
function minCost(colors, neededTime) {
    let total = 0, runMax = neededTime[0];
    for (let i = 1; i < colors.length; i++) {
        if (colors[i] === colors[i - 1]) {
            total += Math.min(runMax, neededTime[i]);
            runMax = Math.max(runMax, neededTime[i]);
        } else {
            runMax = neededTime[i];
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int minCost(String colors, int[] neededTime) {
        int total = 0, runMax = neededTime[0];
        for (int i = 1; i < colors.length(); i++) {
            if (colors.charAt(i) == colors.charAt(i - 1)) {
                total += Math.min(runMax, neededTime[i]);
                runMax = Math.max(runMax, neededTime[i]);
            } else {
                runMax = neededTime[i];
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minCost(string colors, vector<int>& neededTime) {
        int total = 0, runMax = neededTime[0];
        for (size_t i = 1; i < colors.size(); i++) {
            if (colors[i] == colors[i - 1]) {
                total += min(runMax, neededTime[i]);
                runMax = max(runMax, neededTime[i]);
            } else {
                runMax = neededTime[i];
            }
        }
        return total;
    }
};
''',
        "c": '''
int minCost(char* colors, int* neededTime, int neededTimeSize) {
    int total = 0, runMax = neededTime[0];
    for (int i = 1; i < neededTimeSize; i++) {
        if (colors[i] == colors[i - 1]) {
            total += runMax < neededTime[i] ? runMax : neededTime[i];
            if (neededTime[i] > runMax) runMax = neededTime[i];
        } else {
            runMax = neededTime[i];
        }
    }
    return total;
}
''',
        "go": '''
func minCost(colors string, neededTime []int) int {
    total, runMax := 0, neededTime[0]
    for i := 1; i < len(colors); i++ {
        if colors[i] == colors[i-1] {
            if neededTime[i] < runMax {
                total += neededTime[i]
            } else {
                total += runMax
                runMax = neededTime[i]
            }
        } else {
            runMax = neededTime[i]
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int minCost(string colors, int[] neededTime) {
        int total = 0, runMax = neededTime[0];
        for (int i = 1; i < colors.Length; i++) {
            if (colors[i] == colors[i - 1]) {
                total += Math.Min(runMax, neededTime[i]);
                runMax = Math.Max(runMax, neededTime[i]);
            } else {
                runMax = neededTime[i];
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Score From Removing Substrings
# ---------------------------------------------------------------------------------------------

def _rand_gain(rng):
    n = rng.randint(1, 40)
    alpha = rng.choice(["ab", "ab", "abc", "abxyz"])
    hi = rng.choice([5, 10**4])
    return ("".join(rng.choice(alpha) for _ in range(n)), rng.randint(1, hi), rng.randint(1, hi))


P(
    "Maximum Score From Removing Substrings",
    difficulty="medium",
    tags=["String", "Stack", "Greedy"],
    companies=["Google", "Amazon"],
    description="""You are given a lowercase string s and two integers x and y. You may repeat the following operations as often as you like, in any order:
- delete an occurrence of the two-letter substring "ab" and earn x points;
- delete an occurrence of the two-letter substring "ba" and earn y points.

After a deletion the remaining pieces join together, which can create new occurrences.

Return the largest total number of points you can earn.

Constraints:
- 1 <= s.length <= 40000
- 1 <= x, y <= 10^4
- s contains only lowercase English letters.""",
    fn="maximumGain",
    params=[("s", "str"), ("x", "int"), ("y", "int")],
    returns="int",
    examples=[("cbaabqab", 3, 5), ("aabbab", 6, 2), ("xyz", 7, 7)],
    example_notes=[
        "Delete \"ba\" (5) giving \"cabqab\", then \"ab\" twice (3 + 3). Total 11.",
        "Delete \"ab\" three times: 18.",
    ],
    cases=[
        ("a", 1, 1),
        ("ab", 4, 9),
        ("ba", 4, 9),
        ("aaaa", 10, 10),
        ("abababab", 10000, 10000),
        ("bbbaaa", 1, 10000),
        ("aabb", 1, 10000),
        ("abcab", 2, 3),
        _fixed(4810, lambda r: ("".join(r.choice("ab") for _ in range(40000)), 4321, 1234)),
        _fixed(4811, lambda r: ("".join(r.choice("abc") for _ in range(30000)), 17, 9999)),
    ],
    gen=_rand_gain,
    hints=[
        "Letters other than a and b split the string into independent pieces.",
        "Within a piece, always remove the more valuable pair first, as many times as possible.",
        "After that, the leftover letters look like bbb...aaa (or aaa...bbb), and the number of cheaper pairs is the smaller of the two counts.",
    ],
    approach={
        "title": "Greedy with Counters",
        "pattern": "Greedy removal of the higher-valued pair, simulated with counters instead of a stack.",
        "intuition": "Every deletion uses one a and one b, so the number of deletions in a segment is fixed by its letters; greedily taking the expensive pair first maximizes how many of them happen. A stack of the first letter is enough, and since the stack only ever holds one kind of letter it can be a counter.",
        "algorithm": "Let (first, second, hi, lo) = ('a','b',x,y) if x >= y else ('b','a',y,x). Scan s: on first, firstCount++; on second, if firstCount > 0 then firstCount-- and add hi, else secondCount++; on any other letter add lo * min(firstCount, secondCount) and reset both counts. Do the same flush at the end.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No a or b at all; x equal to y; other letters separating a's from b's.",
    pitfalls="Always removing \"ab\" first regardless of the values; letting pairs combine across a different letter.",
    solutions={
        "python": '''
def maximumGain(s: str, x: int, y: int) -> int:
    first, second, hi, lo = ("a", "b", x, y) if x >= y else ("b", "a", y, x)
    score = cf = cs = 0
    for ch in s:
        if ch == first:
            cf += 1
        elif ch == second:
            if cf > 0:
                cf -= 1
                score += hi
            else:
                cs += 1
        else:
            score += min(cf, cs) * lo
            cf = cs = 0
    return score + min(cf, cs) * lo
''',
        "javascript": '''
function maximumGain(s, x, y) {
    const [first, second, hi, lo] = x >= y ? ["a", "b", x, y] : ["b", "a", y, x];
    let score = 0, cf = 0, cs = 0;
    for (const ch of s) {
        if (ch === first) {
            cf++;
        } else if (ch === second) {
            if (cf > 0) { cf--; score += hi; } else cs++;
        } else {
            score += Math.min(cf, cs) * lo;
            cf = 0; cs = 0;
        }
    }
    return score + Math.min(cf, cs) * lo;
}
''',
        "java": '''
class Solution {
    public int maximumGain(String s, int x, int y) {
        char first = x >= y ? 'a' : 'b', second = x >= y ? 'b' : 'a';
        int hi = Math.max(x, y), lo = Math.min(x, y);
        int score = 0, cf = 0, cs = 0;
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (ch == first) {
                cf++;
            } else if (ch == second) {
                if (cf > 0) { cf--; score += hi; } else cs++;
            } else {
                score += Math.min(cf, cs) * lo;
                cf = 0; cs = 0;
            }
        }
        return score + Math.min(cf, cs) * lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumGain(string s, int x, int y) {
        char first = x >= y ? 'a' : 'b', second = x >= y ? 'b' : 'a';
        int hi = max(x, y), lo = min(x, y);
        int score = 0, cf = 0, cs = 0;
        for (char ch : s) {
            if (ch == first) {
                cf++;
            } else if (ch == second) {
                if (cf > 0) { cf--; score += hi; } else cs++;
            } else {
                score += min(cf, cs) * lo;
                cf = 0; cs = 0;
            }
        }
        return score + min(cf, cs) * lo;
    }
};
''',
        "c": '''
int maximumGain(char* s, int x, int y) {
    char first = x >= y ? 'a' : 'b', second = x >= y ? 'b' : 'a';
    int hi = x >= y ? x : y, lo = x >= y ? y : x;
    int score = 0, cf = 0, cs = 0;
    for (int i = 0; s[i]; i++) {
        char ch = s[i];
        if (ch == first) {
            cf++;
        } else if (ch == second) {
            if (cf > 0) { cf--; score += hi; } else cs++;
        } else {
            score += (cf < cs ? cf : cs) * lo;
            cf = 0; cs = 0;
        }
    }
    return score + (cf < cs ? cf : cs) * lo;
}
''',
        "go": '''
func maximumGain(s string, x int, y int) int {
    first, second, hi, lo := byte('a'), byte('b'), x, y
    if x < y {
        first, second, hi, lo = 'b', 'a', y, x
    }
    score, cf, cs := 0, 0, 0
    flush := func() {
        if cf < cs {
            score += cf * lo
        } else {
            score += cs * lo
        }
        cf, cs = 0, 0
    }
    for i := 0; i < len(s); i++ {
        ch := s[i]
        if ch == first {
            cf++
        } else if ch == second {
            if cf > 0 {
                cf--
                score += hi
            } else {
                cs++
            }
        } else {
            flush()
        }
    }
    flush()
    return score
}
''',
        "csharp": '''
public class Solution {
    public int maximumGain(string s, int x, int y) {
        char first = x >= y ? 'a' : 'b', second = x >= y ? 'b' : 'a';
        int hi = Math.Max(x, y), lo = Math.Min(x, y);
        int score = 0, cf = 0, cs = 0;
        foreach (char ch in s) {
            if (ch == first) {
                cf++;
            } else if (ch == second) {
                if (cf > 0) { cf--; score += hi; } else cs++;
            } else {
                score += Math.Min(cf, cs) * lo;
                cf = 0; cs = 0;
            }
        }
        return score + Math.Min(cf, cs) * lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Number After Digit Swaps by Parity
# ---------------------------------------------------------------------------------------------

def _rand_parity_swaps(rng):
    digits = rng.randint(1, 9)
    first = rng.randint(1, 9)
    rest = "".join(str(rng.randint(0, 9)) for _ in range(digits - 1))
    return (int(str(first) + rest),)


P(
    "Largest Number After Digit Swaps by Parity",
    difficulty="easy",
    tags=["Sorting", "Heap (Priority Queue)", "Greedy"],
    companies=["Amazon", "Google"],
    description="""You are given a positive integer num. You may swap any two of its digits as many times as you want, but only if both digits are odd or both are even.

Return the largest number you can obtain.

Constraints:
- 1 <= num <= 10^9""",
    fn="largestInteger",
    params=[("num", "int")],
    returns="int",
    examples=[(2736,), (85041,), (7,)],
    example_notes=[
        "The even digits sit at positions 0 and 3 and become 6, 2; the odd digits at positions 1 and 2 stay 7, 3. Result 6732.",
        "Even digits 8, 0, 4 go to their positions in decreasing order (8, 4, 0); the odd digit 5 and the 1 stay ordered 5, 1. Result 85401.",
    ],
    cases=[
        (1,),
        (10,),
        (1000000000,),
        (999999999,),
        (123456789,),
        (135792468,),
        (24680,),
        (11111,),
        (908172635,),
    ],
    gen=_rand_parity_swaps,
    hints=[
        "Each digit position keeps its parity forever; only the values within a parity class move around.",
        "To make the number as large as possible, the leftmost position of each parity should get the biggest digit of that parity.",
        "Count the digits 0-9, then rebuild the number position by position taking the largest remaining digit with the right parity.",
    ],
    approach={
        "title": "Sort Within Parity Classes",
        "pattern": "Greedy placement: biggest available digit in the most significant slot.",
        "intuition": "Swaps within a parity class can realize any permutation of that class over its positions. A more significant position matters more than all less significant ones together, so fill positions left to right with the largest remaining digit of the needed parity.",
        "algorithm": "Count each digit of num. Walk the digits from the left; for a digit of parity p, take the largest digit d with parity p and count[d] > 0, decrement count[d] and append d to the result.",
        "complexity": "Time O(D * 10) with D the number of digits, space O(1).",
        "time": "O(D)",
        "space": "O(1)",
    },
    edge_cases="A single digit; all digits of one parity (plain descending sort); zeros among the even digits.",
    pitfalls="Sorting all digits together, which may swap odd with even; losing track of which positions are odd or even after sorting.",
    solutions={
        "python": '''
def largestInteger(num: int) -> int:
    digits = [int(c) for c in str(num)]
    odds = sorted((d for d in digits if d % 2), reverse=True)
    evens = sorted((d for d in digits if d % 2 == 0), reverse=True)
    oi = ei = 0
    result = 0
    for d in digits:
        if d % 2:
            result = result * 10 + odds[oi]
            oi += 1
        else:
            result = result * 10 + evens[ei]
            ei += 1
    return result
''',
        "javascript": '''
function largestInteger(num) {
    const digits = String(num).split("").map(Number);
    const count = new Array(10).fill(0);
    for (const d of digits) count[d]++;
    let result = 0;
    for (const d of digits) {
        let pick = d % 2 === 1 ? 9 : 8;
        while (count[pick] === 0) pick -= 2;
        count[pick]--;
        result = result * 10 + pick;
    }
    return result;
}
''',
        "java": '''
class Solution {
    public int largestInteger(int num) {
        String s = Integer.toString(num);
        int[] count = new int[10];
        for (int i = 0; i < s.length(); i++) count[s.charAt(i) - '0']++;
        int result = 0;
        for (int i = 0; i < s.length(); i++) {
            int d = s.charAt(i) - '0';
            int pick = d % 2 == 1 ? 9 : 8;
            while (count[pick] == 0) pick -= 2;
            count[pick]--;
            result = result * 10 + pick;
        }
        return result;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int largestInteger(int num) {
        string s = to_string(num);
        int count[10] = {0};
        for (char c : s) count[c - '0']++;
        int result = 0;
        for (char c : s) {
            int d = c - '0';
            int pick = d % 2 == 1 ? 9 : 8;
            while (count[pick] == 0) pick -= 2;
            count[pick]--;
            result = result * 10 + pick;
        }
        return result;
    }
};
''',
        "c": '''
int largestInteger(int num) {
    char s[16];
    snprintf(s, sizeof s, "%d", num);
    int count[10] = {0};
    for (int i = 0; s[i]; i++) count[s[i] - '0']++;
    int result = 0;
    for (int i = 0; s[i]; i++) {
        int d = s[i] - '0';
        int pick = d % 2 == 1 ? 9 : 8;
        while (count[pick] == 0) pick -= 2;
        count[pick]--;
        result = result * 10 + pick;
    }
    return result;
}
''',
        "go": '''
import "strconv"

func largestInteger(num int) int {
    s := strconv.Itoa(num)
    count := make([]int, 10)
    for i := 0; i < len(s); i++ {
        count[s[i]-'0']++
    }
    result := 0
    for i := 0; i < len(s); i++ {
        d := int(s[i] - '0')
        pick := 8
        if d%2 == 1 {
            pick = 9
        }
        for count[pick] == 0 {
            pick -= 2
        }
        count[pick]--
        result = result*10 + pick
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    public int largestInteger(int num) {
        string s = num.ToString();
        int[] count = new int[10];
        foreach (char c in s) count[c - '0']++;
        int result = 0;
        foreach (char c in s) {
            int d = c - '0';
            int pick = d % 2 == 1 ? 9 : 8;
            while (count[pick] == 0) pick -= 2;
            count[pick]--;
            result = result * 10 + pick;
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Put Marbles in Bags
# ---------------------------------------------------------------------------------------------

def _rand_marbles(rng):
    n = rng.randint(1, 40)
    hi = rng.choice([10, 1000, 10**9])
    weights = [rng.randint(1, hi) for _ in range(n)]
    return (weights, rng.randint(1, n))


P(
    "Put Marbles in Bags",
    difficulty="hard",
    tags=["Array", "Greedy", "Sorting", "Heap (Priority Queue)"],
    companies=["Amazon", "Google"],
    description="""You have n marbles in a row; weights[i] is the weight of marble i. You must split the row into exactly k bags, where every bag holds a non-empty block of consecutive marbles and every marble goes into exactly one bag.

A bag holding marbles i..j (inclusive) has cost weights[i] + weights[j] (for a single marble this is twice its weight). The score of a split is the sum of the costs of its k bags.

Return the maximum possible score minus the minimum possible score. The answer may exceed the 32-bit range.

Constraints:
- 1 <= k <= n <= 3000
- 1 <= weights[i] <= 10^9""",
    fn="putMarbles",
    params=[("weights", "int[]"), ("k", "int")],
    returns="long",
    examples=[([2, 6, 1, 4], 2), ([5, 5], 1), ([3, 9, 1, 8, 2], 3)],
    example_notes=[
        "Bags [2] and [6,1,4] score 4 + 10 = 14 (the maximum); bags [2,6,1] and [4] score 3 + 8 = 11 (the minimum). 14 - 11 = 3.",
        "With one bag there is only one way to split.",
    ],
    cases=[
        ([7], 1),
        ([1, 1000000000], 2),
        ([1, 2, 3, 4, 5], 5),
        ([4, 4, 4, 4], 2),
        ([1000000000] * 6, 3),
        ([1, 9, 1, 9, 1, 9], 3),
        (_fixed(4812, lambda r: [r.randint(1, 10**9) for _ in range(3000)]), 1500),
        (_fixed(4813, lambda r: [r.randint(1, 10**9) for _ in range(3000)]), 2999),
    ],
    gen=_rand_marbles,
    hints=[
        "The first and last marbles are always counted. What does each cut between marbles i and i+1 add to the score?",
        "A cut after marble i adds weights[i] + weights[i+1]. A split is just a choice of k - 1 cut positions.",
        "Sort the n - 1 pair sums: the maximum uses the k - 1 largest, the minimum the k - 1 smallest.",
    ],
    approach={
        "title": "Sort Adjacent Pair Sums",
        "pattern": "Reformulate the partition as choosing cut points, then pick extremes greedily.",
        "intuition": "Every split scores weights[0] + weights[n-1] plus, for each cut between i and i+1, weights[i] + weights[i+1]. The fixed part cancels in the difference, so the answer is (sum of the k-1 largest pair sums) - (sum of the k-1 smallest).",
        "algorithm": "Build pairs[i] = weights[i] + weights[i+1] for i < n-1 using 64-bit values. Sort. For i in 0..k-2 add pairs[n-2-i] - pairs[i].",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="k = 1 or k = n (answer 0); all weights equal (answer 0); a single marble.",
    pitfalls="Overflowing 32-bit integers in pair sums (up to 2 * 10^9) or in the total; trying a DP over all partitions.",
    solutions={
        "python": '''
def putMarbles(weights: List[int], k: int) -> int:
    pairs = sorted(weights[i] + weights[i + 1] for i in range(len(weights) - 1))
    diff = 0
    for i in range(k - 1):
        diff += pairs[len(pairs) - 1 - i] - pairs[i]
    return diff
''',
        "javascript": '''
function putMarbles(weights, k) {
    const pairs = [];
    for (let i = 0; i + 1 < weights.length; i++) pairs.push(weights[i] + weights[i + 1]);
    pairs.sort((a, b) => a - b);
    let diff = 0;
    for (let i = 0; i < k - 1; i++) diff += pairs[pairs.length - 1 - i] - pairs[i];
    return diff;
}
''',
        "java": '''
class Solution {
    public long putMarbles(int[] weights, int k) {
        int m = weights.length - 1;
        long[] pairs = new long[m];
        for (int i = 0; i < m; i++) pairs[i] = (long) weights[i] + weights[i + 1];
        Arrays.sort(pairs);
        long diff = 0;
        for (int i = 0; i < k - 1; i++) diff += pairs[m - 1 - i] - pairs[i];
        return diff;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long putMarbles(vector<int>& weights, int k) {
        int m = (int) weights.size() - 1;
        vector<long long> pairs(m);
        for (int i = 0; i < m; i++) pairs[i] = (long long) weights[i] + weights[i + 1];
        sort(pairs.begin(), pairs.end());
        long long diff = 0;
        for (int i = 0; i < k - 1; i++) diff += pairs[m - 1 - i] - pairs[i];
        return diff;
    }
};
''',
        "c": '''
static int cmpPairSum(const void* a, const void* b) {
    long long x = *(const long long*) a, y = *(const long long*) b;
    return (x > y) - (x < y);
}

long long putMarbles(int* weights, int weightsSize, int k) {
    int m = weightsSize - 1;
    if (m <= 0) return 0;
    long long* pairs = malloc(sizeof(long long) * m);
    for (int i = 0; i < m; i++) pairs[i] = (long long) weights[i] + weights[i + 1];
    qsort(pairs, m, sizeof(long long), cmpPairSum);
    long long diff = 0;
    for (int i = 0; i < k - 1; i++) diff += pairs[m - 1 - i] - pairs[i];
    free(pairs);
    return diff;
}
''',
        "go": '''
import "sort"

func putMarbles(weights []int, k int) int {
    m := len(weights) - 1
    pairs := make([]int, 0, m)
    for i := 0; i < m; i++ {
        pairs = append(pairs, weights[i]+weights[i+1])
    }
    sort.Ints(pairs)
    diff := 0
    for i := 0; i < k-1; i++ {
        diff += pairs[m-1-i] - pairs[i]
    }
    return diff
}
''',
        "csharp": '''
public class Solution {
    public long putMarbles(int[] weights, int k) {
        int m = weights.Length - 1;
        long[] pairs = new long[m];
        for (int i = 0; i < m; i++) pairs[i] = (long) weights[i] + weights[i + 1];
        Array.Sort(pairs);
        long diff = 0;
        for (int i = 0; i < k - 1; i++) diff += pairs[m - 1 - i] - pairs[i];
        return diff;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reducing Dishes
# ---------------------------------------------------------------------------------------------

def _rand_dishes(rng):
    n = rng.randint(1, 40)
    lo = rng.choice([-1000, -50, -5])
    hi = rng.choice([1000, 50, 5, -1])
    if lo > hi:
        lo, hi = hi, lo
    return ([rng.randint(lo, hi) for _ in range(n)],)


P(
    "Reducing Dishes",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Greedy", "Sorting"],
    companies=["Amazon", "Microsoft"],
    description="""A cook knows n recipes; satisfaction[i] is the (possibly negative) satisfaction value of recipe i. Each recipe takes one minute to cook. The cook may choose any subset of recipes, skip the others, and cook the chosen ones in any order.

If a dish is the t-th one cooked (t = 1, 2, ...), it contributes t * satisfaction[i] to the total. Return the largest total the cook can reach. Cooking nothing gives 0.

Constraints:
- 1 <= n <= 500
- -1000 <= satisfaction[i] <= 1000""",
    fn="maxSatisfaction",
    params=[("satisfaction", "int[]")],
    returns="int",
    examples=[([-2, 6, -9, 1, 0],), ([5, 2, 7],), ([-4, -1, -8],)],
    example_notes=[
        "Cook -2, 0, 1, 6 in that order: -2*1 + 0*2 + 1*3 + 6*4 = 25.",
        "Cook 2, 5, 7: 2 + 10 + 21 = 33.",
        "Every dish lowers the total, so cook nothing.",
    ],
    cases=[
        ([0],),
        ([-1],),
        ([1000],),
        ([-1000, 1000],),
        ([0, 0, 0],),
        ([-1, -1, 3],),
        ([1000] * 500,),
        (_fixed(4814, lambda r: [r.randint(-1000, 1000) for _ in range(500)]),),
        (_fixed(4815, lambda r: [r.randint(-1000, 200) for _ in range(500)]),),
    ],
    gen=_rand_dishes,
    hints=[
        "Once a set of dishes is chosen, cook them in increasing order of satisfaction.",
        "Sort descending and consider adding dishes one by one at the front of the schedule: adding a dish shifts every already-chosen dish one minute later.",
        "Adding the next dish increases the total by the sum of all chosen values including it; keep adding while that running sum is positive.",
    ],
    approach={
        "title": "Sort + Greedy Suffix Sums",
        "pattern": "Greedy with prefix sums after sorting.",
        "intuition": "With the chosen dishes cooked from smallest to largest, prepending one more dish adds (its value + sum of all chosen values) to the total, because every other dish moves one minute later. The best set is a group of the largest values, so add dishes in decreasing order while that gain is positive.",
        "algorithm": "Sort descending. running = 0, total = 0. For each s: if running + s <= 0 stop; running += s; total += running. Return total.",
        "complexity": "Time O(n log n), space O(1) besides sorting.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="All negative (answer 0); all positive (take everything); zeros.",
    pitfalls="Discarding all negative dishes: a negative dish cooked first can still raise the total by pushing large dishes to later minutes.",
    solutions={
        "python": '''
def maxSatisfaction(satisfaction: List[int]) -> int:
    running = total = 0
    for s in sorted(satisfaction, reverse=True):
        if running + s <= 0:
            break
        running += s
        total += running
    return total
''',
        "javascript": '''
function maxSatisfaction(satisfaction) {
    const sorted = [...satisfaction].sort((a, b) => b - a);
    let running = 0, total = 0;
    for (const s of sorted) {
        if (running + s <= 0) break;
        running += s;
        total += running;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int maxSatisfaction(int[] satisfaction) {
        int[] sorted = satisfaction.clone();
        Arrays.sort(sorted);
        int running = 0, total = 0;
        for (int i = sorted.length - 1; i >= 0; i--) {
            if (running + sorted[i] <= 0) break;
            running += sorted[i];
            total += running;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxSatisfaction(vector<int>& satisfaction) {
        vector<int> sorted(satisfaction);
        sort(sorted.rbegin(), sorted.rend());
        int running = 0, total = 0;
        for (int s : sorted) {
            if (running + s <= 0) break;
            running += s;
            total += running;
        }
        return total;
    }
};
''',
        "c": '''
static int cmpDescending(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (y > x) - (y < x);
}

int maxSatisfaction(int* satisfaction, int satisfactionSize) {
    int* sorted = malloc(sizeof(int) * satisfactionSize);
    memcpy(sorted, satisfaction, sizeof(int) * satisfactionSize);
    qsort(sorted, satisfactionSize, sizeof(int), cmpDescending);
    int running = 0, total = 0;
    for (int i = 0; i < satisfactionSize; i++) {
        if (running + sorted[i] <= 0) break;
        running += sorted[i];
        total += running;
    }
    free(sorted);
    return total;
}
''',
        "go": '''
import "sort"

func maxSatisfaction(satisfaction []int) int {
    sorted := append([]int(nil), satisfaction...)
    sort.Sort(sort.Reverse(sort.IntSlice(sorted)))
    running, total := 0, 0
    for _, s := range sorted {
        if running+s <= 0 {
            break
        }
        running += s
        total += running
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int maxSatisfaction(int[] satisfaction) {
        int running = 0, total = 0;
        foreach (int s in satisfaction.OrderByDescending(v => v)) {
            if (running + s <= 0) break;
            running += s;
            total += running;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Amount of Time to Collect Garbage
# ---------------------------------------------------------------------------------------------

def _rand_garbage(rng):
    n = rng.randint(2, 25)
    kinds = rng.choice(["MPG", "MPG", "MG", "P"])
    garbage = ["".join(rng.choice(kinds) for _ in range(rng.randint(1, 6))) for _ in range(n)]
    travel = [rng.randint(1, rng.choice([5, 100])) for _ in range(n - 1)]
    return (garbage, travel)


P(
    "Minimum Amount of Time to Collect Garbage",
    difficulty="medium",
    tags=["Array", "String", "Prefix Sum"],
    companies=["Amazon", "Microsoft"],
    description="""Houses 0, 1, ..., n-1 stand along a street. garbage[i] describes the trash at house i: each character is one unit of metal ('M'), paper ('P') or glass ('G'). travel[i] is the number of minutes needed to drive from house i to house i+1.

There are three trucks, one per kind of trash. Each truck starts at house 0, drives forward through the houses in order, and must pick up every unit of its kind; picking up one unit takes one minute. A truck does not need to go further than the last house holding its kind of trash, and a truck whose kind never appears does not move at all. Only one truck may be active at any moment, so the total time is the sum of the three trucks' times.

Return the minimum total number of minutes needed to collect all the trash.

Constraints:
- 2 <= n == garbage.length <= 2000
- travel.length == n - 1
- 1 <= garbage[i].length <= 10
- garbage[i] consists only of 'M', 'P' and 'G'.
- 1 <= travel[i] <= 100""",
    fn="garbageCollection",
    params=[("garbage", "str[]"), ("travel", "int[]")],
    returns="int",
    examples=[(["MG", "P", "GG", "M"], [2, 3, 1]), (["PPP", "G", "G"], [4, 7])],
    example_notes=[
        "Pickups take 6 minutes. The metal truck drives to house 3 (6 minutes), the paper truck to house 1 (2), the glass truck to house 2 (5). Total 6 + 6 + 2 + 5 = 19.",
        "Pickups take 5 minutes, the paper truck stays at house 0, the glass truck drives to house 2 (11). Total 16.",
    ],
    cases=[
        (["M", "M"], [1]),
        (["G", "P"], [100]),
        (["MPG", "MPG", "MPG"], [3, 3]),
        (["PPPPPPPPPP", "M"], [50]),
        (["G", "G", "G", "G", "M"], [1, 2, 3, 4]),
        _fixed(4816, lambda r: (["".join(r.choice("MPG") for _ in range(r.randint(1, 10))) for _ in range(2000)],
                                [r.randint(1, 100) for _ in range(1999)])),
        _fixed(4817, lambda r: (["P"] * 1499 + ["M"],
                                [r.randint(1, 100) for _ in range(1499)])),
    ],
    gen=_rand_garbage,
    hints=[
        "Every unit of trash costs exactly one minute no matter which truck picks it up.",
        "Each truck only needs to drive up to the last house containing its kind of trash.",
        "Record the last house for M, P and G, and add the travel times up to each of those houses.",
    ],
    approach={
        "title": "Last Occurrence + Prefix Travel",
        "pattern": "Prefix sums: the cost of each truck is a prefix of the travel array.",
        "intuition": "Pickup time is simply the total number of characters. Driving time for a truck is the sum of travel[0..last-1], where last is the final house holding its kind.",
        "algorithm": "total = sum of garbage lengths. Find lastM, lastP, lastG (0 when absent). For each i in 0..n-2 add travel[i] once for every kind whose last house is greater than i.",
        "complexity": "Time O(total characters + n), space O(1).",
        "time": "O(N)",
        "space": "O(1)",
    },
    edge_cases="A kind that never appears (that truck stays put); a kind only at house 0; every kind at the last house.",
    pitfalls="Making every truck drive to the end of the street; charging travel for a truck whose trash never appears.",
    solutions={
        "python": '''
def garbageCollection(garbage: List[str], travel: List[int]) -> int:
    total = sum(len(g) for g in garbage)
    last = {"M": 0, "P": 0, "G": 0}
    for i, g in enumerate(garbage):
        for ch in g:
            last[ch] = i
    for i, t in enumerate(travel):
        for kind in "MPG":
            if i < last[kind]:
                total += t
    return total
''',
        "javascript": '''
function garbageCollection(garbage, travel) {
    let total = 0;
    const last = { M: 0, P: 0, G: 0 };
    garbage.forEach((g, i) => {
        total += g.length;
        for (const ch of g) last[ch] = i;
    });
    for (let i = 0; i < travel.length; i++) {
        for (const kind of "MPG") if (i < last[kind]) total += travel[i];
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int garbageCollection(String[] garbage, int[] travel) {
        int total = 0, lastM = 0, lastP = 0, lastG = 0;
        for (int i = 0; i < garbage.length; i++) {
            String g = garbage[i];
            total += g.length();
            for (int j = 0; j < g.length(); j++) {
                char ch = g.charAt(j);
                if (ch == 'M') lastM = i;
                else if (ch == 'P') lastP = i;
                else lastG = i;
            }
        }
        for (int i = 0; i < travel.length; i++) {
            if (i < lastM) total += travel[i];
            if (i < lastP) total += travel[i];
            if (i < lastG) total += travel[i];
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int garbageCollection(vector<string>& garbage, vector<int>& travel) {
        int total = 0, lastM = 0, lastP = 0, lastG = 0;
        for (int i = 0; i < (int) garbage.size(); i++) {
            total += garbage[i].size();
            for (char ch : garbage[i]) {
                if (ch == 'M') lastM = i;
                else if (ch == 'P') lastP = i;
                else lastG = i;
            }
        }
        for (int i = 0; i < (int) travel.size(); i++) {
            if (i < lastM) total += travel[i];
            if (i < lastP) total += travel[i];
            if (i < lastG) total += travel[i];
        }
        return total;
    }
};
''',
        "c": '''
int garbageCollection(char** garbage, int garbageSize, int* travel, int travelSize) {
    int total = 0, lastM = 0, lastP = 0, lastG = 0;
    for (int i = 0; i < garbageSize; i++) {
        for (int j = 0; garbage[i][j]; j++) {
            char ch = garbage[i][j];
            total++;
            if (ch == 'M') lastM = i;
            else if (ch == 'P') lastP = i;
            else lastG = i;
        }
    }
    for (int i = 0; i < travelSize; i++) {
        if (i < lastM) total += travel[i];
        if (i < lastP) total += travel[i];
        if (i < lastG) total += travel[i];
    }
    return total;
}
''',
        "go": '''
func garbageCollection(garbage []string, travel []int) int {
    total, lastM, lastP, lastG := 0, 0, 0, 0
    for i, g := range garbage {
        total += len(g)
        for j := 0; j < len(g); j++ {
            switch g[j] {
            case 'M':
                lastM = i
            case 'P':
                lastP = i
            default:
                lastG = i
            }
        }
    }
    for i, t := range travel {
        if i < lastM {
            total += t
        }
        if i < lastP {
            total += t
        }
        if i < lastG {
            total += t
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int garbageCollection(string[] garbage, int[] travel) {
        int total = 0, lastM = 0, lastP = 0, lastG = 0;
        for (int i = 0; i < garbage.Length; i++) {
            total += garbage[i].Length;
            foreach (char ch in garbage[i]) {
                if (ch == 'M') lastM = i;
                else if (ch == 'P') lastP = i;
                else lastG = i;
            }
        }
        for (int i = 0; i < travel.Length; i++) {
            if (i < lastM) total += travel[i];
            if (i < lastP) total += travel[i];
            if (i < lastG) total += travel[i];
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Laser Beams in a Bank
# ---------------------------------------------------------------------------------------------

def _rand_bank(rng):
    rows = rng.randint(1, 20)
    cols = rng.randint(1, 20)
    density = rng.choice([0.1, 0.3, 0.6])
    return (["".join("1" if rng.random() < density else "0" for _ in range(cols)) for _ in range(rows)],)


P(
    "Number of Laser Beams in a Bank",
    difficulty="medium",
    tags=["Array", "Math", "String", "Matrix"],
    companies=["Amazon", "Google"],
    description="""A vault's floor plan is given as an array bank of equal-length strings; bank[r][c] is '1' if a security device sits in cell (r, c) and '0' if the cell is empty.

A laser beam connects two devices exactly when:
- they are in different rows r1 < r2, and
- every row strictly between r1 and r2 contains no device at all.

Return the total number of laser beams.

Constraints:
- 1 <= bank.length <= 100
- 1 <= bank[i].length <= 500
- every bank[i] has the same length and consists only of '0' and '1'.""",
    fn="numberOfBeams",
    params=[("bank", "str[]")],
    returns="int",
    examples=[(["0110", "0000", "1001", "0100"],), (["111", "000"],)],
    example_notes=[
        "Rows 0 and 2 have 2 devices each with an empty row between them: 4 beams. Rows 2 and 3 add 2 * 1 = 2 more. Total 6.",
        "Only one row has devices, so no beam forms.",
    ],
    cases=[
        (["1"],),
        (["0"],),
        (["1", "1"],),
        (["10", "00", "01"],),
        (["000", "000", "000"],),
        (["11111", "11111", "11111"],),
        (["1" * 500] * 100,),
        (_fixed(4818, lambda r: ["".join(r.choice("0001") for _ in range(500)) for _ in range(100)]),),
    ],
    gen=_rand_bank,
    hints=[
        "Rows without devices can simply be skipped.",
        "Between two consecutive non-empty rows, every device of the first connects to every device of the second.",
        "Count the devices per row and add prev * cur for consecutive non-empty rows.",
    ],
    approach={
        "title": "Count Devices per Row",
        "pattern": "Counting: products of consecutive non-zero counts.",
        "intuition": "Empty rows are transparent, so beams only form between consecutive non-empty rows, and those form a complete bipartite connection.",
        "algorithm": "prev = 0. For each row count its '1's as cur; if cur > 0, add prev * cur and set prev = cur. Return the sum.",
        "complexity": "Time O(m * n), space O(1).",
        "time": "O(m * n)",
        "space": "O(1)",
    },
    edge_cases="A single row; all rows empty; empty rows between device rows.",
    pitfalls="Resetting prev on an empty row (empty rows must be skipped, not break the chain); counting beams inside one row.",
    solutions={
        "python": '''
def numberOfBeams(bank: List[str]) -> int:
    beams = prev = 0
    for row in bank:
        cur = row.count("1")
        if cur:
            beams += prev * cur
            prev = cur
    return beams
''',
        "javascript": '''
function numberOfBeams(bank) {
    let beams = 0, prev = 0;
    for (const row of bank) {
        let cur = 0;
        for (const ch of row) if (ch === "1") cur++;
        if (cur > 0) {
            beams += prev * cur;
            prev = cur;
        }
    }
    return beams;
}
''',
        "java": '''
class Solution {
    public int numberOfBeams(String[] bank) {
        int beams = 0, prev = 0;
        for (String row : bank) {
            int cur = 0;
            for (int i = 0; i < row.length(); i++) if (row.charAt(i) == '1') cur++;
            if (cur > 0) {
                beams += prev * cur;
                prev = cur;
            }
        }
        return beams;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numberOfBeams(vector<string>& bank) {
        int beams = 0, prev = 0;
        for (const string& row : bank) {
            int cur = count(row.begin(), row.end(), '1');
            if (cur > 0) {
                beams += prev * cur;
                prev = cur;
            }
        }
        return beams;
    }
};
''',
        "c": '''
int numberOfBeams(char** bank, int bankSize) {
    int beams = 0, prev = 0;
    for (int r = 0; r < bankSize; r++) {
        int cur = 0;
        for (int c = 0; bank[r][c]; c++) if (bank[r][c] == '1') cur++;
        if (cur > 0) {
            beams += prev * cur;
            prev = cur;
        }
    }
    return beams;
}
''',
        "go": '''
import "strings"

func numberOfBeams(bank []string) int {
    beams, prev := 0, 0
    for _, row := range bank {
        cur := strings.Count(row, "1")
        if cur > 0 {
            beams += prev * cur
            prev = cur
        }
    }
    return beams
}
''',
        "csharp": '''
public class Solution {
    public int numberOfBeams(string[] bank) {
        int beams = 0, prev = 0;
        foreach (string row in bank) {
            int cur = row.Count(ch => ch == '1');
            if (cur > 0) {
                beams += prev * cur;
                prev = cur;
            }
        }
        return beams;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Element After Decreasing and Rearranging
# ---------------------------------------------------------------------------------------------

def _rand_decrease(rng):
    n = rng.randint(1, 50)
    hi = rng.choice([3, n, 100, 10**9])
    return ([rng.randint(1, max(1, hi)) for _ in range(n)],)


P(
    "Maximum Element After Decreasing and Rearranging",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting"],
    companies=["Amazon", "Google"],
    description="""You are given an array arr of positive integers. You may perform these operations any number of times:
- lower any element to any smaller positive integer;
- reorder the elements however you like.

At the end the array must satisfy: arr[0] == 1, and for every i >= 1 the absolute difference between arr[i] and arr[i-1] is at most 1.

Return the largest value the maximum element of arr can have in such a final array.

Constraints:
- 1 <= arr.length <= 4000
- 1 <= arr[i] <= 10^9""",
    fn="maximumElementAfterDecrementingAndRearranging",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([9, 2, 2, 5],), ([1, 1, 1],), ([30, 2, 7, 4, 4],)],
    example_notes=[
        "Sorted: 2, 2, 5, 9 -> lower to 1, 2, 3, 4. The maximum is 4.",
        "Nothing can grow, so every element stays 1.",
        "Sorted: 2, 4, 4, 7, 30 -> 1, 2, 3, 4, 5.",
    ],
    cases=[
        ([1],),
        ([1000000000],),
        ([2, 2, 2, 2],),
        ([1, 2, 3, 4, 5],),
        ([5, 4, 3, 2, 1],),
        ([1, 1, 2, 2, 3, 3],),
        ([100, 1, 1000],),
        (_fixed(4819, lambda r: [r.randint(1, 10**9) for _ in range(4000)]),),
        (_fixed(4820, lambda r: [r.randint(1, 2000) for _ in range(4000)]),),
    ],
    gen=_rand_decrease,
    hints=[
        "Since you can reorder freely, think about the sorted order.",
        "In sorted order each element can be at most one more than the previous final value, and at most its own original value.",
        "Walk the sorted array with cur = min(arr[i], cur + 1), starting from cur = 0.",
    ],
    approach={
        "title": "Sort and Clamp",
        "pattern": "Greedy after sorting: raise the running value by at most one per step.",
        "intuition": "The final array can be assumed non-decreasing, rising by 0 or 1 each step. Assigning the smallest originals first keeps the larger ones available to extend the staircase as high as possible.",
        "algorithm": "Sort arr ascending. cur = 0. For each value a: cur = min(a, cur + 1). Return cur.",
        "complexity": "Time O(n log n), space O(1) besides sorting.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="A single element (answer 1); many duplicates; values already forming 1, 2, 3, ...",
    pitfalls="Forgetting that the first value must be exactly 1; answering with the array length without clamping by the values.",
    solutions={
        "python": '''
def maximumElementAfterDecrementingAndRearranging(arr: List[int]) -> int:
    cur = 0
    for a in sorted(arr):
        cur = min(a, cur + 1)
    return cur
''',
        "javascript": '''
function maximumElementAfterDecrementingAndRearranging(arr) {
    const sorted = [...arr].sort((a, b) => a - b);
    let cur = 0;
    for (const a of sorted) cur = Math.min(a, cur + 1);
    return cur;
}
''',
        "java": '''
class Solution {
    public int maximumElementAfterDecrementingAndRearranging(int[] arr) {
        int[] sorted = arr.clone();
        Arrays.sort(sorted);
        int cur = 0;
        for (int a : sorted) cur = Math.min(a, cur + 1);
        return cur;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumElementAfterDecrementingAndRearranging(vector<int>& arr) {
        vector<int> sorted(arr);
        sort(sorted.begin(), sorted.end());
        int cur = 0;
        for (int a : sorted) cur = min(a, cur + 1);
        return cur;
    }
};
''',
        "c": '''
static int cmpAscending(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int maximumElementAfterDecrementingAndRearranging(int* arr, int arrSize) {
    int* sorted = malloc(sizeof(int) * arrSize);
    memcpy(sorted, arr, sizeof(int) * arrSize);
    qsort(sorted, arrSize, sizeof(int), cmpAscending);
    int cur = 0;
    for (int i = 0; i < arrSize; i++) cur = sorted[i] < cur + 1 ? sorted[i] : cur + 1;
    free(sorted);
    return cur;
}
''',
        "go": '''
import "sort"

func maximumElementAfterDecrementingAndRearranging(arr []int) int {
    sorted := append([]int(nil), arr...)
    sort.Ints(sorted)
    cur := 0
    for _, a := range sorted {
        if a < cur+1 {
            cur = a
        } else {
            cur++
        }
    }
    return cur
}
''',
        "csharp": '''
public class Solution {
    public int maximumElementAfterDecrementingAndRearranging(int[] arr) {
        int cur = 0;
        foreach (int a in arr.OrderBy(v => v)) cur = Math.Min(a, cur + 1);
        return cur;
    }
}
''',
    },
)
