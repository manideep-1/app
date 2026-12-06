public class Solution {
    public int lengthOfLongestSubstring(string s) {
        int best = 0;
        // For every start, extend until a character repeats.
        for (int i = 0; i < s.Length; i++) {
            var seen = new HashSet<char>();
            for (int j = i; j < s.Length; j++) {
                if (!seen.Add(s[j])) break;
                best = Math.Max(best, j - i + 1);
            }
        }
        return best;
    }
}
