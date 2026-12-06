public class Solution {
    private int[,] memo;

    public int longestCommonSubsequence(string text1, string text2) {
        memo = new int[text1.Length, text2.Length];
        for (int i = 0; i < text1.Length; i++) {
            for (int j = 0; j < text2.Length; j++) memo[i, j] = -1;
        }
        return Solve(text1, text2, 0, 0);
    }

    // Try both choices at every pair of positions; remembering the answers keeps the recursion fast.
    private int Solve(string text1, string text2, int i, int j) {
        if (i == text1.Length || j == text2.Length) return 0;
        if (memo[i, j] != -1) return memo[i, j];
        int result;
        if (text1[i] == text2[j]) {
            result = 1 + Solve(text1, text2, i + 1, j + 1);
        } else {
            result = Math.Max(Solve(text1, text2, i + 1, j), Solve(text1, text2, i, j + 1));
        }
        memo[i, j] = result;
        return result;
    }
}
