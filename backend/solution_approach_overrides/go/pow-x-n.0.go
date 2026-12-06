import "math"

// Brute force: multiply x into the result |n| times (using 1/x for a negative n).
// Time O(|n|), space O(1).
func powxN(x float64, n int) float64 {
	if n < 0 {
		if x == 0 {
			return math.Inf(1)
		}
		x = 1 / x
		n = -n
	}
	result := 1.0
	for i := 0; i < n; i++ {
		result *= x
		if result == 0 || math.IsInf(result, 0) {
			break // nothing changes anymore
		}
	}
	return result
}
