static int ascending(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (x > y) - (x < y);
}

void sortColors(int* nums, int numsSize) {
    // Ignore that there are only three colours and use the general-purpose library sort.
    qsort(nums, numsSize, sizeof(int), ascending);
}
