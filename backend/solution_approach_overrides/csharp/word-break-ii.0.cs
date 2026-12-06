public class Solution {
    public List<string> wordBreakIi(string s, List<string> wordDict) {
        var result = new List<string>();
        Build(s, 0, wordDict, new List<string>(), result);
        return result;
    }

    // Try every dictionary word at the current position and keep going with the rest.
    private void Build(string s, int start, List<string> wordDict, List<string> chosen, List<string> result) {
        if (start == s.Length) {
            result.Add(string.Join(" ", chosen));
            return;
        }
        foreach (string word in wordDict) {
            if (word.Length == 0 || string.CompareOrdinal(s, start, word, 0, word.Length) != 0) continue;
            chosen.Add(word);
            Build(s, start + word.Length, wordDict, chosen, result);
            chosen.RemoveAt(chosen.Count - 1);
        }
    }
}
