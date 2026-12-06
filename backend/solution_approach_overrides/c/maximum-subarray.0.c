int maxSubArray(int* nums, int numsSize) {
    if (numsSize == 0) return 0;
    int best = nums[0];
    // Try every start i and every end j, growing the sum of nums[i..j] one element at a time.
    for (int i = 0; i < numsSize; i++) {
        int sum = 0;
        for (int j = i; j < numsSize; j++) {
            sum += nums[j];
            if (sum > best) best = sum;
        }
    }
    return best;
}
