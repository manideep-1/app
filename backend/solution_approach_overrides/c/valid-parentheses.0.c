bool isValid(char* s) {
    // Keep only the brackets, in a scratch copy we are allowed to edit.
    size_t n = strlen(s);
    char *text = malloc(n + 1);
    int len = 0;
    for (size_t i = 0; i < n; i++) {
        if (strchr("()[]{}", s[i]) != NULL) text[len++] = s[i];
    }

    // Repeatedly delete adjacent pairs "()", "[]" and "{}" until none is left.
    bool removed = true;
    while (removed) {
        removed = false;
        int kept = 0;
        for (int i = 0; i < len; i++) {
            bool pair = i + 1 < len
                && ((text[i] == '(' && text[i + 1] == ')')
                 || (text[i] == '[' && text[i + 1] == ']')
                 || (text[i] == '{' && text[i + 1] == '}'));
            if (pair) {
                i++;                // skip both brackets of the pair
                removed = true;
            } else {
                text[kept++] = text[i];
            }
        }
        len = kept;
    }
    free(text);
    return len == 0;    // a valid string disappears completely
}
