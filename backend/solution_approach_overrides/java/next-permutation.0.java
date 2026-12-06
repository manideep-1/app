class Solution {
    public void nextPermutation(int[] nums) {
        int[] current = nums.clone();
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        // Walk through the permutations in sorted order and stop at the first one that is larger.
        int[] candidate = new int[nums.length];
        if (!findLarger(sorted, new boolean[nums.length], candidate, 0, current)) {
            candidate = sorted; // nums was already the largest arrangement
        }
        System.arraycopy(candidate, 0, nums, 0, nums.length);
    }

    // Builds permutations of sorted in lexicographic order; true once one is larger than current.
    private boolean findLarger(int[] sorted, boolean[] used, int[] candidate, int pos, int[] current) {
        if (pos == sorted.length) return Arrays.compare(candidate, current) > 0;
        for (int i = 0; i < sorted.length; i++) {
            if (used[i]) continue;
            if (i > 0 && sorted[i] == sorted[i - 1] && !used[i - 1]) continue; // same value, same permutation
            used[i] = true;
            candidate[pos] = sorted[i];
            if (findLarger(sorted, used, candidate, pos + 1, current)) return true;
            used[i] = false;
        }
        return false;
    }
}
