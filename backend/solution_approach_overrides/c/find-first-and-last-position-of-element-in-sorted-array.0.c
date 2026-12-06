int* findFirstAndLastPositionOfElementInSortedArray(int* nums, int numsSize, int target, int* returnSize) {
    int *result = malloc(sizeof(int) * 2);
    *returnSize = 2;
    result[0] = result[1] = -1;
    // Scan everything, remembering the first and the latest match.
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] != target) continue;
        if (result[0] == -1) result[0] = i;
        result[1] = i;
    }
    return result;
}
