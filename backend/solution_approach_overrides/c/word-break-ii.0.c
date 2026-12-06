typedef struct {
    char **items;
    int count, cap;
} StringList;

// Appends a copy of text.
static void stringListAdd(StringList *list, const char *text) {
    if (list->count == list->cap) {
        list->cap = list->cap > 0 ? list->cap * 2 : 16;
        list->items = realloc(list->items, sizeof(char *) * list->cap);
    }
    size_t n = strlen(text);
    char *copy = malloc(n + 1);
    memcpy(copy, text, n + 1);
    list->items[list->count++] = copy;
}

// sentence[0..len-1] covers s[0..start-1]. Try every dictionary word at `start`
// and keep going with the rest of s; a sentence is stored when s is used up.
static void build(const char *s, int n, int start, char **wordDict, int wordDictSize,
                  char *sentence, int len, StringList *result) {
    if (start == n) {
        sentence[len] = '\0';
        stringListAdd(result, sentence);
        return;
    }
    for (int w = 0; w < wordDictSize; w++) {
        int wordLen = (int) strlen(wordDict[w]);
        if (wordLen == 0 || strncmp(s + start, wordDict[w], wordLen) != 0) continue;
        int pos = len;
        if (pos > 0) sentence[pos++] = ' ';
        memcpy(sentence + pos, wordDict[w], wordLen);
        build(s, n, start + wordLen, wordDict, wordDictSize, sentence, pos + wordLen, result);
    }
}

char** wordBreakIi(char* s, char** wordDict, int wordDictSize, int* returnSize) {
    int n = (int) strlen(s);
    StringList result = {0};
    char *sentence = malloc(2 * (size_t) n + 2);    // the letters plus at most one space per letter
    build(s, n, 0, wordDict, wordDictSize, sentence, 0, &result);
    free(sentence);
    *returnSize = result.count;
    return result.items;
}
