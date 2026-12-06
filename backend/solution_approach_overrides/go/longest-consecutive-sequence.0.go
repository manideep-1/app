// Brute force: start a run at every number and keep looking for the next value with a
// linear scan of the array. Time O(n^3) in the worst case, space O(1).
func longestConsecutive(nums []int) int {
	contains := func(target int) bool {
		for _, v := range nums {
			if v == target {
				return true
			}
		}
		return false
	}

	best := 0
	for _, v := range nums {
		length := 1
		for contains(v + length) {
			length++
		}
		best = max(best, length)
	}
	return best
}
