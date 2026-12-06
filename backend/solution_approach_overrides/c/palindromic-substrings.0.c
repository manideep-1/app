// True when s[left..right] reads the same in both directions.
static bool isPalindrome(const char *s, int left, int right) {
    while (left < right) {
        if (s[left++] != s[right--]) return false;
    }
    return true;
}

int palindromicSubstrings(char* s) {
    int n = (int) strlen(s);
    int count = 0;
    // Check every substring s[i..j] on its own.
    for (int i = 0; i < n; i++) {
        for (int j = i; j < n; j++) {
            if (isPalindrome(s, i, j)) count++;
        }
    }
    return count;
}
