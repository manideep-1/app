class Solution {
    // Try every dictionary word at the current position and keep going with the rest.
    void build(const string& s, const vector<string>& wordDict, size_t start,
               vector<string>& chosen, vector<string>& result) {
        if (start == s.size()) {
            string sentence;
            for (size_t i = 0; i < chosen.size(); i++) {
                if (i > 0) sentence += " ";
                sentence += chosen[i];
            }
            result.push_back(sentence);
            return;
        }
        for (const string& word : wordDict) {
            if (!word.empty() && s.compare(start, word.size(), word) == 0) {
                chosen.push_back(word);
                build(s, wordDict, start + word.size(), chosen, result);
                chosen.pop_back();
            }
        }
    }

public:
    vector<string> wordBreakIi(string s, vector<string>& wordDict) {
        vector<string> result;
        vector<string> chosen;
        build(s, wordDict, 0, chosen, result);
        return result;
    }
};
