// Try both signs for nums[i] and count the assignments that end exactly on the target.
static int countWays(const int *nums, int numsSize, int i, long long total, int target) {
    if (i == numsSize) return total == target ? 1 : 0;
    return countWays(nums, numsSize, i + 1, total + nums[i], target)
         + countWays(nums, numsSize, i + 1, total - nums[i], target);
}

int targetSum(int* nums, int numsSize, int target) {
    return countWays(nums, numsSize, 0, 0, target);
}
