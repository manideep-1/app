public class WordDictionary {
    private readonly List<string> words = new List<string>();

    public WordDictionary() {
    }

    public void AddWord(string word) {
        words.Add(word);
    }

    public bool Search(string word) {
        // Compare the pattern with every stored word, letter by letter.
        foreach (string candidate in words) {
            if (Matches(word, candidate)) return true;
        }
        return false;
    }

    private bool Matches(string pattern, string candidate) {
        if (pattern.Length != candidate.Length) return false;
        for (int i = 0; i < pattern.Length; i++) {
            if (pattern[i] != '.' && pattern[i] != candidate[i]) return false;
        }
        return true;
    }
}
