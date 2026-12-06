class WordDictionary {
    vector<string> words;

public:
    WordDictionary() {}

    void addWord(string word) {
        words.push_back(word);
    }

    bool search(string word) {
        // Compare the pattern with every stored word, letter by letter.
        for (const string& candidate : words) {
            if (candidate.size() != word.size()) continue;
            bool matches = true;
            for (size_t i = 0; i < word.size() && matches; i++) {
                matches = word[i] == '.' || word[i] == candidate[i];
            }
            if (matches) return true;
        }
        return false;
    }
};
