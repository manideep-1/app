bool searchA2dMatrix(int** matrix, int matrixSize, int* matrixColSize, int target) {
    // Look at every cell, ignoring the fact that the matrix is sorted.
    for (int r = 0; r < matrixSize; r++) {
        for (int c = 0; c < matrixColSize[r]; c++) {
            if (matrix[r][c] == target) return true;
        }
    }
    return false;
}
