class Solution {
    public boolean searchA2dMatrixIi(int[][] matrix, int target) {
        // Look at every cell.
        for (int[] row : matrix) {
            for (int value : row) {
                if (value == target) return true;
            }
        }
        return false;
    }
}
