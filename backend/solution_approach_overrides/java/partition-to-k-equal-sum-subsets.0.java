class Solution {
    public boolean partitionToKEqualSumSubsets(int[] nums, int k) {
        int total = 0;
        for (int num : nums) total += num;
        if (k <= 0 || total % k != 0) return false;
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        return place(sorted, sorted.length - 1, new int[k], total / k);
    }

    // Try to put number i into every bucket in turn (largest numbers first).
    private boolean place(int[] nums, int i, int[] buckets, int target) {
        if (i < 0) {
            for (int bucket : buckets) {
                if (bucket != target) return false;
            }
            return true;
        }
        Set<Integer> tried = new HashSet<>();
        for (int b = 0; b < buckets.length; b++) {
            // Buckets with the same fill level are interchangeable: try only one of them.
            if (buckets[b] + nums[i] > target || !tried.add(buckets[b])) continue;
            buckets[b] += nums[i];
            if (place(nums, i - 1, buckets, target)) return true;
            buckets[b] -= nums[i];
        }
        return false;
    }
}
