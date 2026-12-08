"""Batch 11: easy array problems (construction, counting, simple partitions)."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Build Array from Permutation
# ---------------------------------------------------------------------------------------------

def _rand_build_array(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 40), rng.randint(300, 1000)])
    perm = list(range(n))
    rng.shuffle(perm)
    return (perm,)


P(
    "Build Array from Permutation",
    difficulty="easy",
    tags=["Array", "Simulation"],
    companies=["Amazon", "Google"],
    description="""You are given an array nums of length n that contains every integer from 0 to n - 1 exactly once, in some order.

Build and return a new array out of length n where out[i] is the value found in nums at position nums[i]; that is, out[i] = nums[nums[i]] for every index i.

Constraints:
- 1 <= n <= 1000
- 0 <= nums[i] < n
- All values in nums are distinct.

Follow-up: can you produce the answer inside nums itself, using only O(1) extra memory?""",
    fn="buildArray",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([2, 0, 1],), ([3, 1, 0, 2],)],
    example_notes=["out[0] = nums[2] = 1, out[1] = nums[0] = 2, out[2] = nums[1] = 0."],
    cases=[([0],), ([1, 0],), ([0, 1, 2, 3, 4],), ([4, 3, 2, 1, 0],), ([1, 2, 3, 4, 5, 0],)],
    gen=_rand_build_array,
    hints=[
        "Every index nums[i] is a valid position in nums, so a direct double lookup works.",
        "For the O(1)-memory follow-up: each cell can hold two values at once if you store old + n * new, because both are below n.",
    ],
    approach={
        "title": "Double Lookup",
        "pattern": "Array construction by index indirection.",
        "intuition": "The value at position i of the answer is defined directly by two reads from nums, so one pass suffices.",
        "algorithm": "Create out of length n. For each i, set out[i] = nums[nums[i]]. Return out. (In place: first set nums[i] += n * (nums[nums[i]] % n) for every i, then divide every cell by n.)",
        "complexity": "Time O(n), space O(n) for the output (O(1) extra with the encoding trick).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element; the identity permutation (answer equals the input); a single cycle through all positions.",
    pitfalls="Overwriting nums in place without encoding, which destroys values still needed by later indices.",
    solutions={
        "python": '''
def buildArray(nums: List[int]) -> List[int]:
    return [nums[x] for x in nums]
''',
        "javascript": '''
function buildArray(nums) {
    return nums.map(x => nums[x]);
}
''',
        "java": '''
class Solution {
    public int[] buildArray(int[] nums) {
        int[] out = new int[nums.length];
        for (int i = 0; i < nums.length; i++) out[i] = nums[nums[i]];
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> buildArray(vector<int>& nums) {
        vector<int> out(nums.size());
        for (size_t i = 0; i < nums.size(); i++) out[i] = nums[nums[i]];
        return out;
    }
};
''',
        "c": '''
int* buildArray(int* nums, int numsSize, int* returnSize) {
    int* out = malloc(sizeof(int) * numsSize);
    for (int i = 0; i < numsSize; i++) out[i] = nums[nums[i]];
    *returnSize = numsSize;
    return out;
}
''',
        "go": '''
func buildArray(nums []int) []int {
    out := make([]int, len(nums))
    for i, x := range nums {
        out[i] = nums[x]
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] buildArray(int[] nums) {
        int[] out_ = new int[nums.Length];
        for (int i = 0; i < nums.Length; i++) out_[i] = nums[nums[i]];
        return out_;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shuffle the Array
# ---------------------------------------------------------------------------------------------

def _rand_shuffle(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 50), rng.randint(200, 500)])
    lim = rng.choice([9, 1000])
    return ([rng.randint(1, lim) for _ in range(2 * n)], n)


P(
    "Shuffle the Array",
    difficulty="easy",
    tags=["Array"],
    companies=["Adobe", "Apple"],
    description="""You are given an array nums with exactly 2n elements and the integer n. Think of nums as two halves: the first half a = nums[0..n-1] and the second half b = nums[n..2n-1].

Return a new array that interleaves the two halves, taking one element from a and then one from b at each step: a[0], b[0], a[1], b[1], ..., a[n-1], b[n-1].

Constraints:
- 1 <= n <= 500
- nums.length == 2n
- 1 <= nums[i] <= 1000""",
    fn="shuffle",
    params=[("nums", "int[]"), ("n", "int")],
    returns="int[]",
    examples=[([4, 8, 6, 1, 3, 5], 3), ([9, 9, 2, 2], 2)],
    example_notes=["The halves are [4, 8, 6] and [1, 3, 5]; alternating them gives [4, 1, 8, 3, 6, 5]."],
    cases=[([5, 7], 1), ([1, 1], 1), ([1, 2, 3, 4, 5, 6, 7, 8], 4), ([1000] * 1000, 500)],
    gen=_rand_shuffle,
    hints=[
        "The element that ends up at position 2i comes from the first half, and the one at 2i + 1 from the second half.",
        "One loop over i from 0 to n - 1 can write both output positions.",
    ],
    approach={
        "title": "Index Mapping",
        "pattern": "Array construction by index arithmetic.",
        "intuition": "Output position 2i holds nums[i] and position 2i + 1 holds nums[i + n], so the answer can be filled directly.",
        "algorithm": "Create out of length 2n. For i in [0, n): out[2i] = nums[i], out[2i + 1] = nums[i + n]. Return out.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="n = 1 (two elements); all values equal.",
    pitfalls="Mixing up which half goes first; reading nums[i + n] past the end by looping to 2n.",
    solutions={
        "python": '''
def shuffle(nums: List[int], n: int) -> List[int]:
    out = []
    for i in range(n):
        out.append(nums[i])
        out.append(nums[i + n])
    return out
''',
        "javascript": '''
function shuffle(nums, n) {
    const out = new Array(2 * n);
    for (let i = 0; i < n; i++) {
        out[2 * i] = nums[i];
        out[2 * i + 1] = nums[i + n];
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] shuffle(int[] nums, int n) {
        int[] out = new int[2 * n];
        for (int i = 0; i < n; i++) {
            out[2 * i] = nums[i];
            out[2 * i + 1] = nums[i + n];
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> shuffle(vector<int>& nums, int n) {
        vector<int> out(2 * n);
        for (int i = 0; i < n; i++) {
            out[2 * i] = nums[i];
            out[2 * i + 1] = nums[i + n];
        }
        return out;
    }
};
''',
        "c": '''
int* shuffle(int* nums, int numsSize, int n, int* returnSize) {
    int* out = malloc(sizeof(int) * 2 * n);
    for (int i = 0; i < n; i++) {
        out[2 * i] = nums[i];
        out[2 * i + 1] = nums[i + n];
    }
    *returnSize = 2 * n;
    return out;
}
''',
        "go": '''
func shuffle(nums []int, n int) []int {
    out := make([]int, 2*n)
    for i := 0; i < n; i++ {
        out[2*i] = nums[i]
        out[2*i+1] = nums[i+n]
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] shuffle(int[] nums, int n) {
        int[] res = new int[2 * n];
        for (int i = 0; i < n; i++) {
            res[2 * i] = nums[i];
            res[2 * i + 1] = nums[i + n];
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Kids With the Greatest Number of Candies
# ---------------------------------------------------------------------------------------------

def _rand_kids(rng):
    n = rng.choice([rng.randint(2, 8), rng.randint(2, 100)])
    candies = [rng.randint(1, 100) for _ in range(n)]
    return (candies, rng.randint(1, 50))


P(
    "Kids With the Greatest Number of Candies",
    difficulty="easy",
    tags=["Array"],
    companies=["Amazon", "Bloomberg"],
    description="""A group of n children each hold some candies; candies[i] is how many the i-th child has. You also have a bag of extraCandies spare candies.

