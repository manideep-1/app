/* The IsBadVersion API is provided by the judge: bool IsBadVersion(int version); */
public class Solution : VersionControl {
    public int firstBadVersion(int n) {
        // Check the versions one by one.
        for (int version = 1; version < n; version++) {
            if (IsBadVersion(version)) return version;
        }
        return n;
    }
}
