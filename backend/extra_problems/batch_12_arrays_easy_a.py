"""Batch 12: easy array and matrix problems (part A)."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Valid Mountain Array
# ---------------------------------------------------------------------------------------------

def _rand_mountain(rng):
    n = rng.choice([rng.randint(1, 12), rng.randint(3, 60), rng.randint(500, 2000)])
    kind = rng.random()
    if kind < 0.55 and n >= 3:
        peak = rng.randint(1, n - 2)
        top = rng.randint(n, 10000)
        up = sorted(rng.sample(range(0, top), peak))
        down = sorted(rng.sample(range(0, top), n - peak - 1), reverse=True)
        arr = up + [top] + down
        if rng.random() < 0.35:
            i = rng.randint(1, n - 1)
            arr[i] = arr[i - 1]  # create a flat step somewhere
        return (arr,)
    if kind < 0.7:
        arr = sorted(rng.sample(range(0, 10001), n))
        if rng.random() < 0.5:
            arr.reverse()
        return (arr,)
    return ([rng.randint(0, 20) for _ in range(n)],)


P(
    "Valid Mountain Array",
    difficulty="easy",
    tags=["Array"],
    companies=["Google", "Amazon"],
    description="""You are given an integer array arr. Call it a mountain when it climbs and then descends, with no flat steps:

- arr has at least 3 elements, and
- there is a peak index p with 0 < p < arr.length - 1 such that every step before p goes strictly up (arr[i] < arr[i + 1] for i < p) and every step from p onward goes strictly down (arr[i] > arr[i + 1] for i >= p).

Return true if arr is a mountain, otherwise false.

Constraints:
- 1 <= arr.length <= 2000
- 0 <= arr[i] <= 10^4""",
    fn="validMountainArray",
    params=[("arr", "int[]")],
    returns="bool",
    examples=[([1, 4, 9, 6, 2],), ([2, 5, 5, 1],), ([8, 6, 3],)],
    example_notes=["", "The two 5s form a flat step.", "It only goes down, so there is no peak inside the array."],
    cases=[([1],), ([1, 2],), ([1, 3, 2],), ([3, 2, 1],), ([1, 2, 3],), ([0, 10000, 0],), ([5, 5, 5],),
           ([1, 2, 1, 2, 1],), ([0, 1, 2, 3, 2, 1, 0],)],
    gen=_rand_mountain,
    hints=[
        "Walk up from the left while the next value is larger. Where can that walk legally stop?",
        "The peak may not be the first or the last index. After the peak, keep walking while the next value is smaller.",
        "The array is a mountain exactly when the downhill walk reaches the last index.",
    ],
    approach={
        "title": "Climb Then Descend",
        "pattern": "Single linear scan with phases.",
        "intuition": "A mountain is one strictly increasing run followed by one strictly decreasing run. Following the increasing run as far as it goes finds the only possible peak.",
        "algorithm": "i = 0. While i + 1 < n and arr[i] < arr[i + 1], i++. If i is 0 or n - 1, return false. While i + 1 < n and arr[i] > arr[i + 1], i++. Return i == n - 1.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Fewer than 3 elements; only increasing or only decreasing; equal neighbours anywhere.",
    pitfalls="Accepting a peak at index 0 or n - 1; treating equal neighbours as part of a slope.",
    solutions={
        "python": '''
def validMountainArray(arr: List[int]) -> bool:
    n, i = len(arr), 0
    while i + 1 < n and arr[i] < arr[i + 1]:
        i += 1
    if i == 0 or i == n - 1:
        return False
    while i + 1 < n and arr[i] > arr[i + 1]:
        i += 1
    return i == n - 1
''',
        "javascript": '''
function validMountainArray(arr) {
    const n = arr.length;
    let i = 0;
    while (i + 1 < n && arr[i] < arr[i + 1]) i++;
    if (i === 0 || i === n - 1) return false;
    while (i + 1 < n && arr[i] > arr[i + 1]) i++;
    return i === n - 1;
}
''',
        "java": '''
class Solution {
    public boolean validMountainArray(int[] arr) {
        int n = arr.length, i = 0;
        while (i + 1 < n && arr[i] < arr[i + 1]) i++;
        if (i == 0 || i == n - 1) return false;
        while (i + 1 < n && arr[i] > arr[i + 1]) i++;
        return i == n - 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool validMountainArray(vector<int>& arr) {
        int n = arr.size(), i = 0;
        while (i + 1 < n && arr[i] < arr[i + 1]) i++;
        if (i == 0 || i == n - 1) return false;
        while (i + 1 < n && arr[i] > arr[i + 1]) i++;
        return i == n - 1;
    }
};
''',
        "c": '''
bool validMountainArray(int* arr, int arrSize) {
    int n = arrSize, i = 0;
    while (i + 1 < n && arr[i] < arr[i + 1]) i++;
    if (i == 0 || i == n - 1) return false;
    while (i + 1 < n && arr[i] > arr[i + 1]) i++;
    return i == n - 1;
}
''',
        "go": '''
func validMountainArray(arr []int) bool {
    n, i := len(arr), 0
    for i+1 < n && arr[i] < arr[i+1] {
        i++
    }
    if i == 0 || i == n-1 {
        return false
    }
    for i+1 < n && arr[i] > arr[i+1] {
        i++
    }
    return i == n-1
}
''',
        "csharp": '''
public class Solution {
    public bool validMountainArray(int[] arr) {
        int n = arr.Length, i = 0;
        while (i + 1 < n && arr[i] < arr[i + 1]) i++;
        if (i == 0 || i == n - 1) return false;
        while (i + 1 < n && arr[i] > arr[i + 1]) i++;
        return i == n - 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Check If N and Its Double Exist
# ---------------------------------------------------------------------------------------------

def _rand_double_exist(rng):
    n = rng.choice([rng.randint(2, 10), rng.randint(2, 60), rng.randint(200, 500)])
    span = rng.choice([20, 200, 1000])
    arr = [rng.randint(-span, span) for _ in range(n)]
    if rng.random() < 0.4:
        # avoid easy hits: use odd values only (no value is twice another odd value)
        arr = [x if x % 2 else x + 1 if x < 1000 else x - 1 for x in arr]
    return (arr,)


P(
    "Check If N and Its Double Exist",
    difficulty="easy",
    tags=["Array", "Hash Table", "Two Pointers", "Sorting"],
    companies=["Google", "Amazon"],
    description="""You are given an integer array arr. Return true if two different positions i and j (i != j) exist such that arr[i] is exactly twice arr[j]; otherwise return false.

Note that a single 0 does not pair with itself, but two 0s at different positions do count.

