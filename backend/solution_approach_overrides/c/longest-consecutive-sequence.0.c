// Linear scan: is `value` anywhere in the array?
static bool contains(const int *nums, int numsSize, long long value) {
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] == value) return true;
    }
    return false;
}

int longestConsecutive(int* nums, int numsSize) {
    int longest = 0;
    for (int i = 0; i < numsSize; i++) {
        // Only count from the first value of a run.
        if (contains(nums, numsSize, (long long) nums[i] - 1)) continue;
        // Search the whole array for the next value, again and again.
        int length = 1;
        while (contains(nums, numsSize, (long long) nums[i] + length)) length++;
        if (length > longest) longest = length;
    }
    return longest;
}
