class Solution {
    public int targetSum(int[] nums, int target) {
        return count(nums, 0, 0, target);
    }

    // Try both signs for every number and count the assignments that hit the target.
    private int count(int[] nums, int i, int total, int target) {
        if (i == nums.length) return total == target ? 1 : 0;
        return count(nums, i + 1, total + nums[i], target)
             + count(nums, i + 1, total - nums[i], target);
    }
}
