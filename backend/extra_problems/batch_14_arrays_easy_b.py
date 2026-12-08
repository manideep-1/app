"""Batch 14: easy array problems (part b)."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Check if Array Is Sorted and Rotated
# ---------------------------------------------------------------------------------------------

def _rand_sorted_rotated(rng):
    n = rng.randint(1, rng.choice([8, 12, 40, 300]))
    hi = rng.choice([5, 20, 100])
    base = sorted(rng.randint(1, hi) for _ in range(n))
    r = rng.randint(0, n - 1)
    vals = base[r:] + base[:r]
    if n > 1 and rng.random() < 0.45:
        if rng.random() < 0.5:
            i, j = rng.randrange(n), rng.randrange(n)
            vals[i], vals[j] = vals[j], vals[i]
        else:
            vals[rng.randrange(n)] = rng.randint(1, hi)
    return (vals,)


P(
    "Check if Array Is Sorted and Rotated",
    difficulty="easy",
    tags=["Array"],
    companies=["Amazon", "Microsoft", "Adobe"],
    description="""Take any array sorted in non-decreasing order, cut it at some position (possibly before the first element, so nothing changes) and move the front part to the back without reordering either part. Any array you can build this way is called a rotated sorted array. Repeated values are allowed.

Given an integer array nums, return true if nums is a rotated sorted array, and false otherwise.

Constraints:
- 1 <= nums.length <= 300
- 1 <= nums[i] <= 100""",
    fn="isSortedRotated",
    params=[("nums", "int[]")],
    returns="bool",
    examples=[([6, 8, 9, 2, 4],), ([3, 5, 1, 4],), ([2, 2, 7],)],
    example_notes=["Cutting [2,4,6,8,9] after its second element and moving [2,4] to the back gives [6,8,9,2,4].", "", ""],
    cases=[([1],), ([5, 5, 5, 5],), ([4, 1],), ([1, 2, 1],), ([2, 1, 2],), ([3, 1, 2, 1],),
           ([1, 1, 2, 1],), ([100, 1, 50, 100],)],
    gen=_rand_sorted_rotated,
    hints=[
        "In a sorted array, every element is at most the one after it. How many times can that fail in a rotated one?",
        "Look at each neighbouring pair, including the pair formed by the last element and the first one.",
        "Count the places where a value is larger than the next value (wrapping around). The array qualifies when that count is at most 1.",
    ],
    approach={
        "title": "Count the Descents",
        "pattern": "Single pass over circular neighbours.",
        "intuition": "Reading a rotated sorted array in a circle, the values only go down once: at the seam where the original end meets the original start. Any second drop means no rotation of a sorted array can produce it.",
        "algorithm": "For i from 0 to n - 1, compare nums[i] with nums[(i + 1) % n] and count how often the first is strictly larger. Return count <= 1.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element; all values equal; a two-element array (always true); duplicates around the seam.",
    pitfalls="Forgetting the wrap-around pair (last, first), which turns [2,1,2] into a false positive; treating equal neighbours as a descent.",
    solutions={
        "python": '''
def isSortedRotated(nums: List[int]) -> bool:
    n = len(nums)
    drops = 0
    for i in range(n):
        if nums[i] > nums[(i + 1) % n]:
            drops += 1
    return drops <= 1
''',
        "javascript": '''
function isSortedRotated(nums) {
    const n = nums.length;
    let drops = 0;
    for (let i = 0; i < n; i++) {
        if (nums[i] > nums[(i + 1) % n]) drops++;
    }
    return drops <= 1;
}
''',
        "java": '''
class Solution {
    public boolean isSortedRotated(int[] nums) {
        int n = nums.length, drops = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] > nums[(i + 1) % n]) drops++;
        }
        return drops <= 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isSortedRotated(vector<int>& nums) {
        int n = nums.size(), drops = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] > nums[(i + 1) % n]) drops++;
        }
        return drops <= 1;
    }
};
''',
        "c": '''
bool isSortedRotated(int* nums, int numsSize) {
    int drops = 0;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] > nums[(i + 1) % numsSize]) drops++;
    }
    return drops <= 1;
}
''',
        "go": '''
func isSortedRotated(nums []int) bool {
    n := len(nums)
    drops := 0
    for i := 0; i < n; i++ {
        if nums[i] > nums[(i+1)%n] {
            drops++
        }
    }
    return drops <= 1
}
''',
        "csharp": '''
public class Solution {
    public bool isSortedRotated(int[] nums) {
        int n = nums.Length, drops = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] > nums[(i + 1) % n]) drops++;
        }
        return drops <= 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sign of the Product of an Array
# ---------------------------------------------------------------------------------------------

def _rand_sign(rng):
    n = rng.randint(1, rng.choice([6, 20, 1000]))
    vals = [rng.choice([-1, 1]) * rng.randint(1, 100) for _ in range(n)]
    if rng.random() < 0.3:
        vals[rng.randrange(n)] = 0
    return (vals,)


P(
    "Sign of the Product of an Array",
    difficulty="easy",
    tags=["Array", "Math"],
    companies=["Microsoft", "Amazon"],
    description="""You are given an integer array nums. Think of P as the product of all its elements.

Return 1 if P is positive, -1 if P is negative and 0 if P equals zero. The product itself can be far too large for any integer type, so do not compute it directly.

Constraints:
- 1 <= nums.length <= 1000
- -100 <= nums[i] <= 100""",
    fn="arraySign",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([-3, 5, -2, 7],), ([4, -6, 9],), ([8, 0, -1],)],
    cases=[([0],), ([-100],), ([100],), ([-1, -1, -1, -1],), ([-1, -1, -1],), ([100] * 1000,),
           ([-100] * 999,)],
    gen=_rand_sign,
    hints=[
        "The size of the numbers never matters, only their signs.",
        "If any value is 0 the answer is 0. Otherwise, the parity of the count of negative values decides the sign.",
    ],
    approach={
        "title": "Track the Sign Only",
        "pattern": "Math: reduce a product to its sign.",
        "intuition": "Multiplying by a positive number keeps the sign, by a negative number flips it, and by zero makes it zero for good. So a running sign of +1/-1 is all we need.",
        "algorithm": "Start with sign = 1. For each value: if it is 0 return 0; if it is negative, set sign = -sign. Return sign at the end.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single zero; an odd or even number of negatives; many large values whose real product overflows.",
    pitfalls="Multiplying the actual values (overflows after a few dozen elements, even with 64-bit integers).",
    solutions={
        "python": '''
def arraySign(nums: List[int]) -> int:
    sign = 1
    for x in nums:
        if x == 0:
            return 0
        if x < 0:
            sign = -sign
    return sign
''',
        "javascript": '''
function arraySign(nums) {
    let sign = 1;
    for (const x of nums) {
        if (x === 0) return 0;
        if (x < 0) sign = -sign;
    }
    return sign;
}
''',
        "java": '''
class Solution {
    public int arraySign(int[] nums) {
        int sign = 1;
        for (int x : nums) {
            if (x == 0) return 0;
            if (x < 0) sign = -sign;
        }
        return sign;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int arraySign(vector<int>& nums) {
        int sign = 1;
        for (int x : nums) {
            if (x == 0) return 0;
            if (x < 0) sign = -sign;
        }
        return sign;
    }
};
''',
        "c": '''
int arraySign(int* nums, int numsSize) {
    int sign = 1;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] == 0) return 0;
        if (nums[i] < 0) sign = -sign;
    }
    return sign;
}
''',
        "go": '''
func arraySign(nums []int) int {
    sign := 1
    for _, x := range nums {
        if x == 0 {
            return 0
        }
        if x < 0 {
            sign = -sign
        }
    }
    return sign
}
''',
        "csharp": '''
public class Solution {
    public int arraySign(int[] nums) {
        int sign = 1;
        foreach (int x in nums) {
            if (x == 0) return 0;
            if (x < 0) sign = -sign;
        }
        return sign;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Perimeter Triangle
# ---------------------------------------------------------------------------------------------

def _rand_perimeter(rng):
    kind = rng.random()
    if kind < 0.25:
        # Fibonacci-like lengths: no three of them form a triangle
        a, b = rng.randint(1, 5), rng.randint(1, 5)
        vals = [a, b]
        target = rng.randint(3, 25)
        while len(vals) < target and vals[-1] + vals[-2] + 3 <= 10**6:
            vals.append(vals[-1] + vals[-2] + rng.randint(0, 3))
        rng.shuffle(vals)
        if len(vals) < 3:
            vals.append(10**6)
        return (vals,)
    n = rng.randint(3, rng.choice([6, 15, 1000]))
    hi = rng.choice([10, 1000, 10**6])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Largest Perimeter Triangle",
    difficulty="easy",
    tags=["Array", "Math", "Greedy", "Sorting"],
    companies=["Amazon", "Google"],
    description="""You are given an array nums of positive integers, each one the length of a stick. Choose three different sticks (different positions; their lengths may be equal) that form a triangle with positive area, meaning each length is strictly smaller than the sum of the other two.

