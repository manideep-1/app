"""C contracts, part A: flat problems on ints, int arrays and strings (see c_contracts.py)."""
from c_contracts import C, NOTE_ARGS, NOTE_INPLACE, NOTE_RET_ARRAY, NOTE_RET_STRING

# Minimal hash map shared (as source text) by the reference solutions that need one.
INT_MAP = r"""
/* Minimal open-addressing hash map from int keys to int values (fixed capacity). */
typedef struct {
    int *keys;
    int *vals;
    bool *used;
    int cap;                       /* always a power of two */
} IntMap;

static IntMap *mapCreate(int expectedKeys) {
    IntMap *m = malloc(sizeof(IntMap));
    m->cap = 16;
    while (m->cap < 2 * expectedKeys) m->cap *= 2;
    m->keys = malloc(sizeof(int) * m->cap);
    m->vals = malloc(sizeof(int) * m->cap);
    m->used = calloc(m->cap, sizeof(bool));
    return m;
}

/* Slot holding `key`, or the free slot where it would be inserted. */
static int mapSlot(const IntMap *m, int key) {
    int i = (int) (((unsigned) key * 2654435761u) & (unsigned) (m->cap - 1));
    while (m->used[i] && m->keys[i] != key) i = (i + 1) & (m->cap - 1);
    return i;
}

static bool mapGet(const IntMap *m, int key, int *val) {
    int i = mapSlot(m, key);
    if (!m->used[i]) return false;
    *val = m->vals[i];
    return true;
}

static void mapPut(IntMap *m, int key, int val) {
    int i = mapSlot(m, key);
    m->used[i] = true;
    m->keys[i] = key;
    m->vals[i] = val;
}

static void mapFree(IntMap *m) {
    free(m->keys);
    free(m->vals);
    free(m->used);
    free(m);
}
"""


def _ints_main(call: str, kind: str = "int") -> str:
    """main for f(nums, numsSize) with nums on the first line. kind: int | bool."""
    printer = 'printf("%d\\n", {0});' if kind == "int" else "drv_print_bool({0});"
    return (
        "int n = 0;\n"
        "int *nums = drv_ints(drv_line(0), &n);\n"
        + printer.format(f"{call}(nums, n)") + "\n"
        "free(nums);\n"
    )


def _ints_target_main(call: str, kind: str = "int") -> str:
    """main for f(nums, numsSize, target): nums on line 1, target on line 2."""
    printer = 'printf("%d\\n", {0});' if kind == "int" else "drv_print_bool({0});"
    return (
        "int n = 0;\n"
        "int *nums = drv_ints(drv_line(0), &n);\n"
        "int target = drv_int(drv_line(1));\n"
        + printer.format(f"{call}(nums, n, target)") + "\n"
        "free(nums);\n"
    )


def _ints_array_main(call: str, extra_arg: str = "") -> str:
    """main for int* f(nums, numsSize[, target], &returnSize) printing the returned array."""
    pre = "int target = drv_int(drv_line(1));\n" if extra_arg else ""
    return (
        "int n = 0, returnSize = 0;\n"
        "int *nums = drv_ints(drv_line(0), &n);\n"
        + pre +
        f"int *res = {call}(nums, n, {extra_arg}&returnSize);\n"
        "drv_print_ints(res, res ? returnSize : 0);\n"
        "free(res);\n"
        "free(nums);\n"
    )


def _int_main(call: str, kind: str = "int") -> str:
    printer = 'printf("%d\\n", {0});' if kind == "int" else "drv_print_bool({0});"
    return printer.format(f"{call}(drv_int(drv_line(0)))") + "\n"


C(
    "Best Time to Buy and Sell Stock",
    sig="int maxProfit(int* prices, int pricesSize)",
    ret="return 0;",
    main=_ints_main("maxProfit"),
    solution=r"""
int maxProfit(int* prices, int pricesSize) {
    if (pricesSize == 0) return 0;
    int minPrice = prices[0];      // cheapest day seen so far
    int best = 0;
    for (int i = 1; i < pricesSize; i++) {
        if (prices[i] < minPrice) {
            minPrice = prices[i];
        } else if (prices[i] - minPrice > best) {
            best = prices[i] - minPrice;
        }
    }
    return best;
}
""",
)

C(
    "Binary Search",
    sig="int search(int* nums, int numsSize, int target)",
    ret="return -1;",
    main=_ints_target_main("search"),
    solution=r"""
int search(int* nums, int numsSize, int target) {
    int lo = 0, hi = numsSize - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] == target) return mid;
        if (nums[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}
""",
)

C(
    "Climbing Stairs",
    sig="int climbStairs(int n)",
    ret="return 0;",
    note="Plain value in, plain value out: nothing to allocate or free.",
    main=_int_main("climbStairs"),
    solution=r"""
int climbStairs(int n) {
    if (n <= 2) return n;
    int prev = 1, cur = 2;          // ways to reach steps i-1 and i
    for (int i = 3; i <= n; i++) {
        int next = prev + cur;
        prev = cur;
        cur = next;
    }
    return cur;
}
""",
)

