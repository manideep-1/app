int** insert(int** intervals, int intervalsSize, int* intervalsColSize, int* newInterval,
             int newIntervalSize, int* returnSize, int** returnColumnSizes) {
    int total = intervalsSize + 1;
    // Put the new interval at its place in the list (ordered by start)...
    int position = 0;
    while (position < intervalsSize && intervals[position][0] <= newInterval[0]) position++;
    int **everything = malloc(sizeof(int *) * total);
    for (int i = 0; i < position; i++) everything[i] = intervals[i];
    everything[position] = newInterval;
    for (int i = position; i < intervalsSize; i++) everything[i + 1] = intervals[i];

    // ...then walk the list once more and merge neighbours that overlap.
    int **merged = malloc(sizeof(int *) * total);
    int count = 0;
    for (int i = 0; i < total; i++) {
        int start = everything[i][0], end = everything[i][1];
        if (count > 0 && start <= merged[count - 1][1] && merged[count - 1][0] <= end) {
            int *last = merged[count - 1];
            if (start < last[0]) last[0] = start;
            if (end > last[1]) last[1] = end;
        } else {
            merged[count] = malloc(sizeof(int) * 2);
            merged[count][0] = start;
            merged[count][1] = end;
            count++;
        }
    }
    free(everything);

    *returnSize = count;
    *returnColumnSizes = malloc(sizeof(int) * count);
    for (int k = 0; k < count; k++) (*returnColumnSizes)[k] = 2;
    return merged;
}
