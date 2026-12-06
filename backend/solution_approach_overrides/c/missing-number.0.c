int missingNumber(int* nums, int numsSize) {
    // Try every candidate 0..n and scan the array for it.
    for (int candidate = 0; candidate <= numsSize; candidate++) {
        bool found = false;
        for (int i = 0; i < numsSize; i++) {
            if (nums[i] == candidate) {
                found = true;
                break;
            }
        }
        if (!found) return candidate;
    }
    return 0;
}