C(
    "Container With Most Water",
    sig="int maxArea(int* height, int heightSize)",
    ret="return 0;",
    main=_ints_main("maxArea"),
    solution=r"""
int maxArea(int* height, int heightSize) {
    int left = 0, right = heightSize - 1, best = 0;
    while (left < right) {
        int h = height[left] < height[right] ? height[left] : height[right];
        int area = h * (right - left);
        if (area > best) best = area;
        // Moving the taller side can never help, so move the shorter one.
        if (height[left] < height[right]) left++;
        else right--;
    }
    return best;
}
""",
)

C(
    "Contains Duplicate",
    sig="bool containsDuplicate(int* nums, int numsSize)",
    ret="return false;",
    main=_ints_main("containsDuplicate", "bool"),
    solution=r"""
static int compareInts(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (x > y) - (x < y);
}

bool containsDuplicate(int* nums, int numsSize) {
    if (numsSize < 2) return false;
    // Sort a copy (the caller's array stays untouched); duplicates end up adjacent.
    int *sorted = malloc(sizeof(int) * numsSize);
    memcpy(sorted, nums, sizeof(int) * numsSize);
    qsort(sorted, numsSize, sizeof(int), compareInts);
    bool found = false;
    for (int i = 1; i < numsSize && !found; i++) {
        found = sorted[i] == sorted[i - 1];
    }
    free(sorted);
    return found;
}
""",
)

C(
    "Continuous Subarray Sum",
    sig="bool checkSubarraySum(int* nums, int numsSize, int k)",
    ret="return false;",
    main="""
int n = 0;
int *nums = drv_ints(drv_line(0), &n);
int k = drv_int(drv_line(1));
drv_print_bool(checkSubarraySum(nums, n, k));
free(nums);
""",
    solution=INT_MAP + r"""
bool checkSubarraySum(int* nums, int numsSize, int k) {
    if (numsSize < 2) return false;
    // Two prefix sums with the same remainder mod k enclose a subarray whose sum is a multiple of k.
    IntMap *firstIndex = mapCreate(numsSize + 1);   // remainder -> earliest prefix index
    mapPut(firstIndex, 0, -1);
    bool found = false;
    int sum = 0;
    for (int i = 0; i < numsSize && !found; i++) {
        sum += nums[i];
        if (k != 0) sum %= k;
        int seenAt;
        if (mapGet(firstIndex, sum, &seenAt)) {
            found = i - seenAt > 1;                 // the subarray needs at least two elements
        } else {
            mapPut(firstIndex, sum, i);
        }
    }
    mapFree(firstIndex);
    return found;
}
""",
)

C(
    "Count Primes",
    sig="int countPrimes(int n)",
    ret="return 0;",
    note="Plain value in, plain value out. Free any scratch memory you allocate.",
    main=_int_main("countPrimes"),
    solution=r"""
int countPrimes(int n) {
    if (n < 3) return 0;
    // Sieve of Eratosthenes over [0, n).
    bool *composite = calloc(n, sizeof(bool));
    int count = 0;
    for (int i = 2; i < n; i++) {
        if (composite[i]) continue;
        count++;
        for (long long j = (long long) i * i; j < n; j += i) composite[j] = true;
    }
    free(composite);
    return count;
}
""",
)

C(
    "Count of Smaller Numbers After Self",
    sig="int* countOfSmallerNumbersAfterSelf(int* nums, int numsSize, int* returnSize)",
    ret="*returnSize = 0;\n    return NULL;",
    note=NOTE_RET_ARRAY,
    main=_ints_array_main("countOfSmallerNumbersAfterSelf"),
    solution=r"""
// Merge sort on indexes. When an element of the left half is merged, every element of the
// right half that was already merged is smaller than it and originally stood to its right.
static void sortAndCount(const int *nums, int *idx, int *tmp, int *counts, int lo, int hi) {
    if (hi - lo <= 1) return;
    int mid = lo + (hi - lo) / 2;
    sortAndCount(nums, idx, tmp, counts, lo, mid);
    sortAndCount(nums, idx, tmp, counts, mid, hi);
    int i = lo, j = mid, k = lo;
    while (i < mid) {
        while (j < hi && nums[idx[j]] < nums[idx[i]]) tmp[k++] = idx[j++];
        counts[idx[i]] += j - mid;
        tmp[k++] = idx[i++];
    }
    while (j < hi) tmp[k++] = idx[j++];
    memcpy(idx + lo, tmp + lo, sizeof(int) * (hi - lo));
}

int* countOfSmallerNumbersAfterSelf(int* nums, int numsSize, int* returnSize) {
    *returnSize = numsSize;
    int *counts = calloc(numsSize > 0 ? numsSize : 1, sizeof(int));
    if (numsSize == 0) return counts;
    int *idx = malloc(sizeof(int) * numsSize);
    int *tmp = malloc(sizeof(int) * numsSize);
    for (int i = 0; i < numsSize; i++) idx[i] = i;
    sortAndCount(nums, idx, tmp, counts, 0, numsSize);
    free(idx);
    free(tmp);
    return counts;
}
""",
)

