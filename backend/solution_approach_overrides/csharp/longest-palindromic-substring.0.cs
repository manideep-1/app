public class Solution {
    public string longestPalindrome(string s) {
        int bestStart = 0, bestLen = 0;
        // Check every substring and keep the longest palindrome.
        for (int i = 0; i < s.Length; i++) {
            for (int j = i; j < s.Length; j++) {
                int len = j - i + 1;
                if (len > bestLen && IsPalindrome(s, i, j)) {
                    bestStart = i;
                    bestLen = len;
                }
            }
        }
        return s.Substring(bestStart, bestLen);
    }

    private bool IsPalindrome(string s, int left, int right) {
        while (left < right) {
            if (s[left++] != s[right--]) return false;
        }
        return true;
    }
}
