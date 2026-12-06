"""C contracts, part B: searching, DP, strings, linked lists, trees and matrices (see c_contracts.py)."""
from c_contracts import (
    C,
    LIST_NODE_DOC,
    NOTE_ARGS,
    NOTE_INPLACE,
    NOTE_NODES,
    NOTE_RET_ARRAY,
    NOTE_RET_STRING,
    TREE_NODE_DOC,
)
from c_contract_defs_a import INT_MAP

NOTE_MATRIX = (
    "matrix has matrixSize rows; row i has matrixColSize[i] values.\n"
    "The judge owns the matrix: read it, do not free it."
)
NOTE_MATRIX_INPLACE = (
    "matrix has matrixSize rows; row i has matrixColSize[i] values.\n"
    "Modify it in place; the judge owns it and prints it afterwards."
)
NOTE_TREE = "The judge owns the tree: read it, do not free it."

# ------------------------------------------------------------------------------------------
# Arrays, numbers, DP
# ------------------------------------------------------------------------------------------

C(
    "Coin Change",
    sig="int coinChange(int* coins, int coinsSize, int amount)",
    ret="return -1;",
    main="""
int n = 0;
int *coins = drv_ints(drv_line(0), &n);
int amount = drv_int(drv_line(1));
printf("%d\\n", coinChange(coins, n, amount));
free(coins);
""",
    solution=r"""
int coinChange(int* coins, int coinsSize, int amount) {
    if (amount < 0) return -1;
    // fewest[a] = fewest coins that add up to a; amount + 1 stands for "impossible".
    int *fewest = malloc(sizeof(int) * ((size_t) amount + 1));
    fewest[0] = 0;
    for (int a = 1; a <= amount; a++) {
        fewest[a] = amount + 1;
        for (int i = 0; i < coinsSize; i++) {
            int coin = coins[i];
            if (coin > 0 && coin <= a && fewest[a - coin] + 1 < fewest[a]) {
                fewest[a] = fewest[a - coin] + 1;
            }
        }
    }
    int answer = fewest[amount] > amount ? -1 : fewest[amount];
    free(fewest);
    return answer;
}
""",
)

C(
    "Course Schedule",
    sig="bool courseSchedule(int numCourses, int** prerequisites, int prerequisitesSize, int* prerequisitesColSize)",
    ret="return false;",
    note="prerequisites has prerequisitesSize rows of two values [course, requiredCourse].\n" + NOTE_ARGS,
    main="""
int numCourses = drv_int(drv_line(0));
int n = 0, rows = 0, *cols = NULL;
int *flat = drv_ints(drv_line(1), &n);
int **prerequisites = drv_pairs(flat, n, &rows, &cols);
drv_print_bool(courseSchedule(numCourses, prerequisites, rows, cols));
drv_free_rows(prerequisites, rows);
free(cols);
free(flat);
""",
    solution=r"""
bool courseSchedule(int numCourses, int** prerequisites, int prerequisitesSize, int* prerequisitesColSize) {
    if (numCourses <= 0) return true;
    // Adjacency lists packed into one array: the courses unlocked by c are
    // unlocks[start[c]] .. unlocks[start[c + 1] - 1].
    int *start = calloc((size_t) numCourses + 1, sizeof(int));
    int *inDegree = calloc(numCourses, sizeof(int));
    int *unlocks = malloc(sizeof(int) * (prerequisitesSize > 0 ? prerequisitesSize : 1));
    int *fill = calloc(numCourses, sizeof(int));
    for (int i = 0; i < prerequisitesSize; i++) {
        start[prerequisites[i][1] + 1]++;
        inDegree[prerequisites[i][0]]++;
    }
    for (int c = 0; c < numCourses; c++) start[c + 1] += start[c];
    for (int i = 0; i < prerequisitesSize; i++) {
        int from = prerequisites[i][1];
        unlocks[start[from] + fill[from]++] = prerequisites[i][0];
    }

    // Kahn's algorithm: keep taking courses that have no unmet prerequisite.
    int *queue = malloc(sizeof(int) * numCourses);
    int head = 0, tail = 0;
    for (int c = 0; c < numCourses; c++) {
        if (inDegree[c] == 0) queue[tail++] = c;
    }
    while (head < tail) {
        int course = queue[head++];
        for (int e = start[course]; e < start[course + 1]; e++) {
            if (--inDegree[unlocks[e]] == 0) queue[tail++] = unlocks[e];
        }
    }
    bool allTaken = tail == numCourses;   // a cycle leaves some courses untaken

    free(start);
    free(inDegree);
    free(unlocks);
    free(fill);
    free(queue);
    return allTaken;
}
""",
)

C(
    "Edit Distance",
    sig="int editDistance(char* word1, char* word2)",
    ret="return 0;",
    main="""
int n = 0;
char **t = drv_toks(data, &n);
printf("%d\\n", editDistance(n > 0 ? t[0] : "", n > 1 ? t[1] : ""));
drv_free_toks(t, n);
""",
    solution=r"""
static int min3(int a, int b, int c) {
    int m = a < b ? a : b;
    return m < c ? m : c;
}

int editDistance(char* word1, char* word2) {
    int m = (int) strlen(word1), n = (int) strlen(word2);
    // prev[j] / cur[j]: distance between the first i-1 / i letters of word1 and the first j of word2.
    int *prev = malloc(sizeof(int) * (n + 1));
    int *cur = malloc(sizeof(int) * (n + 1));
    for (int j = 0; j <= n; j++) prev[j] = j;
    for (int i = 1; i <= m; i++) {
        cur[0] = i;
        for (int j = 1; j <= n; j++) {
            if (word1[i - 1] == word2[j - 1]) {
                cur[j] = prev[j - 1];
            } else {
                // replace, delete from word1, insert into word1
                cur[j] = 1 + min3(prev[j - 1], prev[j], cur[j - 1]);
            }
        }
        int *swap = prev;
        prev = cur;
        cur = swap;
    }
    int answer = prev[n];
    free(prev);
    free(cur);
    return answer;
}
""",
)

C(
    "Evaluate Reverse Polish Notation",
    sig="int evaluateReversePolishNotation(char** tokens, int tokensSize)",
    ret="return 0;",
    main="""
int n = 0;
char **tokens = drv_toks(data, &n);
printf("%d\\n", evaluateReversePolishNotation(tokens, n));
drv_free_toks(tokens, n);
""",
    solution=r"""
static bool isOperator(const char *token) {
    return token[1] == '\0' && strchr("+-*/", token[0]) != NULL;
}

int evaluateReversePolishNotation(char** tokens, int tokensSize) {
    int *stack = malloc(sizeof(int) * (tokensSize > 0 ? tokensSize : 1));
    int top = 0;
    for (int i = 0; i < tokensSize; i++) {
        if (!isOperator(tokens[i])) {
            stack[top++] = atoi(tokens[i]);
            continue;
        }
        int b = stack[--top];
        int a = stack[--top];
        switch (tokens[i][0]) {
            case '+': stack[top++] = a + b; break;
            case '-': stack[top++] = a - b; break;
            case '*': stack[top++] = a * b; break;
            default:  stack[top++] = a / b; break;   // C division truncates toward zero
        }
    }
    int result = top > 0 ? stack[top - 1] : 0;
    free(stack);
    return result;
}
""",
)

