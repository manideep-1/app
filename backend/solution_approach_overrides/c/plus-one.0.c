int* plusOne(int* digits, int digitsSize, int* returnSize) {
    // Work on a copy and add one the way it is done on paper, starting at the last digit.
    int *result = malloc(sizeof(int) * (digitsSize + 1));
    memcpy(result, digits, sizeof(int) * digitsSize);
    for (int i = digitsSize - 1; i >= 0; i--) {
        if (result[i] < 9) {
            result[i]++;                // no carry left: done
            *returnSize = digitsSize;
            return result;
        }
        result[i] = 0;                  // 9 + 1 = 10: write 0 and carry on to the left
    }
    // Every digit was a 9 (999 -> 1000): the answer is a 1 followed by zeros.
    result[0] = 1;
    for (int i = 1; i <= digitsSize; i++) result[i] = 0;
    *returnSize = digitsSize + 1;
    return result;
}
