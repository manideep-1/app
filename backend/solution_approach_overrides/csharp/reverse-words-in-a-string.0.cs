public class Solution {
    public string reverseWords(string s) {
        // Collect the words one by one, skipping any run of spaces.
        var words = new List<string>();
        int i = 0;
        while (i < s.Length) {
            if (s[i] == ' ') {
                i++;
                continue;
            }
            int start = i;
            while (i < s.Length && s[i] != ' ') i++;
            words.Add(s.Substring(start, i - start));
        }
        // Join them from last to first with single spaces.
        words.Reverse();
        return string.Join(" ", words);
    }
}