Constraints:
- 2 <= arr.length <= 500
- -1000 <= arr[i] <= 1000""",
    fn="checkIfExist",
    params=[("arr", "int[]")],
    returns="bool",
    examples=[([3, 7, 14, 1],), ([5, 9, 4, 11],), ([0, 6, 0],)],
    example_notes=["14 is twice 7.", "", "The two 0s sit at different positions, and 0 = 2 * 0."],
    cases=[([0, 1],), ([0, 0],), ([-4, -2],), ([-3, 6],), ([1000, 500],), ([-1000, 999],), ([7, 1, 3],),
           ([2, 4, 2],)],
    gen=_rand_double_exist,
    hints=[
        "Checking every pair works in O(n^2). Can a set of values seen so far replace the inner loop?",
        "When you read x, the partner could be 2 * x or, if x is even, x / 2. Look both up before adding x.",
    ],
    approach={
        "title": "Hash Set of Seen Values",
        "pattern": "Hash lookup for a complementary value.",
        "intuition": "For any matching pair, whichever element comes second will find its partner already stored, as either its double or its half.",
        "algorithm": "For each x in order: if 2 * x is in the set, or x is even and x / 2 is in the set, return true. Add x. Return false after the loop.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single 0 (no pair) versus two 0s; negative values; odd values that have no half.",
    pitfalls="Matching an element with itself (0 with 0 at the same index); using integer division on odd numbers, which finds a false half.",
    solutions={
        "python": '''
def checkIfExist(arr: List[int]) -> bool:
    seen = set()
    for x in arr:
        if 2 * x in seen or (x % 2 == 0 and x // 2 in seen):
            return True
        seen.add(x)
    return False
''',
        "javascript": '''
function checkIfExist(arr) {
    const seen = new Set();
    for (const x of arr) {
        if (seen.has(2 * x) || (x % 2 === 0 && seen.has(x / 2))) return true;
        seen.add(x);
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean checkIfExist(int[] arr) {
        Set<Integer> seen = new HashSet<>();
        for (int x : arr) {
            if (seen.contains(2 * x) || (x % 2 == 0 && seen.contains(x / 2))) return true;
            seen.add(x);
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool checkIfExist(vector<int>& arr) {
        unordered_set<int> seen;
        for (int x : arr) {
            if (seen.count(2 * x) || (x % 2 == 0 && seen.count(x / 2))) return true;
            seen.insert(x);
        }
        return false;
    }
};
''',
        "c": '''
bool checkIfExist(int* arr, int arrSize) {
    /* values are in [-1000, 1000], doubles in [-2000, 2000]: a flag array with offset 2000 */
    bool seen[4001] = {false};
    for (int i = 0; i < arrSize; i++) {
        int x = arr[i];
        if (seen[2 * x + 2000] || (x % 2 == 0 && seen[x / 2 + 2000])) return true;
        seen[x + 2000] = true;
    }
    return false;
}
''',
        "go": '''
func checkIfExist(arr []int) bool {
    seen := map[int]bool{}
    for _, x := range arr {
        if seen[2*x] || (x%2 == 0 && seen[x/2]) {
            return true
        }
        seen[x] = true
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool checkIfExist(int[] arr) {
        var seen = new HashSet<int>();
        foreach (int x in arr) {
            if (seen.Contains(2 * x) || (x % 2 == 0 && seen.Contains(x / 2))) return true;
            seen.Add(x);
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Duplicate Zeros
# ---------------------------------------------------------------------------------------------

def _rand_dup_zeros(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 80), rng.randint(1000, 10000)])
    p = rng.choice([0.1, 0.3, 0.6])
    return ([0 if rng.random() < p else rng.randint(1, 9) for _ in range(n)],)


P(
    "Duplicate Zeros",
    difficulty="easy",
    tags=["Array", "Two Pointers"],
    companies=["Google", "Apple"],
    description="""You are given an integer array arr of fixed length n. Rewrite it so that every 0 appears twice in a row: each 0 is followed by an extra 0, and the elements after it move one place to the right. Anything pushed past position n - 1 is discarded, so the result still has exactly n elements.

Return the resulting array (instead of changing arr in place).

Constraints:
- 1 <= arr.length <= 10^4
- 0 <= arr[i] <= 9

Follow-up: can you do it in place with O(1) extra space?""",
    fn="duplicateZeros",
    params=[("arr", "int[]")],
    returns="int[]",
    examples=[([4, 0, 2, 7, 0, 5],), ([3, 1, 8],), ([6, 0],)],
    example_notes=["The first 0 is doubled; the second 0 lands in the last slot, so its copy and the 5 fall off the end.", "", ""],
    cases=[([0],), ([5],), ([0, 0, 0],), ([1, 0],), ([0, 1, 0, 1, 0],), ([9, 9, 9, 0],),
           ([1, 2, 0, 0, 3, 4],)],
    gen=_rand_dup_zeros,
    hints=[
        "Think of writing the output left to right with a cursor that advances once for a normal value and twice for a 0.",
        "For the in-place version: first count how many elements survive, then fill the array from the back so nothing is overwritten before it is read.",
    ],
    approach={
        "title": "Write Cursor",
        "pattern": "Simulated rewrite with a bounded write position (two pointers).",
        "intuition": "Reading arr from the front, every value is written once and every 0 one more time, until the output reaches n slots.",
        "algorithm": "out = []. For each x in arr: stop if out has n values; append x; if x is 0 and out still has fewer than n values, append another 0. Return out. (In place: find the last element that survives, then copy backwards, writing each 0 twice.)",
        "complexity": "Time O(n), space O(n) for the returned array.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A 0 in the last position (its copy is dropped); all zeros; no zeros at all.",
    pitfalls="Writing the second copy of a 0 past the end; overwriting values before reading them when working in place from the front.",
    solutions={
        "python": '''
def duplicateZeros(arr: List[int]) -> List[int]:
    n = len(arr)
    out = []
    for x in arr:
        if len(out) >= n:
            break
        out.append(x)
        if x == 0 and len(out) < n:
            out.append(0)
    return out
''',
        "javascript": '''
function duplicateZeros(arr) {
    const n = arr.length, out = [];
    for (const x of arr) {
        if (out.length >= n) break;
        out.push(x);
        if (x === 0 && out.length < n) out.push(0);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] duplicateZeros(int[] arr) {
        int n = arr.length, w = 0;
        int[] out = new int[n];
        for (int i = 0; i < n && w < n; i++) {
            out[w++] = arr[i];
            if (arr[i] == 0 && w < n) out[w++] = 0;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> duplicateZeros(vector<int>& arr) {
        int n = arr.size(), w = 0;
        vector<int> out(n);
        for (int i = 0; i < n && w < n; i++) {
            out[w++] = arr[i];
            if (arr[i] == 0 && w < n) out[w++] = 0;
        }
        return out;
    }
};
''',
        "c": '''
int* duplicateZeros(int* arr, int arrSize, int* returnSize) {
    int n = arrSize, w = 0;
    int* out = malloc(sizeof(int) * n);
    for (int i = 0; i < n && w < n; i++) {
        out[w++] = arr[i];
        if (arr[i] == 0 && w < n) out[w++] = 0;
    }
    *returnSize = n;
    return out;
}
''',
        "go": '''
func duplicateZeros(arr []int) []int {
    n, w := len(arr), 0
    out := make([]int, n)
    for i := 0; i < n && w < n; i++ {
        out[w] = arr[i]
        w++
        if arr[i] == 0 && w < n {
            out[w] = 0
            w++
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] duplicateZeros(int[] arr) {
        int n = arr.Length, w = 0;
        int[] result = new int[n];
        for (int i = 0; i < n && w < n; i++) {
            result[w++] = arr[i];
            if (arr[i] == 0 && w < n) result[w++] = 0;
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Monotonic Array
# ---------------------------------------------------------------------------------------------

def _rand_monotonic(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(2, 100), rng.randint(1000, 5000)])
    span = rng.choice([3, 1000, 100000])
    arr = sorted(rng.randint(-span, span) for _ in range(n))
    if rng.random() < 0.5:
        arr.reverse()
    r = rng.random()
    if r < 0.3 and n >= 2:
        i, j = rng.randrange(n), rng.randrange(n)
        arr[i], arr[j] = arr[j], arr[i]
    elif r < 0.45:
        arr = [rng.randint(-span, span) for _ in range(n)]
    return (arr,)


P(
    "Monotonic Array",
    difficulty="easy",
    tags=["Array"],
    companies=["Facebook", "Amazon"],
    description="""An array is monotonic when it never goes down (nums[i] <= nums[i + 1] for every i) or never goes up (nums[i] >= nums[i + 1] for every i).

Given an integer array nums, return true if it is monotonic and false otherwise.

