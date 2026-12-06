int** subsets(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    int total = 1 << numsSize;      // 2^n subsets
    int **rows = malloc(sizeof(int *) * total);
    *returnColumnSizes = malloc(sizeof(int) * total);
    // Every number from 0 to 2^n - 1 describes one subset: bit i set = take nums[i].
    for (int mask = 0; mask < total; mask++) {
        int *row = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
        int size = 0;
        for (int i = 0; i < numsSize; i++) {
            if (mask & (1 << i)) row[size++] = nums[i];
        }
        rows[mask] = row;
        (*returnColumnSizes)[mask] = size;
    }
    *returnSize = total;
    return rows;
}
