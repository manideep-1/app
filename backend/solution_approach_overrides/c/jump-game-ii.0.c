// Fewest jumps from `position` to the last index, trying every jump length. INT_MAX = stuck.
static int fewestJumps(const int *nums, int numsSize, int position) {
    if (position >= numsSize - 1) return 0;
    int best = INT_MAX;
    for (int step = 1; step <= nums[position]; step++) {
        int rest = fewestJumps(nums, numsSize, position + step);
        if (rest != INT_MAX && rest + 1 < best) best = rest + 1;
    }
    return best;
}

int jump(int* nums, int numsSize) {
    int result = fewestJumps(nums, numsSize, 0);
    return result == INT_MAX ? 0 : result;
}
