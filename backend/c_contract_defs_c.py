"""C contracts, part C: answers that are lists of lists / lists of strings, backtracking, graphs
(see c_contracts.py)."""
from c_contracts import (
    C,
    GRAPH_NODE_DOC,
    NOTE_RET_2D,
    NOTE_RET_ARRAY,
    NOTE_RET_STRINGS,
    TREE_NODE_DOC,
)

RET_2D = "*returnSize = 0;\n    *returnColumnSizes = NULL;\n    return NULL;"
RET_1D = "*returnSize = 0;\n    return NULL;"

# Source snippets shared by the reference solutions.
ROW_LIST = r"""
/* Growable list of int rows: collects a "list of lists" answer. */
typedef struct {
    int **rows;
    int *sizes;
    int count, cap;
} RowList;

/* Appends a copy of values[0..size-1] as a new row. */
static void rowListAdd(RowList *list, const int *values, int size) {
    if (list->count == list->cap) {
        list->cap = list->cap > 0 ? list->cap * 2 : 16;
        list->rows = realloc(list->rows, sizeof(int *) * list->cap);
        list->sizes = realloc(list->sizes, sizeof(int) * list->cap);
    }
    int *row = malloc(sizeof(int) * (size > 0 ? size : 1));
    if (size > 0) memcpy(row, values, sizeof(int) * size);
    list->rows[list->count] = row;
    list->sizes[list->count++] = size;
}
"""

STRING_LIST = r"""
/* Growable list of strings: collects a "list of strings" answer. */
typedef struct {
    char **items;
    int count, cap;
} StringList;

/* Appends a copy of text. */
static void stringListAdd(StringList *list, const char *text) {
    if (list->count == list->cap) {
        list->cap = list->cap > 0 ? list->cap * 2 : 16;
        list->items = realloc(list->items, sizeof(char *) * list->cap);
    }
    size_t n = strlen(text);
    char *copy = malloc(n + 1);
    memcpy(copy, text, n + 1);
    list->items[list->count++] = copy;
}
"""

# main fragments
_PRINT_CANONICAL = """drv_print_canonical_rows(res, returnSize, cols, {sort});
drv_free_rows(res, res ? returnSize : 0);
free(cols);
"""

C(
    "3Sum",
    sig="int** threeSum(int* nums, int numsSize, int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    note=NOTE_RET_2D + "\nThe judge owns nums (you may reorder it, do not free it).",
    main="""
int n = 0, returnSize = 0, *cols = NULL;
int *nums = drv_ints(data, &n);
int **res = threeSum(nums, n, &returnSize, &cols);
""" + _PRINT_CANONICAL.format(sort="true") + "free(nums);\n",
    solution=ROW_LIST + r"""
static int compareInts(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (x > y) - (x < y);
}

int** threeSum(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    RowList result = {0};
    qsort(nums, numsSize, sizeof(int), compareInts);
    for (int i = 0; i < numsSize - 2; i++) {
        if (i > 0 && nums[i] == nums[i - 1]) continue;       // same first value: same triplets
        // Two pointers over the sorted remainder.
        int left = i + 1, right = numsSize - 1;
        while (left < right) {
            int sum = nums[i] + nums[left] + nums[right];
            if (sum == 0) {
                int triplet[3] = {nums[i], nums[left], nums[right]};
                rowListAdd(&result, triplet, 3);
                left++;
                right--;
                while (left < right && nums[left] == nums[left - 1]) left++;      // skip duplicates
                while (left < right && nums[right] == nums[right + 1]) right--;
            } else if (sum < 0) {
                left++;
            } else {
                right--;
            }
        }
    }
    *returnSize = result.count;
    *returnColumnSizes = result.sizes;
    return result.rows;
}
""",
)

C(
    "Binary Tree Level Order Traversal",
    sig="int** binaryTreeLevelOrderTraversal(struct TreeNode* root, int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    doc=TREE_NODE_DOC,
    note=NOTE_RET_2D + "\nThe judge owns the tree: read it, do not free it.",
    main="""
int returnSize = 0, *cols = NULL;
int **res = binaryTreeLevelOrderTraversal(drv_tree(data), &returnSize, &cols);
drv_print_rows(res, res ? returnSize : 0, cols);
drv_free_rows(res, res ? returnSize : 0);
free(cols);
""",
    solution=TREE_NODE_DOC + r"""
static int countNodes(const struct TreeNode *node) {
    return node == NULL ? 0 : 1 + countNodes(node->left) + countNodes(node->right);
}

int** binaryTreeLevelOrderTraversal(struct TreeNode* root, int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (root == NULL) return NULL;

    int total = countNodes(root);
    // Every node enters the queue exactly once; there are at most `total` levels.
    struct TreeNode **queue = malloc(sizeof(struct TreeNode *) * total);
    int **levels = malloc(sizeof(int *) * total);
    *returnColumnSizes = malloc(sizeof(int) * total);
    int head = 0, tail = 0;
    queue[tail++] = root;
    while (head < tail) {
        int size = tail - head;                      // number of nodes on this level
        int *level = malloc(sizeof(int) * size);
        for (int i = 0; i < size; i++) {
            struct TreeNode *node = queue[head++];
            level[i] = node->val;
            if (node->left != NULL) queue[tail++] = node->left;
            if (node->right != NULL) queue[tail++] = node->right;
        }
        levels[*returnSize] = level;
        (*returnColumnSizes)[(*returnSize)++] = size;
    }
    free(queue);
    return levels;
}
""",
)

C(
    "Combination Sum",
    sig="int** combinationSum(int* candidates, int candidatesSize, int target, int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    note=NOTE_RET_2D + "\nThe judge owns candidates (you may reorder it, do not free it).",
    main="""
int n = 0, returnSize = 0, *cols = NULL;
int *candidates = drv_ints(drv_line(0), &n);
int target = drv_int(drv_line(1));
int **res = combinationSum(candidates, n, target, &returnSize, &cols);
""" + _PRINT_CANONICAL.format(sort="true") + "free(candidates);\n",
    solution=ROW_LIST + r"""
static int compareInts(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (x > y) - (x < y);
}

// Extends path[0..depth-1] with candidates[start..] until `remain` reaches zero.
static void backtrack(const int *candidates, int candidatesSize, int remain, int start,
                      int *path, int depth, RowList *result) {
    if (remain == 0) {
        rowListAdd(result, path, depth);
        return;
    }
    for (int i = start; i < candidatesSize; i++) {
        if (candidates[i] > remain) break;        // sorted: every later candidate is too large as well
        if (candidates[i] <= 0) continue;         // only positive values can make progress
        path[depth] = candidates[i];
        // Pass i (not i + 1): the same candidate may be used again.
        backtrack(candidates, candidatesSize, remain - candidates[i], i, path, depth + 1, result);
    }
}

int** combinationSum(int* candidates, int candidatesSize, int target, int* returnSize, int** returnColumnSizes) {
    RowList result = {0};
    if (target >= 0) {
        qsort(candidates, candidatesSize, sizeof(int), compareInts);
        int *path = malloc(sizeof(int) * ((size_t) target + 1));   // a combination has at most `target` values
        backtrack(candidates, candidatesSize, target, 0, path, 0, &result);
        free(path);
    }
    *returnSize = result.count;
    *returnColumnSizes = result.sizes;
    return result.rows;
}
""",
)

