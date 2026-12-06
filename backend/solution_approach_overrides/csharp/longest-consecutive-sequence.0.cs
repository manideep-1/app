public class Solution {
    public int longestConsecutive(int[] nums) {
        int longest = 0;
        // Start a run at every number and keep searching the array for the next value.
        foreach (int num in nums) {
            int current = num;
            int streak = 1;
            while (Contains(nums, current + 1)) {
                current++;
                streak++;
            }
            longest = Math.Max(longest, streak);
        }
        return longest;
    }

    // Linear search through the whole array.
    private bool Contains(int[] nums, int target) {
        foreach (int num in nums) {
            if (num == target) return true;
        }
        return false;
    }
}
