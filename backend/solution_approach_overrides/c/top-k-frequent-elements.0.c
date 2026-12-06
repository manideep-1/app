int* topKFrequentElements(int* nums, int numsSize, int k, int* returnSize) {
    *returnSize = 0;
    if (numsSize == 0 || k <= 0) return NULL;

    // Count every distinct value by searching the list of values seen so far.
    int *values = malloc(sizeof(int) * numsSize);
    int *counts = malloc(sizeof(int) * numsSize);
    int distinct = 0;
    for (int i = 0; i < numsSize; i++) {
        int j = 0;
        while (j < distinct && values[j] != nums[i]) j++;
        if (j == distinct) {
            values[distinct] = nums[i];
            counts[distinct++] = 0;
        }
        counts[j]++;
    }

    // Pick the most frequent remaining value k times (ties: the value seen first wins).
    if (k > distinct) k = distinct;
    int *result = malloc(sizeof(int) * k);
    for (int picked = 0; picked < k; picked++) {
        int best = 0;
        for (int j = 1; j < distinct; j++) {
            if (counts[j] > counts[best]) best = j;
        }
        result[picked] = values[best];
        counts[best] = -1;      // never pick it again
    }
    *returnSize = k;
    free(values);
    free(counts);
    return result;
}