C(
    "Generate Parentheses",
    sig="char** generateParentheses(int n, int* returnSize)",
    ret=RET_1D,
    note=NOTE_RET_STRINGS,
    main="""
int returnSize = 0;
char **res = generateParentheses(drv_int(data), &returnSize);
drv_print_strings(res, res ? returnSize : 0, "\\n");
drv_free_strings(res, res ? returnSize : 0);
""",
    solution=STRING_LIST + r"""
// current[0..len-1] is a valid prefix with `open` '(' and `close` ')' so far.
static void backtrack(int n, int open, int close, char *current, StringList *result) {
    int len = open + close;
    if (len == 2 * n) {
        current[len] = '\0';
        stringListAdd(result, current);
        return;
    }
    if (open < n) {                 // another '(' is still available
        current[len] = '(';
        backtrack(n, open + 1, close, current, result);
    }
    if (close < open) {             // a ')' must always close an earlier '('
        current[len] = ')';
        backtrack(n, open, close + 1, current, result);
    }
}

char** generateParentheses(int n, int* returnSize) {
    StringList result = {0};
    if (n >= 0) {
        char *current = malloc(2 * (size_t) n + 1);
        backtrack(n, 0, 0, current, &result);
        free(current);
    }
    *returnSize = result.count;
    return result.items;
}
""",
)

C(
    "Group Anagrams",
    sig="char*** groupAnagrams(char** strs, int strsSize, int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    note="Return an array of *returnSize groups; group i holds (*returnColumnSizes)[i] strings.\n"
         "Note: The returned array, every group array and *returnColumnSizes must be malloced, assume\n"
         "caller calls free(). The strings inside the groups are the input pointers (not copies):\n"
         "the judge owns them.",
    main="""
int n = 0, returnSize = 0, *cols = NULL;
char **strs = drv_toks(data, &n);
char ***res = groupAnagrams(strs, n, &returnSize, &cols);
if (!res || !cols || returnSize <= 0) putchar('\\n');
for (int i = 0; res && cols && i < returnSize; i++) {
    drv_print_strings(res[i], cols[i], ",");
    free(res[i]);
}
free(res);
free(cols);
drv_free_toks(strs, n);
""",
    solution=r"""
typedef struct {
    char *key;      // the letters of the word, sorted: equal for all anagrams of each other
    int index;      // position of the word in strs
} Entry;

static int compareChars(const void *a, const void *b) {
    return (int) *(const unsigned char *) a - (int) *(const unsigned char *) b;
}

static int compareEntries(const void *a, const void *b) {
    const Entry *x = a, *y = b;
    int c = strcmp(x->key, y->key);
    return c != 0 ? c : x->index - y->index;
}

char*** groupAnagrams(char** strs, int strsSize, int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (strsSize == 0) return NULL;

    // Sort the words by key: all anagrams end up next to each other.
    Entry *entries = malloc(sizeof(Entry) * strsSize);
    for (int i = 0; i < strsSize; i++) {
        size_t len = strlen(strs[i]);
        entries[i].key = malloc(len + 1);
        memcpy(entries[i].key, strs[i], len + 1);
        qsort(entries[i].key, len, sizeof(char), compareChars);
        entries[i].index = i;
    }
    qsort(entries, strsSize, sizeof(Entry), compareEntries);

    char ***groups = malloc(sizeof(char **) * strsSize);
    *returnColumnSizes = malloc(sizeof(int) * strsSize);
    for (int i = 0; i < strsSize; ) {
        int j = i;
        while (j < strsSize && strcmp(entries[j].key, entries[i].key) == 0) j++;
        // entries[i..j-1] form one group.
        char **group = malloc(sizeof(char *) * (j - i));
        for (int k = i; k < j; k++) group[k - i] = strs[entries[k].index];
        groups[*returnSize] = group;
        (*returnColumnSizes)[(*returnSize)++] = j - i;
        i = j;
    }

    for (int i = 0; i < strsSize; i++) free(entries[i].key);
    free(entries);
    return groups;
}
""",
)

C(
    "Insert Interval",
    sig="int** insert(int** intervals, int intervalsSize, int* intervalsColSize, int* newInterval, "
        "int newIntervalSize, int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    note=NOTE_RET_2D + "\nThe judge owns intervals and newInterval: copy what you return, do not hand back its rows.",
    main="""
int n = 0, rows = 0, *inCols = NULL, nn = 0;
int *flat = drv_ints(drv_line(0), &n);
int **intervals = drv_pairs(flat, n, &rows, &inCols);
int *nv = drv_ints(drv_line(1), &nn);
int newInterval[2] = {nn >= 2 ? nv[0] : 0, nn >= 2 ? nv[1] : 0};
int returnSize = 0, *cols = NULL;
int **res = insert(intervals, rows, inCols, newInterval, 2, &returnSize, &cols);
drv_print_rows(res, res ? returnSize : 0, cols);
drv_free_rows(res, res ? returnSize : 0);
free(cols);
drv_free_rows(intervals, rows);
free(inCols);
free(flat);
free(nv);
""",
    solution=r"""
static int *makeInterval(int start, int end) {
    int *interval = malloc(sizeof(int) * 2);
    interval[0] = start;
    interval[1] = end;
    return interval;
}

int** insert(int** intervals, int intervalsSize, int* intervalsColSize, int* newInterval,
             int newIntervalSize, int* returnSize, int** returnColumnSizes) {
    int **result = malloc(sizeof(int *) * (intervalsSize + 1));
    int count = 0, i = 0;
    int start = newInterval[0], end = newInterval[1];
    // 1. Intervals that end before the new one starts are kept as they are.
    while (i < intervalsSize && intervals[i][1] < start) {
        result[count++] = makeInterval(intervals[i][0], intervals[i][1]);
        i++;
    }
    // 2. Everything that overlaps the new interval is merged into it.
    while (i < intervalsSize && intervals[i][0] <= end) {
        if (intervals[i][0] < start) start = intervals[i][0];
        if (intervals[i][1] > end) end = intervals[i][1];
        i++;
    }
    result[count++] = makeInterval(start, end);
    // 3. The rest starts after the new interval ends.
    while (i < intervalsSize) {
        result[count++] = makeInterval(intervals[i][0], intervals[i][1]);
        i++;
    }
    *returnSize = count;
    *returnColumnSizes = malloc(sizeof(int) * count);
    for (int k = 0; k < count; k++) (*returnColumnSizes)[k] = 2;
    return result;
}
""",
)

