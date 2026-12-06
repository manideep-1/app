static int descending(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (x < y) - (x > y);
}

int kthLargestElementInAnArray(int* nums, int numsSize, int k) {
    if (numsSize == 0 || k <= 0 || k > numsSize) return 0;
    // Sort a copy in descending order and read position k - 1.
    int *sorted = malloc(sizeof(int) * numsSize);
    memcpy(sorted, nums, sizeof(int) * numsSize);
    qsort(sorted, numsSize, sizeof(int), descending);
    int answer = sorted[k - 1];
    free(sorted);
    return answer;
}
