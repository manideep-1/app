static void sortThree(int *t) {
    for (int a = 0; a < 3; a++) {
        for (int b = a + 1; b < 3; b++) {
            if (t[b] < t[a]) { int tmp = t[a]; t[a] = t[b]; t[b] = tmp; }
        }
    }
}

int** threeSum(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    int count = 0, cap = 16;
    int **rows = malloc(sizeof(int *) * cap);

    // Try every choice of three positions.
    for (int i = 0; i < numsSize; i++) {
        for (int j = i + 1; j < numsSize; j++) {
            for (int k = j + 1; k < numsSize; k++) {
                if (nums[i] + nums[j] + nums[k] != 0) continue;
                int triplet[3] = {nums[i], nums[j], nums[k]};
                sortThree(triplet);

                // Keep the triplet only if it has not been found before.
                bool seen = false;
                for (int r = 0; r < count && !seen; r++) {
                    seen = rows[r][0] == triplet[0] && rows[r][1] == triplet[1] && rows[r][2] == triplet[2];
                }
                if (seen) continue;

                if (count == cap) {
                    cap *= 2;
                    rows = realloc(rows, sizeof(int *) * cap);
                }
                rows[count] = malloc(sizeof(int) * 3);
                memcpy(rows[count], triplet, sizeof(triplet));
                count++;
            }
        }
    }

    *returnSize = count;
    *returnColumnSizes = malloc(sizeof(int) * (count > 0 ? count : 1));
    for (int r = 0; r < count; r++) (*returnColumnSizes)[r] = 3;
    return rows;
}
