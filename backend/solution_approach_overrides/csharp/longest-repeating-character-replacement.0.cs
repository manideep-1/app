public class Solution {
    public int longestRepeatingCharacterReplacement(string s, int k) {
        int best = 0;
        for (int i = 0; i < s.Length; i++) {
            var counts = new Dictionary<char, int>();
            int most = 0;
            // Grow the substring that starts at i; it works if all but the most common letter fit in k.
            for (int j = i; j < s.Length; j++) {
                counts[s[j]] = counts.GetValueOrDefault(s[j]) + 1;
                most = Math.Max(most, counts[s[j]]);
                if ((j - i + 1) - most <= k) best = Math.Max(best, j - i + 1);
            }
        }
        return best;
    }
}
