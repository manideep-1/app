class Solution {
public:
    void reverseString(vector<char>& s) {
        // Copy the characters in reverse order into a second array...
        vector<char> reversed;
        for (int i = (int)s.size() - 1; i >= 0; i--) {
            reversed.push_back(s[i]);
        }
        // ...then write them back.
        for (size_t i = 0; i < s.size(); i++) {
            s[i] = reversed[i];
        }
    }
};
