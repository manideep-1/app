char* reverseWords(char* s) {
    int n = (int) strlen(s);
    // 1. Split: remember where every word starts and how long it is.
    int *starts = malloc(sizeof(int) * (n + 1));
    int *lengths = malloc(sizeof(int) * (n + 1));
    int words = 0;
    int i = 0;
    while (i < n) {
        while (i < n && s[i] == ' ') i++;       // skip the spaces before the word
        if (i == n) break;
        int start = i;
        while (i < n && s[i] != ' ') i++;
        starts[words] = start;
        lengths[words++] = i - start;
    }

    // 2. Join the words from the last one to the first with single spaces.
    char *result = malloc((size_t) n + 1);
    int len = 0;
    for (int w = words - 1; w >= 0; w--) {
        memcpy(result + len, s + starts[w], lengths[w]);
        len += lengths[w];
        if (w > 0) result[len++] = ' ';
    }
    result[len] = '\0';
    free(starts);
    free(lengths);
    return result;
}
