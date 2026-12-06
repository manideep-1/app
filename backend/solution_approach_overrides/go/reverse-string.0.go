// Brute force: copy the characters in reverse order into a new slice, then write them back.
// Time O(n), space O(n).
func reverseString(s []byte) {
	reversed := make([]byte, 0, len(s))
	for i := len(s) - 1; i >= 0; i-- {
		reversed = append(reversed, s[i])
	}
	copy(s, reversed)
}
