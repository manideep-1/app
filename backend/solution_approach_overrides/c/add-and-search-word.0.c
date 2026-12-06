// Brute force: keep every added word in a plain list.
typedef struct {
    char **words;
    int count, cap;
} WordDictionary;

WordDictionary* wordDictionaryCreate(void) {
    return calloc(1, sizeof(WordDictionary));
}

void wordDictionaryAddWord(WordDictionary* obj, char* word) {
    if (obj->count == obj->cap) {
        obj->cap = obj->cap > 0 ? obj->cap * 2 : 16;
        obj->words = realloc(obj->words, sizeof(char *) * obj->cap);
    }
    // The judge owns word, so store a copy.
    char *copy = malloc(strlen(word) + 1);
    strcpy(copy, word);
    obj->words[obj->count++] = copy;
}

bool wordDictionarySearch(WordDictionary* obj, char* word) {
    // Compare the pattern with every stored word, letter by letter.
    for (int w = 0; w < obj->count; w++) {
        const char *candidate = obj->words[w];
        int i = 0;
        while (word[i] != '\0' && candidate[i] != '\0' && (word[i] == '.' || word[i] == candidate[i])) i++;
        if (word[i] == '\0' && candidate[i] == '\0') return true;
    }
    return false;
}

void wordDictionaryFree(WordDictionary* obj) {
    if (obj == NULL) return;
    for (int w = 0; w < obj->count; w++) free(obj->words[w]);
    free(obj->words);
    free(obj);
}
