// Number of paths from (row, col) to the bottom-right corner, moving only down or right.
static int countPaths(int row, int col, int m, int n) {
    if (row >= m || col >= n) return 0;                 // walked off the grid
    if (row == m - 1 && col == n - 1) return 1;         // reached the corner
    return countPaths(row + 1, col, m, n) + countPaths(row, col + 1, m, n);
}

int uniquePaths(int m, int n) {
    if (m <= 0 || n <= 0) return 0;
    return countPaths(0, 0, m, n);
}
