public class Solution {
    public bool searchA2dMatrix(int[][] matrix, int target) {
        // Look at every cell.
        foreach (int[] row in matrix) {
            foreach (int value in row) {
                if (value == target) return true;
            }
        }
        return false;
    }
}