For every child i, imagine handing the whole bag to that child alone. Decide whether the child would then hold at least as many candies as every other child (ties count as having the most).

Return an integer array of length n where the i-th value is 1 if child i would have the most candies after receiving the bag, and 0 otherwise.

Constraints:
- 2 <= n <= 100
- 1 <= candies[i] <= 100
- 1 <= extraCandies <= 50""",
    fn="kidsWithCandies",
    params=[("candies", "int[]"), ("extraCandies", "int")],
    returns="int[]",
    examples=[([3, 7, 1, 5], 2), ([6, 6, 6], 1), ([10, 1, 4], 3)],
    example_notes=["The current maximum is 7. Child 0 reaches 5 < 7, child 1 reaches 9, child 2 reaches 3, child 3 reaches exactly 7 (a tie counts)."],
    cases=[([1, 100], 50), ([100, 1], 1), ([1, 1], 1), ([50, 99, 100, 49], 1), ([100] * 100, 50)],
    gen=_rand_kids,
    hints=[
        "The other children do not receive anything, so only the current maximum matters.",
        "Compute the maximum once, then compare candies[i] + extraCandies against it.",
    ],
    approach={
        "title": "Compare Against the Maximum",
        "pattern": "Single pass for an aggregate, then a second pass to classify.",
        "intuition": "Child i has the most after the gift exactly when candies[i] + extraCandies is at least the largest current count.",
        "algorithm": "Find best = max(candies). For each i, output 1 if candies[i] + extraCandies >= best, else 0.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All children equal (everyone qualifies); the child who already has the maximum always qualifies.",
    pitfalls="Using a strict > comparison, which wrongly rejects ties; recomputing the maximum inside the loop (O(n^2)).",
    solutions={
        "python": '''
def kidsWithCandies(candies: List[int], extraCandies: int) -> List[int]:
    best = max(candies)
    return [1 if c + extraCandies >= best else 0 for c in candies]
''',
        "javascript": '''
function kidsWithCandies(candies, extraCandies) {
    const best = Math.max(...candies);
    return candies.map(c => (c + extraCandies >= best ? 1 : 0));
}
''',
        "java": '''
class Solution {
    public int[] kidsWithCandies(int[] candies, int extraCandies) {
        int best = 0;
        for (int c : candies) best = Math.max(best, c);
        int[] out = new int[candies.length];
        for (int i = 0; i < candies.length; i++) out[i] = candies[i] + extraCandies >= best ? 1 : 0;
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> kidsWithCandies(vector<int>& candies, int extraCandies) {
        int best = *max_element(candies.begin(), candies.end());
        vector<int> out;
        out.reserve(candies.size());
        for (int c : candies) out.push_back(c + extraCandies >= best ? 1 : 0);
        return out;
    }
};
''',
        "c": '''
int* kidsWithCandies(int* candies, int candiesSize, int extraCandies, int* returnSize) {
    int best = 0;
    for (int i = 0; i < candiesSize; i++) if (candies[i] > best) best = candies[i];
    int* out = malloc(sizeof(int) * candiesSize);
    for (int i = 0; i < candiesSize; i++) out[i] = candies[i] + extraCandies >= best ? 1 : 0;
    *returnSize = candiesSize;
    return out;
}
''',
        "go": '''
func kidsWithCandies(candies []int, extraCandies int) []int {
    best := 0
    for _, c := range candies {
        if c > best {
            best = c
        }
    }
    out := make([]int, len(candies))
    for i, c := range candies {
        if c+extraCandies >= best {
            out[i] = 1
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] kidsWithCandies(int[] candies, int extraCandies) {
        int best = candies.Max();
        return candies.Select(c => c + extraCandies >= best ? 1 : 0).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Good Pairs
# ---------------------------------------------------------------------------------------------

def _rand_good_pairs(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(300, 1000)])
    lim = rng.choice([3, 10, 100])
    return ([rng.randint(1, lim) for _ in range(n)],)


P(
    "Number of Good Pairs",
    difficulty="easy",
    tags=["Array", "Hash Table", "Math", "Counting"],
    companies=["Amazon", "Microsoft"],
    description="""Given an integer array nums, count the index pairs (i, j) with i < j and nums[i] == nums[j]. Return that count.

