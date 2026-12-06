int longestRepeatingCharacterReplacement(char* s, int k) {
    int n = (int) strlen(s);
    int best = 0;
    for (int i = 0; i < n; i++) {
        int count[256] = {0};      // character counts of the substring s[i..j]
        int most = 0;              // count of its most frequent character
        // Grow the substring that starts at i; it works when everything except the
        // most frequent character can be replaced with k changes.
        for (int j = i; j < n; j++) {
            int c = ++count[(unsigned char) s[j]];
            if (c > most) most = c;
            int length = j - i + 1;
            if (length - most <= k && length > best) best = length;
        }
    }
    return best;
}
