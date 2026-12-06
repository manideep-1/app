static int ascending(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (x > y) - (x < y);
}

// Lexicographic comparison of two arrays of the same length.
static int compareArrays(const int *a, const int *b, int n) {
    for (int i = 0; i < n; i++) {
        if (a[i] != b[i]) return a[i] < b[i] ? -1 : 1;
    }
    return 0;
}

// Builds the permutations of `sorted` in increasing order and stops at the first one
// that is larger than `current`. Returns true once that permutation sits in `candidate`.
static bool search(const int *sorted, int n, bool *used, int *candidate, int depth, const int *current) {
    if (depth == n) return compareArrays(candidate, current, n) > 0;
    for (int i = 0; i < n; i++) {
        if (used[i]) continue;
        if (i > 0 && sorted[i] == sorted[i - 1] && !used[i - 1]) continue;   // same arrangement again
        used[i] = true;
        candidate[depth] = sorted[i];
        if (search(sorted, n, used, candidate, depth + 1, current)) return true;
        used[i] = false;
    }
    return false;
}

void nextPermutation(int* nums, int numsSize) {
    if (numsSize <= 1) return;
    int *sorted = malloc(sizeof(int) * numsSize);
    int *candidate = malloc(sizeof(int) * numsSize);
    bool *used = calloc(numsSize, sizeof(bool));
    memcpy(sorted, nums, sizeof(int) * numsSize);
    qsort(sorted, numsSize, sizeof(int), ascending);

    if (search(sorted, numsSize, used, candidate, 0, nums)) {
        memcpy(nums, candidate, sizeof(int) * numsSize);
    } else {
        // nums was already the largest arrangement: wrap around to the smallest one.
        memcpy(nums, sorted, sizeof(int) * numsSize);
    }
    free(sorted);
    free(candidate);
    free(used);
}