Constraints:
- 1 <= nums.length <= 1000
- 1 <= nums[i] <= 100""",
    fn="numIdenticalPairs",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 5, 2, 2, 5],), ([4, 4, 4, 4],), ([1, 2, 3],)],
    example_notes=["The value 2 sits at indices 0, 2, 3 (3 pairs) and the value 5 at indices 1, 4 (1 pair), so the answer is 4."],
    cases=[([7],), ([1, 1],), ([100] * 1000,), ([1, 2] * 500,), (list(range(1, 101)),)],
    gen=_rand_good_pairs,
    hints=[
        "Checking every pair works but is quadratic. Each pair only needs equal values, not specific positions.",
        "Walk left to right and remember how many times each value has appeared so far; the current element pairs with all of those.",
    ],
    approach={
        "title": "Running Frequency Count",
        "pattern": "Counting with a hash map / frequency array.",
        "intuition": "When you reach an element whose value has already appeared k times, it forms exactly k new pairs with the earlier copies.",
        "algorithm": "Keep count[v] = occurrences seen so far. For each x: add count[x] to the answer, then increment count[x]. Return the answer.",
        "complexity": "Time O(n), space O(V) for the counts (V = value range).",
        "time": "O(n)",
        "space": "O(V)",
    },
    edge_cases="A single element (0 pairs); all values equal (n * (n - 1) / 2 pairs); all values distinct.",
    pitfalls="Counting each pair twice (once as (i, j) and again as (j, i)); counting an element paired with itself.",
    solutions={
        "python": '''
def numIdenticalPairs(nums: List[int]) -> int:
    seen = {}
    total = 0
    for x in nums:
        total += seen.get(x, 0)
        seen[x] = seen.get(x, 0) + 1
    return total
''',
        "javascript": '''
function numIdenticalPairs(nums) {
    const count = new Array(101).fill(0);
    let total = 0;
    for (const x of nums) total += count[x]++;
    return total;
}
''',
        "java": '''
class Solution {
    public int numIdenticalPairs(int[] nums) {
        int[] count = new int[101];
        int total = 0;
        for (int x : nums) total += count[x]++;
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numIdenticalPairs(vector<int>& nums) {
        int count[101] = {0};
        int total = 0;
        for (int x : nums) total += count[x]++;
        return total;
    }
};
''',
        "c": '''
int numIdenticalPairs(int* nums, int numsSize) {
    int count[101] = {0};
    int total = 0;
    for (int i = 0; i < numsSize; i++) total += count[nums[i]]++;
    return total;
}
''',
        "go": '''
func numIdenticalPairs(nums []int) int {
    var count [101]int
    total := 0
    for _, x := range nums {
        total += count[x]
        count[x]++
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numIdenticalPairs(int[] nums) {
        int[] count = new int[101];
        int total = 0;
        foreach (int x in nums) total += count[x]++;
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# How Many Numbers Are Smaller Than the Current Number
# ---------------------------------------------------------------------------------------------

def _rand_smaller(rng):
    n = rng.choice([rng.randint(2, 10), rng.randint(2, 100), rng.randint(300, 500)])
    lim = rng.choice([5, 20, 100])
    return ([rng.randint(0, lim) for _ in range(n)],)


P(
    "How Many Numbers Are Smaller Than the Current Number",
    difficulty="easy",
    tags=["Array", "Hash Table", "Sorting", "Counting Sort"],
    companies=["Amazon", "Apple", "Bloomberg"],
    description="""You are given an integer array nums. For each position i, count how many elements of nums are strictly less than nums[i] (looking at the whole array, not only earlier positions).

Return an array out where out[i] is that count for position i.

Constraints:
- 2 <= nums.length <= 500
- 0 <= nums[i] <= 100""",
    fn="smallerNumbersThanCurrent",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([6, 2, 9, 2, 4],), ([3, 3, 3],), ([10, 0, 5],)],
    example_notes=["For 6 the smaller values are 2, 2 and 4, giving 3; nothing is below 2, so both 2s get 0."],
    cases=[([0, 0],), ([0, 100],), ([100, 0],), (list(range(100, -1, -1)),), ([5, 5, 4, 4, 3, 3],)],
    gen=_rand_smaller,
    hints=[
        "A double loop works for small inputs. The values are small, though: only 0..100.",
        "Count how often each value occurs, then take prefix sums: the number of elements below v is the sum of counts for 0..v-1.",
    ],
    approach={
        "title": "Counting Sort Prefix Sums",
        "pattern": "Counting over a small value range with prefix sums.",
        "intuition": "How many elements are smaller than v depends only on v, and with values in 0..100 a frequency table plus a running total answers every query in O(1).",
        "algorithm": "Build cnt[v] for v in 0..100. Turn it into less[v] = cnt[0] + ... + cnt[v-1]. Output less[nums[i]] for each i.",
        "complexity": "Time O(n + V), space O(V) besides the output, with V = 101.",
        "time": "O(n + V)",
        "space": "O(V)",
    },
    edge_cases="All values equal (all zeros in the output); values 0 and 100 at the ends of the range.",
    pitfalls="Counting elements less than or equal (including the element itself); only looking at earlier positions.",
    solutions={
        "python": '''
def smallerNumbersThanCurrent(nums: List[int]) -> List[int]:
    cnt = [0] * 102
    for x in nums:
        cnt[x + 1] += 1
    for v in range(1, 102):
        cnt[v] += cnt[v - 1]
    # cnt[v] now holds how many elements are < v
    return [cnt[x] for x in nums]
''',
        "javascript": '''
function smallerNumbersThanCurrent(nums) {
    const cnt = new Array(102).fill(0);
    for (const x of nums) cnt[x + 1]++;
    for (let v = 1; v < 102; v++) cnt[v] += cnt[v - 1];
    return nums.map(x => cnt[x]);
}
''',
        "java": '''
class Solution {
    public int[] smallerNumbersThanCurrent(int[] nums) {
        int[] cnt = new int[102];
        for (int x : nums) cnt[x + 1]++;
        for (int v = 1; v < 102; v++) cnt[v] += cnt[v - 1];
        int[] out = new int[nums.length];
        for (int i = 0; i < nums.length; i++) out[i] = cnt[nums[i]];
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> smallerNumbersThanCurrent(vector<int>& nums) {
        vector<int> cnt(102, 0);
        for (int x : nums) cnt[x + 1]++;
        for (int v = 1; v < 102; v++) cnt[v] += cnt[v - 1];
        vector<int> out;
        out.reserve(nums.size());
        for (int x : nums) out.push_back(cnt[x]);
        return out;
    }
};
''',
        "c": '''
int* smallerNumbersThanCurrent(int* nums, int numsSize, int* returnSize) {
    int cnt[102] = {0};
    for (int i = 0; i < numsSize; i++) cnt[nums[i] + 1]++;
    for (int v = 1; v < 102; v++) cnt[v] += cnt[v - 1];
    int* out = malloc(sizeof(int) * numsSize);
    for (int i = 0; i < numsSize; i++) out[i] = cnt[nums[i]];
    *returnSize = numsSize;
    return out;
}
''',
        "go": '''
func smallerNumbersThanCurrent(nums []int) []int {
    var cnt [102]int
    for _, x := range nums {
        cnt[x+1]++
    }
    for v := 1; v < 102; v++ {
        cnt[v] += cnt[v-1]
    }
    out := make([]int, len(nums))
    for i, x := range nums {
        out[i] = cnt[x]
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] smallerNumbersThanCurrent(int[] nums) {
        int[] cnt = new int[102];
        foreach (int x in nums) cnt[x + 1]++;
        for (int v = 1; v < 102; v++) cnt[v] += cnt[v - 1];
        return nums.Select(x => cnt[x]).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Create Target Array in the Given Order
# ---------------------------------------------------------------------------------------------

def _rand_target(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(200, 500)])
    nums = [rng.randint(0, 100) for _ in range(n)]
    mode = rng.random()
    index = []
    for i in range(n):
        if mode < 0.15:
            index.append(0)
        elif mode < 0.3:
            index.append(i)
        else:
            index.append(rng.randint(0, i))
    return (nums, index)


P(
    "Create Target Array in the Given Order",
    difficulty="easy",
    tags=["Array", "Simulation"],
    companies=["Amazon", "Google"],
    description="""You are given two integer arrays nums and index of the same length n. Start with an empty list called target and process i = 0, 1, ..., n - 1 in order: insert nums[i] into target at position index[i], shifting the elements already at that position and after it one step to the right.