C(
    "Find First and Last Position of Element in Sorted Array",
    sig="int* findFirstAndLastPositionOfElementInSortedArray(int* nums, int numsSize, int target, int* returnSize)",
    ret="*returnSize = 0;\n    return NULL;",
    note=NOTE_RET_ARRAY + "\nThe answer always has two values: [first, last], or [-1, -1].",
    main="""
int n = 0, returnSize = 0;
int *nums = drv_ints(drv_line(0), &n);
int target = drv_int(drv_line(1));
int *res = findFirstAndLastPositionOfElementInSortedArray(nums, n, target, &returnSize);
drv_print_ints(res, res ? returnSize : 0);
free(res);
free(nums);
""",
    solution=r"""
// First index whose value is >= target.
static int lowerBound(const int *nums, int numsSize, long long target) {
    int lo = 0, hi = numsSize;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] < target) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}

int* findFirstAndLastPositionOfElementInSortedArray(int* nums, int numsSize, int target, int* returnSize) {
    int *result = malloc(sizeof(int) * 2);
    *returnSize = 2;
    int first = lowerBound(nums, numsSize, target);
    if (first == numsSize || nums[first] != target) {
        result[0] = result[1] = -1;
    } else {
        result[0] = first;
        result[1] = lowerBound(nums, numsSize, (long long) target + 1) - 1;
    }
    return result;
}
""",
)

C(
    "Find the Duplicate Number",
    sig="int findTheDuplicateNumber(int* nums, int numsSize)",
    ret="return 0;",
    main="""
int n = 0;
int *nums = drv_ints(data, &n);
printf("%d\\n", findTheDuplicateNumber(nums, n));
free(nums);
""",
    solution=r"""
// Floyd's cycle detection: with n + 1 values in [1, n], following i -> nums[i] must enter a
// cycle, and the entry of that cycle is the duplicated value.
int findTheDuplicateNumber(int* nums, int numsSize) {
    if (numsSize == 0) return 0;
    int slow = nums[0], fast = nums[0];
    do {
        slow = nums[slow];
        fast = nums[nums[fast]];
    } while (slow != fast);
    slow = nums[0];
    while (slow != fast) {
        slow = nums[slow];
        fast = nums[fast];
    }
    return slow;
}
""",
)

C(
    "First Bad Version",
    sig="int firstBadVersion(int n)",
    ret="return 0;",
    doc="// The API isBadVersion is defined for you.\n// bool isBadVersion(int version);\n\n",
    note="Plain value in, plain value out: nothing to allocate or free.",
    needs=("isBadVersion",),
    main="""
int n = drv_int(drv_line(0));
drv_first_bad = drv_int(drv_line(1));
printf("%d\\n", firstBadVersion(n));
""",
    solution=r"""
// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

int firstBadVersion(int n) {
    int lo = 1, hi = n;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;   // written this way to avoid overflow
        if (isBadVersion(mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
""",
)

C(
    "Kth Largest Element in an Array",
    sig="int kthLargestElementInAnArray(int* nums, int numsSize, int k)",
    ret="return 0;",
    main="""
int n = 0;
int *all = drv_ints(data, &n);
if (n == 0) { puts("0"); return 0; }
printf("%d\\n", kthLargestElementInAnArray(all, n - 1, all[n - 1]));
free(all);
""",
    solution=r"""
// Min-heap helpers: heap[0] is always the smallest value.
static void siftUp(int *heap, int i) {
    while (i > 0) {
        int parent = (i - 1) / 2;
        if (heap[parent] <= heap[i]) break;
        int tmp = heap[parent];
        heap[parent] = heap[i];
        heap[i] = tmp;
        i = parent;
    }
}

static void siftDown(int *heap, int size, int i) {
    for (;;) {
        int smallest = i, left = 2 * i + 1, right = 2 * i + 2;
        if (left < size && heap[left] < heap[smallest]) smallest = left;
        if (right < size && heap[right] < heap[smallest]) smallest = right;
        if (smallest == i) break;
        int tmp = heap[smallest];
        heap[smallest] = heap[i];
        heap[i] = tmp;
        i = smallest;
    }
}

int kthLargestElementInAnArray(int* nums, int numsSize, int k) {
    if (numsSize == 0 || k <= 0) return 0;
    // Keep the k largest values seen so far in a min-heap: its root is the k-th largest.
    int *heap = malloc(sizeof(int) * (numsSize < k ? numsSize : k));
    int size = 0;
    for (int i = 0; i < numsSize; i++) {
        if (size < k) {
            heap[size] = nums[i];
            siftUp(heap, size++);
        } else if (nums[i] > heap[0]) {
            heap[0] = nums[i];
            siftDown(heap, size, 0);
        }
    }
    int answer = heap[0];
    free(heap);
    return answer;
}
""",
)

C(
    "Longest Common Subsequence",
    sig="int longestCommonSubsequence(char* text1, char* text2)",
    ret="return 0;",
    main="""
int n = 0;
char **t = drv_toks(data, &n);
printf("%d\\n", longestCommonSubsequence(n > 0 ? t[0] : "", n > 1 ? t[1] : ""));
drv_free_toks(t, n);
""",
    solution=r"""
int longestCommonSubsequence(char* text1, char* text2) {
    int m = (int) strlen(text1), n = (int) strlen(text2);
    // prev[j] / cur[j]: LCS of the first i-1 / i letters of text1 and the first j letters of text2.
    int *prev = calloc(n + 1, sizeof(int));
    int *cur = calloc(n + 1, sizeof(int));
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            if (text1[i - 1] == text2[j - 1]) {
                cur[j] = prev[j - 1] + 1;
            } else {
                cur[j] = prev[j] > cur[j - 1] ? prev[j] : cur[j - 1];
            }
        }
        int *swap = prev;
        prev = cur;
        cur = swap;
    }
    int answer = prev[n];
    free(prev);
    free(cur);
    return answer;
}
""",
)

C(
    "Longest Consecutive Sequence",
    sig="int longestConsecutive(int* nums, int numsSize)",
    ret="return 0;",
    main="""
int n = 0;
int *nums = drv_ints(data, &n);
printf("%d\\n", longestConsecutive(nums, n));
free(nums);
""",
    solution=INT_MAP + r"""
int longestConsecutive(int* nums, int numsSize) {
    IntMap *present = mapCreate(numsSize);       // used as a set of the values
    for (int i = 0; i < numsSize; i++) mapPut(present, nums[i], 1);
    int longest = 0, unused;
    for (int i = 0; i < numsSize; i++) {
        // Only count from the first value of a run, so every run is walked once: O(n) overall.
        if (mapGet(present, nums[i] - 1, &unused)) continue;
        int length = 1;
        while (mapGet(present, nums[i] + length, &unused)) length++;
        if (length > longest) longest = length;
    }
    mapFree(present);
    return longest;
}
""",
)

