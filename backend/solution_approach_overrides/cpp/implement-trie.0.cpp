class Trie {
    vector<string> words;

public:
    Trie() {}

    void insert(string word) {
        if (!search(word)) words.push_back(word);
    }

    bool search(string word) {
        // Linear scan over every stored word.
        return find(words.begin(), words.end(), word) != words.end();
    }

    bool startsWith(string prefix) {
        // A stored word starts with the prefix if its first letters are equal to it.
        for (const string& word : words) {
            if (word.compare(0, prefix.size(), prefix) == 0) return true;
        }
        return false;
    }
};
