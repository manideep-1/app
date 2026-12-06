import "sort"

// Brute force: sort every point by its squared distance and take the first k.
// Time O(n log n), space O(n).
func kClosestPointsToOrigin(points [][]int, k int) [][]int {
	dist := func(p []int) int { return p[0]*p[0] + p[1]*p[1] }
	ordered := append([][]int{}, points...)
	sort.SliceStable(ordered, func(i, j int) bool { return dist(ordered[i]) < dist(ordered[j]) })
	if k < 0 {
		k = 0
	}
	if k > len(ordered) {
		k = len(ordered)
	}
	return ordered[:k]
}
