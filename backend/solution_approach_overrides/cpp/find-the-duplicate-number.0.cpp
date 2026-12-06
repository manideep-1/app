class Solution {
public:
    int findTheDuplicateNumber(vector<int>& nums) {
        int n = nums.size();
        // Compare every pair of positions.
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if (nums[i] == nums[j]) return nums[i];
            }
        }
        return nums.empty() ? 0 : nums[0];
    }
};
