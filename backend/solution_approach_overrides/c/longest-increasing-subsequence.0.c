int longestIncreasingSubsequence(int* nums, int numsSize) {
    if (numsSize == 0) return 0;
    // best[i] = length of the longest increasing subsequence that ends at position i.
    int *best = malloc(sizeof(int) * numsSize);
    int longest = 0;
    for (int i = 0; i < numsSize; i++) {
        best[i] = 1;
        // Try to extend every earlier subsequence that ends on a smaller value.
        for (int j = 0; j < i; j++) {
            if (nums[j] < nums[i] && best[j] + 1 > best[i]) best[i] = best[j] + 1;
        }
        if (best[i] > longest) longest = best[i];
    }
    free(best);
    return longest;
}
