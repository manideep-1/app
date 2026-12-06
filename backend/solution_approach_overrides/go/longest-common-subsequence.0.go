// Recursion that tries both choices at every pair of positions (skip a character of text1
// or of text2). Remembering the answers keeps it fast. Time O(m * n), space O(m * n).
func longestCommonSubsequence(text1 string, text2 string) int {
	m, n := len(text1), len(text2)
	memo := make([][]int, m)
	for i := range memo {
		memo[i] = make([]int, n)
		for j := range memo[i] {
			memo[i][j] = -1
		}
	}

	var solve func(i, j int) int
	solve = func(i, j int) int {
		if i == m || j == n {
			return 0
		}
		if memo[i][j] != -1 {
			return memo[i][j]
		}
		var best int
		if text1[i] == text2[j] {
			best = 1 + solve(i+1, j+1)
		} else {
			best = max(solve(i+1, j), solve(i, j+1))
		}
		memo[i][j] = best
		return best
	}
	return solve(0, 0)
}