C(
    "K Closest Points to Origin",
    sig="int** kClosestPointsToOrigin(int** points, int pointsSize, int* pointsColSize, int k, "
        "int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    note=NOTE_RET_2D + "\nThe judge owns points: return copies of the chosen rows.",
    helpers=r"""
/* Closest first; ties by x, then y. */
static int drv_cmp_point(const void *a, const void *b) {
    const int *p = *(int *const *) a, *q = *(int *const *) b;
    long long dp = (long long) p[0] * p[0] + (long long) p[1] * p[1];
    long long dq = (long long) q[0] * q[0] + (long long) q[1] * q[1];
    if (dp != dq) return dp < dq ? -1 : 1;
    if (p[0] != q[0]) return p[0] < q[0] ? -1 : 1;
    return (p[1] > q[1]) - (p[1] < q[1]);
}
""",
    main="""
int n = 0, k = 0, rows = 0, *inCols = NULL;
int *flat;
if (drv_nL >= 2) {
    flat = drv_ints(drv_line(0), &n);
    k = drv_int(drv_line(1));
} else {
    flat = drv_ints(data, &n);
    if (n > 0) k = flat[--n];
}
int **points = drv_pairs(flat, n, &rows, &inCols);
int returnSize = 0, *cols = NULL;
int **res = kClosestPointsToOrigin(points, rows, inCols, k < rows ? k : rows, &returnSize, &cols);
/* Any order is accepted: printed closest first (ties by x, then y). */
if (res && returnSize > 0) qsort(res, (size_t) returnSize, sizeof(int *), drv_cmp_point);
drv_print_rows(res, res ? returnSize : 0, cols);
drv_free_rows(res, res ? returnSize : 0);
free(cols);
drv_free_rows(points, rows);
free(inCols);
free(flat);
""",
    solution=r"""
static long long squaredDistance(const int *point) {
    return (long long) point[0] * point[0] + (long long) point[1] * point[1];
}

static int byDistance(const void *a, const void *b) {
    long long da = squaredDistance(*(int *const *) a), db = squaredDistance(*(int *const *) b);
    return (da > db) - (da < db);
}

int** kClosestPointsToOrigin(int** points, int pointsSize, int* pointsColSize, int k,
                             int* returnSize, int** returnColumnSizes) {
    if (k > pointsSize) k = pointsSize;
    if (k < 0) k = 0;
    // Sort a copy of the row pointers by distance (the caller's array keeps its order).
    int **sorted = malloc(sizeof(int *) * (pointsSize > 0 ? pointsSize : 1));
    for (int i = 0; i < pointsSize; i++) sorted[i] = points[i];
    qsort(sorted, pointsSize, sizeof(int *), byDistance);

    int **result = malloc(sizeof(int *) * (k > 0 ? k : 1));
    *returnColumnSizes = malloc(sizeof(int) * (k > 0 ? k : 1));
    for (int i = 0; i < k; i++) {
        result[i] = malloc(sizeof(int) * 2);
        result[i][0] = sorted[i][0];
        result[i][1] = sorted[i][1];
        (*returnColumnSizes)[i] = 2;
    }
    *returnSize = k;
    free(sorted);
    return result;
}
""",
)

C(
    "Letter Combinations of a Phone Number",
    sig="char** letterCombinationsOfAPhoneNumber(char* digits, int* returnSize)",
    ret=RET_1D,
    note=NOTE_RET_STRINGS,
    main="""
char *digits = drv_trim(drv_line(0));
int returnSize = 0;
char **res = letterCombinationsOfAPhoneNumber(digits, &returnSize);
drv_print_strings(res, res ? returnSize : 0, "\\n");
drv_free_strings(res, res ? returnSize : 0);
free(digits);
""",
    solution=STRING_LIST + r"""
static const char *const KEYS[10] = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};

// current[0..index-1] holds the letters chosen for the first `index` digits.
static void backtrack(const char *digits, int index, char *current, StringList *result) {
    if (digits[index] == '\0') {
        current[index] = '\0';
        stringListAdd(result, current);
        return;
    }
    char d = digits[index];
    if (d < '2' || d > '9') return;               // this key has no letters
    for (const char *letter = KEYS[d - '0']; *letter != '\0'; letter++) {
        current[index] = *letter;
        backtrack(digits, index + 1, current, result);
    }
}

char** letterCombinationsOfAPhoneNumber(char* digits, int* returnSize) {
    StringList result = {0};
    size_t n = strlen(digits);
    if (n > 0) {
        char *current = malloc(n + 1);
        backtrack(digits, 0, current, &result);
        free(current);
    }
    *returnSize = result.count;
    return result.items;
}
""",
)

