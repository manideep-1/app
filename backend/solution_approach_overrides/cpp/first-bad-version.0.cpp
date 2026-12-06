// The isBadVersion API is provided by the judge: bool isBadVersion(int version);
class Solution {
public:
    int firstBadVersion(int n) {
        // Check the versions one by one, oldest first.
        for (int version = 1; version < n; version++) {
            if (isBadVersion(version)) return version;
        }
        return n;
    }
};