Return the largest possible perimeter of such a triangle, or 0 if no three sticks form one.

Constraints:
- 3 <= nums.length <= 10^4
- 1 <= nums[i] <= 10^6""",
    fn="largestPerimeter",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([4, 9, 5, 6],), ([1, 3, 1],), ([10, 2, 3, 4, 20],)],
    example_notes=["Sides 9, 6 and 5 give perimeter 20; 9 < 6 + 5 holds.", "1 + 1 is not larger than 3.", ""],
    cases=[([1, 1, 1],), ([1, 2, 3],), ([10**6, 10**6, 10**6],), ([1, 1, 2, 3, 5, 8, 13],),
           ([2, 2, 3, 100, 1000],), ([5, 5, 10, 10],)],
    gen=_rand_perimeter,
    hints=[
        "Sort the lengths. For three sorted lengths a <= b <= c, only one of the three triangle inequalities can fail.",
        "Try the largest length as the longest side. Which two other sticks give it the best chance?",
        "Walk from the largest values downward and check consecutive triples; the first one with c < a + b is the answer.",
    ],
    approach={
        "title": "Sort and Scan Consecutive Triples",
        "pattern": "Greedy after sorting.",
        "intuition": "Fix the longest side c. The best partners are the two next-largest sticks: they maximise both the chance that a + b > c and the perimeter. If even they fail, c can never be the longest side, so move to the next one.",
        "algorithm": "Sort nums in descending order. For i from 0 to n - 3, if nums[i] < nums[i + 1] + nums[i + 2], return their sum. If no triple works, return 0.",
        "complexity": "Time O(n log n) for sorting, O(1) extra space besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="Exactly three sticks; degenerate triples where a + b == c (not a triangle); all lengths equal.",
    pitfalls="Using <= instead of < (a flat triangle has zero area); trying all triples in O(n^3).",
    solutions={
        "python": '''
def largestPerimeter(nums: List[int]) -> int:
    nums = sorted(nums, reverse=True)
    for i in range(len(nums) - 2):
        if nums[i] < nums[i + 1] + nums[i + 2]:
            return nums[i] + nums[i + 1] + nums[i + 2]
    return 0
''',
        "javascript": '''
function largestPerimeter(nums) {
    const a = [...nums].sort((x, y) => y - x);
    for (let i = 0; i + 2 < a.length; i++) {
        if (a[i] < a[i + 1] + a[i + 2]) return a[i] + a[i + 1] + a[i + 2];
    }
    return 0;
}
''',
        "java": '''
class Solution {
    public int largestPerimeter(int[] nums) {
        Arrays.sort(nums);
        for (int i = nums.length - 1; i >= 2; i--) {
            if (nums[i] < nums[i - 1] + nums[i - 2]) return nums[i] + nums[i - 1] + nums[i - 2];
        }
        return 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int largestPerimeter(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        for (int i = (int) nums.size() - 1; i >= 2; i--) {
            if (nums[i] < nums[i - 1] + nums[i - 2]) return nums[i] + nums[i - 1] + nums[i - 2];
        }
        return 0;
    }
};
''',
        "c": '''
static int cmpAsc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int largestPerimeter(int* nums, int numsSize) {
    qsort(nums, numsSize, sizeof(int), cmpAsc);
    for (int i = numsSize - 1; i >= 2; i--) {
        if (nums[i] < nums[i - 1] + nums[i - 2]) return nums[i] + nums[i - 1] + nums[i - 2];
    }
    return 0;
}
''',
        "go": '''
import "sort"

func largestPerimeter(nums []int) int {
    sort.Ints(nums)
    for i := len(nums) - 1; i >= 2; i-- {
        if nums[i] < nums[i-1]+nums[i-2] {
            return nums[i] + nums[i-1] + nums[i-2]
        }
    }
    return 0
}
''',
        "csharp": '''
public class Solution {
    public int largestPerimeter(int[] nums) {
        Array.Sort(nums);
        for (int i = nums.Length - 1; i >= 2; i--) {
            if (nums[i] < nums[i - 1] + nums[i - 2]) return nums[i] + nums[i - 1] + nums[i - 2];
        }
        return 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of All Odd Length Subarrays
# ---------------------------------------------------------------------------------------------

def _rand_odd_sub(rng):
    n = rng.randint(1, rng.choice([5, 15, 200]))
    hi = rng.choice([10, 1000])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Sum of All Odd Length Subarrays",
    difficulty="easy",
    tags=["Array", "Math", "Prefix Sum"],
    companies=["LinkedIn", "Amazon"],
    description="""You are given an array arr of positive integers. Look at every contiguous subarray of arr whose length is odd (1, 3, 5, ...), add up the elements of each one, and return the grand total over all of these subarrays.