C(
    "Find Minimum in Rotated Sorted Array",
    sig="int findMin(int* nums, int numsSize)",
    ret="return 0;",
    main=_ints_main("findMin"),
    solution=r"""
int findMin(int* nums, int numsSize) {
    int lo = 0, hi = numsSize - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] > nums[hi]) lo = mid + 1;   // the minimum is to the right of mid
        else hi = mid;                            // mid could be the minimum
    }
    return nums[lo];
}
""",
)

C(
    "Happy Number",
    sig="bool isHappy(int n)",
    ret="return false;",
    note="Plain value in, plain value out: nothing to allocate or free.",
    main=_int_main("isHappy", "bool"),
    solution=r"""
static int digitSquareSum(int n) {
    int sum = 0;
    while (n > 0) {
        int d = n % 10;
        sum += d * d;
        n /= 10;
    }
    return sum;
}

bool isHappy(int n) {
    // Floyd's cycle detection: the sequence either reaches 1 or loops forever.
    int slow = n, fast = digitSquareSum(n);
    while (fast != 1 && slow != fast) {
        slow = digitSquareSum(slow);
        fast = digitSquareSum(digitSquareSum(fast));
    }
    return fast == 1;
}
""",
)

C(
    "House Robber",
    sig="int rob(int* nums, int numsSize)",
    ret="return 0;",
    main=_ints_main("rob"),
    solution=r"""
int rob(int* nums, int numsSize) {
    int skipPrev = 0;   // best total up to house i-2
    int best = 0;       // best total up to house i-1
    for (int i = 0; i < numsSize; i++) {
        int take = skipPrev + nums[i];
        skipPrev = best;
        if (take > best) best = take;
    }
    return best;
}
""",
)

C(
    "Isomorphic Strings",
    sig="bool isIsomorphic(char* s, char* t)",
    ret="return false;",
    main="""
char *s = drv_trim(drv_line(0));
char *t = drv_trim(drv_line(1));
drv_print_bool(isIsomorphic(s, t));
free(s);
free(t);
""",
    solution=r"""
bool isIsomorphic(char* s, char* t) {
    if (strlen(s) != strlen(t)) return false;
    // Mapping in both directions; 0 means "not mapped yet".
    unsigned char sToT[256] = {0}, tToS[256] = {0};
    for (int i = 0; s[i] != '\0'; i++) {
        unsigned char a = (unsigned char) s[i], b = (unsigned char) t[i];
        if (sToT[a] == 0 && tToS[b] == 0) {
            sToT[a] = b;
            tToS[b] = a;
        } else if (sToT[a] != b || tToS[b] != a) {
            return false;
        }
    }
    return true;
}
""",
)

C(
    "Jump Game",
    sig="bool canJump(int* nums, int numsSize)",
    ret="return false;",
    main=_ints_main("canJump", "bool"),
    solution=r"""
bool canJump(int* nums, int numsSize) {
    int farthest = 0;                      // farthest index reachable so far
    for (int i = 0; i < numsSize; i++) {
        if (i > farthest) return false;    // stuck before reaching i
        if (i + nums[i] > farthest) farthest = i + nums[i];
    }
    return true;
}
""",
)

C(
    "Jump Game II",
    sig="int jump(int* nums, int numsSize)",
    ret="return 0;",
    main=_ints_main("jump"),
    solution=r"""
int jump(int* nums, int numsSize) {
    int jumps = 0;
    int currentEnd = 0;   // last index reachable with `jumps` jumps
    int farthest = 0;     // last index reachable with one more jump
    for (int i = 0; i < numsSize - 1; i++) {
        if (i + nums[i] > farthest) farthest = i + nums[i];
        if (i == currentEnd) {
            jumps++;
            currentEnd = farthest;
        }
    }
    return jumps;
}
""",
)

C(
    "Largest Rectangle in Histogram",
    sig="int largestRectangleInHistogram(int* heights, int heightsSize)",
    ret="return 0;",
    main=_ints_main("largestRectangleInHistogram"),
    solution=r"""
int largestRectangleInHistogram(int* heights, int heightsSize) {
    // Stack of bar indexes with increasing heights. A bar is popped when a lower bar arrives:
    // that lower bar is its right boundary and the new stack top is its left boundary.
    int *stack = malloc(sizeof(int) * (heightsSize + 1));
    int top = 0, best = 0;
    for (int i = 0; i <= heightsSize; i++) {
        while (top > 0 && (i == heightsSize || heights[stack[top - 1]] >= heights[i])) {
            int h = heights[stack[--top]];
            int left = top > 0 ? stack[top - 1] : -1;
            int area = h * (i - left - 1);
            if (area > best) best = area;
        }
        stack[top++] = i;
    }
    free(stack);
    return best;
}
""",
)

