// Build the rows one after another: every row starts and ends with 1, and each inner
// value is the sum of the two values above it. Time O(numRows^2), space O(1) besides the output.
func generate(numRows int) [][]int {
	triangle := [][]int{}
	for i := 0; i < numRows; i++ {
		row := make([]int, i+1)
		for j := range row {
			if j == 0 || j == i {
				row[j] = 1
			} else {
				row[j] = triangle[i-1][j-1] + triangle[i-1][j]
			}
		}
		triangle = append(triangle, row)
	}
	return triangle
}
