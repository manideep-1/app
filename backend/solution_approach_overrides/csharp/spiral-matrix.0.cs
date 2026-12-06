public class Solution {
    public List<int> spiralMatrix(int[][] matrix) {
        var result = new List<int>();
        if (matrix.Length == 0 || matrix[0].Length == 0) return result;
        int rows = matrix.Length, cols = matrix[0].Length;
        bool[,] seen = new bool[rows, cols];
        int[] dr = { 0, 1, 0, -1 };
        int[] dc = { 1, 0, -1, 0 };
        int r = 0, c = 0, d = 0;
        // Walk cell by cell, turning right whenever the next cell is outside or already visited.
        for (int step = 0; step < rows * cols; step++) {
            result.Add(matrix[r][c]);
            seen[r, c] = true;
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= rows || nc < 0 || nc >= cols || seen[nr, nc]) {
                d = (d + 1) % 4;
                nr = r + dr[d];
                nc = c + dc[d];
            }
            r = nr;
            c = nc;
        }
        return result;
    }
}
