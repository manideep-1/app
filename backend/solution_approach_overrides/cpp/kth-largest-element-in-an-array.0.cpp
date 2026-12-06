class Solution {
public:
    int kthLargestElementInAnArray(vector<int>& nums, int k) {
        // Sort in descending order and read position k - 1.
        vector<int> ordered = nums;
        sort(ordered.begin(), ordered.end(), greater<int>());
        return ordered[k - 1];
    }
};
