class Solution {
public:
    vector<int> topKFrequentElements(vector<int>& nums, int k) {
        // Count every value, remembering the distinct values in first-appearance order.
        unordered_map<int, int> counts;
        vector<int> distinct;
        for (int num : nums) {
            if (counts[num]++ == 0) distinct.push_back(num);
        }
        // Sort the distinct values by frequency (ties keep their order) and take the first k.
        stable_sort(distinct.begin(), distinct.end(), [&](int a, int b) {
            return counts[a] > counts[b];
        });
        if (k < 0) k = 0;
        if (k < (int)distinct.size()) distinct.resize(k);
        return distinct;
    }
};
