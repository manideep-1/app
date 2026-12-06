class Solution {
    public int findTheDuplicateNumber(int[] nums) {
        // Compare every pair of positions.
        for (int i = 0; i < nums.length; i++) {
            for (int j = i + 1; j < nums.length; j++) {
                if (nums[i] == nums[j]) return nums[i];
            }
        }
        return nums.length > 0 ? nums[0] : 0;
    }
}
