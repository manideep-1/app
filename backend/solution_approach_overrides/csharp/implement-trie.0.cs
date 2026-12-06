public class Trie {
    private readonly List<string> words = new List<string>();

    public Trie() {
    }

    public void Insert(string word) {
        if (!words.Contains(word)) words.Add(word);
    }

    public bool Search(string word) {
        // Linear scan over every stored word.
        return words.Contains(word);
    }

    public bool StartsWith(string prefix) {
        foreach (string word in words) {
            if (word.StartsWith(prefix, StringComparison.Ordinal)) return true;
        }
        return false;
    }
}