Constraints:
- 1 <= arr.length <= 200
- 1 <= arr[i] <= 1000""",
    fn="sumOddLengthSubarrays",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([2, 5, 3],), ([4, 1, 6, 2],), ([9],)],
    example_notes=["Length 1: 2 + 5 + 3 = 10. Length 3: 2 + 5 + 3 = 10. Total 20.", "", ""],
    cases=[([1],), ([1000],), ([1, 1],), ([7, 7, 7, 7, 7],), ([1000] * 200,), ([3, 1, 4, 1, 5, 9, 2, 6],)],
    gen=_rand_odd_sub,
    hints=[
        "Instead of listing subarrays, ask how many odd-length subarrays contain a given position i.",
        "A subarray containing i is fixed by its start (i + 1 choices) and its end (n - i choices). About half of these pairs give an odd length.",
        "Exactly ((i + 1) * (n - i) + 1) / 2 (integer division) of them are odd. Multiply each element by that count.",
    ],
    approach={
        "title": "Contribution of Each Element",
        "pattern": "Counting contributions (combinatorics).",
        "intuition": "The total is the sum over elements of value times the number of odd-length subarrays that cover it. A subarray covering i has i + 1 possible starts and n - i possible ends; the lengths alternate in parity, so the odd ones are the larger half, rounded up.",
        "algorithm": "For each index i, let total = (i + 1) * (n - i) and odd = (total + 1) / 2 using integer division. Add arr[i] * odd to the answer.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element (only itself); length 2 (only the single-element subarrays count).",
    pitfalls="Enumerating every subarray and summing it costs O(n^3); rounding the odd count down instead of up.",
    solutions={
        "python": '''
def sumOddLengthSubarrays(arr: List[int]) -> int:
    n = len(arr)
    total = 0
    for i, x in enumerate(arr):
        covering = (i + 1) * (n - i)
        total += x * ((covering + 1) // 2)
    return total
''',
        "javascript": '''
function sumOddLengthSubarrays(arr) {
    const n = arr.length;
    let total = 0;
    for (let i = 0; i < n; i++) {
        const covering = (i + 1) * (n - i);
        total += arr[i] * Math.floor((covering + 1) / 2);
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int sumOddLengthSubarrays(int[] arr) {
        int n = arr.length, total = 0;
        for (int i = 0; i < n; i++) {
            int covering = (i + 1) * (n - i);
            total += arr[i] * ((covering + 1) / 2);
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int sumOddLengthSubarrays(vector<int>& arr) {
        int n = arr.size(), total = 0;
        for (int i = 0; i < n; i++) {
            int covering = (i + 1) * (n - i);
            total += arr[i] * ((covering + 1) / 2);
        }
        return total;
    }
};
''',
        "c": '''
int sumOddLengthSubarrays(int* arr, int arrSize) {
    int total = 0;
    for (int i = 0; i < arrSize; i++) {
        int covering = (i + 1) * (arrSize - i);
        total += arr[i] * ((covering + 1) / 2);
    }
    return total;
}
''',
        "go": '''
func sumOddLengthSubarrays(arr []int) int {
    n := len(arr)
    total := 0
    for i, x := range arr {
        covering := (i + 1) * (n - i)
        total += x * ((covering + 1) / 2)
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int sumOddLengthSubarrays(int[] arr) {
        int n = arr.Length, total = 0;
        for (int i = 0; i < n; i++) {
            int covering = (i + 1) * (n - i);
            total += arr[i] * ((covering + 1) / 2);
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Students Doing Homework at a Given Time
# ---------------------------------------------------------------------------------------------

def _rand_homework(rng):
    n = rng.randint(1, rng.choice([5, 20, 100]))
    hi = rng.choice([10, 100, 1000])
    starts, ends = [], []
    for _ in range(n):
        a, b = rng.randint(1, hi), rng.randint(1, hi)
        starts.append(min(a, b))
        ends.append(max(a, b))
    return (starts, ends, rng.randint(1, hi))


P(
    "Number of Students Doing Homework at a Given Time",
    difficulty="easy",
    tags=["Array"],
    companies=["Amazon", "Bloomberg"],
    description="""Two integer arrays startTime and endTime of equal length describe a study session for each student: student i began working at time startTime[i] and stopped at time endTime[i]. You are also given an integer queryTime.

Return how many students were working at queryTime, that is, the number of indices i with startTime[i] <= queryTime <= endTime[i] (both ends included).

Constraints:
- 1 <= startTime.length == endTime.length <= 100
- 1 <= startTime[i] <= endTime[i] <= 1000
- 1 <= queryTime <= 1000""",
    fn="countBusyStudents",
    params=[("startTime", "int[]"), ("endTime", "int[]"), ("queryTime", "int")],
    returns="int",
    examples=[([2, 4, 7], [5, 4, 9], 4), ([1, 3], [2, 6], 7), ([5], [8], 8)],
    example_notes=["The first student works from 2 to 5 and the second exactly at 4; the third starts later.", "", ""],
    cases=[([1], [1], 1), ([1], [1000], 500), ([3, 3, 3], [3, 3, 3], 3), ([10, 20], [15, 25], 17),
           ([1, 2, 3], [5, 6, 7], 1000)],
    gen=_rand_homework,
    hints=[
        "Each student can be checked on their own.",
        "Count the indices where queryTime lies inside the closed interval [startTime[i], endTime[i]].",
    ],
    approach={
        "title": "Direct Count",
        "pattern": "Linear scan over intervals.",
        "intuition": "A student is busy at queryTime exactly when the query falls inside their closed interval, so one pass answers the question.",
        "algorithm": "Loop over i, and add 1 to the answer when startTime[i] <= queryTime and queryTime <= endTime[i].",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="queryTime exactly equal to a start or an end; zero-length sessions (start == end); nobody busy.",
    pitfalls="Using strict comparisons and missing the boundary times.",
    solutions={
        "python": '''
def countBusyStudents(startTime: List[int], endTime: List[int], queryTime: int) -> int:
    return sum(1 for s, e in zip(startTime, endTime) if s <= queryTime <= e)
''',
        "javascript": '''
function countBusyStudents(startTime, endTime, queryTime) {
    let count = 0;
    for (let i = 0; i < startTime.length; i++) {
        if (startTime[i] <= queryTime && queryTime <= endTime[i]) count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int countBusyStudents(int[] startTime, int[] endTime, int queryTime) {
        int count = 0;
        for (int i = 0; i < startTime.length; i++) {
            if (startTime[i] <= queryTime && queryTime <= endTime[i]) count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countBusyStudents(vector<int>& startTime, vector<int>& endTime, int queryTime) {
        int count = 0;
        for (size_t i = 0; i < startTime.size(); i++) {
            if (startTime[i] <= queryTime && queryTime <= endTime[i]) count++;
        }
        return count;
    }
};
''',
        "c": '''
int countBusyStudents(int* startTime, int startTimeSize, int* endTime, int endTimeSize, int queryTime) {
    int count = 0;
    for (int i = 0; i < startTimeSize && i < endTimeSize; i++) {
        if (startTime[i] <= queryTime && queryTime <= endTime[i]) count++;
    }
    return count;
}
''',
        "go": '''
func countBusyStudents(startTime []int, endTime []int, queryTime int) int {
    count := 0
    for i := range startTime {
        if startTime[i] <= queryTime && queryTime <= endTime[i] {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int countBusyStudents(int[] startTime, int[] endTime, int queryTime) {
        int count = 0;
        for (int i = 0; i < startTime.Length; i++) {
            if (startTime[i] <= queryTime && queryTime <= endTime[i]) count++;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Ascending Subarray Sum
# ---------------------------------------------------------------------------------------------

def _rand_ascending(rng):
    n = rng.randint(1, rng.choice([6, 20, 500]))
    hi = rng.choice([5, 30, 100])
    vals = [rng.randint(1, hi) for _ in range(n)]
    if n > 4 and rng.random() < 0.4:
        # plant a long increasing run
        i = rng.randrange(n)
        cur = rng.randint(1, 10)
        while i < n and cur <= 100:
            vals[i] = cur
            cur += rng.randint(1, 4)
            i += 1
    return (vals,)


P(
    "Maximum Ascending Subarray Sum",
    difficulty="easy",
    tags=["Array"],
    companies=["Amazon", "Google"],
    description="""You are given an array nums of positive integers. A contiguous, non-empty piece of the array is called ascending when every element is strictly larger than the element before it. A single element is ascending on its own.