Constraints:
- 1 <= nums.length <= 5000
- -10^5 <= nums[i] <= 10^5""",
    fn="isMonotonic",
    params=[("nums", "int[]")],
    returns="bool",
    examples=[([2, 2, 5, 8],), ([9, 4, 4, -1],), ([1, 6, 3],)],
    cases=[([7],), ([3, 3, 3],), ([1, 2],), ([2, 1],), ([1, 1, 2, 1],), ([-100000, 100000],),
           ([5, 4, 4, 4, 6],)],
    gen=_rand_monotonic,
    hints=[
        "Equal neighbours fit both directions, so they never decide the answer.",
        "Track two flags in one pass: could the array still be non-decreasing, and could it still be non-increasing?",
    ],
    approach={
        "title": "Two Flags in One Pass",
        "pattern": "Single scan over adjacent pairs.",
        "intuition": "A rise rules out \"never goes up\" and a fall rules out \"never goes down\". The array is monotonic if at least one of the two survives.",
        "algorithm": "inc = dec = true. For each adjacent pair (a, b): if a < b set dec = false; if a > b set inc = false. Return inc or dec.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One element; all equal; long flat stretches before the first change.",
    pitfalls="Deciding the direction from the first two elements, which fails when they are equal.",
    solutions={
        "python": '''
def isMonotonic(nums: List[int]) -> bool:
    inc = dec = True
    for a, b in zip(nums, nums[1:]):
        if a < b:
            dec = False
        elif a > b:
            inc = False
    return inc or dec
''',
        "javascript": '''
function isMonotonic(nums) {
    let inc = true, dec = true;
    for (let i = 1; i < nums.length; i++) {
        if (nums[i - 1] < nums[i]) dec = false;
        else if (nums[i - 1] > nums[i]) inc = false;
    }
    return inc || dec;
}
''',
        "java": '''
class Solution {
    public boolean isMonotonic(int[] nums) {
        boolean inc = true, dec = true;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i - 1] < nums[i]) dec = false;
            else if (nums[i - 1] > nums[i]) inc = false;
        }
        return inc || dec;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isMonotonic(vector<int>& nums) {
        bool inc = true, dec = true;
        for (size_t i = 1; i < nums.size(); i++) {
            if (nums[i - 1] < nums[i]) dec = false;
            else if (nums[i - 1] > nums[i]) inc = false;
        }
        return inc || dec;
    }
};
''',
        "c": '''
bool isMonotonic(int* nums, int numsSize) {
    bool inc = true, dec = true;
    for (int i = 1; i < numsSize; i++) {
        if (nums[i - 1] < nums[i]) dec = false;
        else if (nums[i - 1] > nums[i]) inc = false;
    }
    return inc || dec;
}
''',
        "go": '''
func isMonotonic(nums []int) bool {
    inc, dec := true, true
    for i := 1; i < len(nums); i++ {
        if nums[i-1] < nums[i] {
            dec = false
        } else if nums[i-1] > nums[i] {
            inc = false
        }
    }
    return inc || dec
}
''',
        "csharp": '''
public class Solution {
    public bool isMonotonic(int[] nums) {
        bool inc = true, dec = true;
        for (int i = 1; i < nums.Length; i++) {
            if (nums[i - 1] < nums[i]) dec = false;
            else if (nums[i - 1] > nums[i]) inc = false;
        }
        return inc || dec;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Toeplitz Matrix
# ---------------------------------------------------------------------------------------------

def _rand_toeplitz(rng):
    m, n = rng.randint(1, 20), rng.randint(1, 20)
    hi = rng.choice([1, 9, 99])
    if rng.random() < 0.6:
        diag = [rng.randint(0, hi) for _ in range(m + n - 1)]
        grid = [[diag[j - i + m - 1] for j in range(n)] for i in range(m)]
        if rng.random() < 0.4:
            grid[rng.randrange(m)][rng.randrange(n)] = rng.randint(0, hi)
        return (grid,)
    return ([[rng.randint(0, hi) for _ in range(n)] for _ in range(m)],)


P(
    "Toeplitz Matrix",
    difficulty="easy",
    tags=["Array", "Matrix"],
    companies=["Google", "Facebook"],
    description="""You are given an m x n integer matrix. It is called Toeplitz when every diagonal that runs from upper-left to lower-right holds a single repeated value, that is, matrix[i][j] == matrix[i - 1][j - 1] whenever both cells exist.

Return true if matrix is Toeplitz, otherwise false.

Constraints:
- 1 <= m, n <= 20
- 0 <= matrix[i][j] <= 99""",
    fn="isToeplitzMatrix",
    params=[("matrix", "int[][]")],
    returns="bool",
    examples=[([[5, 6, 7], [3, 5, 6], [8, 3, 5]],), ([[1, 2], [2, 2]],)],
    example_notes=["", "The main diagonal holds 1 and then 2."],
    cases=[([[4]],), ([[1, 2, 3]],), ([[1], [2], [3]],), ([[0, 0], [0, 0]],), ([[1, 2], [2, 1]],),
           ([[7, 8], [9, 7], [5, 9]],), ([[3, 4, 5], [6, 3, 4], [7, 6, 2]],)],
    gen=_rand_toeplitz,
    hints=[
        "You never need to walk a whole diagonal: a diagonal is constant exactly when each cell equals the one up and to the left of it.",
        "Compare matrix[i][j] with matrix[i - 1][j - 1] for every i >= 1 and j >= 1.",
    ],
    approach={
        "title": "Compare With the Upper-Left Neighbour",
        "pattern": "Matrix scan with a local neighbour check.",
        "intuition": "Consecutive cells of a diagonal are (i - 1, j - 1) and (i, j). If every such pair matches, each diagonal is constant.",
        "algorithm": "For i from 1 to m - 1 and j from 1 to n - 1: if matrix[i][j] != matrix[i - 1][j - 1], return false. Return true.",
        "complexity": "Time O(m * n), space O(1).",
        "time": "O(m * n)",
        "space": "O(1)",
    },
    edge_cases="A single row or a single column (always Toeplitz); a 1 x 1 matrix.",
    pitfalls="Checking anti-diagonals (upper-right to lower-left) instead; reading index -1 at the first row or column.",
    solutions={
        "python": '''
def isToeplitzMatrix(matrix: List[List[int]]) -> bool:
    for i in range(1, len(matrix)):
        for j in range(1, len(matrix[0])):
            if matrix[i][j] != matrix[i - 1][j - 1]:
                return False
    return True
''',
        "javascript": '''
function isToeplitzMatrix(matrix) {
    for (let i = 1; i < matrix.length; i++) {
        for (let j = 1; j < matrix[0].length; j++) {
            if (matrix[i][j] !== matrix[i - 1][j - 1]) return false;
        }
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean isToeplitzMatrix(int[][] matrix) {
        for (int i = 1; i < matrix.length; i++) {
            for (int j = 1; j < matrix[0].length; j++) {
                if (matrix[i][j] != matrix[i - 1][j - 1]) return false;
            }
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isToeplitzMatrix(vector<vector<int>>& matrix) {
        for (size_t i = 1; i < matrix.size(); i++) {
            for (size_t j = 1; j < matrix[0].size(); j++) {
                if (matrix[i][j] != matrix[i - 1][j - 1]) return false;
            }
        }
        return true;
    }
};
''',
        "c": '''
bool isToeplitzMatrix(int** matrix, int matrixSize, int* matrixColSize) {
    int cols = matrixColSize[0];
    for (int i = 1; i < matrixSize; i++) {
        for (int j = 1; j < cols; j++) {
            if (matrix[i][j] != matrix[i - 1][j - 1]) return false;
        }
    }
    return true;
}
''',
        "go": '''
func isToeplitzMatrix(matrix [][]int) bool {
    for i := 1; i < len(matrix); i++ {
        for j := 1; j < len(matrix[0]); j++ {
            if matrix[i][j] != matrix[i-1][j-1] {
                return false
            }
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool isToeplitzMatrix(int[][] matrix) {
        for (int i = 1; i < matrix.Length; i++) {
            for (int j = 1; j < matrix[0].Length; j++) {
                if (matrix[i][j] != matrix[i - 1][j - 1]) return false;
            }
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Transpose Matrix
# ---------------------------------------------------------------------------------------------

def _rand_transpose(rng):
    m, n = rng.randint(1, 30), rng.randint(1, 30)
    lim = rng.choice([9, 1000, 10**9])
    return ([[rng.randint(-lim, lim) for _ in range(n)] for _ in range(m)],)


P(
    "Transpose Matrix",
    difficulty="easy",
    tags=["Array", "Matrix", "Simulation"],
    companies=["Amazon", "Adobe"],
    description="""Given an m x n integer matrix, return its transpose: the n x m matrix whose row j is column j of the input. In other words, the value at position (i, j) moves to position (j, i).

