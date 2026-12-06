public class Solution {
    public int decodeWays(string s) {
        if (string.IsNullOrEmpty(s)) return 0;
        return Ways(s, 0);
    }

    // Number of ways to decode s[i..], trying a one-digit and a two-digit letter at every step.
    private int Ways(string s, int i) {
        if (i == s.Length) return 1;
        if (s[i] == '0') return 0;
        int total = Ways(s, i + 1);
        if (i + 1 < s.Length && (s[i] - '0') * 10 + (s[i + 1] - '0') <= 26) {
            total += Ways(s, i + 2);
        }
        return total;
    }
}
