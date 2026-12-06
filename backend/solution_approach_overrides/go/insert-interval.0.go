// Put the new interval at its place in the list (ordered by start), then walk the whole
// list again and merge neighbours that overlap. Time O(n), space O(n).
func insert(intervals [][]int, newInterval []int) [][]int {
	position := 0
	for position < len(intervals) && intervals[position][0] <= newInterval[0] {
		position++
	}
	everything := [][]int{}
	everything = append(everything, intervals[:position]...)
	everything = append(everything, newInterval)
	everything = append(everything, intervals[position:]...)

	merged := [][]int{}
	for _, cur := range everything {
		start, end := cur[0], cur[1]
		if n := len(merged); n > 0 && start <= merged[n-1][1] {
			// Overlaps the previous interval: stretch it.
			merged[n-1][1] = max(merged[n-1][1], end)
		} else {
			merged = append(merged, []int{start, end})
		}
	}
	return merged
}
