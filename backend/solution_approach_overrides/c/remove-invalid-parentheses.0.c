typedef struct {
    char **items;
    int count, cap;
} StringList;

// Appends a copy of text unless the list already holds it.
static void addUnique(StringList *list, const char *text) {
    for (int i = 0; i < list->count; i++) {
        if (strcmp(list->items[i], text) == 0) return;
    }
    if (list->count == list->cap) {
        list->cap = list->cap > 0 ? list->cap * 2 : 16;
        list->items = realloc(list->items, sizeof(char *) * list->cap);
    }
    size_t n = strlen(text);
    char *copy = malloc(n + 1);
    memcpy(copy, text, n + 1);
    list->items[list->count++] = copy;
}

static bool isBalanced(const char *s) {
    int balance = 0;
    for (; *s != '\0'; s++) {
        if (*s == '(') balance++;
        else if (*s == ')' && --balance < 0) return false;
    }
    return balance == 0;
}

// Chooses `left` more parentheses to drop among positions[from..]; once the choice is
// complete, builds the remaining string and keeps it when it is balanced.
static void choose(const char *s, int n, const int *positions, int total, int from, int left,
                   bool *dropped, char *candidate, StringList *found) {
    if (left == 0) {
        int len = 0;
        for (int i = 0; i < n; i++) {
            if (!dropped[i]) candidate[len++] = s[i];
        }
        candidate[len] = '\0';
        if (isBalanced(candidate)) addUnique(found, candidate);
        return;
    }
    for (int i = from; i + left <= total; i++) {
        dropped[positions[i]] = true;
        choose(s, n, positions, total, i + 1, left - 1, dropped, candidate, found);
        dropped[positions[i]] = false;
    }
}

char** removeInvalidParentheses(char* s, int* returnSize) {
    int n = (int) strlen(s);
    int *positions = malloc(sizeof(int) * (n + 1));     // where the parentheses are
    int total = 0;
    for (int i = 0; i < n; i++) {
        if (s[i] == '(' || s[i] == ')') positions[total++] = i;
    }
    bool *dropped = calloc((size_t) n + 1, sizeof(bool));
    char *candidate = malloc((size_t) n + 1);

    // Try removing 0, 1, 2, ... parentheses in every possible way; the first count that
    // gives a balanced string is the minimum. Removing all of them always works.
    StringList found = {0};
    for (int removals = 0; removals <= total && found.count == 0; removals++) {
        choose(s, n, positions, total, 0, removals, dropped, candidate, &found);
    }
    free(positions);
    free(dropped);
    free(candidate);
    *returnSize = found.count;
    return found.items;
}
