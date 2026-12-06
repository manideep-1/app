// Brute force: try both signs for every number and count the assignments that hit the
// target. Time O(2^n), space O(n) for the recursion.
func targetSum(nums []int, target int) int {
	var count func(i, total int) int
	count = func(i, total int) int {
		if i == len(nums) {
			if total == target {
				return 1
			}
			return 0
		}
		return count(i+1, total+nums[i]) + count(i+1, total-nums[i])
	}
	return count(0, 0)
}
