char* minimumWindowSubstring(char* s, char* t) {
    int n = (int) strlen(s), m = (int) strlen(t);
    int need[256] = {0};
    for (int i = 0; i < m; i++) need[(unsigned char) t[i]]++;

    int bestStart = 0, bestLen = 0;
    if (m > 0) {
        for (int i = 0; i < n; i++) {
            int have[256] = {0};
            int matched = 0;    // characters of t covered by s[i..j]
            // Extend the substring that starts at i until it contains every character of t.
            for (int j = i; j < n; j++) {
                unsigned char ch = (unsigned char) s[j];
                if (++have[ch] <= need[ch]) matched++;
                if (matched == m) {
                    if (bestLen == 0 || j - i + 1 < bestLen) {
                        bestLen = j - i + 1;
                        bestStart = i;
                    }
                    break;
                }
            }
        }
    }

    char *result = malloc(bestLen + 1);
    memcpy(result, s + bestStart, bestLen);
    result[bestLen] = '\0';
    return result;
}