Return the largest sum of any ascending piece of nums.

Constraints:
- 1 <= nums.length <= 500
- 1 <= nums[i] <= 100""",
    fn="maxAscendingSum",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([3, 8, 2, 4, 6, 1],), ([9, 9, 9],), ([20, 1, 2, 3, 4],)],
    example_notes=["[2,4,6] sums to 12, more than [3,8] = 11.", "Equal neighbours break a run, so each piece is a single 9.", "A single 20 beats [1,2,3,4] = 10."],
    cases=[([1],), ([100],), ([5, 4, 3, 2, 1],), ([1, 2, 3, 4, 5],), ([1, 1, 2, 2, 3, 3],),
           (list(range(1, 101)),), ([100, 1, 100],)],
    gen=_rand_ascending,
    hints=[
        "Every maximal ascending run can be found in one left-to-right pass.",
        "Keep the sum of the run that ends at the current element; restart it whenever the current value is not larger than the previous one.",
    ],
    approach={
        "title": "One Pass with a Running Sum",
        "pattern": "Kadane-style running segment.",
        "intuition": "All elements are positive, so the best ascending piece is always a whole maximal run: extending it can only add. Track the run ending at each position.",
        "algorithm": "Set cur = best = nums[0]. For i >= 1: if nums[i] > nums[i - 1], cur += nums[i]; otherwise cur = nums[i]. Update best = max(best, cur).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One element; a strictly decreasing array (answer is the max element); equal neighbours (they break a run).",
    pitfalls="Treating equal neighbours as ascending; forgetting to compare the final run with best.",
    solutions={
        "python": '''
def maxAscendingSum(nums: List[int]) -> int:
    best = cur = nums[0]
    for i in range(1, len(nums)):
        cur = cur + nums[i] if nums[i] > nums[i - 1] else nums[i]
        best = max(best, cur)
    return best
''',
        "javascript": '''
function maxAscendingSum(nums) {
    let best = nums[0], cur = nums[0];
    for (let i = 1; i < nums.length; i++) {
        cur = nums[i] > nums[i - 1] ? cur + nums[i] : nums[i];
        best = Math.max(best, cur);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxAscendingSum(int[] nums) {
        int best = nums[0], cur = nums[0];
        for (int i = 1; i < nums.length; i++) {
            cur = nums[i] > nums[i - 1] ? cur + nums[i] : nums[i];
            best = Math.max(best, cur);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxAscendingSum(vector<int>& nums) {
        int best = nums[0], cur = nums[0];
        for (size_t i = 1; i < nums.size(); i++) {
            cur = nums[i] > nums[i - 1] ? cur + nums[i] : nums[i];
            best = max(best, cur);
        }
        return best;
    }
};
''',
        "c": '''
int maxAscendingSum(int* nums, int numsSize) {
    int best = nums[0], cur = nums[0];
    for (int i = 1; i < numsSize; i++) {
        cur = nums[i] > nums[i - 1] ? cur + nums[i] : nums[i];
        if (cur > best) best = cur;
    }
    return best;
}
''',
        "go": '''
func maxAscendingSum(nums []int) int {
    best, cur := nums[0], nums[0]
    for i := 1; i < len(nums); i++ {
        if nums[i] > nums[i-1] {
            cur += nums[i]
        } else {
            cur = nums[i]
        }
        if cur > best {
            best = cur
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maxAscendingSum(int[] nums) {
        int best = nums[0], cur = nums[0];
        for (int i = 1; i < nums.Length; i++) {
            cur = nums[i] > nums[i - 1] ? cur + nums[i] : nums[i];
            best = Math.Max(best, cur);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Highest Altitude
# ---------------------------------------------------------------------------------------------

def _rand_altitude(rng):
    n = rng.randint(1, rng.choice([6, 30, 1000]))
    bias = rng.choice([-30, 0, 0, 30])
    return ([max(-100, min(100, rng.randint(-100, 100) // 2 + bias)) for _ in range(n)],)


P(
    "Find the Highest Altitude",
    difficulty="easy",
    tags=["Array", "Prefix Sum"],
    companies=["Amazon", "Apple"],
    description="""A hiker walks a trail made of n + 1 checkpoints, numbered 0 to n. Checkpoint 0 is at altitude 0. You are given an integer array gain of length n, where gain[i] is the change in altitude when going from checkpoint i to checkpoint i + 1 (it can be negative).

Return the highest altitude reached at any checkpoint, including the starting one.

Constraints:
- 1 <= gain.length <= 1000
- -100 <= gain[i] <= 100""",
    fn="largestAltitude",
    params=[("gain", "int[]")],
    returns="int",
    examples=[([3, -1, 4, -6],), ([-2, -3, 1],), ([5, 5, -20, 12],)],
    example_notes=["Altitudes are 0, 3, 2, 6, 0; the highest is 6.", "Altitudes are 0, -2, -5, -4; the start is highest.", ""],
    cases=[([0],), ([-100],), ([100],), ([100] * 1000,), ([-100] * 1000,), ([-5, 10, -5, 10],)],
    gen=_rand_altitude,
    hints=[
        "The altitude at a checkpoint is the sum of all gains before it.",
        "Keep a running sum and the largest value it has taken, starting from 0 for checkpoint 0.",
    ],
    approach={
        "title": "Running Prefix Sum",
        "pattern": "Prefix sums.",
        "intuition": "Altitudes are the prefix sums of gain, with 0 in front. The answer is the maximum of those prefix sums.",
        "algorithm": "Set altitude = 0 and best = 0. For each g in gain, add g to altitude and set best = max(best, altitude). Return best.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Every gain negative (answer 0, the start); every gain zero.",
    pitfalls="Starting best at the first altitude instead of 0, which misses the start checkpoint.",
    solutions={
        "python": '''
def largestAltitude(gain: List[int]) -> int:
    altitude = best = 0
    for g in gain:
        altitude += g
        best = max(best, altitude)
    return best
''',
        "javascript": '''
function largestAltitude(gain) {
    let altitude = 0, best = 0;
    for (const g of gain) {
        altitude += g;
        best = Math.max(best, altitude);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int largestAltitude(int[] gain) {
        int altitude = 0, best = 0;
        for (int g : gain) {
            altitude += g;
            best = Math.max(best, altitude);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int largestAltitude(vector<int>& gain) {
        int altitude = 0, best = 0;
        for (int g : gain) {
            altitude += g;
            best = max(best, altitude);
        }
        return best;
    }
};
''',
        "c": '''
int largestAltitude(int* gain, int gainSize) {
    int altitude = 0, best = 0;
    for (int i = 0; i < gainSize; i++) {
        altitude += gain[i];
        if (altitude > best) best = altitude;
    }
    return best;
}
''',
        "go": '''
func largestAltitude(gain []int) int {
    altitude, best := 0, 0
    for _, g := range gain {
        altitude += g
        if altitude > best {
            best = altitude
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int largestAltitude(int[] gain) {
        int altitude = 0, best = 0;
        foreach (int g in gain) {
            altitude += g;
            best = Math.Max(best, altitude);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Negative Numbers in a Sorted Matrix
# ---------------------------------------------------------------------------------------------

def _rand_desc_grid(rng):
    m = rng.randint(1, rng.choice([4, 10, 60]))
    n = rng.randint(1, rng.choice([4, 10, 60]))
    step = rng.choice([1, 3, 8])
    top = rng.randint(-20, 100)
    grid = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0:
                v = top
            elif i == 0:
                v = grid[i][j - 1] - rng.randint(0, step)
            elif j == 0:
                v = grid[i - 1][j] - rng.randint(0, step)
            else:
                v = min(grid[i - 1][j], grid[i][j - 1]) - rng.randint(0, step)
            grid[i][j] = max(-100, v)
    return (grid,)


P(
    "Count Negative Numbers in a Sorted Matrix",
    difficulty="easy",
    tags=["Array", "Binary Search", "Matrix"],
    companies=["Amazon", "Apple", "Bloomberg"],
    description="""You are given an m x n integer matrix grid in which every row and every column is sorted in non-increasing order (values never go up when moving right or down).