C(
    "Longest Repeating Character Replacement",
    sig="int longestRepeatingCharacterReplacement(char* s, int k)",
    ret="return 0;",
    main="""
printf("%d\\n", longestRepeatingCharacterReplacement(drv_L[0], drv_int(drv_line(1))));
""",
    solution=r"""
int longestRepeatingCharacterReplacement(char* s, int k) {
    int count[256] = {0};      // character counts inside the window
    int maxCount = 0;          // highest count of a single character seen in any window so far
    int left = 0, best = 0;
    for (int right = 0; s[right] != '\0'; right++) {
        int c = ++count[(unsigned char) s[right]];
        if (c > maxCount) maxCount = c;
        // The window is valid when everything except the most frequent character fits in k.
        // A stale maxCount is fine: only a larger maxCount can produce a longer window.
        while (right - left + 1 - maxCount > k) {
            count[(unsigned char) s[left]]--;
            left++;
        }
        if (right - left + 1 > best) best = right - left + 1;
    }
    return best;
}
""",
)

C(
    "Maximum Product of Word Lengths",
    sig="int maximumProductOfWordLengths(char** words, int wordsSize)",
    ret="return 0;",
    main="""
int n = 0;
char **words = drv_toks(data, &n);
printf("%d\\n", maximumProductOfWordLengths(words, n));
drv_free_toks(words, n);
""",
    solution=r"""
// One 256-bit set of characters per word (four 64-bit blocks).
typedef struct {
    uint64_t bits[4];
} CharSet;

static bool disjoint(const CharSet *a, const CharSet *b) {
    for (int i = 0; i < 4; i++) {
        if (a->bits[i] & b->bits[i]) return false;
    }
    return true;
}

int maximumProductOfWordLengths(char** words, int wordsSize) {
    if (wordsSize < 2) return 0;
    CharSet *sets = calloc(wordsSize, sizeof(CharSet));
    int *lengths = malloc(sizeof(int) * wordsSize);
    for (int i = 0; i < wordsSize; i++) {
        lengths[i] = (int) strlen(words[i]);
        for (int j = 0; j < lengths[i]; j++) {
            unsigned char c = (unsigned char) words[i][j];
            sets[i].bits[c / 64] |= (uint64_t) 1 << (c % 64);
        }
    }
    int best = 0;
    for (int i = 0; i < wordsSize; i++) {
        for (int j = i + 1; j < wordsSize; j++) {
            if (lengths[i] * lengths[j] > best && disjoint(&sets[i], &sets[j])) {
                best = lengths[i] * lengths[j];
            }
        }
    }
    free(sets);
    free(lengths);
    return best;
}
""",
)

C(
    "Minimum Window Substring",
    sig="char* minimumWindowSubstring(char* s, char* t)",
    ret='return "";',
    note=NOTE_RET_STRING,
    main="""
int n = 0;
char **tk = drv_toks(data, &n);
char *res = minimumWindowSubstring(n > 0 ? tk[0] : "", n > 1 ? tk[1] : "");
puts(res ? res : "");
""",
    solution=r"""
char* minimumWindowSubstring(char* s, char* t) {
    int need[256] = {0};               // how many more of each character the window needs
    int missing = (int) strlen(t);     // characters of t still missing from the window
    for (int i = 0; t[i] != '\0'; i++) need[(unsigned char) t[i]]++;

    int bestStart = 0, bestLen = INT_MAX, left = 0;
    for (int right = 0; s[right] != '\0'; right++) {
        // Characters that are not needed go negative, so they never change `missing`.
        if (need[(unsigned char) s[right]]-- > 0) missing--;
        while (missing == 0) {
            if (right - left + 1 < bestLen) {
                bestLen = right - left + 1;
                bestStart = left;
            }
            // Drop the leftmost character; the window breaks when it was a needed one.
            if (++need[(unsigned char) s[left]] > 0) missing++;
            left++;
        }
    }
    if (bestLen == INT_MAX) bestLen = 0;
    char *result = malloc(bestLen + 1);
    memcpy(result, s + bestStart, bestLen);
    result[bestLen] = '\0';
    return result;
}
""",
)

C(
    "Next Permutation",
    sig="void nextPermutation(int* nums, int numsSize)",
    note=NOTE_INPLACE,
    main="""
int n = 0;
int *nums = drv_ints(data, &n);
nextPermutation(nums, n);
drv_print_ints(nums, n);
free(nums);
""",
    solution=r"""
static void swapInts(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

void nextPermutation(int* nums, int numsSize) {
    // 1. Rightmost position whose value is smaller than its successor.
    int pivot = numsSize - 2;
    while (pivot >= 0 && nums[pivot] >= nums[pivot + 1]) pivot--;
    if (pivot >= 0) {
        // 2. Swap it with the rightmost value that is larger.
        int j = numsSize - 1;
        while (nums[j] <= nums[pivot]) j--;
        swapInts(&nums[pivot], &nums[j]);
    }
    // 3. The tail is in descending order: reverse it to get the smallest arrangement.
    for (int lo = pivot + 1, hi = numsSize - 1; lo < hi; lo++, hi--) swapInts(&nums[lo], &nums[hi]);
}
""",
)

C(
    "Partition to K Equal Sum Subsets",
    sig="bool partitionToKEqualSumSubsets(int* nums, int numsSize, int k)",
    ret="return false;",
    note="The judge owns nums (you may reorder it, do not free it).",
    main="""
int n = 0;
int *all = drv_ints(data, &n);
if (n == 0) { puts("false"); return 0; }
drv_print_bool(partitionToKEqualSumSubsets(all, n - 1, all[n - 1]));
free(all);
""",
    solution=r"""
static int descending(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (y > x) - (y < x);
}

// Put nums[index..] into the buckets so that every bucket ends up at exactly `target`.
static bool place(const int *nums, int numsSize, int index, int *buckets, int k, int target) {
    if (index == numsSize) {
        for (int i = 0; i < k; i++) {
            if (buckets[i] != target) return false;
        }
        return true;
    }
    for (int i = 0; i < k; i++) {
        if (buckets[i] + nums[index] <= target) {
            buckets[i] += nums[index];
            if (place(nums, numsSize, index + 1, buckets, k, target)) return true;
            buckets[i] -= nums[index];
        }
        if (buckets[i] == 0) break;   // every empty bucket is equivalent: try only the first
    }
    return false;
}

bool partitionToKEqualSumSubsets(int* nums, int numsSize, int k) {
    int total = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    if (k <= 0 || total % k != 0) return false;
    // Placing the largest numbers first prunes the search early.
    qsort(nums, numsSize, sizeof(int), descending);
    int *buckets = calloc(k, sizeof(int));
    bool possible = place(nums, numsSize, 0, buckets, k, total / k);
    free(buckets);
    return possible;
}
""",
)

