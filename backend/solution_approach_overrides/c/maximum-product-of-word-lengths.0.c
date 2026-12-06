// Compare the letters of both words directly: does any letter of a appear in b?
static bool shareLetter(const char *a, const char *b) {
    for (; *a != '\0'; a++) {
        if (strchr(b, *a) != NULL) return true;
    }
    return false;
}

int maximumProductOfWordLengths(char** words, int wordsSize) {
    int best = 0;
    // Check every pair of words.
    for (int i = 0; i < wordsSize; i++) {
        for (int j = i + 1; j < wordsSize; j++) {
            if (shareLetter(words[i], words[j])) continue;
            int product = (int) (strlen(words[i]) * strlen(words[j]));
            if (product > best) best = product;
        }
    }
    return best;
}
