/* Growable list of int rows: collects a "list of lists" answer. */
typedef struct {
    int **rows;
    int *sizes;
    int count, cap;
} RowList;

static int compareInts(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (x > y) - (x < y);
}

// Adds the combination unless the same values (in any order) were already found.
static void addIfNew(RowList *list, const int *path, int size) {
    int *row = malloc(sizeof(int) * (size > 0 ? size : 1));
    if (size > 0) memcpy(row, path, sizeof(int) * size);
    qsort(row, size, sizeof(int), compareInts);
    for (int r = 0; r < list->count; r++) {
        if (list->sizes[r] == size && memcmp(list->rows[r], row, sizeof(int) * size) == 0) {
            free(row);
            return;
        }
    }
    if (list->count == list->cap) {
        list->cap = list->cap > 0 ? list->cap * 2 : 16;
        list->rows = realloc(list->rows, sizeof(int *) * list->cap);
        list->sizes = realloc(list->sizes, sizeof(int) * list->cap);
    }
    list->rows[list->count] = row;
    list->sizes[list->count++] = size;
}

// Try every candidate at every step, so the same combination is reached in every order.
static void build(const int *candidates, int candidatesSize, int remain,
                  int *path, int depth, RowList *result) {
    if (remain == 0) {
        addIfNew(result, path, depth);
        return;
    }
    for (int i = 0; i < candidatesSize; i++) {
        if (candidates[i] <= 0 || candidates[i] > remain) continue;
        path[depth] = candidates[i];
        build(candidates, candidatesSize, remain - candidates[i], path, depth + 1, result);
    }
}

int** combinationSum(int* candidates, int candidatesSize, int target, int* returnSize, int** returnColumnSizes) {
    RowList result = {0};
    if (target >= 0) {
        int *path = malloc(sizeof(int) * ((size_t) target + 1));   // a combination has at most `target` values
        build(candidates, candidatesSize, target, path, 0, &result);
        free(path);
    }
    *returnSize = result.count;
    *returnColumnSizes = result.sizes;
    return result.rows;
}