C(
    "Pow(x, n)",
    sig="double powxN(double x, int n)",
    ret="return 0.0;",
    note="Plain values in, plain value out: nothing to allocate or free.",
    main="""
int n = 0;
char **t = drv_toks(data, &n);
double x = n > 0 ? strtod(t[0], NULL) : 0.0;
int e = n > 1 ? (int) strtod(t[1], NULL) : 0;
drv_print_double(powxN(x, e));
putchar('\\n');
drv_free_toks(t, n);
""",
    solution=r"""
double powxN(double x, int n) {
    long long exp = n;             // 64 bits so that -INT_MIN does not overflow
    if (exp < 0) {
        x = 1 / x;
        exp = -exp;
    }
    // Exponentiation by squaring: O(log n) multiplications.
    double result = 1.0;
    while (exp > 0) {
        if (exp & 1) result *= x;
        x *= x;
        exp >>= 1;
    }
    return result;
}
""",
)

C(
    "Reverse Bits",
    sig="uint32_t reverseBits(uint32_t n)",
    ret="return 0;",
    note="n is a 32-bit unsigned value. Nothing to allocate or free.",
    main="""
uint32_t n = (uint32_t) strtoll(data, NULL, 10);
printf("%lu\\n", (unsigned long) reverseBits(n));
""",
    solution=r"""
uint32_t reverseBits(uint32_t n) {
    uint32_t result = 0;
    for (int i = 0; i < 32; i++) {
        result = (result << 1) | (n & 1);   // append the lowest bit of n
        n >>= 1;
    }
    return result;
}
""",
)

C(
    "Reverse String",
    sig="void reverseString(char* s, int sSize)",
    note="s holds sSize characters and is NOT NUL-terminated.\n" + NOTE_INPLACE,
    main="""
int n = 0;
char **t = drv_toks(data, &n);
char *s = drv_alloc((size_t) n);
for (int i = 0; i < n; i++) s[i] = t[i][0];
reverseString(s, n);
for (int i = 0; i < n; i++) { if (i) putchar(' '); putchar(s[i]); }
putchar('\\n');
free(s);
drv_free_toks(t, n);
""",
    solution=r"""
void reverseString(char* s, int sSize) {
    for (int left = 0, right = sSize - 1; left < right; left++, right--) {
        char tmp = s[left];
        s[left] = s[right];
        s[right] = tmp;
    }
}
""",
)

C(
    "Sliding Window Maximum",
    sig="int* slidingWindowMaximum(int* nums, int numsSize, int k, int* returnSize)",
    ret="*returnSize = 0;\n    return NULL;",
    note=NOTE_RET_ARRAY,
    main="""
int n = 0, returnSize = 0;
int *nums = drv_ints(drv_line(0), &n);
int k = drv_int(drv_line(1));
int *res = slidingWindowMaximum(nums, n, k, &returnSize);
drv_print_ints(res, res ? returnSize : 0);
free(res);
free(nums);
""",
    solution=r"""
int* slidingWindowMaximum(int* nums, int numsSize, int k, int* returnSize) {
    *returnSize = 0;
    if (numsSize == 0 || k <= 0 || k > numsSize) return NULL;
    int *result = malloc(sizeof(int) * (numsSize - k + 1));
    // Deque of indexes whose values are decreasing: the front is the maximum of the window.
    int *deque = malloc(sizeof(int) * numsSize);
    int head = 0, tail = 0;
    for (int i = 0; i < numsSize; i++) {
        if (head < tail && deque[head] <= i - k) head++;                    // left the window
        while (head < tail && nums[deque[tail - 1]] <= nums[i]) tail--;     // can never be a maximum
        deque[tail++] = i;
        if (i >= k - 1) result[(*returnSize)++] = nums[deque[head]];
    }
    free(deque);
    return result;
}
""",
)

C(
    "Subarray Sum Equals K",
    sig="int subarraySumEqualsK(int* nums, int numsSize, int k)",
    ret="return 0;",
    main="""
int n = 0;
int *nums = drv_ints(drv_line(0), &n);
int k = drv_int(drv_line(1));
printf("%d\\n", subarraySumEqualsK(nums, n, k));
free(nums);
""",
    solution=INT_MAP + r"""
int subarraySumEqualsK(int* nums, int numsSize, int k) {
    // A subarray (j, i] sums to k exactly when prefix[i] - prefix[j] == k,
    // so count how often each prefix sum has been seen.
    IntMap *seen = mapCreate(numsSize + 1);
    mapPut(seen, 0, 1);
    int count = 0, prefix = 0;
    for (int i = 0; i < numsSize; i++) {
        prefix += nums[i];
        int times = 0;
        if (mapGet(seen, prefix - k, &times)) count += times;
        times = 0;
        mapGet(seen, prefix, &times);
        mapPut(seen, prefix, times + 1);
    }
    mapFree(seen);
    return count;
}
""",
)

C(
    "Target Sum",
    sig="int targetSum(int* nums, int numsSize, int target)",
    ret="return 0;",
    main="""
int n = 0;
int *all = drv_ints(data, &n);
if (n == 0) { puts("0"); return 0; }
printf("%d\\n", targetSum(all, n - 1, all[n - 1]));
free(all);
""",
    solution=r"""
int targetSum(int* nums, int numsSize, int target) {
    // Choosing signs is the same as picking a subset P with sum(P) = (total + target) / 2.
    int total = 0;
    for (int i = 0; i < numsSize; i++) total += abs(nums[i]);
    if (abs(target) > total || (total + target) % 2 != 0) return 0;
    int goal = (total + target) / 2;
    // ways[s] = number of subsets that add up to s.
    int *ways = calloc((size_t) goal + 1, sizeof(int));
    ways[0] = 1;
    for (int i = 0; i < numsSize; i++) {
        int v = abs(nums[i]);
        for (int s = goal; s >= v; s--) ways[s] += ways[s - v];
    }
    int answer = ways[goal];
    free(ways);
    return answer;
}
""",
)

C(
    "Valid Parentheses",
    sig="bool isValid(char* s)",
    ret="return false;",
    main="""
drv_print_bool(isValid(data));
""",
    solution=r"""
bool isValid(char* s) {
    size_t n = strlen(s);
    char *stack = malloc(n + 1);       // the open brackets still waiting for a match
    size_t top = 0;
    bool valid = true;
    for (size_t i = 0; i < n && valid; i++) {
        char c = s[i];
        if (c == '(' || c == '[' || c == '{') {
            stack[top++] = c;
        } else if (c == ')' || c == ']' || c == '}') {
            char expected = c == ')' ? '(' : c == ']' ? '[' : '{';
            valid = top > 0 && stack[--top] == expected;
        }
    }
    valid = valid && top == 0;
    free(stack);
    return valid;
}
""",
)

C(
    "Word Break",
    sig="bool wordBreak(char* s, char** wordDict, int wordDictSize)",
    ret="return false;",
    main="""
int n = 0;
char **wordDict = drv_toks(drv_line(1), &n);
drv_print_bool(wordBreak(drv_L[0], wordDict, n));
drv_free_toks(wordDict, n);
""",
    solution=r"""
bool wordBreak(char* s, char** wordDict, int wordDictSize) {
    int n = (int) strlen(s);
    // breakable[i]: the first i characters of s can be split into dictionary words.
    bool *breakable = calloc((size_t) n + 1, sizeof(bool));
    breakable[0] = true;
    for (int end = 1; end <= n; end++) {
        for (int w = 0; w < wordDictSize && !breakable[end]; w++) {
            int len = (int) strlen(wordDict[w]);
            // The word must end exactly at `end` and what precedes it must be breakable too.
            if (len > 0 && len <= end && breakable[end - len]
                    && strncmp(s + end - len, wordDict[w], len) == 0) {
                breakable[end] = true;
            }
        }
    }
    bool answer = breakable[n];
    free(breakable);
    return answer;
}
""",
)

