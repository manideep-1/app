// Can word[i..] be traced starting at (r, c) without reusing a cell?
static bool trace(char **board, int boardSize, const int *boardColSize, const char *word, int i, int r, int c) {
    if (r < 0 || r >= boardSize || c < 0 || c >= boardColSize[r]) return false;
    if (board[r][c] != word[i]) return false;
    if (word[i + 1] == '\0') return true;
    char saved = board[r][c];
    board[r][c] = '#';                  // mark the cell as used on the current path
    bool found = trace(board, boardSize, boardColSize, word, i + 1, r + 1, c)
              || trace(board, boardSize, boardColSize, word, i + 1, r - 1, c)
              || trace(board, boardSize, boardColSize, word, i + 1, r, c + 1)
              || trace(board, boardSize, boardColSize, word, i + 1, r, c - 1);
    board[r][c] = saved;
    return found;
}

// Tries every cell of the board as the starting point of the word.
static bool onBoard(char **board, int boardSize, const int *boardColSize, const char *word) {
    for (int r = 0; r < boardSize; r++) {
        for (int c = 0; c < boardColSize[r]; c++) {
            if (trace(board, boardSize, boardColSize, word, 0, r, c)) return true;
        }
    }
    return false;
}

char** wordSearchIi(char** board, int boardSize, int* boardColSize, char** words, int wordsSize, int* returnSize) {
    char **found = malloc(sizeof(char *) * (wordsSize > 0 ? wordsSize : 1));
    *returnSize = 0;
    // Search every word separately.
    for (int w = 0; w < wordsSize; w++) {
        if (words[w][0] == '\0') continue;
        bool duplicate = false;         // report a repeated word only once
        for (int i = 0; i < *returnSize && !duplicate; i++) {
            duplicate = strcmp(found[i], words[w]) == 0;
        }
        if (!duplicate && onBoard(board, boardSize, boardColSize, words[w])) {
            found[(*returnSize)++] = words[w];
        }
    }
    return found;
}
