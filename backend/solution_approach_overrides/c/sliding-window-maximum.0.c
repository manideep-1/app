int* slidingWindowMaximum(int* nums, int numsSize, int k, int* returnSize) {
    *returnSize = 0;
    if (numsSize == 0 || k <= 0) return NULL;
    if (k > numsSize) k = numsSize;
    int windows = numsSize - k + 1;
    int *result = malloc(sizeof(int) * windows);
    // Take the maximum of every window separately.
    for (int start = 0; start < windows; start++) {
        int best = nums[start];
        for (int i = start + 1; i < start + k; i++) {
            if (nums[i] > best) best = nums[i];
        }
        result[start] = best;
    }
    *returnSize = windows;
    return result;
}
