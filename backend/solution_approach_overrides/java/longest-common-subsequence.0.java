class Solution {
    private int[][] memo;

    public int longestCommonSubsequence(String text1, String text2) {
        memo = new int[text1.length()][text2.length()];
        for (int[] row : memo) Arrays.fill(row, -1);
        return solve(text1, text2, 0, 0);
    }

    // Try both choices at every pair of positions; remembering the answers keeps the recursion fast.
    private int solve(String a, String b, int i, int j) {
        if (i == a.length() || j == b.length()) return 0;
        if (memo[i][j] != -1) return memo[i][j];
        int best;
        if (a.charAt(i) == b.charAt(j)) {
            best = 1 + solve(a, b, i + 1, j + 1);
        } else {
            best = Math.max(solve(a, b, i + 1, j), solve(a, b, i, j + 1));
        }
        return memo[i][j] = best;
    }
}
