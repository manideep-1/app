class Solution {
public:
    bool courseSchedule(int numCourses, vector<vector<int>>& prerequisites) {
        vector<vector<int>> graph(numCourses);
        for (const vector<int>& pair : prerequisites) {
            graph[pair[0]].push_back(pair[1]);
        }
        // For every course, follow its prerequisites and see whether we come back to it.
        for (int start = 0; start < numCourses; start++) {
            vector<bool> seen(numCourses, false);
            vector<int> pending = graph[start];
            while (!pending.empty()) {
                int course = pending.back();
                pending.pop_back();
                if (course == start) return false;  // the course depends on itself
                if (seen[course]) continue;
                seen[course] = true;
                for (int next : graph[course]) pending.push_back(next);
            }
        }
        return true;
    }
};
