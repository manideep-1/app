import "sort"

// Brute force: sort in descending order and read position k - 1.
// Time O(n log n), space O(n).
func kthLargestElementInAnArray(nums []int, k int) int {
	sorted := append([]int{}, nums...)
	sort.Sort(sort.Reverse(sort.IntSlice(sorted)))
	return sorted[k-1]
}