Return target after all n insertions. Every insertion position is valid: index[i] is never larger than the current length of target.

Constraints:
- 1 <= n <= 500
- 0 <= nums[i] <= 100
- 0 <= index[i] <= i""",
    fn="createTargetArray",
    params=[("nums", "int[]"), ("index", "int[]")],
    returns="int[]",
    examples=[([5, 6, 7, 8], [0, 0, 1, 3]), ([1, 2, 3], [0, 1, 2])],
    example_notes=["target goes [5] -> [6, 5] -> [6, 7, 5] -> [6, 7, 5, 8]."],
    cases=[([9], [0]), ([1, 2, 3, 4], [0, 0, 0, 0]), ([0, 0, 0], [0, 1, 1]), ([4, 2, 4, 3, 2], [0, 0, 1, 3, 1])],
    gen=_rand_target,
    hints=[
        "Simulate exactly what the statement says with a growable list and an insert-at-position operation.",
        "With n up to 500, shifting elements on each insertion (O(n^2) in total) is perfectly fast.",
    ],
    approach={
        "title": "Direct Simulation",
        "pattern": "Simulation with list insertion.",
        "intuition": "The rules fully determine the result, and the input is small enough that shifting on every insertion is cheap.",
        "algorithm": "Keep target and its length len. For each i, move target[len-1..index[i]] one slot right, write nums[i] at index[i] and increase len. Return target.",
        "complexity": "Time O(n^2) in the worst case, space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="Every index 0 (the result is nums reversed); index[i] == i every time (the result equals nums).",
    pitfalls="Overwriting target[index[i]] instead of shifting; shifting left to right, which copies one value over the rest.",
    solutions={
        "python": '''
def createTargetArray(nums: List[int], index: List[int]) -> List[int]:
    target = []
    for x, pos in zip(nums, index):
        target.insert(pos, x)
    return target
''',
        "javascript": '''
function createTargetArray(nums, index) {
    const target = [];
    for (let i = 0; i < nums.length; i++) target.splice(index[i], 0, nums[i]);
    return target;
}
''',
        "java": '''
class Solution {
    public int[] createTargetArray(int[] nums, int[] index) {
        int n = nums.length;
        int[] target = new int[n];
        for (int i = 0; i < n; i++) {
            // shift target[index[i]..i-1] one step right
            for (int j = i; j > index[i]; j--) target[j] = target[j - 1];
            target[index[i]] = nums[i];
        }
        return target;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> createTargetArray(vector<int>& nums, vector<int>& index) {
        vector<int> target;
        target.reserve(nums.size());
        for (size_t i = 0; i < nums.size(); i++) target.insert(target.begin() + index[i], nums[i]);
        return target;
    }
};
''',
        "c": '''
int* createTargetArray(int* nums, int numsSize, int* index, int indexSize, int* returnSize) {
    int* target = malloc(sizeof(int) * numsSize);
    for (int i = 0; i < numsSize; i++) {
        for (int j = i; j > index[i]; j--) target[j] = target[j - 1];
        target[index[i]] = nums[i];
    }
    *returnSize = numsSize;
    return target;
}
''',
        "go": '''
func createTargetArray(nums []int, index []int) []int {
    target := make([]int, 0, len(nums))
    for i, x := range nums {
        pos := index[i]
        target = append(target, 0)
        copy(target[pos+1:], target[pos:])
        target[pos] = x
    }
    return target
}
''',
        "csharp": '''
public class Solution {
    public int[] createTargetArray(int[] nums, int[] index) {
        var target = new List<int>(nums.Length);
        for (int i = 0; i < nums.Length; i++) target.Insert(index[i], nums[i]);
        return target.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Decompress Run-Length Encoded List
# ---------------------------------------------------------------------------------------------

def _rand_rle(rng):
    pairs = rng.choice([rng.randint(1, 5), rng.randint(1, 50)])
    flim = rng.choice([3, 100])
    out = []
    for _ in range(pairs):
        out.append(rng.randint(1, flim))
        out.append(rng.randint(1, 100))
    return (out,)


P(
    "Decompress Run-Length Encoded List",
    difficulty="easy",
    tags=["Array"],
    companies=["Apple", "Amazon"],
    description="""A list was compressed by writing it as consecutive pairs [count, value]: each pair stands for count copies of value. The compressed form is given as a flat integer array nums of even length, where nums[2k] is the count and nums[2k + 1] the value of the k-th pair.

Expand every pair in order and return the concatenation of the expanded runs.

