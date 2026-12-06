// Best total using houses 0..index: either skip this house or rob it and skip the previous one.
static int best(const int *nums, int index) {
    if (index < 0) return 0;
    int skip = best(nums, index - 1);
    int take = nums[index] + best(nums, index - 2);
    return skip > take ? skip : take;
}

int rob(int* nums, int numsSize) {
    return best(nums, numsSize - 1);
}
