// Place one queen per row, trying every column that no earlier queen attacks.
// Returns the number of ways to fill rows row..n-1.
static int place(int row, int n, bool *cols, bool *diagDown, bool *diagUp) {
    if (row == n) return 1;
    int total = 0;
    for (int col = 0; col < n; col++) {
        int down = row - col + n;   // constant on a "\" diagonal
        int up = row + col;         // constant on a "/" diagonal
        if (cols[col] || diagDown[down] || diagUp[up]) continue;   // attacked
        cols[col] = diagDown[down] = diagUp[up] = true;
        total += place(row + 1, n, cols, diagDown, diagUp);
        cols[col] = diagDown[down] = diagUp[up] = false;
    }
    return total;
}

int nQueensIi(int n) {
    if (n <= 0) return 0;
    bool *cols = calloc(n, sizeof(bool));
    bool *diagDown = calloc(2 * n + 1, sizeof(bool));
    bool *diagUp = calloc(2 * n + 1, sizeof(bool));
    int total = place(0, n, cols, diagDown, diagUp);
    free(cols);
    free(diagDown);
    free(diagUp);
    return total;
}