Constraints:
- 2 <= nums.length <= 100
- nums.length is even.
- 1 <= nums[2k] <= 100 (counts)
- 1 <= nums[2k + 1] <= 100 (values)""",
    fn="decompressRLElist",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([2, 7, 3, 1],), ([1, 4, 1, 4, 2, 9],)],
    example_notes=["The pair [2, 7] becomes 7 7 and [3, 1] becomes 1 1 1, so the result is [7, 7, 1, 1, 1]."],
    cases=[([1, 1],), ([100, 100],), ([1, 5, 1, 6, 1, 7],), ([100, 1] * 50,), ([3, 3, 3, 3],)],
    gen=_rand_rle,
    hints=[
        "Step through nums two elements at a time.",
        "If your language needs a fixed-size output, sum all the counts first to know the final length.",
    ],
    approach={
        "title": "Pairwise Expansion",
        "pattern": "Array construction from a run-length encoding.",
        "intuition": "Each pair contributes an independent run, and runs are simply laid end to end.",
        "algorithm": "Compute total = sum of counts. Allocate out of that length. For each pair (c, v), write v c times at the next free positions. Return out.",
        "complexity": "Time O(L) where L is the output length, space O(L).",
        "time": "O(L)",
        "space": "O(L)",
    },
    edge_cases="A single pair; adjacent pairs with the same value (they are not merged in the input, but the output looks the same).",
    pitfalls="Swapping count and value; stepping by 1 instead of 2.",
    solutions={
        "python": '''
def decompressRLElist(nums: List[int]) -> List[int]:
    out = []
    for k in range(0, len(nums), 2):
        out.extend([nums[k + 1]] * nums[k])
    return out
''',
        "javascript": '''
function decompressRLElist(nums) {
    const out = [];
    for (let k = 0; k < nums.length; k += 2) {
        for (let c = 0; c < nums[k]; c++) out.push(nums[k + 1]);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] decompressRLElist(int[] nums) {
        int total = 0;
        for (int k = 0; k < nums.length; k += 2) total += nums[k];
        int[] out = new int[total];
        int p = 0;
        for (int k = 0; k < nums.length; k += 2) {
            for (int c = 0; c < nums[k]; c++) out[p++] = nums[k + 1];
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> decompressRLElist(vector<int>& nums) {
        vector<int> out;
        for (size_t k = 0; k + 1 < nums.size(); k += 2) out.insert(out.end(), nums[k], nums[k + 1]);
        return out;
    }
};
''',
        "c": '''
int* decompressRLElist(int* nums, int numsSize, int* returnSize) {
    int total = 0;
    for (int k = 0; k < numsSize; k += 2) total += nums[k];
    int* out = malloc(sizeof(int) * total);
    int p = 0;
    for (int k = 0; k < numsSize; k += 2) {
        for (int c = 0; c < nums[k]; c++) out[p++] = nums[k + 1];
    }
    *returnSize = total;
    return out;
}
''',
        "go": '''
func decompressRLElist(nums []int) []int {
    out := []int{}
    for k := 0; k+1 < len(nums); k += 2 {
        for c := 0; c < nums[k]; c++ {
            out = append(out, nums[k+1])
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] decompressRLElist(int[] nums) {
        var out_ = new List<int>();
        for (int k = 0; k + 1 < nums.Length; k += 2) {
            for (int c = 0; c < nums[k]; c++) out_.Add(nums[k + 1]);
        }
        return out_.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Richest Customer Wealth
# ---------------------------------------------------------------------------------------------

def _rand_wealth(rng):
    m = rng.choice([rng.randint(1, 5), rng.randint(1, 50)])
    n = rng.choice([rng.randint(1, 5), rng.randint(1, 50)])
    lim = rng.choice([10, 100])
    return ([[rng.randint(1, lim) for _ in range(n)] for _ in range(m)],)


P(
    "Richest Customer Wealth",
    difficulty="easy",
    tags=["Array", "Matrix"],
    companies=["Amazon", "Adobe"],
    description="""A bank stores balances in an m x n integer grid accounts: accounts[i][j] is the money customer i keeps in bank j. A customer's wealth is the sum of all of their balances (their whole row).

Return the largest wealth among all customers.

Constraints:
- 1 <= m, n <= 50
- 1 <= accounts[i][j] <= 100""",
    fn="maximumWealth",
    params=[("accounts", "int[][]")],
    returns="int",
    examples=[([[3, 4, 1], [2, 2, 2], [8, 1, 1]],), ([[5], [9], [2]],)],
    example_notes=["The row sums are 8, 6 and 10, so the richest customer has 10."],
    cases=[([[1]],), ([[100] * 50] * 50,), ([[1, 1, 1, 1]],), ([[7], [7]],), ([[1, 100], [100, 1], [50, 50]],)],
    gen=_rand_wealth,
    hints=[
        "Each customer's wealth is independent of the others: just a row sum.",
        "Keep the best row sum seen so far while scanning the rows.",
    ],
    approach={
        "title": "Row Sums",
        "pattern": "Matrix traversal with a running maximum.",
        "intuition": "The answer is the maximum over rows of the row sum, which needs a single pass over the grid.",
        "algorithm": "best = 0. For each row, compute its sum s and set best = max(best, s). Return best.",
        "complexity": "Time O(m * n), space O(1).",
        "time": "O(m * n)",
        "space": "O(1)",
    },
    edge_cases="A single customer; a single bank (one column); several customers tied for the maximum.",
    pitfalls="Summing columns (per bank) instead of rows (per customer).",
    solutions={
        "python": '''
def maximumWealth(accounts: List[List[int]]) -> int:
    return max(sum(row) for row in accounts)
''',
        "javascript": '''
function maximumWealth(accounts) {
    let best = 0;
    for (const row of accounts) best = Math.max(best, row.reduce((a, b) => a + b, 0));
    return best;
}
''',
        "java": '''
class Solution {
    public int maximumWealth(int[][] accounts) {
        int best = 0;
        for (int[] row : accounts) {
            int s = 0;
            for (int v : row) s += v;
            best = Math.max(best, s);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumWealth(vector<vector<int>>& accounts) {
        int best = 0;
        for (auto& row : accounts) best = max(best, accumulate(row.begin(), row.end(), 0));
        return best;
    }
};
''',
        "c": '''
int maximumWealth(int** accounts, int accountsSize, int* accountsColSize) {
    int best = 0;
    for (int i = 0; i < accountsSize; i++) {
        int s = 0;
        for (int j = 0; j < accountsColSize[i]; j++) s += accounts[i][j];
        if (s > best) best = s;
    }
    return best;
}
''',
        "go": '''
func maximumWealth(accounts [][]int) int {
    best := 0
    for _, row := range accounts {
        s := 0
        for _, v := range row {
            s += v
        }
        if s > best {
            best = s
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maximumWealth(int[][] accounts) {
        return accounts.Max(row => row.Sum());
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Numbers with Even Number of Digits
# ---------------------------------------------------------------------------------------------

def _rand_even_digits(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(300, 500)])
    return ([rng.randint(1, 10 ** rng.randint(1, 9)) for _ in range(n)],)


P(
    "Find Numbers with Even Number of Digits",
    difficulty="easy",
    tags=["Array", "Math"],
    companies=["Amazon", "Microsoft"],
    description="""Given an array nums of positive integers, return how many of them are written with an even number of decimal digits (no leading zeros).

