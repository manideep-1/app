/* The isBadVersion API is provided by the judge: boolean isBadVersion(int version); */
class Solution extends VersionControl {
    public int firstBadVersion(int n) {
        // Check the versions one by one.
        for (int version = 1; version < n; version++) {
            if (isBadVersion(version)) return version;
        }
        return n;
    }
}
