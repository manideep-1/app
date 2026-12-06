static int ascending(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (x > y) - (x < y);
}

bool partitionEqualSubsetSum(int* nums, int numsSize) {
    int total = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    if (total % 2 != 0) return false;
    int target = total / 2;

    // Collect the sum of every possible subset, one number at a time.
    int count = 1, cap = 16;
    int *sums = malloc(sizeof(int) * cap);
    sums[0] = 0;    // the empty subset
    for (int i = 0; i < numsSize; i++) {
        if (2 * count > cap) {
            cap = 2 * count;
            sums = realloc(sums, sizeof(int) * cap);
        }
        // Every known sum can also be extended with nums[i].
        for (int j = 0; j < count; j++) sums[count + j] = sums[j] + nums[i];
        count *= 2;
        // Keep each distinct sum only once so the list stays small.
        qsort(sums, count, sizeof(int), ascending);
        int unique = 1;
        for (int j = 1; j < count; j++) {
            if (sums[j] != sums[unique - 1]) sums[unique++] = sums[j];
        }
        count = unique;
    }

    bool found = false;
    for (int j = 0; j < count; j++) {
        if (sums[j] == target) {
            found = true;
            break;
        }
    }
    free(sums);
    return found;
}