C(
    "Longest Increasing Subsequence",
    sig="int longestIncreasingSubsequence(int* nums, int numsSize)",
    ret="return 0;",
    main=_ints_main("longestIncreasingSubsequence"),
    solution=r"""
int longestIncreasingSubsequence(int* nums, int numsSize) {
    if (numsSize == 0) return 0;
    // tails[len - 1] = smallest possible tail of an increasing subsequence of length len.
    int *tails = malloc(sizeof(int) * numsSize);
    int size = 0;
    for (int i = 0; i < numsSize; i++) {
        int lo = 0, hi = size;             // first position whose tail is >= nums[i]
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (tails[mid] < nums[i]) lo = mid + 1;
            else hi = mid;
        }
        tails[lo] = nums[i];
        if (lo == size) size++;
    }
    free(tails);
    return size;
}
""",
)

C(
    "Maximum Product Subarray",
    sig="int maxProduct(int* nums, int numsSize)",
    ret="return 0;",
    main=_ints_main("maxProduct"),
    solution=r"""
int maxProduct(int* nums, int numsSize) {
    if (numsSize == 0) return 0;
    // Track both the largest and the smallest product ending here:
    // a negative number turns the smallest into the largest.
    int best = nums[0], maxHere = nums[0], minHere = nums[0];
    for (int i = 1; i < numsSize; i++) {
        int x = nums[i];
        if (x < 0) {
            int swap = maxHere;
            maxHere = minHere;
            minHere = swap;
        }
        maxHere = maxHere * x > x ? maxHere * x : x;
        minHere = minHere * x < x ? minHere * x : x;
        if (maxHere > best) best = maxHere;
    }
    return best;
}
""",
)

C(
    "Maximum Subarray",
    sig="int maxSubArray(int* nums, int numsSize)",
    ret="return 0;",
    main=_ints_main("maxSubArray"),
    solution=r"""
int maxSubArray(int* nums, int numsSize) {
    if (numsSize == 0) return 0;
    // Kadane: the best subarray ending at i either extends the previous one or starts fresh.
    int best = nums[0], current = nums[0];
    for (int i = 1; i < numsSize; i++) {
        current = current > 0 ? current + nums[i] : nums[i];
        if (current > best) best = current;
    }
    return best;
}
""",
)

C(
    "Maximum XOR of Two Numbers in an Array",
    sig="int maximumXorOfTwoNumbersInAnArray(int* nums, int numsSize)",
    ret="return 0;",
    main=_ints_main("maximumXorOfTwoNumbersInAnArray"),
    solution=r"""
#define BITS 32

// Binary trie over the 32 bits of each number, stored in one flat array of nodes.
typedef struct {
    int child[2];   // index of the child node, 0 = none (node 0 is the root)
} BitNode;

int maximumXorOfTwoNumbersInAnArray(int* nums, int numsSize) {
    if (numsSize == 0) return 0;
    BitNode *trie = calloc((size_t) numsSize * BITS + 1, sizeof(BitNode));
    int nodeCount = 1;
    for (int i = 0; i < numsSize; i++) {
        int node = 0;
        for (int b = BITS - 1; b >= 0; b--) {
            int bit = ((unsigned) nums[i] >> b) & 1;
            if (trie[node].child[bit] == 0) trie[node].child[bit] = nodeCount++;
            node = trie[node].child[bit];
        }
    }
    int best = 0;
    for (int i = 0; i < numsSize; i++) {
        int node = 0;
        unsigned xorValue = 0;
        for (int b = BITS - 1; b >= 0; b--) {
            int bit = ((unsigned) nums[i] >> b) & 1;
            // Every lower bit should differ. The sign bit should match instead, so that
            // the XOR stays non-negative (this only matters when negatives are present).
            int want = b == BITS - 1 ? bit : bit ^ 1;
            if (trie[node].child[want] == 0) want ^= 1;
            if (want != bit) xorValue |= 1u << b;
            node = trie[node].child[want];
        }
        if ((xorValue >> (BITS - 1)) == 0 && (int) xorValue > best) best = (int) xorValue;
    }
    free(trie);
    return best;
}
""",
)

C(
    "Missing Number",
    sig="int missingNumber(int* nums, int numsSize)",
    ret="return 0;",
    main=_ints_main("missingNumber"),
    solution=r"""
int missingNumber(int* nums, int numsSize) {
    // Sum of 0..n minus the sum of the array leaves the missing value.
    int missing = numsSize * (numsSize + 1) / 2;
    for (int i = 0; i < numsSize; i++) missing -= nums[i];
    return missing;
}
""",
)

C(
    "N-Queens II",
    sig="int nQueensIi(int n)",
    ret="return 0;",
    note="Plain value in, plain value out. Free any scratch memory you allocate.",
    main=_int_main("nQueensIi"),
    solution=r"""
// Bitmask backtracking: `cols`, `diag1` and `diag2` hold the squares of the current row that
// are attacked by the queens already placed.
static int place(int n, int row, unsigned cols, unsigned diag1, unsigned diag2) {
    if (row == n) return 1;
    int count = 0;
    unsigned all = (1u << n) - 1;
    unsigned free_ = all & ~(cols | diag1 | diag2);
    while (free_ != 0) {
        unsigned bit = free_ & (~free_ + 1);   // lowest free square
        free_ ^= bit;
        count += place(n, row + 1, cols | bit, ((diag1 | bit) << 1) & all, (diag2 | bit) >> 1);
    }
    return count;
}

int nQueensIi(int n) {
    if (n <= 0 || n > 16) return 0;
    return place(n, 0, 0, 0, 0);
}
""",
)