Return the number of cells holding a negative value.

Constraints:
- 1 <= m, n <= 100
- -100 <= grid[i][j] <= 100
- Each row and each column is sorted in non-increasing order.

Follow-up: can you solve it in O(m + n) time?""",
    fn="countNegatives",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[5, 2, -1], [3, 0, -2], [1, -4, -6]],), ([[4, 3], [2, 1]],), ([[-1]],)],
    cases=[([[0]],), ([[7]],), ([[-5, -6], [-7, -8]],), ([[3, -1, -2, -3]],), ([[2], [0], [-1], [-9]],),
           ([[1, 1, 0], [1, 0, 0], [0, 0, -1]],)],
    gen=_rand_desc_grid,
    hints=[
        "Within a row, the negative values form a suffix. In which direction does that suffix's start move as you go down the rows?",
        "Start at the bottom-left corner. If the cell is negative, the rest of its row is negative too, so count them and move up; otherwise move right.",
    ],
    approach={
        "title": "Staircase Walk",
        "pattern": "Two-pointer walk on a sorted matrix.",
        "intuition": "Going down, rows only get smaller, so the first negative position in each row can only move left. Starting at the bottom-left, every step either finishes a row or moves one column right, so the walk is at most m + n steps.",
        "algorithm": "Let r = m - 1, c = 0, count = 0. While r >= 0 and c < n: if grid[r][c] < 0, add n - c to count and decrease r; otherwise increase c. Return count.",
        "complexity": "Time O(m + n), space O(1).",
        "time": "O(m + n)",
        "space": "O(1)",
    },
    edge_cases="No negatives at all; everything negative; a single row or a single column; zeros (not negative).",
    pitfalls="Counting zeros as negative; scanning every cell is correct but O(m * n).",
    solutions={
        "python": '''
def countNegatives(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    r, c, count = rows - 1, 0, 0
    while r >= 0 and c < cols:
        if grid[r][c] < 0:
            count += cols - c
            r -= 1
        else:
            c += 1
    return count
''',
        "javascript": '''
function countNegatives(grid) {
    const cols = grid[0].length;
    let r = grid.length - 1, c = 0, count = 0;
    while (r >= 0 && c < cols) {
        if (grid[r][c] < 0) {
            count += cols - c;
            r--;
        } else {
            c++;
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int countNegatives(int[][] grid) {
        int cols = grid[0].length, r = grid.length - 1, c = 0, count = 0;
        while (r >= 0 && c < cols) {
            if (grid[r][c] < 0) {
                count += cols - c;
                r--;
            } else {
                c++;
            }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countNegatives(vector<vector<int>>& grid) {
        int cols = grid[0].size(), r = (int) grid.size() - 1, c = 0, count = 0;
        while (r >= 0 && c < cols) {
            if (grid[r][c] < 0) {
                count += cols - c;
                r--;
            } else {
                c++;
            }
        }
        return count;
    }
};
''',
        "c": '''
int countNegatives(int** grid, int gridSize, int* gridColSize) {
    int cols = gridColSize[0], r = gridSize - 1, c = 0, count = 0;
    while (r >= 0 && c < cols) {
        if (grid[r][c] < 0) {
            count += cols - c;
            r--;
        } else {
            c++;
        }
    }
    return count;
}
''',
        "go": '''
func countNegatives(grid [][]int) int {
    cols := len(grid[0])
    r, c, count := len(grid)-1, 0, 0
    for r >= 0 && c < cols {
        if grid[r][c] < 0 {
            count += cols - c
            r--
        } else {
            c++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int countNegatives(int[][] grid) {
        int cols = grid[0].Length, r = grid.Length - 1, c = 0, count = 0;
        while (r >= 0 && c < cols) {
            if (grid[r][c] < 0) {
                count += cols - c;
                r--;
            } else {
                c++;
            }
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Special Array With X Elements Greater Than or Equal X
# ---------------------------------------------------------------------------------------------

def _rand_special(rng):
    n = rng.randint(1, rng.choice([6, 20, 100]))
    if rng.random() < 0.6:
        x = rng.randint(0, n)
        hi = rng.choice([x + 5, 1000])
        vals = [rng.randint(x, max(x, hi)) for _ in range(x)]
        vals += [rng.randint(0, x - 1) for _ in range(n - x)] if x > 0 else [0] * (n - x)
        rng.shuffle(vals)
        return (vals,)
    hi = rng.choice([3, 10, 1000])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Special Array With X Elements Greater Than or Equal X",
    difficulty="easy",
    tags=["Array", "Binary Search", "Sorting", "Counting"],
    companies=["Google", "Amazon"],
    description="""You are given an array nums of non-negative integers. Call an integer x a pivot of nums if exactly x elements of nums are greater than or equal to x. The value x does not need to appear in nums.

It can be shown that an array has at most one pivot. Return the pivot, or -1 if there is none.