Constraints:
- 1 <= nums.length <= 500
- 1 <= nums[i] <= 10^9""",
    fn="findNumbers",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([34, 7, 1200, 905, 88],), ([5, 123, 4],)],
    example_notes=["34 (2 digits), 1200 (4 digits) and 88 (2 digits) qualify; 7 and 905 do not."],
    cases=[([1],), ([10],), ([9, 99, 999, 9999, 99999],), ([1000000000],), ([999999999, 100000000],), ([10, 100, 1000, 10000, 100000, 1000000],)],
    gen=_rand_even_digits,
    hints=[
        "Repeatedly dividing by 10 until the number becomes 0 counts its digits.",
        "With values up to 10^9 you could also compare against the boundaries 10, 100, 1000, ... directly.",
    ],
    approach={
        "title": "Digit Counting",
        "pattern": "Simple math per element.",
        "intuition": "A number with d digits needs exactly d divisions by 10 to reach 0, so the parity of that count is what matters.",
        "algorithm": "For each x, count digits d by dividing by 10 until x becomes 0. Increase the answer when d is even. Return the answer.",
        "complexity": "Time O(n * D) with D <= 10 digits, space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Powers of ten (10 has 2 digits, 100 has 3); the maximum 10^9 which has 10 digits.",
    pitfalls="Off-by-one at powers of ten when using logarithms; floating-point log10 errors.",
    solutions={
        "python": '''
def findNumbers(nums: List[int]) -> int:
    return sum(1 for x in nums if len(str(x)) % 2 == 0)
''',
        "javascript": '''
function findNumbers(nums) {
    let count = 0;
    for (const x of nums) if (String(x).length % 2 === 0) count++;
    return count;
}
''',
        "java": '''
class Solution {
    public int findNumbers(int[] nums) {
        int count = 0;
        for (int x : nums) {
            int d = 0;
            for (int v = x; v > 0; v /= 10) d++;
            if (d % 2 == 0) count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findNumbers(vector<int>& nums) {
        int count = 0;
        for (int x : nums) {
            int d = 0;
            for (int v = x; v > 0; v /= 10) d++;
            if (d % 2 == 0) count++;
        }
        return count;
    }
};
''',
        "c": '''
int findNumbers(int* nums, int numsSize) {
    int count = 0;
    for (int i = 0; i < numsSize; i++) {
        int d = 0;
        for (int v = nums[i]; v > 0; v /= 10) d++;
        if (d % 2 == 0) count++;
    }
    return count;
}
''',
        "go": '''
func findNumbers(nums []int) int {
    count := 0
    for _, x := range nums {
        d := 0
        for v := x; v > 0; v /= 10 {
            d++
        }
        if d%2 == 0 {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int findNumbers(int[] nums) {
        int count = 0;
        foreach (int x in nums) {
            int d = 0;
            for (int v = x; v > 0; v /= 10) d++;
            if (d % 2 == 0) count++;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Replace Elements with Greatest Element on Right Side
# ---------------------------------------------------------------------------------------------

def _rand_replace(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(1000, 5000)])
    lim = rng.choice([10, 100000])
    return ([rng.randint(1, lim) for _ in range(n)],)


P(
    "Replace Elements with Greatest Element on Right Side",
    difficulty="easy",
    tags=["Array"],
    companies=["Amazon", "Bloomberg"],
    description="""Given an integer array arr, build a new array of the same length where each position i holds the largest value among the elements strictly to the right of i in arr. The last position has nothing to its right, so it holds -1.

Return the new array.

Constraints:
- 1 <= arr.length <= 5000
- 1 <= arr[i] <= 10^5""",
    fn="replaceElements",
    params=[("arr", "int[]")],
    returns="int[]",
    examples=[([12, 3, 8, 5, 1],), ([42],), ([2, 2, 9],)],
    example_notes=["Right of 12 the maximum is 8; right of 3 it is 8; right of 8 it is 5; right of 5 it is 1; the last element becomes -1."],
    cases=[([1],), ([1, 2],), ([2, 1],), ([5, 5, 5, 5],), (list(range(1, 51)),), (list(range(50, 0, -1)),)],
    gen=_rand_replace,
    hints=[
        "Scanning to the right from every position is quadratic. Which direction lets you reuse earlier work?",
        "Walk from the end to the start, keeping the maximum of everything you have already passed.",
    ],
    approach={
        "title": "Right-to-Left Running Maximum",
        "pattern": "Suffix maximum computed in one reverse pass.",
        "intuition": "The maximum to the right of i is the maximum of arr[i + 1] and the maximum to the right of i + 1, so a single backward pass suffices.",
        "algorithm": "best = -1. For i from n - 1 down to 0: out[i] = best, then best = max(best, arr[i]). Return out.",
        "complexity": "Time O(n), space O(n) for the output (O(1) if done in place).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element (answer [-1]); strictly decreasing input; all values equal.",
    pitfalls="Updating best before writing out[i], which includes arr[i] itself in its own maximum.",
    solutions={
        "python": '''
def replaceElements(arr: List[int]) -> List[int]:
    out = [0] * len(arr)
    best = -1
    for i in range(len(arr) - 1, -1, -1):
        out[i] = best
        best = max(best, arr[i])
    return out
''',
        "javascript": '''
function replaceElements(arr) {
    const out = new Array(arr.length);
    let best = -1;
    for (let i = arr.length - 1; i >= 0; i--) {
        out[i] = best;
        best = Math.max(best, arr[i]);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] replaceElements(int[] arr) {
        int[] out = new int[arr.length];
        int best = -1;
        for (int i = arr.length - 1; i >= 0; i--) {
            out[i] = best;
            best = Math.max(best, arr[i]);
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> replaceElements(vector<int>& arr) {
        vector<int> out(arr.size());
        int best = -1;
        for (int i = (int) arr.size() - 1; i >= 0; i--) {
            out[i] = best;
            best = max(best, arr[i]);
        }
        return out;
    }
};
''',
        "c": '''
int* replaceElements(int* arr, int arrSize, int* returnSize) {
    int* out = malloc(sizeof(int) * arrSize);
    int best = -1;
    for (int i = arrSize - 1; i >= 0; i--) {
        out[i] = best;
        if (arr[i] > best) best = arr[i];
    }
    *returnSize = arrSize;
    return out;
}
''',
        "go": '''
func replaceElements(arr []int) []int {
    out := make([]int, len(arr))
    best := -1
    for i := len(arr) - 1; i >= 0; i-- {
        out[i] = best
        if arr[i] > best {
            best = arr[i]
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] replaceElements(int[] arr) {
        int[] res = new int[arr.Length];
        int best = -1;
        for (int i = arr.Length - 1; i >= 0; i--) {
            res[i] = best;
            best = Math.Max(best, arr[i]);
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sort Array By Parity
# ---------------------------------------------------------------------------------------------

def _rand_parity(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(1000, 5000)])
    lim = rng.choice([10, 5000])
    return ([rng.randint(0, lim) for _ in range(n)],)


P(
    "Sort Array By Parity",
    difficulty="easy",
    tags=["Array", "Two Pointers", "Sorting"],
    companies=["Amazon", "Microsoft", "Google"],
    description="""Given an integer array nums, rearrange it so that every even value comes before every odd value. To make the answer unique, keep the original relative order inside each group: the even values appear in the same order as in nums, followed by the odd values in the same order as in nums.

