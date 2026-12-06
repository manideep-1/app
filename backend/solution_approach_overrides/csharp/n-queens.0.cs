public class Solution {
    public List<List<string>> nQueens(int n) {
        var result = new List<List<string>>();
        Permute(0, n, new int[n], new bool[n], result);
        return result;
    }

    // One queen per row and per column = a permutation of the columns.
    // Generate them all and keep those without two queens on a diagonal.
    private void Permute(int row, int n, int[] queens, bool[] usedCol, List<List<string>> result) {
        if (row == n) {
            if (NoDiagonalAttack(queens)) {
                var board = new List<string>();
                foreach (int col in queens) {
                    board.Add(new string('.', col) + "Q" + new string('.', n - col - 1));
                }
                result.Add(board);
            }
            return;
        }
        for (int col = 0; col < n; col++) {
            if (usedCol[col]) continue;
            usedCol[col] = true;
            queens[row] = col;
            Permute(row + 1, n, queens, usedCol, result);
            usedCol[col] = false;
        }
    }

    private bool NoDiagonalAttack(int[] queens) {
        for (int r1 = 0; r1 < queens.Length; r1++) {
            for (int r2 = r1 + 1; r2 < queens.Length; r2++) {
                if (Math.Abs(queens[r1] - queens[r2]) == r2 - r1) return false;
            }
        }
        return true;
    }
}
