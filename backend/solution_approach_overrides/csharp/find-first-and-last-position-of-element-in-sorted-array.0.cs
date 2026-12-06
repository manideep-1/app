public class Solution {
    public int[] findFirstAndLastPositionOfElementInSortedArray(int[] nums, int target) {
        int first = -1, last = -1;
        // Scan everything, remembering the first and the latest match.
        for (int i = 0; i < nums.Length; i++) {
            if (nums[i] == target) {
                if (first == -1) first = i;
                last = i;
            }
        }
        return new int[] { first, last };
    }
}