Constraints:
- 1 <= m, n <= 30
- -10^9 <= matrix[i][j] <= 10^9""",
    fn="transpose",
    params=[("matrix", "int[][]")],
    returns="int[][]",
    examples=[([[1, 2, 3], [4, 5, 6]],), ([[8, -1], [0, 7]],)],
    cases=[([[42]],), ([[1, 2, 3, 4]],), ([[1], [2], [3]],), ([[-1000000000, 1000000000]],),
           ([[1, 2], [3, 4], [5, 6]],)],
    gen=_rand_transpose,
    hints=[
        "The result has as many rows as the input has columns.",
        "Allocate an n x m result and set result[j][i] = matrix[i][j] for every cell.",
    ],
    approach={
        "title": "Copy Across the Main Diagonal",
        "pattern": "Matrix index mapping.",
        "intuition": "Transposing swaps the roles of row and column indices, so each value has exactly one destination.",
        "algorithm": "Create an n x m array. For each i < m and j < n, set result[j][i] = matrix[i][j]. Return result.",
        "complexity": "Time O(m * n), space O(m * n) for the result.",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="A single row (becomes a column) or a single column; a 1 x 1 matrix.",
    pitfalls="Swapping in place, which only works for square matrices; mixing up m and n when allocating.",
    solutions={
        "python": '''
def transpose(matrix: List[List[int]]) -> List[List[int]]:
    return [list(col) for col in zip(*matrix)]
''',
        "javascript": '''
function transpose(matrix) {
    const m = matrix.length, n = matrix[0].length;
    const out = Array.from({ length: n }, () => new Array(m));
    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) out[j][i] = matrix[i][j];
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] transpose(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        int[][] out = new int[n][m];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) out[j][i] = matrix[i][j];
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> transpose(vector<vector<int>>& matrix) {
        int m = matrix.size(), n = matrix[0].size();
        vector<vector<int>> out(n, vector<int>(m));
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) out[j][i] = matrix[i][j];
        }
        return out;
    }
};
''',
        "c": '''
int** transpose(int** matrix, int matrixSize, int* matrixColSize, int* returnSize, int** returnColumnSizes) {
    int m = matrixSize, n = matrixColSize[0];
    int** out = malloc(sizeof(int*) * n);
    *returnColumnSizes = malloc(sizeof(int) * n);
    for (int j = 0; j < n; j++) {
        out[j] = malloc(sizeof(int) * m);
        (*returnColumnSizes)[j] = m;
        for (int i = 0; i < m; i++) out[j][i] = matrix[i][j];
    }
    *returnSize = n;
    return out;
}
''',
        "go": '''
func transpose(matrix [][]int) [][]int {
    m, n := len(matrix), len(matrix[0])
    out := make([][]int, n)
    for j := range out {
        out[j] = make([]int, m)
        for i := 0; i < m; i++ {
            out[j][i] = matrix[i][j]
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] transpose(int[][] matrix) {
        int m = matrix.Length, n = matrix[0].Length;
        int[][] result = new int[n][];
        for (int j = 0; j < n; j++) {
            result[j] = new int[m];
            for (int i = 0; i < m; i++) result[j][i] = matrix[i][j];
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Flipping an Image
# ---------------------------------------------------------------------------------------------

def _rand_flip_image(rng):
    n = rng.randint(1, 20)
    p = rng.choice([0.2, 0.5, 0.8])
    return ([[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(n)],)


P(
    "Flipping an Image",
    difficulty="easy",
    tags=["Array", "Two Pointers", "Matrix", "Bit Manipulation", "Simulation"],
    companies=["Google", "Amazon"],
    description="""You are given an n x n binary matrix image (every cell is 0 or 1). Apply two steps and return the result:

1. Mirror each row left-to-right, so its first value becomes its last.
2. Invert every cell: 0 becomes 1 and 1 becomes 0.

Constraints:
- 1 <= n <= 20
- image[i][j] is 0 or 1.""",
    fn="flipAndInvertImage",
    params=[("image", "int[][]")],
    returns="int[][]",
    examples=[([[1, 0, 0], [0, 1, 1], [1, 1, 1]],), ([[0, 1], [0, 0]],)],
    example_notes=["Row [1, 0, 0] mirrors to [0, 0, 1] and inverts to [1, 1, 0].", ""],
    cases=[([[0]],), ([[1]],), ([[1, 1], [1, 1]],), ([[1, 0, 1], [0, 1, 0], [1, 0, 1]],),
           ([[0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 1, 0], [1, 1, 0, 1]],)],
    gen=_rand_flip_image,
    hints=[
        "Both steps act on one row at a time and do not interact with other rows.",
        "Use two pointers from both ends of a row: swap the values and invert them in the same step. The middle cell of an odd row is only inverted.",
    ],
    approach={
        "title": "Two Pointers per Row",
        "pattern": "In-place reversal with two pointers, combined with a bit flip.",
        "intuition": "After both steps, cell j of a row holds 1 minus the old cell n - 1 - j, so mirroring and inverting can be done in one sweep.",
        "algorithm": "For each row, set lo = 0, hi = n - 1. While lo <= hi: (row[lo], row[hi]) = (1 - row[hi], 1 - row[lo]); lo++, hi--. Return the image.",
        "complexity": "Time O(n^2), space O(1) extra.",
        "time": "O(n^2)",
        "space": "O(1)",
    },
    edge_cases="A 1 x 1 image; odd n (the middle cell is inverted once, not twice).",
    pitfalls="Inverting the middle cell twice when lo == hi in a swap-then-invert implementation.",
    solutions={
        "python": '''
def flipAndInvertImage(image: List[List[int]]) -> List[List[int]]:
    for row in image:
        lo, hi = 0, len(row) - 1
        while lo <= hi:
            row[lo], row[hi] = 1 - row[hi], 1 - row[lo]
            lo += 1
            hi -= 1
    return image
''',
        "javascript": '''
function flipAndInvertImage(image) {
    for (const row of image) {
        let lo = 0, hi = row.length - 1;
        while (lo <= hi) {
            const a = row[lo], b = row[hi];
            row[lo] = 1 - b;
            row[hi] = 1 - a;
            lo++;
            hi--;
        }
    }
    return image;
}
''',
        "java": '''
class Solution {
    public int[][] flipAndInvertImage(int[][] image) {
        for (int[] row : image) {
            int lo = 0, hi = row.length - 1;
            while (lo <= hi) {
                int a = row[lo], b = row[hi];
                row[lo] = 1 - b;
                row[hi] = 1 - a;
                lo++;
                hi--;
            }
        }
        return image;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> flipAndInvertImage(vector<vector<int>>& image) {
        for (auto& row : image) {
            int lo = 0, hi = row.size() - 1;
            while (lo <= hi) {
                int a = row[lo], b = row[hi];
                row[lo] = 1 - b;
                row[hi] = 1 - a;
                lo++;
                hi--;
            }
        }
        return image;
    }
};
''',
        "c": '''
int** flipAndInvertImage(int** image, int imageSize, int* imageColSize, int* returnSize, int** returnColumnSizes) {
    int n = imageSize;
    int** out = malloc(sizeof(int*) * n);
    *returnColumnSizes = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) {
        int cols = imageColSize[i];
        out[i] = malloc(sizeof(int) * cols);
        (*returnColumnSizes)[i] = cols;
        for (int j = 0; j < cols; j++) out[i][j] = 1 - image[i][cols - 1 - j];
    }
    *returnSize = n;
    return out;
}
''',
        "go": '''
func flipAndInvertImage(image [][]int) [][]int {
    for _, row := range image {
        lo, hi := 0, len(row)-1
        for lo <= hi {
            row[lo], row[hi] = 1-row[hi], 1-row[lo]
            lo++
            hi--
        }
    }
    return image
}
''',
        "csharp": '''
public class Solution {
    public int[][] flipAndInvertImage(int[][] image) {
        foreach (int[] row in image) {
            int lo = 0, hi = row.Length - 1;
            while (lo <= hi) {
                int a = row[lo], b = row[hi];
                row[lo] = 1 - b;
                row[hi] = 1 - a;
                lo++;
                hi--;
            }
        }
        return image;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Matrix Diagonal Sum
# ---------------------------------------------------------------------------------------------

def _rand_diag_sum(rng):
    n = rng.choice([rng.randint(1, 6), rng.randint(1, 40), rng.randint(80, 100)])
    hi = rng.choice([1, 9, 100])
    return ([[rng.randint(1, hi) for _ in range(n)] for _ in range(n)],)


P(
    "Matrix Diagonal Sum",
    difficulty="easy",
    tags=["Array", "Matrix"],
    companies=["Adobe", "Amazon"],
    description="""Given an n x n integer matrix mat, add up the values on its main diagonal (top-left to bottom-right) and on its secondary diagonal (top-right to bottom-left). When n is odd the two diagonals share the centre cell; count it only once.

Return the total.

