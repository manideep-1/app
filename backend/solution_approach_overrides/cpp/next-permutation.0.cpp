class Solution {
    // Builds the permutations of `sorted` in increasing order and stops at the
    // first complete one that is larger than `target`.
    bool search(const vector<int>& sorted, const vector<int>& target,
                vector<bool>& used, vector<int>& current) {
        if (current.size() == sorted.size()) return current > target;
        for (size_t i = 0; i < sorted.size(); i++) {
            if (used[i]) continue;
            // Equal values give the same permutations: use only the first free one.
            if (i > 0 && sorted[i] == sorted[i - 1] && !used[i - 1]) continue;
            used[i] = true;
            current.push_back(sorted[i]);
            if (search(sorted, target, used, current)) return true;
            current.pop_back();
            used[i] = false;
        }
        return false;
    }

public:
    void nextPermutation(vector<int>& nums) {
        vector<int> sorted = nums;
        sort(sorted.begin(), sorted.end());
        vector<bool> used(nums.size(), false);
        vector<int> current;
        // No larger permutation means nums was the largest: wrap around to the smallest.
        nums = search(sorted, nums, used, current) ? current : sorted;
    }
};
