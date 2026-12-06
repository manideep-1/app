int maximumXorOfTwoNumbersInAnArray(int* nums, int numsSize) {
    int best = 0;
    // XOR every pair and keep the largest result.
    for (int i = 0; i < numsSize; i++) {
        for (int j = i + 1; j < numsSize; j++) {
            int value = nums[i] ^ nums[j];
            if (value > best) best = value;
        }
    }
    return best;
}