Constraints:
- 1 <= n <= 100
- 1 <= mat[i][j] <= 100""",
    fn="diagonalSum",
    params=[("mat", "int[][]")],
    returns="int",
    examples=[([[2, 1, 3], [4, 5, 6], [7, 8, 9]],), ([[1, 2], [3, 4]],)],
    example_notes=["2 + 5 + 9 on the main diagonal plus 3 + 7 on the other; the centre 5 is counted once: 26.", ""],
    cases=[([[7]],), ([[100]],), ([[1, 1, 1], [1, 1, 1], [1, 1, 1]],),
           ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]],)],
    gen=_rand_diag_sum,
    hints=[
        "Row i contributes mat[i][i] and mat[i][n - 1 - i].",
        "Those two positions coincide only in the middle row of an odd-sized matrix.",
    ],
    approach={
        "title": "One Pass Over the Rows",
        "pattern": "Direct indexing of both diagonals.",
        "intuition": "Each row has exactly one cell on each diagonal, so a single loop over the rows visits every diagonal cell.",
        "algorithm": "total = 0. For each i: add mat[i][i]; if n - 1 - i != i, also add mat[i][n - 1 - i]. Return total.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (one cell counted once); even n (the diagonals never meet).",
    pitfalls="Counting the centre cell twice for odd n; looping over the full matrix, which is O(n^2).",
    solutions={
        "python": '''
def diagonalSum(mat: List[List[int]]) -> int:
    n = len(mat)
    total = 0
    for i in range(n):
        total += mat[i][i]
        if n - 1 - i != i:
            total += mat[i][n - 1 - i]
    return total
''',
        "javascript": '''
function diagonalSum(mat) {
    const n = mat.length;
    let total = 0;
    for (let i = 0; i < n; i++) {
        total += mat[i][i];
        if (n - 1 - i !== i) total += mat[i][n - 1 - i];
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int diagonalSum(int[][] mat) {
        int n = mat.length, total = 0;
        for (int i = 0; i < n; i++) {
            total += mat[i][i];
            if (n - 1 - i != i) total += mat[i][n - 1 - i];
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int diagonalSum(vector<vector<int>>& mat) {
        int n = mat.size(), total = 0;
        for (int i = 0; i < n; i++) {
            total += mat[i][i];
            if (n - 1 - i != i) total += mat[i][n - 1 - i];
        }
        return total;
    }
};
''',
        "c": '''
int diagonalSum(int** mat, int matSize, int* matColSize) {
    int n = matSize, total = 0;
    for (int i = 0; i < n; i++) {
        total += mat[i][i];
        if (n - 1 - i != i) total += mat[i][n - 1 - i];
    }
    return total;
}
''',
        "go": '''
func diagonalSum(mat [][]int) int {
    n, total := len(mat), 0
    for i := 0; i < n; i++ {
        total += mat[i][i]
        if n-1-i != i {
            total += mat[i][n-1-i]
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int diagonalSum(int[][] mat) {
        int n = mat.Length, total = 0;
        for (int i = 0; i < n; i++) {
            total += mat[i][i];
            if (n - 1 - i != i) total += mat[i][n - 1 - i];
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Lucky Numbers in a Matrix
# ---------------------------------------------------------------------------------------------

def _rand_lucky(rng):
    big = rng.random() < 0.3
    m = rng.randint(1, 50 if big else 6)
    n = rng.randint(1, 50 if big else 6)
    vals = rng.sample(range(1, 100001), m * n)
    if rng.random() < 0.6:
        # plant a lucky value v at (r, c): its column holds smaller values, its row larger ones
        vals.sort()
        k = rng.randint(m - 1, m * n - n)
        v, below, above = vals[k], vals[:k], vals[k + 1:]
        rng.shuffle(below)
        rng.shuffle(above)
        col, row = iter(below[:m - 1]), iter(above[:n - 1])
        rest = below[m - 1:] + above[n - 1:]
        rng.shuffle(rest)
        rest = iter(rest)
        r, c = rng.randrange(m), rng.randrange(n)
        grid = []
        for i in range(m):
            line = []
            for j in range(n):
                if i == r and j == c:
                    line.append(v)
                elif j == c:
                    line.append(next(col))
                elif i == r:
                    line.append(next(row))
                else:
                    line.append(next(rest))
            grid.append(line)
        return (grid,)
    return ([vals[i * n:(i + 1) * n] for i in range(m)],)


P(
    "Lucky Numbers in a Matrix",
    difficulty="easy",
    tags=["Array", "Matrix"],
    companies=["Oracle", "Amazon"],
    description="""You are given an m x n matrix of distinct positive integers. A value is lucky when it is the smallest value in its row and, at the same time, the largest value in its column.

Return all lucky values in ascending order. Return an empty array when there are none.

Constraints:
- 1 <= m, n <= 50
- 1 <= matrix[i][j] <= 10^5
- All values in the matrix are distinct.""",
    fn="luckyNumbers",
    params=[("matrix", "int[][]")],
    returns="int[]",
    examples=[([[9, 4, 7], [2, 3, 1], [11, 8, 10]],), ([[3, 6], [5, 1]],)],
    example_notes=["8 is the smallest value in row 2 and the largest value in column 1.", "No value is both a row minimum and a column maximum."],
    cases=[([[5]],), ([[1, 2, 3]],), ([[1], [2], [3]],), ([[10, 20], [30, 40]],), ([[2, 1], [3, 4]],),
           ([[100000, 1], [99999, 2]],)],
    gen=_rand_lucky,
    hints=[
        "Compute the minimum of every row and the maximum of every column first.",
        "A cell is lucky when its value equals both its row minimum and its column maximum.",
        "With distinct values there can be at most one lucky number. Can you see why?",
    ],
    approach={
        "title": "Row Minima and Column Maxima",
        "pattern": "Precompute per-row and per-column aggregates, then test each cell.",
        "intuition": "Whether a cell is lucky depends only on its row minimum and its column maximum, both of which can be computed once.",
        "algorithm": "rowMin[i] = min of row i, colMax[j] = max of column j. Collect matrix[i][j] where it equals both rowMin[i] and colMax[j]. Sort the collected values and return them.",
        "complexity": "Time O(m * n), space O(m + n).",
        "time": "O(m * n)",
        "space": "O(m + n)",
    },
    edge_cases="A 1 x 1 matrix (its value is lucky); a single row (its minimum is lucky); a single column (its maximum is lucky); no lucky value.",
    pitfalls="Swapping the roles (row maximum and column minimum); returning a value that is only a row minimum.",
    solutions={
        "python": '''
def luckyNumbers(matrix: List[List[int]]) -> List[int]:
    row_min = [min(row) for row in matrix]
    col_max = [max(col) for col in zip(*matrix)]
    out = []
    for i, row in enumerate(matrix):
        for j, v in enumerate(row):
            if v == row_min[i] and v == col_max[j]:
                out.append(v)
    return sorted(out)
''',
        "javascript": '''
function luckyNumbers(matrix) {
    const m = matrix.length, n = matrix[0].length;
    const rowMin = matrix.map(row => Math.min(...row));
    const colMax = new Array(n).fill(0);
    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) colMax[j] = Math.max(colMax[j], matrix[i][j]);
    }
    const out = [];
    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (matrix[i][j] === rowMin[i] && matrix[i][j] === colMax[j]) out.push(matrix[i][j]);
        }
    }
    return out.sort((a, b) => a - b);
}
''',
        "java": '''
class Solution {
    public int[] luckyNumbers(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        int[] rowMin = new int[m], colMax = new int[n];
        Arrays.fill(rowMin, Integer.MAX_VALUE);
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                rowMin[i] = Math.min(rowMin[i], matrix[i][j]);
                colMax[j] = Math.max(colMax[j], matrix[i][j]);
            }
        }
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (matrix[i][j] == rowMin[i] && matrix[i][j] == colMax[j]) out.add(matrix[i][j]);
            }
        }
        Collections.sort(out);
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> luckyNumbers(vector<vector<int>>& matrix) {
        int m = matrix.size(), n = matrix[0].size();
        vector<int> rowMin(m, INT_MAX), colMax(n, 0);
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                rowMin[i] = min(rowMin[i], matrix[i][j]);
                colMax[j] = max(colMax[j], matrix[i][j]);
            }
        }
        vector<int> out;
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (matrix[i][j] == rowMin[i] && matrix[i][j] == colMax[j]) out.push_back(matrix[i][j]);
            }
        }
        sort(out.begin(), out.end());
        return out;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int* luckyNumbers(int** matrix, int matrixSize, int* matrixColSize, int* returnSize) {
    int m = matrixSize, n = matrixColSize[0];
    int* rowMin = malloc(sizeof(int) * m);
    int* colMax = calloc(n, sizeof(int));
    for (int i = 0; i < m; i++) {
        rowMin[i] = INT_MAX;
        for (int j = 0; j < n; j++) {
            if (matrix[i][j] < rowMin[i]) rowMin[i] = matrix[i][j];
            if (matrix[i][j] > colMax[j]) colMax[j] = matrix[i][j];
        }
    }
    int* out = malloc(sizeof(int) * (m < n ? m : n));
    int k = 0;
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            if (matrix[i][j] == rowMin[i] && matrix[i][j] == colMax[j]) out[k++] = matrix[i][j];
        }
    }
    qsort(out, k, sizeof(int), cmpInt);
    free(rowMin);
    free(colMax);
    *returnSize = k;
    return out;
}
''',
        "go": '''
import "sort"

func luckyNumbers(matrix [][]int) []int {
    m, n := len(matrix), len(matrix[0])
    rowMin := make([]int, m)
    colMax := make([]int, n)
    for i := 0; i < m; i++ {
        rowMin[i] = matrix[i][0]
        for j := 0; j < n; j++ {
            if matrix[i][j] < rowMin[i] {
                rowMin[i] = matrix[i][j]
            }
            if matrix[i][j] > colMax[j] {
                colMax[j] = matrix[i][j]
            }
        }
    }
    out := []int{}
    for i := 0; i < m; i++ {
        for j := 0; j < n; j++ {
            if matrix[i][j] == rowMin[i] && matrix[i][j] == colMax[j] {
                out = append(out, matrix[i][j])
            }
        }
    }
    sort.Ints(out)
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] luckyNumbers(int[][] matrix) {
        int m = matrix.Length, n = matrix[0].Length;
        int[] rowMin = new int[m], colMax = new int[n];
        for (int i = 0; i < m; i++) {
            rowMin[i] = int.MaxValue;
            for (int j = 0; j < n; j++) {
                rowMin[i] = Math.Min(rowMin[i], matrix[i][j]);
                colMax[j] = Math.Max(colMax[j], matrix[i][j]);
            }
        }
        var result = new List<int>();
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (matrix[i][j] == rowMin[i] && matrix[i][j] == colMax[j]) result.Add(matrix[i][j]);
            }
        }
        result.Sort();
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reshape the Matrix
# ---------------------------------------------------------------------------------------------

def _rand_reshape(rng):
    m, n = rng.randint(1, 20), rng.randint(1, 20)
    mat = [[rng.randint(-1000, 1000) for _ in range(n)] for _ in range(m)]
    total = m * n
    if rng.random() < 0.7:
        divisors = [d for d in range(1, total + 1) if total % d == 0 and d <= 300 and total // d <= 300]
        r = rng.choice(divisors)
        return (mat, r, total // r)
    return (mat, rng.randint(1, 30), rng.randint(1, 30))


P(
    "Reshape the Matrix",
    difficulty="easy",
    tags=["Array", "Matrix", "Simulation"],
    companies=["Mathworks", "Amazon"],
    description="""You are given an m x n integer matrix mat and two integers r and c. Read the values of mat row by row (left to right, top to bottom) and write them in the same order into a new r x c matrix, filling it row by row.

