class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        vector<vector<int>> merged = intervals;
        // Keep merging any two intervals that overlap until no pair overlaps anymore.
        bool changed = true;
        while (changed) {
            changed = false;
            for (size_t i = 0; i < merged.size() && !changed; i++) {
                for (size_t j = i + 1; j < merged.size(); j++) {
                    if (merged[i][0] <= merged[j][1] && merged[j][0] <= merged[i][1]) {
                        merged[i][0] = min(merged[i][0], merged[j][0]);
                        merged[i][1] = max(merged[i][1], merged[j][1]);
                        merged.erase(merged.begin() + j);
                        changed = true;
                        break;
                    }
                }
            }
        }
        sort(merged.begin(), merged.end());
        return merged;
    }
};