C(
    "Number of 1 Bits",
    sig="int hammingWeight(int n)",
    ret="return 0;",
    note="Plain value in, plain value out: nothing to allocate or free.",
    main=_int_main("hammingWeight"),
    solution=r"""
int hammingWeight(int n) {
    unsigned bits = (unsigned) n;
    int count = 0;
    while (bits != 0) {
        bits &= bits - 1;   // clears the lowest set bit
        count++;
    }
    return count;
}
""",
)

C(
    "Partition Equal Subset Sum",
    sig="bool partitionEqualSubsetSum(int* nums, int numsSize)",
    ret="return false;",
    main=_ints_main("partitionEqualSubsetSum", "bool"),
    solution=r"""
bool partitionEqualSubsetSum(int* nums, int numsSize) {
    // Subset sums lie in [lo, hi]: lo adds up the negative values, hi the positive ones.
    int total = 0, lo = 0, hi = 0;
    for (int i = 0; i < numsSize; i++) {
        total += nums[i];
        if (nums[i] < 0) lo += nums[i];
        else hi += nums[i];
    }
    if (total % 2 != 0) return false;
    int target = total / 2;
    if (target < lo || target > hi) return false;

    // reach[s - lo] is true when some subset sums to s (0/1 knapsack).
    bool *reach = calloc((size_t) (hi - lo) + 1, sizeof(bool));
    reach[0 - lo] = true;
    for (int i = 0; i < numsSize; i++) {
        int v = nums[i];
        if (v >= 0) {
            // Go downwards so each value is used at most once.
            for (int s = hi; s - v >= lo; s--) reach[s - lo] = reach[s - lo] || reach[s - v - lo];
        } else {
            for (int s = lo; s - v <= hi; s++) reach[s - lo] = reach[s - lo] || reach[s - v - lo];
        }
    }
    bool answer = reach[target - lo];
    free(reach);
    return answer;
}
""",
)

C(
    "Plus One",
    sig="int* plusOne(int* digits, int digitsSize, int* returnSize)",
    ret="*returnSize = 0;\n    return NULL;",
    note=NOTE_RET_ARRAY,
    main=_ints_array_main("plusOne"),
    solution=r"""
int* plusOne(int* digits, int digitsSize, int* returnSize) {
    // One extra slot in front in case the carry runs through every digit (999 -> 1000).
    int *result = malloc(sizeof(int) * (digitsSize + 1));
    int carry = 1;
    for (int i = digitsSize - 1; i >= 0; i--) {
        int sum = digits[i] + carry;
        result[i + 1] = sum % 10;
        carry = sum / 10;
    }
    if (carry > 0) {
        result[0] = carry;
        *returnSize = digitsSize + 1;
    } else {
        memmove(result, result + 1, sizeof(int) * digitsSize);
        *returnSize = digitsSize;
    }
    return result;
}
""",
)

C(
    "Product of Array Except Self",
    sig="int* productExceptSelf(int* nums, int numsSize, int* returnSize)",
    ret="*returnSize = 0;\n    return NULL;",
    note=NOTE_RET_ARRAY,
    main=_ints_array_main("productExceptSelf"),
    solution=r"""
int* productExceptSelf(int* nums, int numsSize, int* returnSize) {
    *returnSize = numsSize;
    int *result = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    // First pass: result[i] = product of everything to the left of i.
    int product = 1;
    for (int i = 0; i < numsSize; i++) {
        result[i] = product;
        product *= nums[i];
    }
    // Second pass: multiply by the product of everything to the right of i.
    product = 1;
    for (int i = numsSize - 1; i >= 0; i--) {
        result[i] *= product;
        product *= nums[i];
    }
    return result;
}
""",
)

C(
    "Remove Duplicates from Sorted Array",
    sig="int removeDuplicates(int* nums, int numsSize)",
    ret="return 0;",
    note="Compact nums in place and return the number of unique values; the judge owns nums.",
    main=_ints_main("removeDuplicates"),
    solution=r"""
int removeDuplicates(int* nums, int numsSize) {
    if (numsSize == 0) return 0;
    int unique = 1;                        // nums[0..unique-1] holds the distinct values
    for (int i = 1; i < numsSize; i++) {
        if (nums[i] != nums[i - 1]) nums[unique++] = nums[i];
    }
    return unique;
}
""",
)

C(
    "Search Insert Position",
    sig="int searchInsert(int* nums, int numsSize, int target)",
    ret="return 0;",
    main=_ints_target_main("searchInsert"),
    solution=r"""
int searchInsert(int* nums, int numsSize, int target) {
    // Lower bound: first index whose value is >= target.
    int lo = 0, hi = numsSize;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] < target) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}
""",
)

