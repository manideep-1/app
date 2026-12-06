int search(int* nums, int numsSize, int target) {
    // Linear scan: look at every element until the target shows up.
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] == target) return i;
    }
    return -1;
}