Constraints:
- 1 <= nums.length <= 100
- 0 <= nums[i] <= 1000""",
    fn="specialArray",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([4, 6],), ([0, 0, 1],), ([1, 5, 0, 3, 3],)],
    example_notes=["Both values are at least 2, so x = 2.", "Exactly one element (the 1) is at least 1, so x = 1.", ""],
    cases=[([0],), ([1],), ([1000],), ([0, 0],), ([2, 2],), ([1, 1],), ([3, 3, 3],), ([0, 4, 3, 0, 4],),
           ([1000] * 100,)],
    gen=_rand_special,
    hints=[
        "The pivot can only be between 0 and n, because no more than n elements can satisfy anything.",
        "For each candidate x, you need the number of elements >= x. Values larger than n behave exactly like n here.",
        "Bucket the values (capping them at n), then sweep x from n down to 0 while keeping a running count of elements >= x.",
    ],
    approach={
        "title": "Counting Sort with a Suffix Sweep",
        "pattern": "Counting / bucket sort.",
        "intuition": "Only x in [0, n] can work, and for such x the elements larger than n all count the same. With buckets for 0..n, the number of elements >= x is a suffix sum that we can grow while x decreases.",
        "algorithm": "Make cnt of size n + 1 and add 1 to cnt[min(v, n)] for each value. Set ge = 0. For x from n down to 0: ge += cnt[x]; if ge == x return x. Return -1.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All zeros (no pivot); x = n when every element is at least n; values far larger than n.",
    pitfalls="Searching x only among the values in nums; stopping at x = 1 and never trying x = n.",
    solutions={
        "python": '''
def specialArray(nums: List[int]) -> int:
    n = len(nums)
    cnt = [0] * (n + 1)
    for v in nums:
        cnt[min(v, n)] += 1
    ge = 0
    for x in range(n, -1, -1):
        ge += cnt[x]
        if ge == x:
            return x
    return -1
''',
        "javascript": '''
function specialArray(nums) {
    const n = nums.length;
    const cnt = new Array(n + 1).fill(0);
    for (const v of nums) cnt[Math.min(v, n)]++;
    let ge = 0;
    for (let x = n; x >= 0; x--) {
        ge += cnt[x];
        if (ge === x) return x;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int specialArray(int[] nums) {
        int n = nums.length;
        int[] cnt = new int[n + 1];
        for (int v : nums) cnt[Math.min(v, n)]++;
        int ge = 0;
        for (int x = n; x >= 0; x--) {
            ge += cnt[x];
            if (ge == x) return x;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int specialArray(vector<int>& nums) {
        int n = nums.size();
        vector<int> cnt(n + 1, 0);
        for (int v : nums) cnt[min(v, n)]++;
        int ge = 0;
        for (int x = n; x >= 0; x--) {
            ge += cnt[x];
            if (ge == x) return x;
        }
        return -1;
    }
};
''',
        "c": '''
int specialArray(int* nums, int numsSize) {
    int n = numsSize;
    int* cnt = calloc(n + 1, sizeof(int));
    for (int i = 0; i < n; i++) cnt[nums[i] < n ? nums[i] : n]++;
    int ge = 0, answer = -1;
    for (int x = n; x >= 0; x--) {
        ge += cnt[x];
        if (ge == x) { answer = x; break; }
    }
    free(cnt);
    return answer;
}
''',
        "go": '''
func specialArray(nums []int) int {
    n := len(nums)
    cnt := make([]int, n+1)
    for _, v := range nums {
        if v > n {
            v = n
        }
        cnt[v]++
    }
    ge := 0
    for x := n; x >= 0; x-- {
        ge += cnt[x]
        if ge == x {
            return x
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int specialArray(int[] nums) {
        int n = nums.Length;
        int[] cnt = new int[n + 1];
        foreach (int v in nums) cnt[Math.Min(v, n)]++;
        int ge = 0;
        for (int x = n; x >= 0; x--) {
            ge += cnt[x];
            if (ge == x) return x;
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Kth Missing Positive Number
# ---------------------------------------------------------------------------------------------

def _rand_kth_missing(rng):
    n = rng.randint(1, rng.choice([6, 30, 1000]))
    hi = max(n, rng.choice([n, n + 10, 2 * n, 2000]))
    hi = min(hi, 2000)
    arr = sorted(rng.sample(range(1, hi + 1), n))
    return (arr, rng.randint(1, rng.choice([5, 50, 1000])))


P(
    "Kth Missing Positive Number",
    difficulty="easy",
    tags=["Array", "Binary Search"],
    companies=["Facebook", "Amazon", "Microsoft"],
    description="""You are given an array arr of positive integers in strictly increasing order and an integer k. List the positive integers 1, 2, 3, ... and cross out every number that appears in arr.

Return the k-th number that is left (counting from 1).

Constraints:
- 1 <= arr.length <= 1000
- 1 <= arr[i] <= 2000
- arr[i] < arr[i + 1]
- 1 <= k <= 1000

Follow-up: can you do better than O(n)?""",
    fn="findKthPositive",
    params=[("arr", "int[]"), ("k", "int")],
    returns="int",
    examples=[([2, 3, 6, 7], 3), ([1, 2, 3], 2), ([5, 9], 6)],
    example_notes=["The missing numbers are 1, 4, 5, 8, ...; the third is 5.", "Nothing is missing before 3, so the answers are 4, 5, ...; the second is 5.", ""],
    cases=[([1], 1), ([2], 1), ([1000], 1000), ([1], 1000), (list(range(1, 1001)), 1000),
           (list(range(2, 2001, 2)), 1000), ([3, 4, 5], 2), ([3, 4, 5], 3)],
    gen=_rand_kth_missing,
    hints=[
        "How many positive integers are missing before arr[i]? Compare arr[i] with i + 1.",
        "That missing count never decreases as i grows, so you can binary search for the first index where it reaches k.",
        "If lo elements of arr lie before the answer, the answer is simply lo + k.",
    ],
    approach={
        "title": "Binary Search on the Missing Count",
        "pattern": "Binary search on a monotone function of the index.",
        "intuition": "Before arr[i] there are arr[i] - (i + 1) missing numbers, and this count is non-decreasing. Find how many elements of arr come before the k-th missing number; the answer is then k shifted right by that many.",
        "algorithm": "lo = 0, hi = n. While lo < hi: mid = (lo + hi) / 2; if arr[mid] - mid - 1 < k then lo = mid + 1 else hi = mid. Return lo + k.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="The answer lies before arr[0]; the answer lies after the last element; arr = 1..n with nothing missing inside.",
    pitfalls="Off-by-one in the missing count (it is arr[i] - i - 1, not arr[i] - i); returning arr[lo] + something instead of lo + k.",
    solutions={
        "python": '''
def findKthPositive(arr: List[int], k: int) -> int:
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] - mid - 1 < k:
            lo = mid + 1
        else:
            hi = mid
    return lo + k
''',
        "javascript": '''
function findKthPositive(arr, k) {
    let lo = 0, hi = arr.length;
    while (lo < hi) {
        const mid = (lo + hi) >> 1;
        if (arr[mid] - mid - 1 < k) lo = mid + 1;
        else hi = mid;
    }
    return lo + k;
}
''',
        "java": '''
class Solution {
    public int findKthPositive(int[] arr, int k) {
        int lo = 0, hi = arr.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (arr[mid] - mid - 1 < k) lo = mid + 1;
            else hi = mid;
        }
        return lo + k;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findKthPositive(vector<int>& arr, int k) {
        int lo = 0, hi = arr.size();
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (arr[mid] - mid - 1 < k) lo = mid + 1;
            else hi = mid;
        }
        return lo + k;
    }
};
''',
        "c": '''
int findKthPositive(int* arr, int arrSize, int k) {
    int lo = 0, hi = arrSize;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (arr[mid] - mid - 1 < k) lo = mid + 1;
        else hi = mid;
    }
    return lo + k;
}
''',
        "go": '''
func findKthPositive(arr []int, k int) int {
    lo, hi := 0, len(arr)
    for lo < hi {
        mid := (lo + hi) / 2
        if arr[mid]-mid-1 < k {
            lo = mid + 1
        } else {
            hi = mid
        }
    }
    return lo + k
}
''',
        "csharp": '''
public class Solution {
    public int findKthPositive(int[] arr, int k) {
        int lo = 0, hi = arr.Length;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (arr[mid] - mid - 1 < k) lo = mid + 1;
            else hi = mid;
        }
        return lo + k;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Three Consecutive Odds
# ---------------------------------------------------------------------------------------------

def _rand_three_odds(rng):
    n = rng.randint(1, rng.choice([6, 20, 1000]))
    p_odd = rng.choice([0.3, 0.5, 0.7]) if n < 50 else rng.choice([0.05, 0.1, 0.3])
    vals = []
    for _ in range(n):
        if rng.random() < p_odd:
            vals.append(rng.randrange(1, 1000, 2))
        else:
            vals.append(rng.randrange(2, 1001, 2))
    return (vals,)


P(
    "Three Consecutive Odds",
    difficulty="easy",
    tags=["Array"],
    companies=["DJI", "Amazon"],
    description="""Given an integer array arr, return true if somewhere in it three odd numbers stand right next to each other (at positions i, i + 1 and i + 2), and false otherwise.

