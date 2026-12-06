class Solution {
    public int kthLargestElementInAnArray(int[] nums, int k) {
        // Sort ascending; the k-th largest sits k places from the end.
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        return sorted[sorted.length - k];
    }
}