C(
    "Merge Intervals",
    sig="int** merge(int** intervals, int intervalsSize, int* intervalsColSize, int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    note=NOTE_RET_2D + "\nThe judge owns intervals: return new rows, do not hand back its rows.",
    main="""
int n = 0, rows = 0, *inCols = NULL;
int *flat = drv_ints(data, &n);
int **intervals = drv_pairs(flat, n, &rows, &inCols);
int returnSize = 0, *cols = NULL;
int **res = merge(intervals, rows, inCols, &returnSize, &cols);
drv_print_rows(res, res ? returnSize : 0, cols);
drv_free_rows(res, res ? returnSize : 0);
free(cols);
drv_free_rows(intervals, rows);
free(inCols);
free(flat);
""",
    solution=r"""
static int byStart(const void *a, const void *b) {
    int x = (*(int *const *) a)[0], y = (*(int *const *) b)[0];
    return (x > y) - (x < y);
}

int** merge(int** intervals, int intervalsSize, int* intervalsColSize, int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (intervalsSize == 0) return NULL;

    // Sort a copy of the row pointers by start (the caller's array keeps its order).
    int **sorted = malloc(sizeof(int *) * intervalsSize);
    for (int i = 0; i < intervalsSize; i++) sorted[i] = intervals[i];
    qsort(sorted, intervalsSize, sizeof(int *), byStart);

    int **merged = malloc(sizeof(int *) * intervalsSize);
    int count = 0;
    for (int i = 0; i < intervalsSize; i++) {
        if (count == 0 || merged[count - 1][1] < sorted[i][0]) {
            // No overlap with the last merged interval: start a new one.
            merged[count] = malloc(sizeof(int) * 2);
            merged[count][0] = sorted[i][0];
            merged[count][1] = sorted[i][1];
            count++;
        } else if (sorted[i][1] > merged[count - 1][1]) {
            merged[count - 1][1] = sorted[i][1];      // overlap: extend the last interval
        }
    }
    free(sorted);

    *returnSize = count;
    *returnColumnSizes = malloc(sizeof(int) * count);
    for (int i = 0; i < count; i++) (*returnColumnSizes)[i] = 2;
    return merged;
}
""",
)

C(
    "N-Queens",
    sig="char*** nQueens(int n, int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    note="Return an array of *returnSize boards. Board i is an array of (*returnColumnSizes)[i] (= n)\n"
         "NUL-terminated strings of 'Q' and '.', one per row.\n"
         "Note: The returned array, every board, every row string and *returnColumnSizes must be\n"
         "malloced, assume caller calls free().",
    main="""
/* Each board is n strings made of 'Q' and '.'. Boards are printed separated by a blank line. */
int returnSize = 0, *cols = NULL;
char ***res = nQueens(drv_int(data), &returnSize, &cols);
int count = res && cols && returnSize > 0 ? returnSize : 0;
char **boards = drv_alloc(sizeof(char *) * (size_t) count);
for (int b = 0; b < count; b++) {
    size_t cap = 1;
    for (int r = 0; r < cols[b]; r++) cap += 2 * strlen(res[b][r]) + 1;
    char *text = drv_alloc(cap);
    size_t len = 0;
    for (int r = 0; r < cols[b]; r++) {
        if (r) text[len++] = '\\n';
        for (size_t i = 0; res[b][r][i]; i++) { if (i) text[len++] = ' '; text[len++] = res[b][r][i]; }
    }
    boards[b] = text;
    drv_free_strings(res[b], cols[b]);
}
qsort(boards, (size_t) count, sizeof(char *), drv_cmp_str);
drv_print_strings(boards, count, "\\n\\n");
drv_free_strings(boards, count);
free(res);
free(cols);
""",
    solution=r"""
typedef struct {
    char ***boards;
    int count, cap;
} BoardList;

// Stores a copy of the current board.
static void addBoard(BoardList *list, char **board, int n) {
    if (list->count == list->cap) {
        list->cap = list->cap > 0 ? list->cap * 2 : 16;
        list->boards = realloc(list->boards, sizeof(char **) * list->cap);
    }
    char **copy = malloc(sizeof(char *) * n);
    for (int r = 0; r < n; r++) {
        copy[r] = malloc(n + 1);
        memcpy(copy[r], board[r], n + 1);
    }
    list->boards[list->count++] = copy;
}

// Places one queen per row; cols/diag/anti mark the columns and diagonals already attacked.
static void place(int row, int n, char **board, bool *cols, bool *diag, bool *anti, BoardList *result) {
    if (row == n) {
        addBoard(result, board, n);
        return;
    }
    for (int col = 0; col < n; col++) {
        int d = row - col + n, a = row + col;
        if (cols[col] || diag[d] || anti[a]) continue;
        cols[col] = diag[d] = anti[a] = true;
        board[row][col] = 'Q';
        place(row + 1, n, board, cols, diag, anti, result);
        board[row][col] = '.';
        cols[col] = diag[d] = anti[a] = false;
    }
}

char*** nQueens(int n, int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (n <= 0) return NULL;

    char **board = malloc(sizeof(char *) * n);
    for (int r = 0; r < n; r++) {
        board[r] = malloc(n + 1);
        memset(board[r], '.', n);
        board[r][n] = '\0';
    }
    bool *cols = calloc(n, sizeof(bool));
    bool *diag = calloc(2 * n + 1, sizeof(bool));
    bool *anti = calloc(2 * n + 1, sizeof(bool));
    BoardList result = {0};
    place(0, n, board, cols, diag, anti, &result);

    for (int r = 0; r < n; r++) free(board[r]);
    free(board);
    free(cols);
    free(diag);
    free(anti);

    *returnSize = result.count;
    *returnColumnSizes = malloc(sizeof(int) * (result.count > 0 ? result.count : 1));
    for (int i = 0; i < result.count; i++) (*returnColumnSizes)[i] = n;
    return result.boards;
}
""",
)

C(
    "Pacific Atlantic Water Flow",
    sig="int** pacificAtlanticWaterFlow(int** heights, int heightsSize, int* heightsColSize, "
        "int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    note="heights has heightsSize rows; row i has heightsColSize[i] values (the judge owns it).\n"
         "Each answer row is a [row, col] pair.\n" + NOTE_RET_2D,
    main="""
/* One row of heights per line. The answer is printed as "row col" pairs in row-major order. */
int rows = 0, *inCols = NULL, returnSize = 0, *cols = NULL;
int **heights = drv_matrix(0, drv_nL, &rows, &inCols);
int **res = pacificAtlanticWaterFlow(heights, rows, inCols, &returnSize, &cols);
int count = res && cols && returnSize > 0 ? returnSize : 0;
drv_row *cells = drv_alloc(sizeof(drv_row) * (size_t) count);
for (int i = 0; i < count; i++) { cells[i].v = res[i]; cells[i].n = cols[i]; }
qsort(cells, (size_t) count, sizeof(drv_row), drv_cmp_row);
int printed = 0;
for (int i = 0; i < count; i++) {
    for (int j = 0; j < cells[i].n; j++) printf(printed++ ? " %d" : "%d", cells[i].v[j]);
}
putchar('\\n');
free(cells);
drv_free_rows(res, count);
free(cols);
drv_free_rows(heights, rows);
free(inCols);
""",
    solution=r"""
// Marks every cell from which water can flow down to (r, c): walk uphill from the ocean.
static void climb(int **heights, int m, int n, bool *reached, int r, int c) {
    static const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    if (reached[r * n + c]) return;
    reached[r * n + c] = true;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
        if (heights[nr][nc] >= heights[r][c]) climb(heights, m, n, reached, nr, nc);
    }
}

int** pacificAtlanticWaterFlow(int** heights, int heightsSize, int* heightsColSize,
                               int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (heightsSize == 0 || heightsColSize[0] == 0) return NULL;
    int m = heightsSize, n = heightsColSize[0];
    bool *pacific = calloc((size_t) m * n, sizeof(bool));
    bool *atlantic = calloc((size_t) m * n, sizeof(bool));
    // The Pacific touches the top and left edges, the Atlantic the bottom and right edges.
    for (int r = 0; r < m; r++) {
        climb(heights, m, n, pacific, r, 0);
        climb(heights, m, n, atlantic, r, n - 1);
    }
    for (int c = 0; c < n; c++) {
        climb(heights, m, n, pacific, 0, c);
        climb(heights, m, n, atlantic, m - 1, c);
    }

    int **result = malloc(sizeof(int *) * m * n);
    *returnColumnSizes = malloc(sizeof(int) * m * n);
    for (int r = 0; r < m; r++) {
        for (int c = 0; c < n; c++) {
            if (!pacific[r * n + c] || !atlantic[r * n + c]) continue;
            int *cell = malloc(sizeof(int) * 2);
            cell[0] = r;
            cell[1] = c;
            result[*returnSize] = cell;
            (*returnColumnSizes)[(*returnSize)++] = 2;
        }
    }
    free(pacific);
    free(atlantic);
    return result;
}
""",
)