# ------------------------------------------------------------------------------------------
# Linked lists
# ------------------------------------------------------------------------------------------

C(
    "Linked List Cycle",
    sig="bool linkedListCycle(struct ListNode* head)",
    ret="return false;",
    doc=LIST_NODE_DOC,
    note="The judge owns the list: read it, do not modify or free it.",
    main="""
/* Line 1: node values. Line 2: index (0-based) the tail links back to, or -1 for no cycle. */
int n = 0;
int *vals = drv_ints(drv_line(0), &n);
char *posText = drv_trim(drv_line(1));
int pos = drv_nL > 1 && posText[0] ? drv_int(posText) : -1;
struct ListNode *head = drv_list(vals, n);
if (pos >= 0 && pos < n) {
    struct ListNode *target = head, *tail = head;
    for (int i = 0; i < pos; i++) target = target->next;
    while (tail->next) tail = tail->next;
    tail->next = target;
}
drv_print_bool(linkedListCycle(head));
""",
    solution=LIST_NODE_DOC + r"""
bool linkedListCycle(struct ListNode* head) {
    // Floyd's tortoise and hare: the fast pointer catches the slow one only inside a cycle.
    struct ListNode *slow = head, *fast = head;
    while (fast != NULL && fast->next != NULL) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) return true;
    }
    return false;
}
""",
)

C(
    "Merge Two Sorted Lists",
    sig="struct ListNode* mergeTwoLists(struct ListNode* list1, struct ListNode* list2)",
    ret="return NULL;",
    doc=LIST_NODE_DOC,
    note="Return the head of the merged list, built by relinking the given nodes.\n" + NOTE_NODES,
    main="""
/* Line 1: first sorted list. Line 2: second sorted list. */
int n1 = 0, n2 = 0;
int *a = drv_ints(drv_line(0), &n1);
int *b = drv_ints(drv_line(1), &n2);
drv_print_list(mergeTwoLists(drv_list(a, n1), drv_list(b, n2)));
free(a);
free(b);
""",
    solution=LIST_NODE_DOC + r"""
struct ListNode* mergeTwoLists(struct ListNode* list1, struct ListNode* list2) {
    struct ListNode dummy = {0, NULL};     // placeholder in front of the merged list
    struct ListNode *tail = &dummy;
    while (list1 != NULL && list2 != NULL) {
        if (list1->val <= list2->val) {
            tail->next = list1;
            list1 = list1->next;
        } else {
            tail->next = list2;
            list2 = list2->next;
        }
        tail = tail->next;
    }
    tail->next = list1 != NULL ? list1 : list2;   // whatever is left is already sorted
    return dummy.next;
}
""",
)

C(
    "Merge k Sorted Lists",
    sig="struct ListNode* mergeKSortedLists(struct ListNode** lists, int listsSize)",
    ret="return NULL;",
    doc=LIST_NODE_DOC,
    note="lists holds listsSize list heads (some may be NULL). Return the head of the merged list.\n"
         "The judge owns the nodes and the lists array: relink the nodes, do not free anything.",
    main="""
/* Line 1: k. Next k lines: one sorted list per line. */
int k = drv_int(drv_line(0));
if (k < 0) k = 0;
struct ListNode **lists = drv_alloc(sizeof(struct ListNode *) * (size_t) k);
for (int i = 0; i < k; i++) {
    int n = 0;
    int *vals = drv_ints(drv_line(i + 1), &n);
    lists[i] = drv_list(vals, n);
    free(vals);
}
drv_print_list(mergeKSortedLists(lists, k));
free(lists);
""",
    solution=LIST_NODE_DOC + r"""
static struct ListNode *mergeTwo(struct ListNode *a, struct ListNode *b) {
    struct ListNode dummy = {0, NULL};
    struct ListNode *tail = &dummy;
    while (a != NULL && b != NULL) {
        if (a->val <= b->val) {
            tail->next = a;
            a = a->next;
        } else {
            tail->next = b;
            b = b->next;
        }
        tail = tail->next;
    }
    tail->next = a != NULL ? a : b;
    return dummy.next;
}

struct ListNode* mergeKSortedLists(struct ListNode** lists, int listsSize) {
    if (listsSize == 0) return NULL;
    // Merge the lists in pairs, halving their number each round: O(N log k) overall.
    for (int step = 1; step < listsSize; step *= 2) {
        for (int i = 0; i + step < listsSize; i += 2 * step) {
            lists[i] = mergeTwo(lists[i], lists[i + step]);
        }
    }
    return lists[0];
}
""",
)

C(
    "Remove Nth Node From End of List",
    sig="struct ListNode* removeNthNodeFromEndOfList(struct ListNode* head, int n)",
    ret="return head;",
    doc=LIST_NODE_DOC,
    note="Return the head of the list after unlinking the node.\n" + NOTE_NODES,
    main="""
/* Line 1: list values. Line 2: n. */
int count = 0;
int *all = drv_ints(data, &count);
if (count == 0) { putchar('\\n'); return 0; }
struct ListNode *head = drv_list(all, count - 1);
drv_print_list(removeNthNodeFromEndOfList(head, all[count - 1]));
free(all);
""",
    solution=LIST_NODE_DOC + r"""
struct ListNode* removeNthNodeFromEndOfList(struct ListNode* head, int n) {
    struct ListNode dummy = {0, head};     // makes removing the head a normal case
    struct ListNode *fast = &dummy, *slow = &dummy;
    // Move fast n nodes ahead, then advance both: slow stops right before the node to remove.
    for (int i = 0; i < n && fast != NULL; i++) fast = fast->next;
    if (fast == NULL) return head;         // n is larger than the list
    while (fast->next != NULL) {
        fast = fast->next;
        slow = slow->next;
    }
    slow->next = slow->next->next;
    return dummy.next;
}
""",
)

C(
    "Reorder List",
    sig="void reorderList(struct ListNode* head)",
    doc=LIST_NODE_DOC,
    note="Relink the nodes in place (head stays the first node); the judge prints the list afterwards.\n"
         + NOTE_NODES,
    main="""
int n = 0;
int *vals = drv_ints(data, &n);
struct ListNode *head = drv_list(vals, n);
reorderList(head);
drv_print_list(head);
free(vals);
""",
    solution=LIST_NODE_DOC + r"""
void reorderList(struct ListNode* head) {
    if (head == NULL || head->next == NULL) return;
    // 1. Find the middle.
    struct ListNode *slow = head, *fast = head;
    while (fast->next != NULL && fast->next->next != NULL) {
        slow = slow->next;
        fast = fast->next->next;
    }
    // 2. Reverse the second half.
    struct ListNode *prev = NULL, *cur = slow->next;
    slow->next = NULL;
    while (cur != NULL) {
        struct ListNode *next = cur->next;
        cur->next = prev;
        prev = cur;
        cur = next;
    }
    // 3. Weave the two halves together.
    struct ListNode *first = head, *second = prev;
    while (second != NULL) {
        struct ListNode *next1 = first->next, *next2 = second->next;
        first->next = second;
        second->next = next1;
        first = next1;
        second = next2;
    }
}
""",
)

