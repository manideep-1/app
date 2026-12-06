// Brute force: check the versions one by one until the first bad one shows up.
// Time O(n) API calls, space O(1).
func firstBadVersion(n int) int {
	for version := 1; version <= n; version++ {
		if isBadVersion(version) {
			return version
		}
	}
	return n
}