C(
    "Pascal's Triangle",
    sig="int** generate(int numRows, int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    note=NOTE_RET_2D,
    main="""
int returnSize = 0, *cols = NULL;
int **res = generate(drv_int(data), &returnSize, &cols);
drv_print_rows(res, res ? returnSize : 0, cols);
drv_free_rows(res, res ? returnSize : 0);
free(cols);
""",
    solution=r"""
int** generate(int numRows, int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (numRows <= 0) return NULL;
    int **triangle = malloc(sizeof(int *) * numRows);
    *returnColumnSizes = malloc(sizeof(int) * numRows);
    for (int i = 0; i < numRows; i++) {
        triangle[i] = malloc(sizeof(int) * (i + 1));
        (*returnColumnSizes)[i] = i + 1;
        triangle[i][0] = triangle[i][i] = 1;
        // Every inner value is the sum of the two values above it.
        for (int j = 1; j < i; j++) {
            triangle[i][j] = triangle[i - 1][j - 1] + triangle[i - 1][j];
        }
    }
    *returnSize = numRows;
    return triangle;
}
""",
)

C(
    "Permutations",
    sig="int** permutations(int* nums, int numsSize, int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    note=NOTE_RET_2D + "\nThe judge owns nums: read it, do not free it.",
    main="""
int n = 0, returnSize = 0, *cols = NULL;
int *nums = drv_ints(data, &n);
int **res = permutations(nums, n, &returnSize, &cols);
""" + _PRINT_CANONICAL.format(sort="false") + "free(nums);\n",
    solution=ROW_LIST + r"""
// current[0..depth-1] is the permutation built so far; used[i] marks the values already in it.
static void backtrack(const int *nums, int numsSize, bool *used, int *current, int depth, RowList *result) {
    if (depth == numsSize) {
        rowListAdd(result, current, depth);
        return;
    }
    for (int i = 0; i < numsSize; i++) {
        if (used[i]) continue;
        used[i] = true;
        current[depth] = nums[i];
        backtrack(nums, numsSize, used, current, depth + 1, result);
        used[i] = false;
    }
}

int** permutations(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    RowList result = {0};
    bool *used = calloc(numsSize > 0 ? numsSize : 1, sizeof(bool));
    int *current = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    backtrack(nums, numsSize, used, current, 0, &result);
    free(used);
    free(current);
    *returnSize = result.count;
    *returnColumnSizes = result.sizes;
    return result.rows;
}
""",
)

C(
    "Remove Invalid Parentheses",
    sig="char** removeInvalidParentheses(char* s, int* returnSize)",
    ret=RET_1D,
    note=NOTE_RET_STRINGS + "\nThe judge owns s: do not modify or free it.",
    main="""
/* Any order is accepted: the results are printed sorted, one per line. */
char *s = drv_trim(data);
int returnSize = 0;
char **res = removeInvalidParentheses(s, &returnSize);
if (drv_print_sorted_unique(res, res ? returnSize : 0, true) == 0) puts("['']");
drv_free_strings(res, res ? returnSize : 0);
free(s);
""",
    solution=STRING_LIST + r"""
static bool isBalanced(const char *s) {
    int balance = 0;
    for (; *s != '\0'; s++) {
        if (*s == '(') balance++;
        else if (*s == ')' && --balance < 0) return false;
    }
    return balance == 0;
}

// Removes `openLeft` more '(' and `closeLeft` more ')' from s, only at positions >= start.
static void removeFrom(const char *s, int start, int openLeft, int closeLeft, StringList *result) {
    if (openLeft == 0 && closeLeft == 0) {
        if (isBalanced(s)) stringListAdd(result, s);
        return;
    }
    int n = (int) strlen(s);
    char *shorter = malloc(n + 1);
    for (int i = start; i < n; i++) {
        // Removing either of two equal neighbours gives the same string: only try the first.
        if (i > start && s[i] == s[i - 1]) continue;
        bool removeOpen = s[i] == '(' && openLeft > 0;
        bool removeClose = s[i] == ')' && closeLeft > 0;
        if (!removeOpen && !removeClose) continue;
        memcpy(shorter, s, i);
        memcpy(shorter + i, s + i + 1, n - i);         // copies the NUL as well
        removeFrom(shorter, i, openLeft - removeOpen, closeLeft - removeClose, result);
    }
    free(shorter);
}

char** removeInvalidParentheses(char* s, int* returnSize) {
    // The minimum number of removals: every ')' without a partner, and every '(' left open.
    int openExtra = 0, closeExtra = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        if (s[i] == '(') {
            openExtra++;
        } else if (s[i] == ')') {
            if (openExtra > 0) openExtra--;
            else closeExtra++;
        }
    }
    StringList result = {0};
    removeFrom(s, 0, openExtra, closeExtra, &result);
    *returnSize = result.count;
    return result.items;
}
""",
)

