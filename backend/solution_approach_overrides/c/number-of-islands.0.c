int numberOfIslands(char** grid, int gridSize, int* gridColSize) {
    static const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    int rows = gridSize, cols = 0, cells = 0;
    for (int r = 0; r < rows; r++) {
        if (gridColSize[r] > cols) cols = gridColSize[r];
        cells += gridColSize[r];
    }
    if (cells == 0) return 0;

    bool *seen = calloc((size_t) rows * cols, sizeof(bool));
    int *stack = malloc(sizeof(int) * cells);    // cells waiting to be explored (r * cols + c)
    int islands = 0;

    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < gridColSize[r]; c++) {
            if (grid[r][c] != '1' || seen[r * cols + c]) continue;
            // A new island: flood-fill everything connected to this cell.
            islands++;
            int top = 0;
            seen[r * cols + c] = true;
            stack[top++] = r * cols + c;
            while (top > 0) {
                int cell = stack[--top];
                int cr = cell / cols, cc = cell % cols;
                for (int d = 0; d < 4; d++) {
                    int nr = cr + dr[d], nc = cc + dc[d];
                    if (nr < 0 || nr >= rows || nc < 0 || nc >= gridColSize[nr]) continue;
                    if (grid[nr][nc] != '1' || seen[nr * cols + nc]) continue;
                    seen[nr * cols + nc] = true;
                    stack[top++] = nr * cols + nc;
                }
            }
        }
    }
    free(seen);
    free(stack);
    return islands;
}
