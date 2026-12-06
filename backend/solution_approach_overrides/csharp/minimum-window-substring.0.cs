public class Solution {
    public string minimumWindowSubstring(string s, string t) {
        if (s.Length == 0 || t.Length == 0) return "";
        var need = new Dictionary<char, int>();
        foreach (char c in t) need[c] = need.GetValueOrDefault(c) + 1;

        string best = "";
        for (int i = 0; i < s.Length; i++) {
            var have = new Dictionary<char, int>();
            // Extend the substring that starts at i until it contains every character of t.
            for (int j = i; j < s.Length; j++) {
                have[s[j]] = have.GetValueOrDefault(s[j]) + 1;
                if (Covers(have, need)) {
                    if (best.Length == 0 || j - i + 1 < best.Length) best = s.Substring(i, j - i + 1);
                    break;
                }
            }
        }
        return best;
    }

    private bool Covers(Dictionary<char, int> have, Dictionary<char, int> need) {
        foreach (var pair in need) {
            if (have.GetValueOrDefault(pair.Key) < pair.Value) return false;
        }
        return true;
    }
}
