static const char *const KEYS[10] = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};

char** letterCombinationsOfAPhoneNumber(char* digits, int* returnSize) {
    *returnSize = 0;
    size_t n = strlen(digits);
    if (n == 0) return NULL;

    // Start with one empty word and grow the list digit by digit:
    // every partial word gets every letter of the next digit.
    int count = 1;
    char **combos = malloc(sizeof(char *));
    combos[0] = calloc(n + 1, 1);
    for (size_t d = 0; d < n; d++) {
        const char *letters = (digits[d] >= '2' && digits[d] <= '9') ? KEYS[digits[d] - '0'] : "";
        int perWord = (int) strlen(letters);
        char **next = malloc(sizeof(char *) * (count * perWord > 0 ? count * perWord : 1));
        int nextCount = 0;
        for (int w = 0; w < count; w++) {
            for (int l = 0; l < perWord; l++) {
                char *word = malloc(n + 1);
                memcpy(word, combos[w], n + 1);
                word[d] = letters[l];
                next[nextCount++] = word;
            }
            free(combos[w]);
        }
        free(combos);
        combos = next;
        count = nextCount;
    }

    *returnSize = count;
    return combos;
}
