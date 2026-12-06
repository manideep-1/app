// Can the last index be reached from `index`? Tries every jump length and backtracks.
static bool canReach(const int *nums, int numsSize, int index) {
    if (index >= numsSize - 1) return true;
    for (int step = 1; step <= nums[index]; step++) {
        if (canReach(nums, numsSize, index + step)) return true;
    }
    return false;
}

bool canJump(int* nums, int numsSize) {
    return canReach(nums, numsSize, 0);
}
