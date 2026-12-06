class Solution {
    // Try both signs for every number and count the assignments that hit the target.
    int count(const vector<int>& nums, size_t i, long long total, int target) {
        if (i == nums.size()) return total == target ? 1 : 0;
        return count(nums, i + 1, total + nums[i], target) +
               count(nums, i + 1, total - nums[i], target);
    }

public:
    int targetSum(vector<int>& nums, int target) {
        return count(nums, 0, 0, target);
    }
};
