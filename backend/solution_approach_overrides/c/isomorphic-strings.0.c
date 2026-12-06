bool isIsomorphic(char* s, char* t) {
    if (strlen(s) != strlen(t)) return false;
    // One mapping per direction; `known` tells whether a character already has a partner.
    unsigned char sToT[256], tToS[256];
    bool sKnown[256] = {false}, tKnown[256] = {false};
    for (int i = 0; s[i] != '\0'; i++) {
        unsigned char a = (unsigned char) s[i], b = (unsigned char) t[i];
        if (sKnown[a]) {
            if (sToT[a] != b) return false;     // a was already paired with another character
        } else {
            sKnown[a] = true;
            sToT[a] = b;
        }
        if (tKnown[b]) {
            if (tToS[b] != a) return false;     // b was already paired with another character
        } else {
            tKnown[b] = true;
            tToS[b] = a;
        }
    }
    return true;
}
