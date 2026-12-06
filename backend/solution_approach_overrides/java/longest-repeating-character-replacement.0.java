class Solution {
    public int longestRepeatingCharacterReplacement(String s, int k) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            Map<Character, Integer> counts = new HashMap<>();
            int most = 0;
            // Grow the substring that starts at i while it can still be fixed with k replacements.
            for (int j = i; j < s.length(); j++) {
                most = Math.max(most, counts.merge(s.charAt(j), 1, Integer::sum));
                int length = j - i + 1;
                if (length - most <= k) best = Math.max(best, length);
            }
        }
        return best;
    }
}
