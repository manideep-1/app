class Solution {
    bool isValid(const string& text) {
        int balance = 0;
        for (char c : text) {
            if (c == '(') balance++;
            else if (c == ')' && --balance < 0) return false;
        }
        return balance == 0;
    }

    // Choose `left` more parentheses to remove among positions[from..], then test the result.
    void choose(const string& s, const vector<int>& positions, size_t from, int left,
                vector<bool>& removed, set<string>& found) {
        if (left == 0) {
            string candidate;
            for (size_t i = 0; i < s.size(); i++) {
                if (!removed[i]) candidate.push_back(s[i]);
            }
            if (isValid(candidate)) found.insert(candidate);
            return;
        }
        for (size_t p = from; p + left <= positions.size(); p++) {
            removed[positions[p]] = true;
            choose(s, positions, p + 1, left - 1, removed, found);
            removed[positions[p]] = false;
        }
    }

public:
    vector<string> removeInvalidParentheses(string s) {
        vector<int> positions;
        for (size_t i = 0; i < s.size(); i++) {
            if (s[i] == '(' || s[i] == ')') positions.push_back(i);
        }
        // Try removing 0, 1, 2, ... parentheses in every possible way.
        for (int removals = 0; removals <= (int)positions.size(); removals++) {
            set<string> found;
            vector<bool> removed(s.size(), false);
            choose(s, positions, 0, removals, removed, found);
            if (!found.empty()) return vector<string>(found.begin(), found.end());
        }
        return {""};
    }
};
