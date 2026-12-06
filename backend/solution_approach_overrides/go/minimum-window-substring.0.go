// Brute force: for every start index, extend the substring until it contains every
// character of t, and remember the shortest such substring. Time O(n^2), space O(1).
func minimumWindowSubstring(s string, t string) string {
	if len(s) == 0 || len(t) == 0 {
		return ""
	}
	var need [128]int
	for i := 0; i < len(t); i++ {
		need[t[i]]++
	}

	best := ""
	for i := 0; i < len(s); i++ {
		var have [128]int
		missing := len(t) // characters of t not yet covered by s[i..j]
		for j := i; j < len(s); j++ {
			have[s[j]]++
			if have[s[j]] <= need[s[j]] {
				missing--
			}
			if missing == 0 {
				if best == "" || j-i+1 < len(best) {
					best = s[i : j+1]
				}
				break // a longer substring from i cannot be better
			}
		}
	}
	return best
}
