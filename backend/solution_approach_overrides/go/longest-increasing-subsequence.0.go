// best[i] = length of the longest increasing subsequence that ends at position i,
// found by checking every earlier position. Time O(n^2), space O(n).
func longestIncreasingSubsequence(nums []int) int {
	best := make([]int, len(nums))
	longest := 0
	for i := range nums {
		best[i] = 1
		for j := 0; j < i; j++ {
			if nums[j] < nums[i] {
				best[i] = max(best[i], best[j]+1)
			}
		}
		longest = max(longest, best[i])
	}
	return longest
}
