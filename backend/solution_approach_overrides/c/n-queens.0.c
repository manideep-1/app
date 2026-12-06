typedef struct {
    char ***boards;
    int count, cap;
} BoardList;

// True when no two queens share a diagonal (queens[r] = column of the queen in row r).
static bool noDiagonalClash(const int *queens, int n) {
    for (int r1 = 0; r1 < n; r1++) {
        for (int r2 = r1 + 1; r2 < n; r2++) {
            if (abs(queens[r1] - queens[r2]) == r2 - r1) return false;
        }
    }
    return true;
}

// Draws the placement as n strings and stores it.
static void addBoard(BoardList *list, const int *queens, int n) {
    if (list->count == list->cap) {
        list->cap = list->cap > 0 ? list->cap * 2 : 16;
        list->boards = realloc(list->boards, sizeof(char **) * list->cap);
    }
    char **board = malloc(sizeof(char *) * n);
    for (int r = 0; r < n; r++) {
        board[r] = malloc(n + 1);
        memset(board[r], '.', n);
        board[r][queens[r]] = 'Q';
        board[r][n] = '\0';
    }
    list->boards[list->count++] = board;
}

// One queen per row and per column = a permutation of the columns.
// Generate every permutation and only test the diagonals once it is complete.
static void permute(int row, int n, int *queens, bool *used, BoardList *result) {
    if (row == n) {
        if (noDiagonalClash(queens, n)) addBoard(result, queens, n);
        return;
    }
    for (int col = 0; col < n; col++) {
        if (used[col]) continue;
        used[col] = true;
        queens[row] = col;
        permute(row + 1, n, queens, used, result);
        used[col] = false;
    }
}

char*** nQueens(int n, int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (n <= 0) return NULL;

    int *queens = malloc(sizeof(int) * n);
    bool *used = calloc(n, sizeof(bool));
    BoardList result = {0};
    permute(0, n, queens, used, &result);
    free(queens);
    free(used);

    *returnSize = result.count;
    *returnColumnSizes = malloc(sizeof(int) * (result.count > 0 ? result.count : 1));
    for (int i = 0; i < result.count; i++) (*returnColumnSizes)[i] = n;
    return result.boards;
}