If r * c is different from m * n the reshape is impossible; return mat unchanged in that case.

Constraints:
- 1 <= m, n <= 20
- -1000 <= mat[i][j] <= 1000
- 1 <= r, c <= 400""",
    fn="matrixReshape",
    params=[("mat", "int[][]"), ("r", "int"), ("c", "int")],
    returns="int[][]",
    examples=[([[1, 2, 3], [4, 5, 6]], 3, 2), ([[7, 8], [9, 10]], 1, 4), ([[1, 2], [3, 4]], 3, 3)],
    example_notes=["", "", "3 * 3 = 9 cells cannot hold 4 values, so the matrix is returned as it is."],
    cases=[([[5]], 1, 1), ([[5]], 2, 1), ([[1, 2, 3, 4]], 4, 1), ([[1], [2], [3], [4]], 1, 4),
           ([[1, 2], [3, 4]], 2, 2), ([[1, 2, 3], [4, 5, 6]], 2, 4), ([[-1000, 1000, 0, 7, 8, 9]], 2, 3)],
    gen=_rand_reshape,
    hints=[
        "Check first whether the cell counts match.",
        "The k-th value read from mat (counting from 0) sits at mat[k / n][k % n] and goes to result[k / c][k % c].",
    ],
    approach={
        "title": "Flat Index Mapping",
        "pattern": "Row-major index arithmetic.",
        "intuition": "Both matrices are just the same sequence of values laid out with different row widths, so one running index connects positions in the old and new shapes.",
        "algorithm": "If m * n != r * c, return mat. Otherwise allocate r x c and for k from 0 to m * n - 1 set result[k / c][k % c] = mat[k / n][k % n]. Return result.",
        "complexity": "Time O(m * n), space O(m * n) for the result.",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="The same shape (an identical copy); reshaping into a single row or a single column; counts that do not match.",
    pitfalls="Dividing by the wrong width (c for the source or n for the target); returning an empty matrix instead of mat when the counts differ.",
    solutions={
        "python": '''
def matrixReshape(mat: List[List[int]], r: int, c: int) -> List[List[int]]:
    m, n = len(mat), len(mat[0])
    if m * n != r * c:
        return mat
    flat = [v for row in mat for v in row]
    return [flat[i * c:(i + 1) * c] for i in range(r)]
''',
        "javascript": '''
function matrixReshape(mat, r, c) {
    const m = mat.length, n = mat[0].length;
    if (m * n !== r * c) return mat;
    const out = Array.from({ length: r }, () => new Array(c));
    for (let k = 0; k < m * n; k++) out[Math.floor(k / c)][k % c] = mat[Math.floor(k / n)][k % n];
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] matrixReshape(int[][] mat, int r, int c) {
        int m = mat.length, n = mat[0].length;
        if (m * n != r * c) return mat;
        int[][] out = new int[r][c];
        for (int k = 0; k < m * n; k++) out[k / c][k % c] = mat[k / n][k % n];
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> matrixReshape(vector<vector<int>>& mat, int r, int c) {
        int m = mat.size(), n = mat[0].size();
        if (m * n != r * c) return mat;
        vector<vector<int>> out(r, vector<int>(c));
        for (int k = 0; k < m * n; k++) out[k / c][k % c] = mat[k / n][k % n];
        return out;
    }
};
''',
        "c": '''
int** matrixReshape(int** mat, int matSize, int* matColSize, int r, int c, int* returnSize, int** returnColumnSizes) {
    int m = matSize, n = matColSize[0];
    if (m * n != r * c) {
        /* return a copy of mat unchanged */
        r = m;
        c = n;
    }
    int** out = malloc(sizeof(int*) * r);
    *returnColumnSizes = malloc(sizeof(int) * r);
    for (int i = 0; i < r; i++) {
        out[i] = malloc(sizeof(int) * c);
        (*returnColumnSizes)[i] = c;
    }
    for (int k = 0; k < m * n; k++) out[k / c][k % c] = mat[k / n][k % n];
    *returnSize = r;
    return out;
}
''',
        "go": '''
func matrixReshape(mat [][]int, r int, c int) [][]int {
    m, n := len(mat), len(mat[0])
    if m*n != r*c {
        return mat
    }
    out := make([][]int, r)
    for i := range out {
        out[i] = make([]int, c)
    }
    for k := 0; k < m*n; k++ {
        out[k/c][k%c] = mat[k/n][k%n]
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] matrixReshape(int[][] mat, int r, int c) {
        int m = mat.Length, n = mat[0].Length;
        if (m * n != r * c) return mat;
        int[][] result = new int[r][];
        for (int i = 0; i < r; i++) result[i] = new int[c];
        for (int k = 0; k < m * n; k++) result[k / c][k % c] = mat[k / n][k % n];
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Image Smoother
# ---------------------------------------------------------------------------------------------

def _rand_smoother(rng):
    m, n = rng.randint(1, 30), rng.randint(1, 30)
    hi = rng.choice([1, 10, 255])
    return ([[rng.randint(0, hi) for _ in range(n)] for _ in range(m)],)


P(
    "Image Smoother",
    difficulty="easy",
    tags=["Array", "Matrix"],
    companies=["Amazon", "Apple"],
    description="""You are given an m x n grayscale image img with values from 0 to 255. Smooth it: the new value of each cell is the average of the cell itself and all of its neighbours (up to 8 cells around it, including diagonals) that lie inside the image, rounded down to an integer.

Every new value is computed from the original image. Return the smoothed image.

