public class Solution {
    public int targetSum(int[] nums, int target) {
        return Count(nums, 0, 0, target);
    }

    // Try both signs for every number and count the assignments that hit the target.
    private int Count(int[] nums, int i, int total, int target) {
        if (i == nums.Length) return total == target ? 1 : 0;
        return Count(nums, i + 1, total + nums[i], target)
             + Count(nums, i + 1, total - nums[i], target);
    }
}
