// Number of ways to decode the rest of the string, trying a one-digit and a two-digit letter.
static int ways(const char *s) {
    if (*s == '\0') return 1;
    if (*s == '0') return 0;           // no letter starts with 0
    int total = ways(s + 1);
    if (s[1] != '\0' && (s[0] - '0') * 10 + (s[1] - '0') <= 26) total += ways(s + 2);
    return total;
}

int decodeWays(char* s) {
    if (*s == '\0') return 0;
    return ways(s);
}