Return the rearranged array as a new array.

Constraints:
- 1 <= nums.length <= 5000
- 0 <= nums[i] <= 5000""",
    fn="sortArrayByParity",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([7, 2, 5, 8, 4],), ([3],), ([6, 1, 0],)],
    example_notes=["The evens in order are 2, 8, 4 and the odds in order are 7, 5, giving [2, 8, 4, 7, 5]."],
    cases=[([0],), ([1, 3, 5],), ([2, 4, 6],), ([1, 2],), ([2, 1],), ([5000, 4999, 0, 1],)],
    gen=_rand_parity,
    hints=[
        "Because the order inside each group must be preserved, the in-place swapping trick changes the order. A stable partition is needed.",
        "Make two passes: first copy every even value, then every odd value.",
    ],
    approach={
        "title": "Stable Two-Pass Partition",
        "pattern": "Stable partition by a predicate.",
        "intuition": "Writing all evens in their original order and then all odds in their original order produces exactly the required arrangement.",
        "algorithm": "Create out of length n and a write pointer p = 0. Pass 1: for each even x, out[p++] = x. Pass 2: for each odd x, out[p++] = x. Return out.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All even or all odd (output equals input); a single element; zero counts as even.",
    pitfalls="Using the classic two-pointer swap, which is not stable and gives a different order than required.",
    solutions={
        "python": '''
def sortArrayByParity(nums: List[int]) -> List[int]:
    return [x for x in nums if x % 2 == 0] + [x for x in nums if x % 2 == 1]
''',
        "javascript": '''
function sortArrayByParity(nums) {
    return nums.filter(x => x % 2 === 0).concat(nums.filter(x => x % 2 === 1));
}
''',
        "java": '''
class Solution {
    public int[] sortArrayByParity(int[] nums) {
        int[] out = new int[nums.length];
        int p = 0;
        for (int x : nums) if (x % 2 == 0) out[p++] = x;
        for (int x : nums) if (x % 2 == 1) out[p++] = x;
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> sortArrayByParity(vector<int>& nums) {
        vector<int> out;
        out.reserve(nums.size());
        for (int x : nums) if (x % 2 == 0) out.push_back(x);
        for (int x : nums) if (x % 2 == 1) out.push_back(x);
        return out;
    }
};
''',
        "c": '''
int* sortArrayByParity(int* nums, int numsSize, int* returnSize) {
    int* out = malloc(sizeof(int) * numsSize);
    int p = 0;
    for (int i = 0; i < numsSize; i++) if (nums[i] % 2 == 0) out[p++] = nums[i];
    for (int i = 0; i < numsSize; i++) if (nums[i] % 2 == 1) out[p++] = nums[i];
    *returnSize = numsSize;
    return out;
}
''',
        "go": '''
func sortArrayByParity(nums []int) []int {
    out := make([]int, 0, len(nums))
    for _, x := range nums {
        if x%2 == 0 {
            out = append(out, x)
        }
    }
    for _, x := range nums {
        if x%2 == 1 {
            out = append(out, x)
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] sortArrayByParity(int[] nums) {
        return nums.Where(x => x % 2 == 0).Concat(nums.Where(x => x % 2 == 1)).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sort Array By Parity II
# ---------------------------------------------------------------------------------------------

def _rand_parity2(rng):
    half = rng.choice([rng.randint(1, 5), rng.randint(1, 50), rng.randint(500, 2000)])
    lim = rng.choice([20, 1000])
    evens = [2 * rng.randint(0, lim // 2) for _ in range(half)]
    odds = [2 * rng.randint(0, (lim - 1) // 2) + 1 for _ in range(half)]
    nums = evens + odds
    rng.shuffle(nums)
    return (nums,)


P(
    "Sort Array By Parity II",
    difficulty="easy",
    tags=["Array", "Two Pointers", "Sorting"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an integer array nums of even length in which exactly half of the values are even and the other half are odd.

Rearrange the values so that every even index holds an even value and every odd index holds an odd value. To make the answer unique, keep the original relative order inside each group: the even values fill indices 0, 2, 4, ... in the order they appear in nums, and the odd values fill indices 1, 3, 5, ... in the order they appear in nums.

Return the rearranged array as a new array.

Constraints:
- 2 <= nums.length <= 4000
- nums.length is even.
- Exactly half of the values in nums are even.
- 0 <= nums[i] <= 1000""",
    fn="sortArrayByParityII",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([3, 8, 5, 2],), ([1, 0],), ([4, 6, 7, 9, 10, 1],)],
    example_notes=["The evens 8, 2 go to indices 0 and 2; the odds 3, 5 go to indices 1 and 3, giving [8, 3, 2, 5]."],
    cases=[([0, 1],), ([2, 4, 1, 3],), ([1, 3, 5, 0, 2, 4],), ([1000, 999] * 10,), ([7, 7, 8, 8],)],
    gen=_rand_parity2,
    hints=[
        "The required order inside each group rules out swapping in place. Think of two write positions instead.",
        "Keep one pointer for the next free even index and one for the next free odd index, and move each by 2.",
    ],
    approach={
        "title": "Two Write Pointers",
        "pattern": "Stable placement with separate even/odd write cursors.",
        "intuition": "Scanning nums once, each even value goes to the next unused even index and each odd value to the next unused odd index, which keeps both groups in their original order.",
        "algorithm": "Create out of length n, set e = 0 and o = 1. For each x in nums: if x is even, out[e] = x and e += 2; otherwise out[o] = x and o += 2. Return out.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Length 2; input already alternating (output equals input); all evens first then all odds.",
    pitfalls="Swapping mismatched pairs in place, which is valid for the classic problem but breaks the required order here.",
    solutions={
        "python": '''
def sortArrayByParityII(nums: List[int]) -> List[int]:
    out = [0] * len(nums)
    e, o = 0, 1
    for x in nums:
        if x % 2 == 0:
            out[e] = x
            e += 2
        else:
            out[o] = x
            o += 2
    return out
''',
        "javascript": '''
function sortArrayByParityII(nums) {
    const out = new Array(nums.length);
    let e = 0, o = 1;
    for (const x of nums) {
        if (x % 2 === 0) { out[e] = x; e += 2; }
        else { out[o] = x; o += 2; }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] sortArrayByParityII(int[] nums) {
        int[] out = new int[nums.length];
        int e = 0, o = 1;
        for (int x : nums) {
            if (x % 2 == 0) { out[e] = x; e += 2; }
            else { out[o] = x; o += 2; }
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> sortArrayByParityII(vector<int>& nums) {
        vector<int> out(nums.size());
        size_t e = 0, o = 1;
        for (int x : nums) {
            if (x % 2 == 0) { out[e] = x; e += 2; }
            else { out[o] = x; o += 2; }
        }
        return out;
    }
};
''',
        "c": '''
int* sortArrayByParityII(int* nums, int numsSize, int* returnSize) {
    int* out = malloc(sizeof(int) * numsSize);
    int e = 0, o = 1;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] % 2 == 0) { out[e] = nums[i]; e += 2; }
        else { out[o] = nums[i]; o += 2; }
    }
    *returnSize = numsSize;
    return out;
}
''',
        "go": '''
func sortArrayByParityII(nums []int) []int {
    out := make([]int, len(nums))
    e, o := 0, 1
    for _, x := range nums {
        if x%2 == 0 {
            out[e] = x
            e += 2
        } else {
            out[o] = x
            o += 2
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] sortArrayByParityII(int[] nums) {
        int[] res = new int[nums.Length];
        int e = 0, o = 1;
        foreach (int x in nums) {
            if (x % 2 == 0) { res[e] = x; e += 2; }
            else { res[o] = x; o += 2; }
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Height Checker
# ---------------------------------------------------------------------------------------------

def _rand_heights(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(300, 1000)])
    lim = rng.choice([5, 100])
    vals = [rng.randint(1, lim) for _ in range(n)]
    if rng.random() < 0.15:
        vals.sort()
        if n > 1:
            i, j = rng.randrange(n), rng.randrange(n)
            vals[i], vals[j] = vals[j], vals[i]
    return (vals,)


P(
    "Height Checker",
    difficulty="easy",
    tags=["Array", "Sorting", "Counting Sort"],
    companies=["Amazon", "Google"],
    description="""Students stand in a line for a photo, and heights[i] is the height of the student at position i. The photographer wants the line in non-decreasing order of height.

Compare the current line with the line sorted in non-decreasing order and return the number of positions where the two lines show different heights.

Constraints:
- 1 <= heights.length <= 1000
- 1 <= heights[i] <= 100""",
    fn="heightChecker",
    params=[("heights", "int[]")],
    returns="int",
    examples=[([2, 1, 2, 4, 3],), ([1, 2, 3],), ([5, 4, 3, 2, 1],)],
    example_notes=["Sorted, the line is [1, 2, 2, 3, 4]; positions 0, 1, 3 and 4 differ, so the answer is 4."],
    cases=[([1],), ([7, 7, 7],), ([2, 1],), ([1, 1, 2, 2, 1],), ([100] + [1] * 999,)],
    gen=_rand_heights,
    hints=[
        "Make a sorted copy and compare position by position.",
        "Heights only range from 1 to 100, so a counting sort builds the sorted line in linear time.",
    ],
    approach={
        "title": "Counting Sort and Compare",
        "pattern": "Counting sort over a small value range.",
        "intuition": "The expected line is just the sorted heights; with values in 1..100, counting each height gives that order without a comparison sort.",
        "algorithm": "Count each height. Walk positions i = 0..n-1 while moving a pointer h to the next height with a non-zero count; if heights[i] != h, add one. Decrease count[h] after each position.",
        "complexity": "Time O(n + V), space O(V) with V = 100.",
        "time": "O(n + V)",
        "space": "O(V)",
    },
    edge_cases="A single student; an already sorted line (answer 0); all heights equal.",
    pitfalls="Sorting the input in place before comparing it with itself; counting the number of swaps instead of mismatched positions.",
    solutions={
        "python": '''
def heightChecker(heights: List[int]) -> int:
    cnt = [0] * 101
    for h in heights:
        cnt[h] += 1
    diff, cur = 0, 1
    for h in heights:
        while cnt[cur] == 0:
            cur += 1
        if h != cur:
            diff += 1
        cnt[cur] -= 1
    return diff
''',
        "javascript": '''
function heightChecker(heights) {
    const cnt = new Array(101).fill(0);
    for (const h of heights) cnt[h]++;
    let diff = 0, cur = 1;
    for (const h of heights) {
        while (cnt[cur] === 0) cur++;
        if (h !== cur) diff++;
        cnt[cur]--;
    }
    return diff;
}
''',
        "java": '''
class Solution {
    public int heightChecker(int[] heights) {
        int[] cnt = new int[101];
        for (int h : heights) cnt[h]++;
        int diff = 0, cur = 1;
        for (int h : heights) {
            while (cnt[cur] == 0) cur++;
            if (h != cur) diff++;
            cnt[cur]--;
        }
        return diff;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int heightChecker(vector<int>& heights) {
        int cnt[101] = {0};
        for (int h : heights) cnt[h]++;
        int diff = 0, cur = 1;
        for (int h : heights) {
            while (cnt[cur] == 0) cur++;
            if (h != cur) diff++;
            cnt[cur]--;
        }
        return diff;
    }
};
''',
        "c": '''
int heightChecker(int* heights, int heightsSize) {
    int cnt[101] = {0};
    for (int i = 0; i < heightsSize; i++) cnt[heights[i]]++;
    int diff = 0, cur = 1;
    for (int i = 0; i < heightsSize; i++) {
        while (cnt[cur] == 0) cur++;
        if (heights[i] != cur) diff++;
        cnt[cur]--;
    }
    return diff;
}
''',
        "go": '''
func heightChecker(heights []int) int {
    var cnt [101]int
    for _, h := range heights {
        cnt[h]++
    }
    diff, cur := 0, 1
    for _, h := range heights {
        for cnt[cur] == 0 {
            cur++
        }
        if h != cur {
            diff++
        }
        cnt[cur]--
    }
    return diff
}
''',
        "csharp": '''
public class Solution {
    public int heightChecker(int[] heights) {
        int[] cnt = new int[101];
        foreach (int h in heights) cnt[h]++;
        int diff = 0, cur = 1;
        foreach (int h in heights) {
            while (cnt[cur] == 0) cur++;
            if (h != cur) diff++;
            cnt[cur]--;
        }
        return diff;
    }
}
''',
    },
)
