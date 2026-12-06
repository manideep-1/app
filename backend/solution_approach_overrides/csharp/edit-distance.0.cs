public class Solution {
    private int[,] memo;

    public int editDistance(string word1, string word2) {
        memo = new int[word1.Length + 1, word2.Length + 1];
        for (int i = 0; i <= word1.Length; i++) {
            for (int j = 0; j <= word2.Length; j++) memo[i, j] = -1;
        }
        return Solve(word1, word2, 0, 0);
    }

    // Try every operation at every position; remembering the answers keeps the recursion fast.
    private int Solve(string word1, string word2, int i, int j) {
        if (i == word1.Length) return word2.Length - j; // insert what is left of word2
        if (j == word2.Length) return word1.Length - i; // delete what is left of word1
        if (memo[i, j] != -1) return memo[i, j];
        int result;
        if (word1[i] == word2[j]) {
            result = Solve(word1, word2, i + 1, j + 1);
        } else {
            int replace = Solve(word1, word2, i + 1, j + 1);
            int delete = Solve(word1, word2, i + 1, j);
            int insert = Solve(word1, word2, i, j + 1);
            result = 1 + Math.Min(replace, Math.Min(delete, insert));
        }
        memo[i, j] = result;
        return result;
    }
}
