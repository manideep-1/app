// Number of BSTs that can be built from `size` consecutive values:
// try every value as the root and combine the counts of both sides.
static int countTrees(int size) {
    if (size <= 1) return 1;
    int total = 0;
    for (int left = 0; left < size; left++) {
        total += countTrees(left) * countTrees(size - 1 - left);
    }
    return total;
}

int uniqueBinarySearchTrees(int n) {
    if (n < 0) return 0;
    return countTrees(n);
}