C(
    "Reverse Linked List",
    sig="struct ListNode* reverseLinkedList(struct ListNode* head)",
    ret="return head;",
    doc=LIST_NODE_DOC,
    note="Return the new head.\n" + NOTE_NODES,
    main="""
int n = 0;
int *vals = drv_ints(data, &n);
drv_print_list(reverseLinkedList(drv_list(vals, n)));
free(vals);
""",
    solution=LIST_NODE_DOC + r"""
struct ListNode* reverseLinkedList(struct ListNode* head) {
    struct ListNode *prev = NULL;
    while (head != NULL) {
        struct ListNode *next = head->next;
        head->next = prev;     // point this node backwards
        prev = head;
        head = next;
    }
    return prev;
}
""",
)

# ------------------------------------------------------------------------------------------
# Trees
# ------------------------------------------------------------------------------------------

C(
    "Binary Tree Maximum Path Sum",
    sig="int binaryTreeMaximumPathSum(struct TreeNode* root)",
    ret="return 0;",
    doc=TREE_NODE_DOC,
    note=NOTE_TREE,
    main="""
printf("%d\\n", binaryTreeMaximumPathSum(drv_tree(data)));
""",
    solution=TREE_NODE_DOC + r"""
// Best sum of a path that starts at `node` and goes down; updates *best with the best path
// that bends at `node`.
static int gain(struct TreeNode *node, int *best) {
    if (node == NULL) return 0;
    int left = gain(node->left, best);
    int right = gain(node->right, best);
    if (left < 0) left = 0;        // a negative branch is better left out
    if (right < 0) right = 0;
    if (node->val + left + right > *best) *best = node->val + left + right;
    return node->val + (left > right ? left : right);
}

int binaryTreeMaximumPathSum(struct TreeNode* root) {
    int best = INT_MIN;
    gain(root, &best);
    return best;
}
""",
)

C(
    "Invert Binary Tree",
    sig="struct TreeNode* invertBinaryTree(struct TreeNode* root)",
    ret="return root;",
    doc=TREE_NODE_DOC,
    note="Return the root of the inverted tree (swap the children in place).\n"
         "The judge owns the nodes: do not free them.",
    main="""
struct TreeNode *res = invertBinaryTree(drv_tree(data));
/* Printed as the values in level order (missing children are skipped). */
int total = drv_tree_count(res, 200000);
struct TreeNode **queue = drv_alloc(sizeof(struct TreeNode *) * (size_t) (total + 1));
int head = 0, tail = 0;
if (res) queue[tail++] = res;
while (head < tail) {
    struct TreeNode *cur = queue[head++];
    printf(head > 1 ? " %d" : "%d", cur->val);
    if (cur->left && tail < total) queue[tail++] = cur->left;
    if (cur->right && tail < total) queue[tail++] = cur->right;
}
putchar('\\n');
free(queue);
""",
    solution=TREE_NODE_DOC + r"""
struct TreeNode* invertBinaryTree(struct TreeNode* root) {
    if (root == NULL) return NULL;
    struct TreeNode *left = invertBinaryTree(root->left);
    root->left = invertBinaryTree(root->right);
    root->right = left;
    return root;
}
""",
)

C(
    "Lowest Common Ancestor of a BST",
    sig="struct TreeNode* lowestCommonAncestorOfABst(struct TreeNode* root, struct TreeNode* p, struct TreeNode* q)",
    ret="return root;",
    doc=TREE_NODE_DOC,
    note="Return a pointer to a node of the given tree.\n" + NOTE_TREE,
    main="""
/* Line 1: BST in level order. Line 2: value of p. Line 3: value of q. */
struct TreeNode *root = drv_tree(drv_line(0));
int pv = drv_int(drv_line(1)), qv = drv_int(drv_line(2));
struct TreeNode *p = drv_find_node(root, pv), *q = drv_find_node(root, qv);
if (!p) p = drv_tree_node(pv);
if (!q) q = drv_tree_node(qv);
struct TreeNode *res = lowestCommonAncestorOfABst(root, p, q);
if (res) printf("%d\\n", res->val); else puts("None");
""",
    solution=TREE_NODE_DOC + r"""
struct TreeNode* lowestCommonAncestorOfABst(struct TreeNode* root, struct TreeNode* p, struct TreeNode* q) {
    struct TreeNode *node = root;
    while (node != NULL) {
        if (p->val < node->val && q->val < node->val) {
            node = node->left;         // both are in the left subtree
        } else if (p->val > node->val && q->val > node->val) {
            node = node->right;        // both are in the right subtree
        } else {
            return node;               // p and q split here (or one of them is this node)
        }
    }
    return NULL;
}
""",
)

C(
    "Maximum Depth of Binary Tree",
    sig="int maximumDepthOfBinaryTree(struct TreeNode* root)",
    ret="return 0;",
    doc=TREE_NODE_DOC,
    note=NOTE_TREE,
    main="""
printf("%d\\n", maximumDepthOfBinaryTree(drv_tree(data)));
""",
    solution=TREE_NODE_DOC + r"""
int maximumDepthOfBinaryTree(struct TreeNode* root) {
    if (root == NULL) return 0;
    int left = maximumDepthOfBinaryTree(root->left);
    int right = maximumDepthOfBinaryTree(root->right);
    return 1 + (left > right ? left : right);
}
""",
)

C(
    "Same Tree",
    sig="bool sameTree(struct TreeNode* p, struct TreeNode* q)",
    ret="return false;",
    doc=TREE_NODE_DOC,
    note="The judge owns both trees: read them, do not free them.",
    main="""
drv_print_bool(sameTree(drv_tree(drv_line(0)), drv_tree(drv_line(1))));
""",
    solution=TREE_NODE_DOC + r"""
bool sameTree(struct TreeNode* p, struct TreeNode* q) {
    if (p == NULL || q == NULL) return p == q;   // equal only when both are missing
    return p->val == q->val && sameTree(p->left, q->left) && sameTree(p->right, q->right);
}
""",
)