C(
    "Subsets",
    sig="int** subsets(int* nums, int numsSize, int* returnSize, int** returnColumnSizes)",
    ret=RET_2D,
    note=NOTE_RET_2D + "\nThe judge owns nums: read it, do not free it.",
    helpers=r"""
typedef struct { int *v; int n; unsigned long long mask; int order; } drv_subset;
static const int *drv_sub_nums;
static int drv_sub_n;
/* Index of the first occurrence of v in the input (0 when it is absent). */
static int drv_sub_pos(int v) {
    for (int i = 0; i < drv_sub_n; i++) if (drv_sub_nums[i] == v) return i;
    return 0;
}
static int drv_cmp_by_pos(const void *a, const void *b) {
    int x = drv_sub_pos(*(const int *) a), y = drv_sub_pos(*(const int *) b);
    return (x > y) - (x < y);
}
static int drv_cmp_subset(const void *a, const void *b) {
    const drv_subset *x = a, *y = b;
    if (x->mask != y->mask) return x->mask < y->mask ? -1 : 1;
    return (x->order > y->order) - (x->order < y->order);
}
""",
    main="""
/* Any order is accepted. Each subset is printed in the order its values appear in the input;
 * the subsets are ordered by the bitmask of chosen positions (empty set first). */
int n = 0, returnSize = 0, *cols = NULL;
int *nums = drv_ints(data, &n);
int **res = subsets(nums, n, &returnSize, &cols);
int count = res && cols && returnSize > 0 ? returnSize : 0;
drv_sub_nums = nums;
drv_sub_n = n;
drv_subset *all = drv_alloc(sizeof(drv_subset) * (size_t) count);
for (int i = 0; i < count; i++) {
    all[i].n = cols[i];
    all[i].v = res[i];
    all[i].order = i;
    all[i].mask = 0;
    qsort(all[i].v, (size_t) all[i].n, sizeof(int), drv_cmp_by_pos);
    for (int j = 0; j < all[i].n; j++) {
        int pos = drv_sub_pos(all[i].v[j]);
        all[i].mask |= 1ULL << (pos < 63 ? pos : 63);
    }
}
qsort(all, (size_t) count, sizeof(drv_subset), drv_cmp_subset);
if (count == 0) putchar('\\n');
for (int i = 0; i < count; i++) drv_print_ints(all[i].v, all[i].n);
free(all);
drv_free_rows(res, count);
free(cols);
free(nums);
""",
    solution=ROW_LIST + r"""
// Records current[0..depth-1], then extends it with each of nums[start..].
static void backtrack(const int *nums, int numsSize, int start, int *current, int depth, RowList *result) {
    rowListAdd(result, current, depth);
    for (int i = start; i < numsSize; i++) {
        current[depth] = nums[i];
        backtrack(nums, numsSize, i + 1, current, depth + 1, result);
    }
}

int** subsets(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    RowList result = {0};
    int *current = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    backtrack(nums, numsSize, 0, current, 0, &result);
    free(current);
    *returnSize = result.count;
    *returnColumnSizes = result.sizes;
    return result.rows;
}
""",
)

C(
    "Top K Frequent Elements",
    sig="int* topKFrequentElements(int* nums, int numsSize, int k, int* returnSize)",
    ret=RET_1D,
    note=NOTE_RET_ARRAY + "\nThe judge owns nums: read it, do not free it.",
    helpers=r"""
static const int *drv_top_nums;
static int drv_top_n;
/* Most frequent first; ties by first appearance in the input. */
static int drv_cmp_frequency(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    int fx = 0, fy = 0, px = INT_MAX, py = INT_MAX;
    for (int i = 0; i < drv_top_n; i++) {
        if (drv_top_nums[i] == x) { fx++; if (px == INT_MAX) px = i; }
        if (drv_top_nums[i] == y) { fy++; if (py == INT_MAX) py = i; }
    }
    if (fx != fy) return fx > fy ? -1 : 1;
    return (px > py) - (px < py);
}
""",
    main="""
/* Line 1: nums. Line 2: k. Any order is accepted: printed most frequent first (ties by first appearance). */
int n = 0, returnSize = 0;
int *nums = drv_ints(drv_line(0), &n);
int k = drv_int(drv_line(1));
int *res = topKFrequentElements(nums, n, k, &returnSize);
int count = res && returnSize > 0 ? returnSize : 0;
drv_top_nums = nums;
drv_top_n = n;
if (count > 0) qsort(res, (size_t) count, sizeof(int), drv_cmp_frequency);
drv_print_ints(res, count);
free(res);
free(nums);
""",
    solution=r"""
typedef struct {
    int value;
    int count;      // how often the value occurs
    int first;      // index of its first occurrence
} Entry;

static int byValue(const void *a, const void *b) {
    const Entry *x = a, *y = b;
    if (x->value != y->value) return x->value < y->value ? -1 : 1;
    return x->first - y->first;
}

static int byCountDescending(const void *a, const void *b) {
    const Entry *x = a, *y = b;
    if (x->count != y->count) return y->count - x->count;
    return x->first - y->first;            // ties: the value that appeared first wins
}

int* topKFrequentElements(int* nums, int numsSize, int k, int* returnSize) {
    *returnSize = 0;
    if (numsSize == 0 || k <= 0) return NULL;

    // Sort (value, index) pairs by value, then squeeze every run of equal values into one entry.
    Entry *entries = malloc(sizeof(Entry) * numsSize);
    for (int i = 0; i < numsSize; i++) {
        entries[i].value = nums[i];
        entries[i].count = 1;
        entries[i].first = i;
    }
    qsort(entries, numsSize, sizeof(Entry), byValue);
    int distinct = 0;
    for (int i = 0; i < numsSize; i++) {
        if (distinct > 0 && entries[distinct - 1].value == entries[i].value) {
            entries[distinct - 1].count++;
        } else {
            entries[distinct++] = entries[i];
        }
    }

    qsort(entries, distinct, sizeof(Entry), byCountDescending);
    if (k > distinct) k = distinct;
    int *result = malloc(sizeof(int) * k);
    for (int i = 0; i < k; i++) result[i] = entries[i].value;
    *returnSize = k;
    free(entries);
    return result;
}
""",
)

