import "strings"

// Brute force: one queen per row and per column is a permutation of the columns.
// Generate every permutation and keep those without two queens on a diagonal.
// Time O(n! * n^2), space O(n) besides the output.
func nQueens(n int) [][]string {
	res := [][]string{}
	queens := make([]int, 0, n) // queens[r] = column of the queen in row r
	used := make([]bool, n)

	noDiagonalAttack := func() bool {
		for r1 := 0; r1 < n; r1++ {
			for r2 := r1 + 1; r2 < n; r2++ {
				d := queens[r1] - queens[r2]
				if d == r2-r1 || -d == r2-r1 {
					return false
				}
			}
		}
		return true
	}

	var permute func()
	permute = func() {
		if len(queens) == n {
			if noDiagonalAttack() {
				board := make([]string, n)
				for r, c := range queens {
					board[r] = strings.Repeat(".", c) + "Q" + strings.Repeat(".", n-c-1)
				}
				res = append(res, board)
			}
			return
		}
		for c := 0; c < n; c++ {
			if !used[c] {
				used[c] = true
				queens = append(queens, c)
				permute()
				queens = queens[:len(queens)-1]
				used[c] = false
			}
		}
	}
	permute()
	return res
}
