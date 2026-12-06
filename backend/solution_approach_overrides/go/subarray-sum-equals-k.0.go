// Brute force: for every start index, extend the subarray one element at a time while
// keeping a running sum. Time O(n^2), space O(1).
func subarraySumEqualsK(nums []int, k int) int {
	count := 0
	for start := range nums {
		total := 0
		for end := start; end < len(nums); end++ {
			total += nums[end]
			if total == k {
				count++
			}
		}
	}
	return count
}