C(
    "Serialize and Deserialize Binary Tree",
    doc=TREE_NODE_DOC,
    starter=TREE_NODE_DOC + r"""
/**
 * serialize: return a malloced, NUL-terminated string; the judge passes it to deserialize
 * and then frees it.
 * deserialize: build a brand-new tree with malloc and return its root. Do not keep pointers
 * into `data`. The judge only reads the new tree.
 */

/** Encodes a tree to a single string. */
char* serialize(struct TreeNode* root) {
    // Write your code here
    char *out = malloc(1);
    out[0] = '\0';
    return out;
}

/** Decodes your encoded data to a tree. */
struct TreeNode* deserialize(char* data) {
    // Write your code here
    return NULL;
}
""",
    main="""
/* The driver runs deserialize(serialize(tree)) and prints the resulting tree in level order. */
struct TreeNode *root = drv_tree(data);
char *encoded = serialize(root);
struct TreeNode *copy = deserialize(encoded);
free(encoded);
if (drv_print_tree(copy) == 0) fputs("[]", stdout);
putchar('\\n');
""",
    solution=TREE_NODE_DOC + r"""
// Growable string used while encoding.
typedef struct {
    char *text;
    size_t len, cap;
} Buffer;

static void append(Buffer *buf, const char *piece) {
    size_t n = strlen(piece);
    if (buf->len + n + 1 > buf->cap) {
        while (buf->len + n + 1 > buf->cap) buf->cap *= 2;
        buf->text = realloc(buf->text, buf->cap);
    }
    memcpy(buf->text + buf->len, piece, n + 1);
    buf->len += n;
}

// Preorder, every value followed by ',' and "#," standing for a missing child.
static void writeNode(const struct TreeNode *node, Buffer *buf) {
    if (node == NULL) {
        append(buf, "#,");
        return;
    }
    char number[16];
    snprintf(number, sizeof number, "%d,", node->val);
    append(buf, number);
    writeNode(node->left, buf);
    writeNode(node->right, buf);
}

/** Encodes a tree to a single string. */
char* serialize(struct TreeNode* root) {
    Buffer buf = {malloc(64), 0, 64};
    buf.text[0] = '\0';
    writeNode(root, &buf);
    return buf.text;
}

// Reads one subtree starting at *cursor and leaves *cursor just after it.
static struct TreeNode *readNode(char **cursor) {
    if (**cursor == '\0') return NULL;
    if (**cursor == '#') {
        *cursor += 2;                              // skip "#,"
        return NULL;
    }
    struct TreeNode *node = malloc(sizeof(struct TreeNode));
    node->val = (int) strtol(*cursor, cursor, 10);
    if (**cursor == ',') (*cursor)++;
    node->left = readNode(cursor);
    node->right = readNode(cursor);
    return node;
}

/** Decodes your encoded data to a tree. */
struct TreeNode* deserialize(char* data) {
    char *cursor = data;
    return readNode(&cursor);
}
""",
)

C(
    "Symmetric Tree",
    sig="bool symmetricTree(struct TreeNode* root)",
    ret="return false;",
    doc=TREE_NODE_DOC,
    note=NOTE_TREE,
    main="""
drv_print_bool(symmetricTree(drv_tree(data)));
""",
    solution=TREE_NODE_DOC + r"""
// True when the two subtrees are mirror images of each other.
static bool isMirror(const struct TreeNode *a, const struct TreeNode *b) {
    if (a == NULL || b == NULL) return a == b;
    return a->val == b->val && isMirror(a->left, b->right) && isMirror(a->right, b->left);
}

bool symmetricTree(struct TreeNode* root) {
    return root == NULL || isMirror(root->left, root->right);
}
""",
)

C(
    "Validate Binary Search Tree",
    sig="bool validateBinarySearchTree(struct TreeNode* root)",
    ret="return false;",
    doc=TREE_NODE_DOC,
    note=NOTE_TREE,
    main="""
drv_print_bool(validateBinarySearchTree(drv_tree(data)));
""",
    solution=TREE_NODE_DOC + r"""
// Every value in the subtree must lie strictly between low and high.
// 64-bit bounds so that INT_MIN / INT_MAX node values are handled too.
static bool validate(const struct TreeNode *node, long long low, long long high) {
    if (node == NULL) return true;
    if (node->val <= low || node->val >= high) return false;
    return validate(node->left, low, node->val) && validate(node->right, node->val, high);
}

bool validateBinarySearchTree(struct TreeNode* root) {
    return validate(root, LLONG_MIN, LLONG_MAX);
}
""",
)

# ------------------------------------------------------------------------------------------
# Matrices
# ------------------------------------------------------------------------------------------

C(
    "Minimum Path Sum",
    sig="int minPathSum(int** grid, int gridSize, int* gridColSize)",
    ret="return 0;",
    note="grid has gridSize rows; row i has gridColSize[i] values.\n" + NOTE_ARGS,
    main="""
/* Line 1: rows. Line 2: columns. Then the grid, one row per line. */
int m = drv_int(drv_line(0));
int rows = 0, *cols = NULL;
int **grid = drv_matrix(2, 2 + m, &rows, &cols);
printf("%d\\n", minPathSum(grid, rows, cols));
drv_free_rows(grid, rows);
free(cols);
""",
    solution=r"""
int minPathSum(int** grid, int gridSize, int* gridColSize) {
    if (gridSize == 0 || gridColSize[0] == 0) return 0;
    int n = gridColSize[0];
    // best[c] = cheapest path to column c of the current row (rolling 1-D DP).
    int *best = malloc(sizeof(int) * n);
    for (int r = 0; r < gridSize; r++) {
        for (int c = 0; c < n; c++) {
            if (r == 0 && c == 0) best[c] = grid[0][0];
            else if (r == 0) best[c] = best[c - 1] + grid[r][c];                 // only from the left
            else if (c == 0) best[c] = best[c] + grid[r][c];                     // only from above
            else best[c] = (best[c] < best[c - 1] ? best[c] : best[c - 1]) + grid[r][c];
        }
    }
    int answer = best[n - 1];
    free(best);
    return answer;
}
""",
)

C(
    "Number of Islands",
    sig="int numberOfIslands(char** grid, int gridSize, int* gridColSize)",
    ret="return 0;",
    note="grid has gridSize rows; row i has gridColSize[i] cells, each '1' (land) or '0' (water).\n"
         "The judge owns the grid: you may overwrite cells, do not free it.",
    main="""
/* Line 1: "rows cols". Then the grid, one row per line, cells separated by spaces ('1' = land). */
int m = drv_int(drv_line(0));
if (m < 0) m = 0;
char **grid = drv_alloc(sizeof(char *) * (size_t) m);
int *cols = drv_alloc(sizeof(int) * (size_t) m);
for (int i = 0; i < m; i++) {
    int n = 0;
    char **cells = drv_toks(drv_line(i + 1), &n);
    grid[i] = drv_alloc((size_t) n + 1);
    for (int j = 0; j < n; j++) grid[i][j] = strcmp(cells[j], "1") == 0 ? '1' : '0';
    cols[i] = n;
    drv_free_toks(cells, n);
}
printf("%d\\n", numberOfIslands(grid, m, cols));
for (int i = 0; i < m; i++) free(grid[i]);
free(grid);
free(cols);
""",
    solution=r"""
// Turns the whole island containing (r, c) into water.
static void sink(char **grid, int gridSize, const int *gridColSize, int r, int c) {
    if (r < 0 || r >= gridSize || c < 0 || c >= gridColSize[r] || grid[r][c] != '1') return;
    grid[r][c] = '0';
    sink(grid, gridSize, gridColSize, r + 1, c);
    sink(grid, gridSize, gridColSize, r - 1, c);
    sink(grid, gridSize, gridColSize, r, c + 1);
    sink(grid, gridSize, gridColSize, r, c - 1);
}

int numberOfIslands(char** grid, int gridSize, int* gridColSize) {
    int count = 0;
    for (int r = 0; r < gridSize; r++) {
        for (int c = 0; c < gridColSize[r]; c++) {
            if (grid[r][c] == '1') {
                count++;                 // found a new island: remove it so it is counted once
                sink(grid, gridSize, gridColSize, r, c);
            }
        }
    }
    return count;
}
""",
)

