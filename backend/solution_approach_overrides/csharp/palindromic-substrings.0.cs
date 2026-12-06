public class Solution {
    public int palindromicSubstrings(string s) {
        int count = 0;
        // Check every substring s[i..j] on its own.
        for (int i = 0; i < s.Length; i++) {
            for (int j = i; j < s.Length; j++) {
                if (IsPalindrome(s, i, j)) count++;
            }
        }
        return count;
    }

    private bool IsPalindrome(string s, int left, int right) {
        while (left < right) {
            if (s[left++] != s[right--]) return false;
        }
        return true;
    }
}
