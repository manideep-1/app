import "strings"

// Brute force: keep deleting adjacent matching pairs "()", "[]" and "{}" until nothing
// changes; the string is valid exactly when it ends up empty. Time O(n^2), space O(n).
func isValid(s string) bool {
	for {
		shorter := strings.ReplaceAll(s, "()", "")
		shorter = strings.ReplaceAll(shorter, "[]", "")
		shorter = strings.ReplaceAll(shorter, "{}", "")
		if len(shorter) == len(s) {
			break
		}
		s = shorter
	}
	return len(s) == 0
}