C(
    "Search in Rotated Sorted Array",
    sig="int search(int* nums, int numsSize, int target)",
    ret="return -1;",
    main=_ints_target_main("search"),
    solution=r"""
int search(int* nums, int numsSize, int target) {
    int lo = 0, hi = numsSize - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] == target) return mid;
        if (nums[lo] <= nums[mid]) {
            // The left half is sorted.
            if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
            else lo = mid + 1;
        } else {
            // The right half is sorted.
            if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
            else hi = mid - 1;
        }
    }
    return -1;
}
""",
)

C(
    "Single Number",
    sig="int singleNumber(int* nums, int numsSize)",
    ret="return 0;",
    main=_ints_main("singleNumber"),
    solution=r"""
int singleNumber(int* nums, int numsSize) {
    // x ^ x == 0, so every pair cancels and only the single value remains.
    int result = 0;
    for (int i = 0; i < numsSize; i++) result ^= nums[i];
    return result;
}
""",
)

C(
    "Sqrt(x)",
    sig="int mySqrt(int x)",
    ret="return 0;",
    note="Plain value in, plain value out: nothing to allocate or free.",
    main=_int_main("mySqrt"),
    solution=r"""
int mySqrt(int x) {
    if (x < 2) return x;
    // Binary search for the largest r with r * r <= x.
    int lo = 1, hi = x / 2, answer = 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if ((long long) mid * mid <= x) {
            answer = mid;
            lo = mid + 1;
        } else {
            hi = mid - 1;
        }
    }
    return answer;
}
""",
)

C(
    "Squares of a Sorted Array",
    sig="int* sortedSquares(int* nums, int numsSize, int* returnSize)",
    ret="*returnSize = 0;\n    return NULL;",
    note=NOTE_RET_ARRAY,
    main=_ints_array_main("sortedSquares"),
    solution=r"""
int* sortedSquares(int* nums, int numsSize, int* returnSize) {
    *returnSize = numsSize;
    int *result = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    // The largest square is always at one of the two ends: fill the result from the back.
    int left = 0, right = numsSize - 1;
    for (int pos = numsSize - 1; pos >= 0; pos--) {
        int a = nums[left] * nums[left], b = nums[right] * nums[right];
        if (a > b) {
            result[pos] = a;
            left++;
        } else {
            result[pos] = b;
            right--;
        }
    }
    return result;
}
""",
)

C(
    "Trapping Rain Water",
    sig="int trappingRainWater(int* height, int heightSize)",
    ret="return 0;",
    main=_ints_main("trappingRainWater"),
    solution=r"""
int trappingRainWater(int* height, int heightSize) {
    int left = 0, right = heightSize - 1;
    int leftMax = 0, rightMax = 0, water = 0;
    while (left < right) {
        // The lower side is bounded by its own running maximum.
        if (height[left] < height[right]) {
            if (height[left] >= leftMax) leftMax = height[left];
            else water += leftMax - height[left];
            left++;
        } else {
            if (height[right] >= rightMax) rightMax = height[right];
            else water += rightMax - height[right];
            right--;
        }
    }
    return water;
}
""",
)

C(
    "Two Sum",
    sig="int* twoSum(int* nums, int numsSize, int target, int* returnSize)",
    ret="*returnSize = 0;\n    return NULL;",
    note=NOTE_RET_ARRAY,
    main=_ints_array_main("twoSum", "target, "),
    solution=INT_MAP + r"""
int* twoSum(int* nums, int numsSize, int target, int* returnSize) {
    IntMap *indexOf = mapCreate(numsSize);   // value -> index of an earlier element
    int *result = NULL;
    *returnSize = 0;
    for (int i = 0; i < numsSize; i++) {
        int j;
        if (mapGet(indexOf, target - nums[i], &j)) {
            result = malloc(sizeof(int) * 2);
            result[0] = j;
            result[1] = i;
            *returnSize = 2;
            break;
        }
        mapPut(indexOf, nums[i], i);
    }
    mapFree(indexOf);
    return result;
}
""",
)

C(
    "Two Sum II - Input Array Is Sorted",
    sig="int* twoSum(int* numbers, int numbersSize, int target, int* returnSize)",
    ret="*returnSize = 0;\n    return NULL;",
    note=NOTE_RET_ARRAY + "\nThe two indexes are 1-based.",
    main=_ints_array_main("twoSum", "target, "),
    solution=r"""
int* twoSum(int* numbers, int numbersSize, int target, int* returnSize) {
    *returnSize = 0;
    int left = 0, right = numbersSize - 1;
    while (left < right) {
        int sum = numbers[left] + numbers[right];
        if (sum == target) {
            int *result = malloc(sizeof(int) * 2);
            result[0] = left + 1;          // the answer is 1-indexed
            result[1] = right + 1;
            *returnSize = 2;
            return result;
        }
        if (sum < target) left++;
        else right--;
    }
    return NULL;
}
""",
)

