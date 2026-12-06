// LCS of text1[i..] and text2[j..]: try both choices at every pair of positions.
// memo remembers the answers (-1 = not computed yet) so the recursion stays fast.
static int solve(const char *text1, int m, const char *text2, int n, int i, int j, int *memo) {
    if (i == m || j == n) return 0;
    int *slot = &memo[i * n + j];
    if (*slot != -1) return *slot;
    if (text1[i] == text2[j]) {
        *slot = 1 + solve(text1, m, text2, n, i + 1, j + 1, memo);
    } else {
        int skipFirst = solve(text1, m, text2, n, i + 1, j, memo);
        int skipSecond = solve(text1, m, text2, n, i, j + 1, memo);
        *slot = skipFirst > skipSecond ? skipFirst : skipSecond;
    }
    return *slot;
}

int longestCommonSubsequence(char* text1, char* text2) {
    int m = (int) strlen(text1), n = (int) strlen(text2);
    if (m == 0 || n == 0) return 0;
    int *memo = malloc(sizeof(int) * (size_t) m * n);
    for (int k = 0; k < m * n; k++) memo[k] = -1;
    int answer = solve(text1, m, text2, n, 0, 0, memo);
    free(memo);
    return answer;
}
