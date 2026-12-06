class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        int longest = 0;
        // Start a run at every element and keep searching the array for the next value.
        for (int num : nums) {
            int length = 1;
            while (find(nums.begin(), nums.end(), num + length) != nums.end()) {
                length++;
            }
            longest = max(longest, length);
        }
        return longest;
    }
};