C(
    "Unique Binary Search Trees",
    sig="int uniqueBinarySearchTrees(int n)",
    ret="return 0;",
    note="Plain value in, plain value out. Free any scratch memory you allocate.",
    main=_int_main("uniqueBinarySearchTrees"),
    solution=r"""
int uniqueBinarySearchTrees(int n) {
    if (n < 0) return 0;
    // trees[k] = number of BSTs with k nodes: pick the root, multiply the two subtree counts.
    int *trees = calloc((size_t) n + 2, sizeof(int));
    trees[0] = trees[1] = 1;
    for (int nodes = 2; nodes <= n; nodes++) {
        for (int left = 0; left < nodes; left++) {
            trees[nodes] += trees[left] * trees[nodes - 1 - left];
        }
    }
    int answer = trees[n];
    free(trees);
    return answer;
}
""",
)

C(
    "Unique Paths",
    sig="int uniquePaths(int m, int n)",
    ret="return 0;",
    note="Plain values in, plain value out. Free any scratch memory you allocate.",
    main="""
printf("%d\\n", uniquePaths(drv_int(drv_line(0)), drv_int(drv_line(1))));
""",
    solution=r"""
int uniquePaths(int m, int n) {
    if (m <= 0 || n <= 0) return 0;
    // row[c] = number of paths to column c of the current row (rolling 1-D DP).
    int *row = malloc(sizeof(int) * n);
    for (int c = 0; c < n; c++) row[c] = 1;
    for (int r = 1; r < m; r++) {
        for (int c = 1; c < n; c++) row[c] += row[c - 1];
    }
    int answer = row[n - 1];
    free(row);
    return answer;
}
""",
)

C(
    "Valid Palindrome",
    sig="bool isPalindrome(char* s)",
    ret="return false;",
    main="""
char *s = drv_trim(drv_line(0));
drv_print_bool(isPalindrome(s));
free(s);
""",
    solution=r"""
bool isPalindrome(char* s) {
    int left = 0, right = (int) strlen(s) - 1;
    while (left < right) {
        // Skip everything that is not a letter or a digit.
        if (!isalnum((unsigned char) s[left])) {
            left++;
        } else if (!isalnum((unsigned char) s[right])) {
            right--;
        } else {
            if (tolower((unsigned char) s[left]) != tolower((unsigned char) s[right])) return false;
            left++;
            right--;
        }
    }
    return true;
}
""",
)

# ------------------------------------------------------------------------------------------
# Problems that also have a C# contract (same input/output format).
# ------------------------------------------------------------------------------------------

C(
    "Decode Ways",
    sig="int decodeWays(char* s)",
    ret="return 0;",
    main="""
char *s = drv_trim(drv_line(0));
printf("%d\\n", decodeWays(s));
free(s);
""",
    solution=r"""
int decodeWays(char* s) {
    int n = (int) strlen(s);
    if (n == 0 || s[0] == '0') return 0;
    int prev2 = 1;   // ways to decode s[0..i-2]
    int prev1 = 1;   // ways to decode s[0..i-1]
    for (int i = 1; i < n; i++) {
        int ways = 0;
        if (s[i] != '0') ways += prev1;                       // s[i] on its own
        int two = (s[i - 1] - '0') * 10 + (s[i] - '0');
        if (two >= 10 && two <= 26) ways += prev2;            // s[i-1..i] as one letter
        prev2 = prev1;
        prev1 = ways;
    }
    return prev1;
}
""",
)

C(
    "Longest Palindromic Substring",
    sig="char* longestPalindrome(char* s)",
    ret='return "";',
    note=NOTE_RET_STRING,
    main="""
char *s = drv_trim(drv_line(0));
char *res = longestPalindrome(s);
puts(res ? res : "");
""",
    solution=r"""
// Length of the longest palindrome centred between left and right (left == right for odd lengths).
static int expand(const char *s, int n, int left, int right) {
    while (left >= 0 && right < n && s[left] == s[right]) {
        left--;
        right++;
    }
    return right - left - 1;
}

char* longestPalindrome(char* s) {
    int n = (int) strlen(s);
    int start = 0, maxLen = n > 0 ? 1 : 0;
    for (int i = 0; i < n; i++) {
        int odd = expand(s, n, i, i);
        int even = expand(s, n, i, i + 1);
        int len = odd > even ? odd : even;
        if (len > maxLen) {
            maxLen = len;
            start = i - (len - 1) / 2;
        }
    }
    char *result = malloc(maxLen + 1);
    memcpy(result, s + start, maxLen);
    result[maxLen] = '\0';
    return result;
}
""",
)

C(
    "Longest Substring Without Repeating Characters",
    sig="int lengthOfLongestSubstring(char* s)",
    ret="return 0;",
    main="""
char *s = drv_trim(drv_line(0));
printf("%d\\n", lengthOfLongestSubstring(s));
free(s);
""",
    solution=r"""
int lengthOfLongestSubstring(char* s) {
    int lastSeen[256];                 // index of the last occurrence of each character, or -1
    for (int c = 0; c < 256; c++) lastSeen[c] = -1;
    int best = 0, windowStart = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        unsigned char c = (unsigned char) s[i];
        // A repeat inside the window moves the window start just past the previous occurrence.
        if (lastSeen[c] >= windowStart) windowStart = lastSeen[c] + 1;
        lastSeen[c] = i;
        if (i - windowStart + 1 > best) best = i - windowStart + 1;
    }
    return best;
}
""",
)

