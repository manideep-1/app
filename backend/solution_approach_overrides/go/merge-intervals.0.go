import "sort"

// Brute force: keep merging any two intervals that overlap until no pair overlaps anymore.
// Time O(n^3) in the worst case, space O(n).
func merge(intervals [][]int) [][]int {
	merged := [][]int{}
	for _, in := range intervals {
		merged = append(merged, []int{in[0], in[1]})
	}

	for changed := true; changed; {
		changed = false
		for i := 0; i < len(merged) && !changed; i++ {
			for j := i + 1; j < len(merged); j++ {
				a, b := merged[i], merged[j]
				if a[0] <= b[1] && b[0] <= a[1] {
					// Overlap: fold b into a and start over.
					merged[i] = []int{min(a[0], b[0]), max(a[1], b[1])}
					merged = append(merged[:j], merged[j+1:]...)
					changed = true
					break
				}
			}
		}
	}

	sort.Slice(merged, func(i, j int) bool { return merged[i][0] < merged[j][0] })
	return merged
}
