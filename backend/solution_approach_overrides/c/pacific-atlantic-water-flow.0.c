// Lets water flow downhill from (r, c) and reports whether it reaches both oceans.
static bool reachesBothOceans(int **heights, int rows, int cols, int r, int c, bool *seen, int *stack) {
    static const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    bool pacific = false, atlantic = false;
    memset(seen, 0, sizeof(bool) * rows * cols);
    int top = 0;
    seen[r * cols + c] = true;
    stack[top++] = r * cols + c;
    while (top > 0) {
        int cell = stack[--top];
        int cr = cell / cols, cc = cell % cols;
        if (cr == 0 || cc == 0) pacific = true;                   // top or left edge
        if (cr == rows - 1 || cc == cols - 1) atlantic = true;    // bottom or right edge
        if (pacific && atlantic) return true;
        for (int d = 0; d < 4; d++) {
            int nr = cr + dr[d], nc = cc + dc[d];
            if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;
            if (seen[nr * cols + nc] || heights[nr][nc] > heights[cr][cc]) continue;
            seen[nr * cols + nc] = true;
            stack[top++] = nr * cols + nc;
        }
    }
    return false;
}

int** pacificAtlanticWaterFlow(int** heights, int heightsSize, int* heightsColSize,
                               int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (heightsSize == 0 || heightsColSize[0] == 0) return NULL;
    int rows = heightsSize, cols = heightsColSize[0];
    bool *seen = malloc(sizeof(bool) * rows * cols);
    int *stack = malloc(sizeof(int) * rows * cols);

    int **result = malloc(sizeof(int *) * rows * cols);
    *returnColumnSizes = malloc(sizeof(int) * rows * cols);
    // Brute force: run a separate search from every single cell.
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (!reachesBothOceans(heights, rows, cols, r, c, seen, stack)) continue;
            int *cell = malloc(sizeof(int) * 2);
            cell[0] = r;
            cell[1] = c;
            result[*returnSize] = cell;
            (*returnColumnSizes)[(*returnSize)++] = 2;
        }
    }
    free(seen);
    free(stack);
    return result;
}
