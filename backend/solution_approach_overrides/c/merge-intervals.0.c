static int byStart(const void *a, const void *b) {
    int x = (*(int *const *) a)[0], y = (*(int *const *) b)[0];
    return (x > y) - (x < y);
}

int** merge(int** intervals, int intervalsSize, int* intervalsColSize, int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (intervalsSize == 0) return NULL;

    // Work on copies of the rows: the judge owns the originals.
    int **merged = malloc(sizeof(int *) * intervalsSize);
    int count = intervalsSize;
    for (int i = 0; i < count; i++) {
        merged[i] = malloc(sizeof(int) * 2);
        merged[i][0] = intervals[i][0];
        merged[i][1] = intervals[i][1];
    }

    // Compare every interval with every later one; an overlapping one is absorbed and removed.
    for (int i = 0; i < count; i++) {
        int j = i + 1;
        while (j < count) {
            int *a = merged[i], *b = merged[j];
            if (a[0] <= b[1] && b[0] <= a[1]) {
                if (b[0] < a[0]) a[0] = b[0];
                if (b[1] > a[1]) a[1] = b[1];
                free(b);
                merged[j] = merged[--count];
                j = i + 1;             // interval i grew: check the others again
            } else {
                j++;
            }
        }
    }
    qsort(merged, count, sizeof(int *), byStart);

    *returnSize = count;
    *returnColumnSizes = malloc(sizeof(int) * count);
    for (int i = 0; i < count; i++) (*returnColumnSizes)[i] = 2;
    return merged;
}
