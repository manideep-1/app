import "sort"

// Count every value, sort the distinct values by frequency and take the first k.
// Time O(n log n), space O(n).
func topKFrequentElements(nums []int, k int) []int {
	counts := map[int]int{}
	distinct := []int{} // in order of first appearance
	for _, v := range nums {
		if counts[v] == 0 {
			distinct = append(distinct, v)
		}
		counts[v]++
	}
	sort.SliceStable(distinct, func(i, j int) bool { return counts[distinct[i]] > counts[distinct[j]] })
	if k < 0 {
		k = 0
	}
	if k > len(distinct) {
		k = len(distinct)
	}
	return distinct[:k]
}
