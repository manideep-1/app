int findTheDuplicateNumber(int* nums, int numsSize) {
    // Compare every pair of positions.
    for (int i = 0; i < numsSize; i++) {
        for (int j = i + 1; j < numsSize; j++) {
            if (nums[i] == nums[j]) return nums[i];
        }
    }
    return numsSize > 0 ? nums[0] : 0;
}
