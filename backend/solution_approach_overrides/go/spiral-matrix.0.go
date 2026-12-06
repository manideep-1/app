// Simulation: walk cell by cell, turning right whenever the next cell is outside the
// matrix or already visited. Time O(m * n), space O(m * n) for the visited marks.
func spiralMatrix(matrix [][]int) []int {
	res := []int{}
	if len(matrix) == 0 || len(matrix[0]) == 0 {
		return res
	}
	rows, cols := len(matrix), len(matrix[0])
	seen := make([][]bool, rows)
	for i := range seen {
		seen[i] = make([]bool, cols)
	}

	directions := [4][2]int{{0, 1}, {1, 0}, {0, -1}, {-1, 0}} // right, down, left, up
	r, c, d := 0, 0, 0
	for step := 0; step < rows*cols; step++ {
		res = append(res, matrix[r][c])
		seen[r][c] = true
		nr, nc := r+directions[d][0], c+directions[d][1]
		if nr < 0 || nr >= rows || nc < 0 || nc >= cols || seen[nr][nc] {
			d = (d + 1) % 4
			nr, nc = r+directions[d][0], c+directions[d][1]
		}
		r, c = nr, nc
	}
	return res
}