C(
    "Move Zeroes",
    sig="void moveZeroes(int* nums, int numsSize)",
    note=NOTE_INPLACE,
    main="""
int n = 0;
int *nums = drv_ints(drv_line(0), &n);
moveZeroes(nums, n);
drv_print_ints(nums, n);
free(nums);
""",
    solution=r"""
void moveZeroes(int* nums, int numsSize) {
    int write = 0;                               // next slot for a non-zero value
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] != 0) nums[write++] = nums[i];
    }
    while (write < numsSize) nums[write++] = 0;  // the rest are the zeroes
}
""",
)

C(
    "Palindromic Substrings",
    sig="int palindromicSubstrings(char* s)",
    ret="return 0;",
    main="""
char *s = drv_trim(drv_line(0));
printf("%d\\n", palindromicSubstrings(s));
free(s);
""",
    solution=r"""
// Number of palindromes obtained by growing outwards from the given centre.
static int countFromCentre(const char *s, int n, int left, int right) {
    int count = 0;
    while (left >= 0 && right < n && s[left] == s[right]) {
        count++;
        left--;
        right++;
    }
    return count;
}

int palindromicSubstrings(char* s) {
    int n = (int) strlen(s);
    int total = 0;
    for (int i = 0; i < n; i++) {
        total += countFromCentre(s, n, i, i);       // odd length
        total += countFromCentre(s, n, i, i + 1);   // even length
    }
    return total;
}
""",
)

C(
    "Reverse Words in a String",
    sig="char* reverseWords(char* s)",
    ret='return "";',
    note=NOTE_RET_STRING,
    main="""
char *s = drv_trim(drv_line(0));
char *res = reverseWords(s);
puts(res ? res : "");
""",
    solution=r"""
char* reverseWords(char* s) {
    int n = (int) strlen(s);
    char *result = malloc(n + 1);
    int len = 0;
    // Walk the words from the last one to the first and append them separated by one space.
    int end = n;
    while (end > 0) {
        while (end > 0 && s[end - 1] == ' ') end--;          // skip spaces after the word
        if (end == 0) break;
        int start = end;
        while (start > 0 && s[start - 1] != ' ') start--;    // find the start of the word
        if (len > 0) result[len++] = ' ';
        memcpy(result + len, s + start, end - start);
        len += end - start;
        end = start;
    }
    result[len] = '\0';
    return result;
}
""",
)

C(
    "Rotate Array",
    sig="void rotate(int* nums, int numsSize, int k)",
    note=NOTE_INPLACE,
    main="""
int n = 0;
int *nums = drv_ints(drv_line(0), &n);
int k = drv_int(drv_line(1));
rotate(nums, n, k);
drv_print_ints(nums, n);
free(nums);
""",
    solution=r"""
static void reverseRange(int *nums, int left, int right) {
    while (left < right) {
        int tmp = nums[left];
        nums[left++] = nums[right];
        nums[right--] = tmp;
    }
}

void rotate(int* nums, int numsSize, int k) {
    if (numsSize == 0) return;
    k %= numsSize;
    if (k <= 0) return;
    // Reverse everything, then put each of the two parts back in order.
    reverseRange(nums, 0, numsSize - 1);
    reverseRange(nums, 0, k - 1);
    reverseRange(nums, k, numsSize - 1);
}
""",
)

C(
    "Sort Colors",
    sig="void sortColors(int* nums, int numsSize)",
    note=NOTE_INPLACE,
    main="""
int n = 0;
int *nums = drv_ints(drv_line(0), &n);
sortColors(nums, n);
drv_print_ints(nums, n);
free(nums);
""",
    solution=r"""
static void swapInts(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

void sortColors(int* nums, int numsSize) {
    // Dutch national flag: [0, low) are 0s, [low, mid) are 1s, (high, end] are 2s.
    int low = 0, mid = 0, high = numsSize - 1;
    while (mid <= high) {
        if (nums[mid] == 0) {
            swapInts(&nums[low++], &nums[mid++]);
        } else if (nums[mid] == 1) {
            mid++;
        } else {
            swapInts(&nums[mid], &nums[high--]);
        }
    }
}
""",
)

C(
    "Valid Anagram",
    sig="bool isAnagram(char* s, char* t)",
    ret="return false;",
    main="""
char *s = drv_trim(drv_line(0));
char *t = drv_trim(drv_line(1));
drv_print_bool(isAnagram(s, t));
free(s);
free(t);
""",
    solution=r"""
bool isAnagram(char* s, char* t) {
    int counts[256] = {0};
    for (int i = 0; s[i] != '\0'; i++) counts[(unsigned char) s[i]]++;
    for (int i = 0; t[i] != '\0'; i++) counts[(unsigned char) t[i]]--;
    // Every character must be used exactly as often in both strings.
    for (int c = 0; c < 256; c++) {
        if (counts[c] != 0) return false;
    }
    return true;
}
""",
)