C(
    "Word Break II",
    sig="char** wordBreakIi(char* s, char** wordDict, int wordDictSize, int* returnSize)",
    ret=RET_1D,
    note=NOTE_RET_STRINGS + "\nThe judge owns s and wordDict: read them, do not free them.",
    main="""
/* Line 1: s. Line 2: dictionary words. Any order is accepted: sentences are printed sorted, one per line. */
char *s = drv_trim(drv_line(0));
int n = 0, returnSize = 0;
char **wordDict = drv_toks(drv_line(1), &n);
char **res = wordBreakIi(s, wordDict, n, &returnSize);
if (drv_print_sorted_unique(res, res ? returnSize : 0, false) == 0) putchar('\\n');
drv_free_strings(res, res ? returnSize : 0);
drv_free_toks(wordDict, n);
free(s);
""",
    solution=STRING_LIST + r"""
// True when the `len` characters at `text` are one of the dictionary words.
static bool inDictionary(const char *text, int len, char **wordDict, int wordDictSize) {
    for (int i = 0; i < wordDictSize; i++) {
        if ((int) strlen(wordDict[i]) == len && strncmp(text, wordDict[i], len) == 0) return true;
    }
    return false;
}

// sentence[0..len-1] covers s[0..start-1]; extend it with every word that starts at `start`.
static void build(const char *s, int n, int start, char **wordDict, int wordDictSize,
                  const bool *breakable, char *sentence, int len, StringList *result) {
    if (start == n) {
        sentence[len] = '\0';
        stringListAdd(result, sentence);
        return;
    }
    for (int end = start + 1; end <= n; end++) {
        // Skip words after which the rest of s cannot be completed.
        if (!breakable[end] || !inDictionary(s + start, end - start, wordDict, wordDictSize)) continue;
        int pos = len;
        if (pos > 0) sentence[pos++] = ' ';
        memcpy(sentence + pos, s + start, end - start);
        build(s, n, end, wordDict, wordDictSize, breakable, sentence, pos + end - start, result);
    }
}

char** wordBreakIi(char* s, char** wordDict, int wordDictSize, int* returnSize) {
    int n = (int) strlen(s);
    // breakable[i]: the suffix s[i..] can be split into dictionary words (prunes dead ends).
    bool *breakable = calloc((size_t) n + 1, sizeof(bool));
    breakable[n] = true;
    for (int start = n - 1; start >= 0; start--) {
        for (int end = start + 1; end <= n && !breakable[start]; end++) {
            breakable[start] = breakable[end] && inDictionary(s + start, end - start, wordDict, wordDictSize);
        }
    }
    StringList result = {0};
    char *sentence = malloc(2 * (size_t) n + 2);       // the letters plus at most one space per letter
    if (n > 0) build(s, n, 0, wordDict, wordDictSize, breakable, sentence, 0, &result);
    free(sentence);
    free(breakable);
    *returnSize = result.count;
    return result.items;
}
""",
)

C(
    "Word Search II",
    sig="char** wordSearchIi(char** board, int boardSize, int* boardColSize, char** words, int wordsSize, int* returnSize)",
    ret=RET_1D,
    note="board has boardSize rows; row i has boardColSize[i] letters (rows are not NUL-terminated).\n"
         "Return a malloced array of *returnSize strings; each entry may point at one of the input\n"
         "words (or be any string that outlives the call). The judge frees only the array itself.\n"
         "The judge owns board and words: you may overwrite board cells, do not free anything.",
    main="""
/* One board row per line (letters separated by spaces); the last line is the word list.
 * Any order is accepted: found words are printed in word-list order. */
int m = drv_nL - 1;
char **board = drv_alloc(sizeof(char *) * (size_t) m);
int *boardCols = drv_alloc(sizeof(int) * (size_t) m);
for (int i = 0; i < m; i++) {
    int n = 0;
    char **cells = drv_toks(drv_line(i), &n);
    board[i] = drv_alloc((size_t) n + 1);
    for (int j = 0; j < n; j++) board[i][j] = cells[j][0];
    boardCols[i] = n;
    drv_free_toks(cells, n);
}
int nw = 0, returnSize = 0;
char **words = drv_toks(drv_line(drv_nL - 1), &nw);
char **res = wordSearchIi(board, m, boardCols, words, nw, &returnSize);
int count = res && returnSize > 0 ? returnSize : 0;
bool *used = drv_alloc((size_t) count);
int printed = 0;
for (int w = 0; w < nw; w++) {
    for (int i = 0; i < count; i++) {
        if (used[i] || !res[i] || strcmp(res[i], words[w]) != 0) continue;
        /* Each found word is printed once, even when the answer lists it twice. */
        for (int j = i; j < count; j++) if (res[j] && strcmp(res[j], words[w]) == 0) used[j] = true;
        if (printed++) putchar(' ');
        fputs(words[w], stdout);
        break;
    }
}
putchar('\\n');
free(used);
free(res);
drv_free_toks(words, nw);
for (int i = 0; i < m; i++) free(board[i]);
free(board);
free(boardCols);
""",
    solution=r"""
#define ALPHABET 128    // one child per ASCII character

typedef struct TrieNode {
    struct TrieNode *children[ALPHABET];
    char *word;         // set on the node that ends a word
} TrieNode;

static void freeTrie(TrieNode *node) {
    if (node == NULL) return;
    for (int i = 0; i < ALPHABET; i++) freeTrie(node->children[i]);
    free(node);
}

// Continues a path that has reached trie node `node` with the cell (r, c).
static void dfs(char **board, int boardSize, const int *boardColSize, int r, int c,
                TrieNode *node, char **found, int *foundCount) {
    if (r < 0 || r >= boardSize || c < 0 || c >= boardColSize[r]) return;
    char ch = board[r][c];
    if (ch == '#' || (unsigned char) ch >= ALPHABET) return;      // '#' marks a cell already on the path
    TrieNode *next = node->children[(unsigned char) ch];
    if (next == NULL) return;                                      // no word continues this way
    if (next->word != NULL) {
        found[(*foundCount)++] = next->word;
        next->word = NULL;                                         // report each word once
    }
    board[r][c] = '#';
    dfs(board, boardSize, boardColSize, r + 1, c, next, found, foundCount);
    dfs(board, boardSize, boardColSize, r - 1, c, next, found, foundCount);
    dfs(board, boardSize, boardColSize, r, c + 1, next, found, foundCount);
    dfs(board, boardSize, boardColSize, r, c - 1, next, found, foundCount);
    board[r][c] = ch;
}

char** wordSearchIi(char** board, int boardSize, int* boardColSize, char** words, int wordsSize, int* returnSize) {
    // Put every word in a trie so that one walk over the board searches for all of them at once.
    TrieNode *root = calloc(1, sizeof(TrieNode));
    for (int w = 0; w < wordsSize; w++) {
        TrieNode *node = root;
        const char *p = words[w];
        for (; *p != '\0' && (unsigned char) *p < ALPHABET; p++) {
            unsigned char ch = (unsigned char) *p;
            if (node->children[ch] == NULL) node->children[ch] = calloc(1, sizeof(TrieNode));
            node = node->children[ch];
        }
        if (*p == '\0' && node != root) node->word = words[w];
    }

    char **found = malloc(sizeof(char *) * (wordsSize > 0 ? wordsSize : 1));
    *returnSize = 0;
    for (int r = 0; r < boardSize; r++) {
        for (int c = 0; c < boardColSize[r]; c++) {
            dfs(board, boardSize, boardColSize, r, c, root, found, returnSize);
        }
    }
    freeTrie(root);
    return found;
}
""",
)

