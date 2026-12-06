// Brute force: no tree at all, just a list of the inserted words.
typedef struct {
    char **words;
    int count, cap;
} Trie;

Trie* trieCreate(void) {
    return calloc(1, sizeof(Trie));
}

bool trieSearch(Trie* obj, char* word) {
    // Linear scan over every stored word.
    for (int i = 0; i < obj->count; i++) {
        if (strcmp(obj->words[i], word) == 0) return true;
    }
    return false;
}

void trieInsert(Trie* obj, char* word) {
    if (trieSearch(obj, word)) return;
    if (obj->count == obj->cap) {
        obj->cap = obj->cap > 0 ? obj->cap * 2 : 16;
        obj->words = realloc(obj->words, sizeof(char *) * obj->cap);
    }
    // The judge owns word, so store a copy.
    char *copy = malloc(strlen(word) + 1);
    strcpy(copy, word);
    obj->words[obj->count++] = copy;
}

bool trieStartsWith(Trie* obj, char* prefix) {
    size_t len = strlen(prefix);
    for (int i = 0; i < obj->count; i++) {
        if (strncmp(obj->words[i], prefix, len) == 0) return true;
    }
    return false;
}

void trieFree(Trie* obj) {
    if (obj == NULL) return;
    for (int i = 0; i < obj->count; i++) free(obj->words[i]);
    free(obj->words);
    free(obj);
}
