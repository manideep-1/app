// Cheapest way to reach the bottom-right corner from (r, c), trying both moves.
// memo stops the same cell from being explored again and again (-1 = not computed yet).
static long long walk(int **grid, int rows, int cols, int r, int c, long long *memo, bool *known) {
    if (r == rows - 1 && c == cols - 1) return grid[r][c];
    int key = r * cols + c;
    if (known[key]) return memo[key];

    long long best = LLONG_MAX;
    if (r + 1 < rows) {
        long long down = walk(grid, rows, cols, r + 1, c, memo, known);
        if (down < best) best = down;
    }
    if (c + 1 < cols) {
        long long right = walk(grid, rows, cols, r, c + 1, memo, known);
        if (right < best) best = right;
    }
    known[key] = true;
    memo[key] = grid[r][c] + best;
    return memo[key];
}

int minPathSum(int** grid, int gridSize, int* gridColSize) {
    if (gridSize == 0 || gridColSize[0] == 0) return 0;
    int rows = gridSize, cols = gridColSize[0];
    long long *memo = malloc(sizeof(long long) * rows * cols);
    bool *known = calloc((size_t) rows * cols, sizeof(bool));
    int answer = (int) walk(grid, rows, cols, 0, 0, memo, known);
    free(memo);
    free(known);
    return answer;
}