Constraints:
- 1 <= arr.length <= 1000
- 1 <= arr[i] <= 1000""",
    fn="threeConsecutiveOdds",
    params=[("arr", "int[]")],
    returns="bool",
    examples=[([4, 7, 9, 15, 2],), ([3, 5, 8, 11, 13],), ([1, 1],)],
    example_notes=["7, 9 and 15 are adjacent odd numbers.", "The 8 splits the odd numbers into runs of two.", ""],
    cases=[([1],), ([1, 3, 5],), ([2, 4, 6],), ([1, 3, 2, 5, 7, 4, 9, 11],), ([2, 2, 1, 1, 1],),
           ([999] * 1000,), ([1000] * 1000,)],
    gen=_rand_three_odds,
    hints=[
        "Walk through the array once and remember how many odd numbers you have seen in a row.",
        "Reset that streak to zero on every even number; return true as soon as it reaches 3.",
    ],
    approach={
        "title": "Odd Streak Counter",
        "pattern": "Single pass with a run-length counter.",
        "intuition": "Three adjacent odds is the same as an odd streak of length at least 3.",
        "algorithm": "streak = 0. For each value: if it is odd, streak += 1 and return true when streak == 3; else streak = 0. Return false after the loop.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Arrays shorter than 3; the only streak at the very end; all odd.",
    pitfalls="Counting odd numbers in total instead of in a row; indexing past the end when checking i + 2.",
    solutions={
        "python": '''
def threeConsecutiveOdds(arr: List[int]) -> bool:
    streak = 0
    for x in arr:
        if x % 2 == 1:
            streak += 1
            if streak == 3:
                return True
        else:
            streak = 0
    return False
''',
        "javascript": '''
function threeConsecutiveOdds(arr) {
    let streak = 0;
    for (const x of arr) {
        if (x % 2 === 1) {
            if (++streak === 3) return true;
        } else {
            streak = 0;
        }
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean threeConsecutiveOdds(int[] arr) {
        int streak = 0;
        for (int x : arr) {
            if (x % 2 == 1) {
                if (++streak == 3) return true;
            } else {
                streak = 0;
            }
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool threeConsecutiveOdds(vector<int>& arr) {
        int streak = 0;
        for (int x : arr) {
            if (x % 2 == 1) {
                if (++streak == 3) return true;
            } else {
                streak = 0;
            }
        }
        return false;
    }
};
''',
        "c": '''
bool threeConsecutiveOdds(int* arr, int arrSize) {
    int streak = 0;
    for (int i = 0; i < arrSize; i++) {
        if (arr[i] % 2 == 1) {
            if (++streak == 3) return true;
        } else {
            streak = 0;
        }
    }
    return false;
}
''',
        "go": '''
func threeConsecutiveOdds(arr []int) bool {
    streak := 0
    for _, x := range arr {
        if x%2 == 1 {
            streak++
            if streak == 3 {
                return true
            }
        } else {
            streak = 0
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool threeConsecutiveOdds(int[] arr) {
        int streak = 0;
        foreach (int x in arr) {
            if (x % 2 == 1) {
                if (++streak == 3) return true;
            } else {
                streak = 0;
            }
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Element Appearing More Than 25% In Sorted Array
# ---------------------------------------------------------------------------------------------

def _rand_quarter(rng):
    while True:
        n = rng.randint(1, rng.choice([8, 40, 2000]))
        hi = rng.choice([20, 1000, 10**5])
        c = min(n, n // 4 + 1 + rng.randint(0, n // 3))
        special = rng.randint(0, hi)
        vals = [special] * c
        pool_hi = rng.choice([max(4, n // 6), hi])
        vals += [rng.randint(0, pool_hi) for _ in range(n - c)]
        counts = {}
        for v in vals:
            counts[v] = counts.get(v, 0) + 1
        if sum(1 for v in counts.values() if 4 * v > n) == 1:
            return (sorted(vals),)


P(
    "Element Appearing More Than 25% In Sorted Array",
    difficulty="easy",
    tags=["Array"],
    companies=["Amazon", "Google"],
    description="""You are given an integer array arr of length n sorted in non-decreasing order. Exactly one value in arr occurs more than n / 4 times (strictly more than a quarter of the length).

Return that value.

Constraints:
- 1 <= arr.length <= 2000
- 0 <= arr[i] <= 10^5
- arr is sorted in non-decreasing order.
- Exactly one value occurs more than arr.length / 4 times.""",
    fn="findSpecialInteger",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([2, 3, 3, 3, 5, 8, 9, 11],), ([6],), ([0, 1, 4, 4, 4, 7, 9],)],
    example_notes=["3 occurs 3 times, more than 8 / 4 = 2.", "", ""],
    cases=[([0],), ([5, 5],), ([7, 7, 7],), ([1, 2, 3, 3],), ([1, 1, 2, 3, 4],), ([1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 9],),
           ([100000] * 2000,)],
    gen=_rand_quarter,
    hints=[
        "Because arr is sorted, all copies of a value sit in one block.",
        "A block longer than n / 4 must contain both arr[i] and arr[i + n / 4] for its first index i.",
        "Scan i and return arr[i] as soon as arr[i] == arr[i + n / 4] (integer division).",
    ],
    approach={
        "title": "Compare Elements a Quarter Apart",
        "pattern": "Sorted array: equal values are contiguous.",
        "intuition": "With step = n / 4 (rounded down), a value occurs more than n / 4 times exactly when its block has length at least step + 1, which happens exactly when some arr[i] equals arr[i + step].",
        "algorithm": "Let step = n / 4. For i from 0 to n - 1 - step, if arr[i] == arr[i + step], return arr[i]. (The loop always returns because the value is guaranteed to exist.)",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Very short arrays (n < 4, where step is 0); the special value at the start or end of the array.",
    pitfalls="Comparing arr[i] with arr[i + step + 1] (that needs one copy too many); counting with a hash map ignores the sorted order but still works.",
    solutions={
        "python": '''
def findSpecialInteger(arr: List[int]) -> int:
    step = len(arr) // 4
    for i in range(len(arr) - step):
        if arr[i] == arr[i + step]:
            return arr[i]
    return arr[0]
''',
        "javascript": '''
function findSpecialInteger(arr) {
    const step = Math.floor(arr.length / 4);
    for (let i = 0; i + step < arr.length; i++) {
        if (arr[i] === arr[i + step]) return arr[i];
    }
    return arr[0];
}
''',
        "java": '''
class Solution {
    public int findSpecialInteger(int[] arr) {
        int step = arr.length / 4;
        for (int i = 0; i + step < arr.length; i++) {
            if (arr[i] == arr[i + step]) return arr[i];
        }
        return arr[0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findSpecialInteger(vector<int>& arr) {
        int n = arr.size(), step = n / 4;
        for (int i = 0; i + step < n; i++) {
            if (arr[i] == arr[i + step]) return arr[i];
        }
        return arr[0];
    }
};
''',
        "c": '''
int findSpecialInteger(int* arr, int arrSize) {
    int step = arrSize / 4;
    for (int i = 0; i + step < arrSize; i++) {
        if (arr[i] == arr[i + step]) return arr[i];
    }
    return arr[0];
}
''',
        "go": '''
func findSpecialInteger(arr []int) int {
    step := len(arr) / 4
    for i := 0; i+step < len(arr); i++ {
        if arr[i] == arr[i+step] {
            return arr[i]
        }
    }
    return arr[0]
}
''',
        "csharp": '''
public class Solution {
    public int findSpecialInteger(int[] arr) {
        int step = arr.Length / 4;
        for (int i = 0; i + step < arr.Length; i++) {
            if (arr[i] == arr[i + step]) return arr[i];
        }
        return arr[0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Common Characters
# ---------------------------------------------------------------------------------------------

def _rand_common(rng):
    k = rng.randint(1, rng.choice([3, 8, 100]))
    alpha = "abcdefghijklmnopqrstuvwxyz"[: rng.choice([3, 6, 26])]
    maxlen = rng.choice([5, 15, 100])
    words = ["".join(rng.choice(alpha) for _ in range(rng.randint(1, maxlen))) for _ in range(k)]
    return (words,)


P(
    "Find Common Characters",
    difficulty="easy",
    tags=["Array", "Hash Table", "String"],
    companies=["Amazon", "Google", "TripAdvisor"],
    description="""You are given an array words of lowercase strings. Find every character that shows up in all of the words, counting repeats: if a letter occurs at least twice in every word, it should be reported twice, and so on.

