bool containsDuplicate(int* nums, int numsSize) {
    // Compare every element with every later element.
    for (int i = 0; i < numsSize; i++) {
        for (int j = i + 1; j < numsSize; j++) {
            if (nums[i] == nums[j]) return true;
        }
    }
    return false;
}
