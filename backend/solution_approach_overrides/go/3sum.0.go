import "sort"

// Brute force: try every triplet of indices and keep the ones that sum to zero.
// Time O(n^3), space O(number of distinct triplets).
func threeSum(nums []int) [][]int {
	res := [][]int{}
	seen := map[[3]int]bool{} // triplets already reported (stored sorted)
	n := len(nums)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			for k := j + 1; k < n; k++ {
				if nums[i]+nums[j]+nums[k] != 0 {
					continue
				}
				triplet := []int{nums[i], nums[j], nums[k]}
				sort.Ints(triplet)
				key := [3]int{triplet[0], triplet[1], triplet[2]}
				if !seen[key] {
					seen[key] = true
					res = append(res, triplet)
				}
			}
		}
	}
	return res
}
