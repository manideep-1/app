static int byChar(const void *a, const void *b) {
    return (int) *(const unsigned char *) a - (int) *(const unsigned char *) b;
}

bool isAnagram(char* s, char* t) {
    size_t n = strlen(s);
    if (strlen(t) != n) return false;
    // Sort a copy of both strings: anagrams become identical.
    char *a = malloc(n + 1), *b = malloc(n + 1);
    memcpy(a, s, n + 1);
    memcpy(b, t, n + 1);
    qsort(a, n, 1, byChar);
    qsort(b, n, 1, byChar);
    bool same = memcmp(a, b, n) == 0;
    free(a);
    free(b);
    return same;
}
