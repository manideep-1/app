static int min3(int a, int b, int c) {
    int m = a < b ? a : b;
    return m < c ? m : c;
}

// Distance between word1[i..] and word2[j..]: try every operation at every position.
// memo remembers the answers (-1 = not computed yet) so the recursion stays fast.
static int solve(const char *word1, int m, const char *word2, int n, int i, int j, int *memo) {
    if (i == m) return n - j;          // insert what is left of word2
    if (j == n) return m - i;          // delete what is left of word1
    int *slot = &memo[i * n + j];
    if (*slot != -1) return *slot;
    if (word1[i] == word2[j]) {
        *slot = solve(word1, m, word2, n, i + 1, j + 1, memo);
    } else {
        *slot = 1 + min3(solve(word1, m, word2, n, i + 1, j + 1, memo),    // replace
                         solve(word1, m, word2, n, i + 1, j, memo),        // delete
                         solve(word1, m, word2, n, i, j + 1, memo));       // insert
    }
    return *slot;
}

int editDistance(char* word1, char* word2) {
    int m = (int) strlen(word1), n = (int) strlen(word2);
    if (m == 0 || n == 0) return m + n;
    int *memo = malloc(sizeof(int) * (size_t) m * n);
    for (int k = 0; k < m * n; k++) memo[k] = -1;
    int answer = solve(word1, m, word2, n, 0, 0, memo);
    free(memo);
    return answer;
}
