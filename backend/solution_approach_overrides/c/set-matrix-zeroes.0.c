void setMatrixZeroes(int** matrix, int matrixSize, int* matrixColSize) {
    if (matrixSize == 0) return;
    int m = matrixSize, n = matrixColSize[0];
    if (n == 0) return;
    // Keep an untouched copy so that zeros written now are not mistaken for original ones.
    int *original = malloc(sizeof(int) * m * n);
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) original[i * n + j] = matrix[i][j];
    }
    // For every zero of the original, clear its whole row and its whole column.
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            if (original[i * n + j] != 0) continue;
            for (int c = 0; c < n; c++) matrix[i][c] = 0;
            for (int r = 0; r < m; r++) matrix[r][j] = 0;
        }
    }
    free(original);
}
