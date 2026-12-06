import "sort"

// Brute force: walk through the permutations in sorted order and stop at the first one
// that is larger than nums. Time O(n! * n), space O(n).
func nextPermutation(nums []int) {
	n := len(nums)
	current := append([]int{}, nums...)
	sorted := append([]int{}, nums...)
	sort.Ints(sorted)

	// isLarger reports whether candidate comes after current lexicographically.
	isLarger := func(candidate []int) bool {
		for i := range candidate {
			if candidate[i] != current[i] {
				return candidate[i] > current[i]
			}
		}
		return false
	}

	candidate := make([]int, 0, n)
	used := make([]bool, n)
	// Picking the unused values in sorted order yields the permutations in sorted order.
	var search func() bool
	search = func() bool {
		if len(candidate) == n {
			if isLarger(candidate) {
				copy(nums, candidate)
				return true
			}
			return false
		}
		for i := 0; i < n; i++ {
			if used[i] {
				continue
			}
			used[i] = true
			candidate = append(candidate, sorted[i])
			if search() {
				return true
			}
			candidate = candidate[:len(candidate)-1]
			used[i] = false
		}
		return false
	}

	if !search() {
		copy(nums, sorted) // nums was the largest arrangement: wrap around to the smallest
	}
}
