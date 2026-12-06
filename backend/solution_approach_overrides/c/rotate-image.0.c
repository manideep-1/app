void rotateImage(int** matrix, int matrixSize, int* matrixColSize) {
    int n = matrixSize;
    if (n == 0) return;
    // Fill a second matrix: the cell (r, c) moves to (c, n - 1 - r).
    int *rotated = malloc(sizeof(int) * n * n);
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < n; c++) {
            rotated[c * n + (n - 1 - r)] = matrix[r][c];
        }
    }
    // Copy the result back, because the caller looks at `matrix`.
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < n; c++) matrix[r][c] = rotated[r * n + c];
    }
    free(rotated);
}
