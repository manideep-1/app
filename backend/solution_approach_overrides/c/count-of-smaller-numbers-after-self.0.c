int* countOfSmallerNumbersAfterSelf(int* nums, int numsSize, int* returnSize) {
    *returnSize = numsSize;
    int *counts = calloc(numsSize > 0 ? numsSize : 1, sizeof(int));
    for (int i = 0; i < numsSize; i++) {
        // Count the smaller values to the right of position i.
        for (int j = i + 1; j < numsSize; j++) {
            if (nums[j] < nums[i]) counts[i]++;
        }
    }
    return counts;
}
