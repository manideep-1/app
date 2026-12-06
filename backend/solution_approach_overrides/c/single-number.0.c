int singleNumber(int* nums, int numsSize) {
    // Count the occurrences of every element; the one seen exactly once is the answer.
    for (int i = 0; i < numsSize; i++) {
        int count = 0;
        for (int j = 0; j < numsSize; j++) {
            if (nums[j] == nums[i]) count++;
        }
        if (count == 1) return nums[i];
    }
    return 0;
}