C(
    "Clone Graph",
    sig="struct Node* cloneGraph(struct Node* s)",
    ret="return NULL;",
    doc=GRAPH_NODE_DOC,
    note="Return a deep copy of the graph reachable from s: every node of the copy and every\n"
         "neighbors array must be newly malloced. The judge owns the original graph (do not modify\n"
         "or free it) and takes ownership of the copy.",
    needs=("Node",),
    helpers=r"""
static struct Node **drv_nodes;
static int drv_node_count;
static int drv_node_index(const struct Node *p) {
    for (int i = 0; i < drv_node_count; i++) if (drv_nodes[i] == p) return i;
    return -1;
}
static struct Node *drv_node_by_val(int val) {
    for (int i = 0; i < drv_node_count; i++) if (drv_nodes[i]->val == val) return drv_nodes[i];
    return NULL;
}
static void drv_link(struct Node *a, struct Node *b) {
    for (int i = 0; i < a->numNeighbors; i++) if (a->neighbors[i] == b) return;
    a->neighbors[a->numNeighbors++] = b;
}
""",
    main="""
/* Input: undirected edges as "u v" pairs (a single value is a one-node graph).
 * The driver clones from the first node, checks the copy is deep, and prints it back in the same form. */
int n = 0;
int *vals = drv_ints(data, &n);
if (n == 0) { putchar('\\n'); return 0; }
drv_nodes = drv_alloc(sizeof(struct Node *) * (size_t) n);
for (int i = 0; i < n; i++) {
    if (drv_node_by_val(vals[i])) continue;
    struct Node *node = drv_alloc(sizeof(struct Node));
    node->val = vals[i];
    node->numNeighbors = 0;
    node->neighbors = drv_alloc(sizeof(struct Node *) * (size_t) n);
    drv_nodes[drv_node_count++] = node;
}
for (int i = 0; i + 1 < n; i += 2) {
    struct Node *a = drv_node_by_val(vals[i]), *b = drv_node_by_val(vals[i + 1]);
    drv_link(a, b);
    drv_link(b, a);
}
struct Node *start = drv_node_by_val(vals[0]);
struct Node *copy = cloneGraph(start);
if (!copy) { puts("null"); return 0; }
/* Walk the original and the copy together: same values and neighbor order, but no shared nodes. */
struct Node **match = drv_alloc(sizeof(struct Node *) * (size_t) drv_node_count);
int *queue = drv_alloc(sizeof(int) * (size_t) drv_node_count);
int head = 0, tail = 0;
bool deep = true;
match[drv_node_index(start)] = copy;
queue[tail++] = drv_node_index(start);
while (deep && head < tail) {
    struct Node *o = drv_nodes[queue[head]], *c = match[queue[head]];
    head++;
    if (!c || drv_node_index(c) >= 0 || c->val != o->val || c->numNeighbors != o->numNeighbors
            || (o->numNeighbors > 0 && !c->neighbors)) { deep = false; break; }
    for (int i = 0; i < o->numNeighbors; i++) {
        int oi = drv_node_index(o->neighbors[i]);
        struct Node *cn = c->neighbors[i];
        if (!match[oi]) { match[oi] = cn; queue[tail++] = oi; }
        else if (match[oi] != cn) { deep = false; break; }
    }
}
puts(deep ? data : "not a deep copy");
""",
    solution=GRAPH_NODE_DOC + r"""
// Hash map from an original node to its copy (open addressing, doubles when half full).
typedef struct {
    struct Node **originals;
    struct Node **copies;
    int cap, count;
} NodeMap;

// Slot holding `original`, or the free slot where it would be inserted.
static int slotFor(const NodeMap *map, const struct Node *original) {
    size_t hash = ((uintptr_t) original >> 4) * (size_t) 2654435761u;
    int i = (int) (hash & (size_t) (map->cap - 1));
    while (map->originals[i] != NULL && map->originals[i] != original) i = (i + 1) & (map->cap - 1);
    return i;
}

static void mapInsert(NodeMap *map, struct Node *original, struct Node *copy) {
    if (2 * (map->count + 1) > map->cap) {
        NodeMap bigger = {calloc(2 * (size_t) map->cap, sizeof(struct Node *)),
                          calloc(2 * (size_t) map->cap, sizeof(struct Node *)),
                          2 * map->cap, map->count};
        for (int i = 0; i < map->cap; i++) {
            if (map->originals[i] == NULL) continue;
            int j = slotFor(&bigger, map->originals[i]);
            bigger.originals[j] = map->originals[i];
            bigger.copies[j] = map->copies[i];
        }
        free(map->originals);
        free(map->copies);
        *map = bigger;
    }
    int i = slotFor(map, original);
    map->originals[i] = original;
    map->copies[i] = copy;
    map->count++;
}

static struct Node *cloneNode(struct Node *node, NodeMap *map) {
    int slot = slotFor(map, node);
    if (map->originals[slot] != NULL) return map->copies[slot];     // already cloned
    struct Node *copy = malloc(sizeof(struct Node));
    copy->val = node->val;
    copy->numNeighbors = node->numNeighbors;
    copy->neighbors = malloc(sizeof(struct Node *) * (node->numNeighbors > 0 ? node->numNeighbors : 1));
    // Register the copy before visiting the neighbors, otherwise a cycle would recurse forever.
    mapInsert(map, node, copy);
    for (int i = 0; i < node->numNeighbors; i++) {
        copy->neighbors[i] = cloneNode(node->neighbors[i], map);
    }
    return copy;
}

struct Node* cloneGraph(struct Node* s) {
    if (s == NULL) return NULL;
    NodeMap map = {calloc(16, sizeof(struct Node *)), calloc(16, sizeof(struct Node *)), 16, 0};
    struct Node *copy = cloneNode(s, &map);
    free(map.originals);
    free(map.copies);
    return copy;
}
""",
)
