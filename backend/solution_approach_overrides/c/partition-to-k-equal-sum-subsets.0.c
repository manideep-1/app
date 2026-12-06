static int descending(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (y > x) - (y < x);
}

// Try to put nums[index] into every bucket in turn.
static bool place(const int *nums, int numsSize, int index, int *buckets, int k, int target) {
    if (index == numsSize) {
        for (int b = 0; b < k; b++) {
            if (buckets[b] != target) return false;
        }
        return true;
    }
    for (int b = 0; b < k; b++) {
        if (buckets[b] + nums[index] > target) continue;
        // Buckets with the same fill level are interchangeable: try only the first of them.
        bool triedSameLevel = false;
        for (int earlier = 0; earlier < b; earlier++) {
            if (buckets[earlier] == buckets[b]) {
                triedSameLevel = true;
                break;
            }
        }
        if (triedSameLevel) continue;

        buckets[b] += nums[index];
        if (place(nums, numsSize, index + 1, buckets, k, target)) return true;
        buckets[b] -= nums[index];
    }
    return false;
}

bool partitionToKEqualSumSubsets(int* nums, int numsSize, int k) {
    int total = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    if (k <= 0 || total % k != 0) return false;
    qsort(nums, numsSize, sizeof(int), descending);   // big numbers first fail faster
    int *buckets = calloc(k, sizeof(int));
    bool possible = place(nums, numsSize, 0, buckets, k, total / k);
    free(buckets);
    return possible;
}
