static void swapInts(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

// Fix position `first` by swapping every remaining element into it.
static void arrange(int *items, int n, int first, int **rows, int *count) {
    if (first >= n - 1) {
        // Everything is fixed: store a copy of this arrangement.
        int *row = malloc(sizeof(int) * (n > 0 ? n : 1));
        if (n > 0) memcpy(row, items, sizeof(int) * n);
        rows[(*count)++] = row;
        return;
    }
    for (int i = first; i < n; i++) {
        swapInts(&items[first], &items[i]);
        arrange(items, n, first + 1, rows, count);
        swapInts(&items[first], &items[i]);     // undo before trying the next element
    }
}

int** permutations(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    // There are n! arrangements in total.
    int total = 1;
    for (int i = 2; i <= numsSize; i++) total *= i;

    int *items = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    if (numsSize > 0) memcpy(items, nums, sizeof(int) * numsSize);
    int **rows = malloc(sizeof(int *) * total);
    int count = 0;
    arrange(items, numsSize, 0, rows, &count);
    free(items);

    *returnSize = count;
    *returnColumnSizes = malloc(sizeof(int) * total);
    for (int i = 0; i < count; i++) (*returnColumnSizes)[i] = numsSize;
    return rows;
}
