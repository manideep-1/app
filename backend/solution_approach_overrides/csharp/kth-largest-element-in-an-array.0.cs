public class Solution {
    public int kthLargestElementInAnArray(int[] nums, int k) {
        // Sort a copy in ascending order: the k-th largest sits k places from the end.
        int[] sorted = (int[])nums.Clone();
        Array.Sort(sorted);
        return sorted[sorted.Length - k];
    }
}