Constraints:
- 1 <= m, n <= 30
- 0 <= img[i][j] <= 255""",
    fn="imageSmoother",
    params=[("img", "int[][]")],
    returns="int[][]",
    examples=[([[10, 20], [30, 40]],), ([[0, 9, 0], [9, 0, 9], [0, 9, 0]],)],
    example_notes=["Every cell sees all four values: (10 + 20 + 30 + 40) / 4 = 25.", ""],
    cases=[([[7]],), ([[255]],), ([[1, 2, 3, 4, 5]],), ([[1], [2], [3], [4]],), ([[255, 255], [255, 255]],),
           ([[0, 0, 0], [0, 255, 0], [0, 0, 0]],)],
    gen=_rand_smoother,
    hints=[
        "For each cell, look at the 3 x 3 block centred on it and skip positions outside the grid.",
        "Keep both a sum and a count, since border cells have fewer neighbours. Write into a separate result so you always read original values.",
    ],
    approach={
        "title": "3 x 3 Window per Cell",
        "pattern": "Neighbourhood scan with bounds checks.",
        "intuition": "Each output cell depends on at most 9 input cells, so visiting the window directly is already linear in the image size.",
        "algorithm": "For each (i, j): sum and count img[x][y] for x in i-1..i+1 and y in j-1..j+1 that are inside the image. result[i][j] = sum / count (integer division). Return result.",
        "complexity": "Time O(m * n), space O(m * n) for the result.",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="A 1 x 1 image; a single row or column; corner cells with only 3 neighbours.",
    pitfalls="Dividing by 9 at the borders; updating img in place and then reading already smoothed values.",
    solutions={
        "python": '''
def imageSmoother(img: List[List[int]]) -> List[List[int]]:
    m, n = len(img), len(img[0])
    out = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            total = count = 0
            for x in range(max(0, i - 1), min(m, i + 2)):
                for y in range(max(0, j - 1), min(n, j + 2)):
                    total += img[x][y]
                    count += 1
            out[i][j] = total // count
    return out
''',
        "javascript": '''
function imageSmoother(img) {
    const m = img.length, n = img[0].length;
    const out = Array.from({ length: m }, () => new Array(n).fill(0));
    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            let total = 0, count = 0;
            for (let x = Math.max(0, i - 1); x <= Math.min(m - 1, i + 1); x++) {
                for (let y = Math.max(0, j - 1); y <= Math.min(n - 1, j + 1); y++) {
                    total += img[x][y];
                    count++;
                }
            }
            out[i][j] = Math.floor(total / count);
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] imageSmoother(int[][] img) {
        int m = img.length, n = img[0].length;
        int[][] out = new int[m][n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                int total = 0, count = 0;
                for (int x = Math.max(0, i - 1); x <= Math.min(m - 1, i + 1); x++) {
                    for (int y = Math.max(0, j - 1); y <= Math.min(n - 1, j + 1); y++) {
                        total += img[x][y];
                        count++;
                    }
                }
                out[i][j] = total / count;
            }
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> imageSmoother(vector<vector<int>>& img) {
        int m = img.size(), n = img[0].size();
        vector<vector<int>> out(m, vector<int>(n));
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                int total = 0, count = 0;
                for (int x = max(0, i - 1); x <= min(m - 1, i + 1); x++) {
                    for (int y = max(0, j - 1); y <= min(n - 1, j + 1); y++) {
                        total += img[x][y];
                        count++;
                    }
                }
                out[i][j] = total / count;
            }
        }
        return out;
    }
};
''',
        "c": '''
int** imageSmoother(int** img, int imgSize, int* imgColSize, int* returnSize, int** returnColumnSizes) {
    int m = imgSize, n = imgColSize[0];
    int** out = malloc(sizeof(int*) * m);
    *returnColumnSizes = malloc(sizeof(int) * m);
    for (int i = 0; i < m; i++) {
        out[i] = malloc(sizeof(int) * n);
        (*returnColumnSizes)[i] = n;
        for (int j = 0; j < n; j++) {
            int total = 0, count = 0;
            for (int x = i - 1; x <= i + 1; x++) {
                for (int y = j - 1; y <= j + 1; y++) {
                    if (x < 0 || x >= m || y < 0 || y >= n) continue;
                    total += img[x][y];
                    count++;
                }
            }
            out[i][j] = total / count;
        }
    }
    *returnSize = m;
    return out;
}
''',
        "go": '''
func imageSmoother(img [][]int) [][]int {
    m, n := len(img), len(img[0])
    out := make([][]int, m)
    for i := 0; i < m; i++ {
        out[i] = make([]int, n)
        for j := 0; j < n; j++ {
            total, count := 0, 0
            for x := i - 1; x <= i+1; x++ {
                for y := j - 1; y <= j+1; y++ {
                    if x < 0 || x >= m || y < 0 || y >= n {
                        continue
                    }
                    total += img[x][y]
                    count++
                }
            }
            out[i][j] = total / count
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] imageSmoother(int[][] img) {
        int m = img.Length, n = img[0].Length;
        int[][] result = new int[m][];
        for (int i = 0; i < m; i++) {
            result[i] = new int[n];
            for (int j = 0; j < n; j++) {
                int total = 0, count = 0;
                for (int x = Math.Max(0, i - 1); x <= Math.Min(m - 1, i + 1); x++) {
                    for (int y = Math.Max(0, j - 1); y <= Math.Min(n - 1, j + 1); y++) {
                        total += img[x][y];
                        count++;
                    }
                }
                result[i][j] = total / count;
            }
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Degree of an Array
# ---------------------------------------------------------------------------------------------

def _rand_degree(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(1000, 5000)])
    hi = rng.choice([3, 20, n, 49999])
    return ([rng.randint(0, min(hi, 49999)) for _ in range(n)],)


P(
    "Degree of an Array",
    difficulty="easy",
    tags=["Array", "Hash Table"],
    companies=["Walmart Labs", "GE Digital"],
    description="""The degree of an array is the largest number of times any single value occurs in it.

Given a non-empty array nums of non-negative integers, return the length of the shortest contiguous subarray whose degree equals the degree of the whole array.

Constraints:
- 1 <= nums.length <= 5000
- 0 <= nums[i] < 50000""",
    fn="findShortestSubArray",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([4, 7, 7, 3, 4],), ([5, 1, 5, 2, 1, 1, 8],)],
    example_notes=["The degree is 2 (both 4 and 7 occur twice). [7, 7] has length 2.",
                   "The degree is 3, reached only by 1; the shortest subarray holding all three 1s is [1, 5, 2, 1, 1]."],
    cases=[([9],), ([2, 2],), ([1, 2, 3, 4],), ([0, 0, 0, 0, 0],), ([1, 2, 1, 3, 3],), ([49999, 0, 49999],),
           ([3, 1, 2, 2, 1, 3],)],
    gen=_rand_degree,
    hints=[
        "A subarray with the full degree must contain every occurrence of some most-frequent value.",
        "For each value, the shortest such subarray runs from its first to its last occurrence.",
        "Record the count, first index and last index of every value in one pass; among values with the maximum count take the smallest span.",
    ],
    approach={
        "title": "First Index, Count and Span",
        "pattern": "Hash map of per-value statistics.",
        "intuition": "Only values of maximum frequency can give the degree, and for each of them the tightest window is from its first to its last occurrence.",
        "algorithm": "Scan nums keeping first[x] and count[x]. At index i, with c = ++count[x] and span = i - first[x] + 1: if c > bestDegree, or c == bestDegree and span < bestLen, update both. Return bestLen.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="One element (answer 1); all values distinct (answer 1); several values tied for the degree.",
    pitfalls="Using the span of the first most-frequent value found instead of the smallest among ties.",
    solutions={
        "python": '''
def findShortestSubArray(nums: List[int]) -> int:
    first, count = {}, {}
    best_degree, best_len = 0, 0
    for i, x in enumerate(nums):
        first.setdefault(x, i)
        count[x] = count.get(x, 0) + 1
        span = i - first[x] + 1
        if count[x] > best_degree or (count[x] == best_degree and span < best_len):
            best_degree, best_len = count[x], span
    return best_len
''',
        "javascript": '''
function findShortestSubArray(nums) {
    const first = new Map(), count = new Map();
    let bestDegree = 0, bestLen = 0;
    nums.forEach((x, i) => {
        if (!first.has(x)) first.set(x, i);
        const c = (count.get(x) || 0) + 1;
        count.set(x, c);
        const span = i - first.get(x) + 1;
        if (c > bestDegree || (c === bestDegree && span < bestLen)) {
            bestDegree = c;
            bestLen = span;
        }
    });
    return bestLen;
}
''',
        "java": '''
class Solution {
    public int findShortestSubArray(int[] nums) {
        Map<Integer, Integer> first = new HashMap<>(), count = new HashMap<>();
        int bestDegree = 0, bestLen = 0;
        for (int i = 0; i < nums.length; i++) {
            int x = nums[i];
            first.putIfAbsent(x, i);
            int c = count.merge(x, 1, Integer::sum);
            int span = i - first.get(x) + 1;
            if (c > bestDegree || (c == bestDegree && span < bestLen)) {
                bestDegree = c;
                bestLen = span;
            }
        }
        return bestLen;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findShortestSubArray(vector<int>& nums) {
        unordered_map<int, int> first, count;
        int bestDegree = 0, bestLen = 0;
        for (int i = 0; i < (int) nums.size(); i++) {
            int x = nums[i];
            if (!first.count(x)) first[x] = i;
            int c = ++count[x];
            int span = i - first[x] + 1;
            if (c > bestDegree || (c == bestDegree && span < bestLen)) {
                bestDegree = c;
                bestLen = span;
            }
        }
        return bestLen;
    }
};
''',
        "c": '''
int findShortestSubArray(int* nums, int numsSize) {
    /* values are below 50000, so plain arrays work as maps */
    int* first = malloc(sizeof(int) * 50000);
    int* count = calloc(50000, sizeof(int));
    int bestDegree = 0, bestLen = 0;
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        if (count[x] == 0) first[x] = i;
        int c = ++count[x];
        int span = i - first[x] + 1;
        if (c > bestDegree || (c == bestDegree && span < bestLen)) {
            bestDegree = c;
            bestLen = span;
        }
    }
    free(first);
    free(count);
    return bestLen;
}
''',
        "go": '''
func findShortestSubArray(nums []int) int {
    first, count := map[int]int{}, map[int]int{}
    bestDegree, bestLen := 0, 0
    for i, x := range nums {
        if _, ok := first[x]; !ok {
            first[x] = i
        }
        count[x]++
        c := count[x]
        span := i - first[x] + 1
        if c > bestDegree || (c == bestDegree && span < bestLen) {
            bestDegree, bestLen = c, span
        }
    }
    return bestLen
}
''',
        "csharp": '''
public class Solution {
    public int findShortestSubArray(int[] nums) {
        var first = new Dictionary<int, int>();
        var count = new Dictionary<int, int>();
        int bestDegree = 0, bestLen = 0;
        for (int i = 0; i < nums.Length; i++) {
            int x = nums[i];
            if (!first.ContainsKey(x)) first[x] = i;
            count.TryGetValue(x, out int c);
            c++;
            count[x] = c;
            int span = i - first[x] + 1;
            if (c > bestDegree || (c == bestDegree && span < bestLen)) {
                bestDegree = c;
                bestLen = span;
            }
        }
        return bestLen;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Product of Three Numbers
# ---------------------------------------------------------------------------------------------

def _rand_max_product(rng):
    n = rng.choice([rng.randint(3, 8), rng.randint(3, 100), rng.randint(1000, 5000)])
    kind = rng.random()
    if kind < 0.2:
        return ([rng.randint(-1000, -1) for _ in range(n)],)
    if kind < 0.35:
        return ([rng.randint(0, 1000) for _ in range(n)],)
    span = rng.choice([5, 1000])
    return ([rng.randint(-span, span) for _ in range(n)],)


P(
    "Maximum Product of Three Numbers",
    difficulty="easy",
    tags=["Array", "Math", "Sorting"],
    companies=["Amazon", "Microsoft"],
    description="""Given an integer array nums, choose three elements at different positions so that their product is as large as possible, and return that product.

