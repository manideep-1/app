class Solution {
public:
    vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval) {
        // Put the new interval at its place in the list (ordered by start)...
        vector<vector<int>> everything = intervals;
        size_t position = 0;
        while (position < everything.size() && everything[position][0] <= newInterval[0]) {
            position++;
        }
        everything.insert(everything.begin() + position, newInterval);

        // ...then walk the list once more and merge neighbours that overlap.
        vector<vector<int>> merged;
        for (const vector<int>& interval : everything) {
            if (!merged.empty() && interval[0] <= merged.back()[1]) {
                merged.back()[1] = max(merged.back()[1], interval[1]);
            } else {
                merged.push_back(interval);
            }
        }
        return merged;
    }
};
