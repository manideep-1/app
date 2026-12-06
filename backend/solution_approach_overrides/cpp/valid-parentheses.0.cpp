class Solution {
public:
    bool isValid(string s) {
        // Keep deleting adjacent matching pairs "()", "[]", "{}" until none is left.
        bool removed = true;
        while (removed) {
            removed = false;
            for (const string pair : {"()", "[]", "{}"}) {
                size_t at = s.find(pair);
                if (at != string::npos) {
                    s.erase(at, 2);
                    removed = true;
                }
            }
        }
        // A valid string disappears completely.
        return s.empty();
    }
};
