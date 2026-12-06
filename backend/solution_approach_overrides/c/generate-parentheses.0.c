// A string is balanced when no prefix closes more than it opened and the total is even.
static bool isValid(const char *s) {
    int balance = 0;
    for (; *s != '\0'; s++) {
        balance += *s == '(' ? 1 : -1;
        if (balance < 0) return false;
    }
    return balance == 0;
}

char** generateParentheses(int n, int* returnSize) {
    int count = 0, cap = 16;
    char **result = malloc(sizeof(char *) * cap);
    int len = n > 0 ? 2 * n : 0;
    char *current = malloc((size_t) len + 1);
    current[len] = '\0';

    // Build every string of 2n parentheses (one per bit pattern) and keep the balanced ones.
    unsigned long long total = 1ULL << len;
    for (unsigned long long mask = 0; mask < total; mask++) {
        for (int i = 0; i < len; i++) {
            current[i] = ((mask >> (len - 1 - i)) & 1ULL) ? ')' : '(';
        }
        if (!isValid(current)) continue;
        if (count == cap) {
            cap *= 2;
            result = realloc(result, sizeof(char *) * cap);
        }
        result[count] = malloc((size_t) len + 1);
        memcpy(result[count++], current, (size_t) len + 1);
    }

    free(current);
    *returnSize = count;
    return result;
}
