// True when the `len` characters at `text` are one of the dictionary words.
static bool inDictionary(const char *text, int len, char **wordDict, int wordDictSize) {
    for (int i = 0; i < wordDictSize; i++) {
        if ((int) strlen(wordDict[i]) == len && strncmp(text, wordDict[i], len) == 0) return true;
    }
    return false;
}

// Can s[start..] be split into dictionary words? Try every prefix as the first word.
static bool canBreak(const char *s, int n, int start, char **wordDict, int wordDictSize) {
    if (start == n) return true;
    for (int end = start + 1; end <= n; end++) {
        if (inDictionary(s + start, end - start, wordDict, wordDictSize)
                && canBreak(s, n, end, wordDict, wordDictSize)) {
            return true;
        }
    }
    return false;
}

bool wordBreak(char* s, char** wordDict, int wordDictSize) {
    return canBreak(s, (int) strlen(s), 0, wordDict, wordDictSize);
}
