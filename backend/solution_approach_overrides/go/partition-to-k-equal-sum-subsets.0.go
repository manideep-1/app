// Brute force: try to put every number into every bucket in turn and check at the end
// that all k buckets hold the same sum. Time O(k^n), space O(n + k).
func partitionToKEqualSumSubsets(nums []int, k int) bool {
	total := 0
	for _, v := range nums {
		total += v
	}
	if k <= 0 || total%k != 0 {
		return false
	}
	target := total / k
	buckets := make([]int, k)

	var place func(i int) bool
	place = func(i int) bool {
		if i == len(nums) {
			return true // nothing overflowed and the sums add up, so every bucket is full
		}
		for b := 0; b < k; b++ {
			if buckets[b]+nums[i] > target {
				continue
			}
			buckets[b] += nums[i]
			if place(i + 1) {
				return true
			}
			buckets[b] -= nums[i]
		}
		return false
	}
	return place(0)
}
