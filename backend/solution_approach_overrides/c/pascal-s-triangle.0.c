int** generate(int numRows, int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (numRows <= 0) return NULL;
    int **triangle = malloc(sizeof(int *) * numRows);
    *returnColumnSizes = malloc(sizeof(int) * numRows);
    // Build the triangle row by row, each row from the one above it.
    for (int i = 0; i < numRows; i++) {
        int *row = malloc(sizeof(int) * (i + 1));
        for (int j = 0; j <= i; j++) {
            if (j == 0 || j == i) {
                row[j] = 1;                                              // both ends are 1
            } else {
                row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j];    // sum of the two above
            }
        }
        triangle[i] = row;
        (*returnColumnSizes)[i] = i + 1;
    }
    *returnSize = numRows;
    return triangle;
}