Constraints:
- 3 <= nums.length <= 5000
- -1000 <= nums[i] <= 1000

Follow-up: can you do it in one pass without sorting?""",
    fn="maximumProduct",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 5, 3, 1],), ([-8, -6, 1, 4],), ([-3, -2, -1, -7],)],
    example_notes=["5 * 3 * 2 = 30.", "(-8) * (-6) * 4 = 192: two negatives make a large positive.",
                   "With only negatives, the three closest to 0 give -6."],
    cases=[([1, 2, 3],), ([0, 0, 0],), ([-1000, -1000, 1000],), ([1000, 1000, 1000],), ([-1, 0, 1],),
           ([-5, -4, 0, 2, 3],), ([-10, -9, 1, 2, 3, 4],)],
    gen=_rand_max_product,
    hints=[
        "After sorting, the answer uses either the three largest values or the two smallest values with the largest one.",
        "Why the two smallest? Two negatives multiply to a positive.",
        "You only need the top three and the bottom two values, which you can track in one pass.",
    ],
    approach={
        "title": "Track Three Largest and Two Smallest",
        "pattern": "Single pass keeping a few running extremes.",
        "intuition": "A maximal product is either the three biggest values, or the two most negative values (whose product is positive) times the biggest value.",
        "algorithm": "Maintain max1 >= max2 >= max3 and min1 <= min2 while scanning. Return max(max1 * max2 * max3, min1 * min2 * max1).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Exactly three elements; all negatives; zeros mixed in; repeated extremes.",
    pitfalls="Only considering the three largest values; using the same element twice when updating the running extremes.",
    solutions={
        "python": '''
def maximumProduct(nums: List[int]) -> int:
    max1 = max2 = max3 = float("-inf")
    min1 = min2 = float("inf")
    for x in nums:
        if x > max1:
            max1, max2, max3 = x, max1, max2
        elif x > max2:
            max2, max3 = x, max2
        elif x > max3:
            max3 = x
        if x < min1:
            min1, min2 = x, min1
        elif x < min2:
            min2 = x
    return int(max(max1 * max2 * max3, min1 * min2 * max1))
''',
        "javascript": '''
function maximumProduct(nums) {
    let max1 = -Infinity, max2 = -Infinity, max3 = -Infinity;
    let min1 = Infinity, min2 = Infinity;
    for (const x of nums) {
        if (x > max1) { max3 = max2; max2 = max1; max1 = x; }
        else if (x > max2) { max3 = max2; max2 = x; }
        else if (x > max3) max3 = x;
        if (x < min1) { min2 = min1; min1 = x; }
        else if (x < min2) min2 = x;
    }
    return Math.max(max1 * max2 * max3, min1 * min2 * max1);
}
''',
        "java": '''
class Solution {
    public int maximumProduct(int[] nums) {
        int max1 = Integer.MIN_VALUE, max2 = Integer.MIN_VALUE, max3 = Integer.MIN_VALUE;
        int min1 = Integer.MAX_VALUE, min2 = Integer.MAX_VALUE;
        for (int x : nums) {
            if (x > max1) { max3 = max2; max2 = max1; max1 = x; }
            else if (x > max2) { max3 = max2; max2 = x; }
            else if (x > max3) max3 = x;
            if (x < min1) { min2 = min1; min1 = x; }
            else if (x < min2) min2 = x;
        }
        return Math.max(max1 * max2 * max3, min1 * min2 * max1);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumProduct(vector<int>& nums) {
        int max1 = INT_MIN, max2 = INT_MIN, max3 = INT_MIN;
        int min1 = INT_MAX, min2 = INT_MAX;
        for (int x : nums) {
            if (x > max1) { max3 = max2; max2 = max1; max1 = x; }
            else if (x > max2) { max3 = max2; max2 = x; }
            else if (x > max3) max3 = x;
            if (x < min1) { min2 = min1; min1 = x; }
            else if (x < min2) min2 = x;
        }
        return max(max1 * max2 * max3, min1 * min2 * max1);
    }
};
''',
        "c": '''
int maximumProduct(int* nums, int numsSize) {
    int max1 = INT_MIN, max2 = INT_MIN, max3 = INT_MIN;
    int min1 = INT_MAX, min2 = INT_MAX;
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        if (x > max1) { max3 = max2; max2 = max1; max1 = x; }
        else if (x > max2) { max3 = max2; max2 = x; }
        else if (x > max3) max3 = x;
        if (x < min1) { min2 = min1; min1 = x; }
        else if (x < min2) min2 = x;
    }
    int a = max1 * max2 * max3, b = min1 * min2 * max1;
    return a > b ? a : b;
}
''',
        "go": '''
import "math"

func maximumProduct(nums []int) int {
    max1, max2, max3 := math.MinInt64, math.MinInt64, math.MinInt64
    min1, min2 := math.MaxInt64, math.MaxInt64
    for _, x := range nums {
        if x > max1 {
            max1, max2, max3 = x, max1, max2
        } else if x > max2 {
            max2, max3 = x, max2
        } else if x > max3 {
            max3 = x
        }
        if x < min1 {
            min1, min2 = x, min1
        } else if x < min2 {
            min2 = x
        }
    }
    a, b := max1*max2*max3, min1*min2*max1
    if a > b {
        return a
    }
    return b
}
''',
        "csharp": '''
public class Solution {
    public int maximumProduct(int[] nums) {
        int max1 = int.MinValue, max2 = int.MinValue, max3 = int.MinValue;
        int min1 = int.MaxValue, min2 = int.MaxValue;
        foreach (int x in nums) {
            if (x > max1) { max3 = max2; max2 = max1; max1 = x; }
            else if (x > max2) { max3 = max2; max2 = x; }
            else if (x > max3) max3 = x;
            if (x < min1) { min2 = min1; min1 = x; }
            else if (x < min2) min2 = x;
        }
        return Math.Max(max1 * max2 * max3, min1 * min2 * max1);
    }
}
''',
    },
)
