public class Solution {
    public List<string> wordSearchIi(char[][] board, string[] words) {
        // Search every word separately, starting from every cell.
        var found = new List<string>();
        foreach (string word in words) {
            if (word.Length == 0 || found.Contains(word)) continue;
            if (Exists(board, word)) found.Add(word);
        }
        return found;
    }

    private bool Exists(char[][] board, string word) {
        for (int r = 0; r < board.Length; r++) {
            for (int c = 0; c < board[r].Length; c++) {
                if (Trace(board, word, 0, r, c)) return true;
            }
        }
        return false;
    }

    // Can word[i..] be traced starting at (r, c) without reusing a cell?
    private bool Trace(char[][] board, string word, int i, int r, int c) {
        if (r < 0 || r >= board.Length || c < 0 || c >= board[r].Length) return false;
        if (board[r][c] != word[i]) return false;
        if (i == word.Length - 1) return true;
        char saved = board[r][c];
        board[r][c] = '#'; // mark as used on the current path
        bool ok = Trace(board, word, i + 1, r + 1, c) || Trace(board, word, i + 1, r - 1, c)
               || Trace(board, word, i + 1, r, c + 1) || Trace(board, word, i + 1, r, c - 1);
        board[r][c] = saved;
        return ok;
    }
}
