int subarraySumEqualsK(int* nums, int numsSize, int k) {
    int count = 0;
    for (int start = 0; start < numsSize; start++) {
        // Extend the subarray that begins at `start`, keeping a running sum.
        long long total = 0;
        for (int end = start; end < numsSize; end++) {
            total += nums[end];
            if (total == k) count++;
        }
    }
    return count;
}