C(
    "Rotate Image",
    sig="void rotateImage(int** matrix, int matrixSize, int* matrixColSize)",
    note=NOTE_MATRIX_INPLACE,
    main="""
/* Line 1: n. Then n rows. Rotate in place; the driver prints the matrix afterwards. */
int n = drv_int(drv_line(0));
int rows = 0, *cols = NULL;
int **matrix = drv_matrix(1, 1 + n, &rows, &cols);
rotateImage(matrix, rows, cols);
drv_print_rows(matrix, rows, cols);
drv_free_rows(matrix, rows);
free(cols);
""",
    solution=r"""
void rotateImage(int** matrix, int matrixSize, int* matrixColSize) {
    int n = matrixSize;
    // A clockwise rotation is a transpose followed by reversing every row.
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            int tmp = matrix[i][j];
            matrix[i][j] = matrix[j][i];
            matrix[j][i] = tmp;
        }
    }
    for (int i = 0; i < n; i++) {
        for (int left = 0, right = n - 1; left < right; left++, right--) {
            int tmp = matrix[i][left];
            matrix[i][left] = matrix[i][right];
            matrix[i][right] = tmp;
        }
    }
}
""",
)

C(
    "Search a 2D Matrix",
    sig="bool searchA2dMatrix(int** matrix, int matrixSize, int* matrixColSize, int target)",
    ret="return false;",
    note=NOTE_MATRIX,
    main="""
/* One matrix row per line; the last line is the target. */
int rows = 0, *cols = NULL;
int **matrix = drv_matrix(0, drv_nL - 1, &rows, &cols);
int target = drv_int(drv_line(drv_nL - 1));
drv_print_bool(searchA2dMatrix(matrix, rows, cols, target));
drv_free_rows(matrix, rows);
free(cols);
""",
    solution=r"""
bool searchA2dMatrix(int** matrix, int matrixSize, int* matrixColSize, int target) {
    if (matrixSize == 0 || matrixColSize[0] == 0) return false;
    int m = matrixSize, n = matrixColSize[0];
    // Treat the matrix as one sorted array of m * n values.
    int lo = 0, hi = m * n - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        int value = matrix[mid / n][mid % n];
        if (value == target) return true;
        if (value < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return false;
}
""",
)

C(
    "Search a 2D Matrix II",
    sig="bool searchA2dMatrixIi(int** matrix, int matrixSize, int* matrixColSize, int target)",
    ret="return false;",
    note=NOTE_MATRIX,
    main="""
/* One matrix row per line; the last line is the target. */
int rows = 0, *cols = NULL;
int **matrix = drv_matrix(0, drv_nL - 1, &rows, &cols);
int target = drv_int(drv_line(drv_nL - 1));
drv_print_bool(searchA2dMatrixIi(matrix, rows, cols, target));
drv_free_rows(matrix, rows);
free(cols);
""",
    solution=r"""
bool searchA2dMatrixIi(int** matrix, int matrixSize, int* matrixColSize, int target) {
    if (matrixSize == 0 || matrixColSize[0] == 0) return false;
    // Start at the top-right corner: everything to the left is smaller, everything below is larger.
    int row = 0, col = matrixColSize[0] - 1;
    while (row < matrixSize && col >= 0) {
        if (matrix[row][col] == target) return true;
        if (matrix[row][col] > target) col--;
        else row++;
    }
    return false;
}
""",
)

C(
    "Set Matrix Zeroes",
    sig="void setMatrixZeroes(int** matrix, int matrixSize, int* matrixColSize)",
    note=NOTE_MATRIX_INPLACE,
    main="""
/* Line 1: "rows cols". Then the matrix. Modify in place; the driver prints the matrix afterwards. */
int m = drv_int(drv_line(0));
int rows = 0, *cols = NULL;
int **matrix = drv_matrix(1, 1 + m, &rows, &cols);
setMatrixZeroes(matrix, rows, cols);
drv_print_rows(matrix, rows, cols);
drv_free_rows(matrix, rows);
free(cols);
""",
    solution=r"""
void setMatrixZeroes(int** matrix, int matrixSize, int* matrixColSize) {
    if (matrixSize == 0) return;
    int m = matrixSize, n = matrixColSize[0];
    // Remember which rows and columns contain a zero, then clear them in a second pass.
    bool *zeroRow = calloc(m, sizeof(bool));
    bool *zeroCol = calloc(n > 0 ? n : 1, sizeof(bool));
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            if (matrix[i][j] == 0) {
                zeroRow[i] = true;
                zeroCol[j] = true;
            }
        }
    }
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            if (zeroRow[i] || zeroCol[j]) matrix[i][j] = 0;
        }
    }
    free(zeroRow);
    free(zeroCol);
}
""",
)

C(
    "Spiral Matrix",
    sig="int* spiralMatrix(int** matrix, int matrixSize, int* matrixColSize, int* returnSize)",
    ret="*returnSize = 0;\n    return NULL;",
    note="matrix has matrixSize rows; row i has matrixColSize[i] values (the judge owns it).\n" + NOTE_RET_ARRAY,
    main="""
/* Line 1: "rows cols". Then the matrix, one row per line. */
int nd = 0;
int *dims = drv_ints(drv_line(0), &nd);
int m = nd > 0 ? dims[0] : 0;
int rows = 0, *cols = NULL, returnSize = 0;
int **matrix = drv_matrix(1, 1 + m, &rows, &cols);
/* Only the first "cols" values of every row belong to the matrix. */
for (int i = 0; i < rows; i++) if (nd > 1 && dims[1] >= 0 && cols[i] > dims[1]) cols[i] = dims[1];
free(dims);
int *res = spiralMatrix(matrix, rows, cols, &returnSize);
drv_print_ints(res, res ? returnSize : 0);
free(res);
drv_free_rows(matrix, rows);
free(cols);
""",
    solution=r"""
int* spiralMatrix(int** matrix, int matrixSize, int* matrixColSize, int* returnSize) {
    *returnSize = 0;
    if (matrixSize == 0 || matrixColSize[0] == 0) return NULL;
    int top = 0, bottom = matrixSize - 1, left = 0, right = matrixColSize[0] - 1;
    int *result = malloc(sizeof(int) * matrixSize * matrixColSize[0]);
    int count = 0;
    // Peel the matrix one ring at a time: top row, right column, bottom row, left column.
    while (top <= bottom && left <= right) {
        for (int c = left; c <= right; c++) result[count++] = matrix[top][c];
        top++;
        for (int r = top; r <= bottom; r++) result[count++] = matrix[r][right];
        right--;
        if (top <= bottom) {
            for (int c = right; c >= left; c--) result[count++] = matrix[bottom][c];
            bottom--;
        }
        if (left <= right) {
            for (int r = bottom; r >= top; r--) result[count++] = matrix[r][left];
            left++;
        }
    }
    *returnSize = count;
    return result;
}
""",
)
