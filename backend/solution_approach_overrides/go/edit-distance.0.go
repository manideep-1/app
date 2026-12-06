// Recursion that tries every operation (replace, delete, insert) at every position.
// Remembering the answers keeps it fast. Time O(m * n), space O(m * n).
func editDistance(word1 string, word2 string) int {
	m, n := len(word1), len(word2)
	memo := make([][]int, m)
	for i := range memo {
		memo[i] = make([]int, n)
		for j := range memo[i] {
			memo[i][j] = -1
		}
	}

	var solve func(i, j int) int
	solve = func(i, j int) int {
		if i == m {
			return n - j // insert what is left of word2
		}
		if j == n {
			return m - i // delete what is left of word1
		}
		if memo[i][j] != -1 {
			return memo[i][j]
		}
		var best int
		if word1[i] == word2[j] {
			best = solve(i+1, j+1)
		} else {
			best = 1 + min(solve(i+1, j+1), solve(i+1, j), solve(i, j+1))
		}
		memo[i][j] = best
		return best
	}
	return solve(0, 0)
}
