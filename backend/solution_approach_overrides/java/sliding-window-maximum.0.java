class Solution {
    public int[] slidingWindowMaximum(int[] nums, int k) {
        int n = nums.length;
        if (n == 0 || k <= 0) return new int[0];
        k = Math.min(k, n);
        int[] result = new int[n - k + 1];
        // Take the maximum of every window separately.
        for (int i = 0; i + k <= n; i++) {
            int max = nums[i];
            for (int j = i + 1; j < i + k; j++) max = Math.max(max, nums[j]);
            result[i] = max;
        }
        return result;
    }
}
