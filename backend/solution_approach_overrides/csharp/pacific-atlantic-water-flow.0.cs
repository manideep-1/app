public class Solution {
    private static readonly int[][] Dirs = { new[] { 1, 0 }, new[] { -1, 0 }, new[] { 0, 1 }, new[] { 0, -1 } };

    public List<List<int>> pacificAtlanticWaterFlow(int[][] heights) {
        var result = new List<List<int>>();
        if (heights.Length == 0 || heights[0].Length == 0) return result;
        // Start a separate search from every cell.
        for (int r = 0; r < heights.Length; r++) {
            for (int c = 0; c < heights[0].Length; c++) {
                if (ReachesBothOceans(heights, r, c)) result.Add(new List<int> { r, c });
            }
        }
        return result;
    }

    // Let water flow downhill from (r, c) and see which oceans it reaches.
    private bool ReachesBothOceans(int[][] heights, int r, int c) {
        int rows = heights.Length, cols = heights[0].Length;
        bool pacific = false, atlantic = false;
        bool[,] seen = new bool[rows, cols];
        var stack = new Stack<(int, int)>();
        seen[r, c] = true;
        stack.Push((r, c));
        while (stack.Count > 0) {
            var (cr, cc) = stack.Pop();
            if (cr == 0 || cc == 0) pacific = true;
            if (cr == rows - 1 || cc == cols - 1) atlantic = true;
            foreach (int[] d in Dirs) {
                int nr = cr + d[0], nc = cc + d[1];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols || seen[nr, nc]) continue;
                if (heights[nr][nc] <= heights[cr][cc]) {
                    seen[nr, nc] = true;
                    stack.Push((nr, nc));
                }
            }
        }
        return pacific && atlantic;
    }
}
