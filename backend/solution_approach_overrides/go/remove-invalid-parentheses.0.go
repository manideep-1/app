import "sort"

// Brute force: try removing 0, 1, 2, ... parentheses in every possible way and stop at the
// first count that gives at least one valid string. Time O(2^p * n) for p parentheses.
func removeInvalidParentheses(s string) []string {
	isValid := func(text []byte) bool {
		balance := 0
		for _, ch := range text {
			if ch == '(' {
				balance++
			} else if ch == ')' {
				balance--
				if balance < 0 {
					return false
				}
			}
		}
		return balance == 0
	}

	positions := []int{} // indices of the parentheses
	for i := 0; i < len(s); i++ {
		if s[i] == '(' || s[i] == ')' {
			positions = append(positions, i)
		}
	}

	for removals := 0; removals <= len(positions); removals++ {
		found := map[string]bool{}
		dropped := make([]bool, len(s))

		// choose picks `left` more parentheses to drop among positions[from:].
		var choose func(from, left int)
		choose = func(from, left int) {
			if left == 0 {
				candidate := []byte{}
				for i := 0; i < len(s); i++ {
					if !dropped[i] {
						candidate = append(candidate, s[i])
					}
				}
				if isValid(candidate) {
					found[string(candidate)] = true
				}
				return
			}
			for p := from; p+left <= len(positions); p++ {
				dropped[positions[p]] = true
				choose(p+1, left-1)
				dropped[positions[p]] = false
			}
		}
		choose(0, removals)

		if len(found) > 0 {
			res := []string{}
			for candidate := range found {
				res = append(res, candidate)
			}
			sort.Strings(res)
			return res
		}
	}
	return []string{""}
}
