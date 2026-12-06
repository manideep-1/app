int* spiralMatrix(int** matrix, int matrixSize, int* matrixColSize, int* returnSize) {
    *returnSize = 0;
    if (matrixSize == 0 || matrixColSize[0] == 0) return NULL;
    static const int dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0};     // right, down, left, up
    int rows = matrixSize, cols = matrixColSize[0];
    bool *seen = calloc((size_t) rows * cols, sizeof(bool));
    int *result = malloc(sizeof(int) * rows * cols);

    // Walk cell by cell, turning right whenever the next cell is outside or already visited.
    int r = 0, c = 0, d = 0;
    for (int i = 0; i < rows * cols; i++) {
        result[i] = matrix[r][c];
        seen[r * cols + c] = true;
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= rows || nc < 0 || nc >= cols || seen[nr * cols + nc]) {
            d = (d + 1) % 4;
            nr = r + dr[d];
            nc = c + dc[d];
        }
        r = nr;
        c = nc;
    }
    free(seen);
    *returnSize = rows * cols;
    return result;
}
