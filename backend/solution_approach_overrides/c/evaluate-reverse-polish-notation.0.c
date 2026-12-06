static bool isOperator(const char *token) {
    return token[1] == '\0' && strchr("+-*/", token[0]) != NULL;
}

int evaluateReversePolishNotation(char** tokens, int tokensSize) {
    if (tokensSize == 0) return 0;
    // values[i] is the number at position i; ops[i] is the operator there (0 for a number).
    int *values = malloc(sizeof(int) * tokensSize);
    char *ops = malloc(tokensSize);
    int count = tokensSize;
    for (int i = 0; i < count; i++) {
        ops[i] = isOperator(tokens[i]) ? tokens[i][0] : 0;
        values[i] = ops[i] ? 0 : atoi(tokens[i]);
    }

    // Repeatedly find the first operator and replace "a b op" with its value.
    while (count > 1) {
        int i = 0;
        while (i < count && !ops[i]) i++;
        if (i == count || i < 2) break;
        int a = values[i - 2], b = values[i - 1], value;
        switch (ops[i]) {
            case '+': value = a + b; break;
            case '-': value = a - b; break;
            case '*': value = a * b; break;
            default:  value = a / b; break;   // C division truncates toward zero
        }
        values[i - 2] = value;
        // Close the gap left by the two consumed items.
        for (int k = i + 1; k < count; k++) {
            values[k - 2] = values[k];
            ops[k - 2] = ops[k];
        }
        count -= 2;
    }

    int result = values[count - 1];
    free(values);
    free(ops);
    return result;
}
