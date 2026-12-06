class Solution {
    // Try to put number i into every bucket in turn.
    bool place(const vector<int>& nums, size_t i, vector<int>& buckets, int target) {
        if (i == nums.size()) {
            for (int filled : buckets) {
                if (filled != target) return false;
            }
            return true;
        }
        for (size_t b = 0; b < buckets.size(); b++) {
            if (buckets[b] + nums[i] > target) continue;
            // Buckets with the same fill level are interchangeable: try only one of them.
            bool sameAsEarlier = false;
            for (size_t prev = 0; prev < b && !sameAsEarlier; prev++) {
                sameAsEarlier = buckets[prev] == buckets[b];
            }
            if (sameAsEarlier) continue;
            buckets[b] += nums[i];
            if (place(nums, i + 1, buckets, target)) return true;
            buckets[b] -= nums[i];
        }
        return false;
    }

public:
    bool partitionToKEqualSumSubsets(vector<int>& nums, int k) {
        int total = 0;
        for (int num : nums) total += num;
        if (k <= 0 || total % k != 0) return false;
        vector<int> ordered = nums;
        sort(ordered.begin(), ordered.end(), greater<int>());  // big numbers first fail faster
        vector<int> buckets(k, 0);
        return place(ordered, 0, buckets, total / k);
    }
};