Return these characters as an array of one-letter strings in alphabetical order. If no character is shared by all words, return an empty array.

Constraints:
- 1 <= words.length <= 100
- 1 <= words[i].length <= 100
- words[i] contains only lowercase English letters.""",
    fn="commonChars",
    params=[("words", "str[]")],
    returns="str[]",
    examples=[(["banana", "bandana", "cabana"],), (["moon", "noon", "onion"],), (["xyz", "abc"],)],
    example_notes=["Every word has at least three a's, one b and one n.", "", "No letter appears in both words."],
    cases=[(["a"],), (["zzz"],), (["ab", "ba"],), (["aaa", "aa", "a"],), (["abc", "def", "abc"],),
           (["abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba"],), (["q" * 100] * 100,)],
    gen=_rand_common,
    canon="sort",
    hints=[
        "Count the letters of each word separately.",
        "A letter can be reported as many times as its smallest count over all words.",
        "Keep 26 running minimums, then output each letter that many times, from 'a' to 'z'.",
    ],
    approach={
        "title": "Per-Letter Minimum Counts",
        "pattern": "Frequency counting with a fixed 26-letter alphabet.",
        "intuition": "A letter can be common k times only if every word contains it at least k times, so the number of copies to report is the minimum of its counts across words.",
        "algorithm": "Start with minCount[c] = infinity for all 26 letters. For each word, count its letters and set minCount[c] = min(minCount[c], count[c]). Finally, for c from 'a' to 'z', append c to the answer minCount[c] times.",
        "complexity": "Time O(total characters + 26 * words), space O(26).",
        "time": "O(L)",
        "space": "O(1)",
    },
    edge_cases="A single word (all its letters, sorted); nothing shared (empty answer); repeated letters with different counts.",
    pitfalls="Using a set and losing duplicate letters; removing characters from strings one by one, which is slow.",
    solutions={
        "python": '''
def commonChars(words: List[str]) -> List[str]:
    min_count = [float("inf")] * 26
    for w in words:
        cnt = [0] * 26
        for ch in w:
            cnt[ord(ch) - 97] += 1
        for c in range(26):
            min_count[c] = min(min_count[c], cnt[c])
    out = []
    for c in range(26):
        out.extend([chr(97 + c)] * int(min_count[c]))
    return out
''',
        "javascript": '''
function commonChars(words) {
    const minCount = new Array(26).fill(Infinity);
    for (const w of words) {
        const cnt = new Array(26).fill(0);
        for (const ch of w) cnt[ch.charCodeAt(0) - 97]++;
        for (let c = 0; c < 26; c++) minCount[c] = Math.min(minCount[c], cnt[c]);
    }
    const out = [];
    for (let c = 0; c < 26; c++) {
        for (let t = 0; t < minCount[c]; t++) out.push(String.fromCharCode(97 + c));
    }
    return out;
}
''',
        "java": '''
class Solution {
    public String[] commonChars(String[] words) {
        int[] minCount = new int[26];
        Arrays.fill(minCount, Integer.MAX_VALUE);
        for (String w : words) {
            int[] cnt = new int[26];
            for (int i = 0; i < w.length(); i++) cnt[w.charAt(i) - 'a']++;
            for (int c = 0; c < 26; c++) minCount[c] = Math.min(minCount[c], cnt[c]);
        }
        List<String> out = new ArrayList<>();
        for (int c = 0; c < 26; c++) {
            for (int t = 0; t < minCount[c]; t++) out.add(String.valueOf((char) ('a' + c)));
        }
        return out.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> commonChars(vector<string>& words) {
        vector<int> minCount(26, INT_MAX);
        for (const string& w : words) {
            vector<int> cnt(26, 0);
            for (char ch : w) cnt[ch - 'a']++;
            for (int c = 0; c < 26; c++) minCount[c] = min(minCount[c], cnt[c]);
        }
        vector<string> out;
        for (int c = 0; c < 26; c++) {
            for (int t = 0; t < minCount[c]; t++) out.push_back(string(1, (char) ('a' + c)));
        }
        return out;
    }
};
''',
        "c": '''
char** commonChars(char** words, int wordsSize, int* returnSize) {
    int minCount[26];
    for (int c = 0; c < 26; c++) minCount[c] = INT_MAX;
    for (int w = 0; w < wordsSize; w++) {
        int cnt[26] = {0};
        for (const char* p = words[w]; *p; p++) cnt[*p - 'a']++;
        for (int c = 0; c < 26; c++) {
            if (cnt[c] < minCount[c]) minCount[c] = cnt[c];
        }
    }
    int total = 0;
    for (int c = 0; c < 26; c++) total += minCount[c];
    char** out = malloc(sizeof(char*) * (total > 0 ? total : 1));
    int k = 0;
    for (int c = 0; c < 26; c++) {
        for (int t = 0; t < minCount[c]; t++) {
            char* s = malloc(2);
            s[0] = (char) ('a' + c);
            s[1] = 0;
            out[k++] = s;
        }
    }
    *returnSize = k;
    return out;
}
''',
        "go": '''
func commonChars(words []string) []string {
    minCount := make([]int, 26)
    for c := range minCount {
        minCount[c] = 1 << 30
    }
    for _, w := range words {
        cnt := make([]int, 26)
        for i := 0; i < len(w); i++ {
            cnt[w[i]-'a']++
        }
        for c := 0; c < 26; c++ {
            if cnt[c] < minCount[c] {
                minCount[c] = cnt[c]
            }
        }
    }
    out := []string{}
    for c := 0; c < 26; c++ {
        for t := 0; t < minCount[c]; t++ {
            out = append(out, string(rune('a'+c)))
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public string[] commonChars(string[] words) {
        int[] minCount = new int[26];
        Array.Fill(minCount, int.MaxValue);
        foreach (string w in words) {
            int[] cnt = new int[26];
            foreach (char ch in w) cnt[ch - 'a']++;
            for (int c = 0; c < 26; c++) minCount[c] = Math.Min(minCount[c], cnt[c]);
        }
        var output = new List<string>();
        for (int c = 0; c < 26; c++) {
            for (int t = 0; t < minCount[c]; t++) output.Add(((char) ('a' + c)).ToString());
        }
        return output.ToArray();
    }
}
''',
    },
)
