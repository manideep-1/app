public class Solution {
    public bool partitionToKEqualSumSubsets(int[] nums, int k) {
        int total = nums.Sum();
        if (k <= 0 || total % k != 0) return false;
        int[] sorted = nums.OrderByDescending(x => x).ToArray();
        return Place(sorted, 0, new int[k], total / k);
    }

    // Try to put number i into every bucket in turn.
    private bool Place(int[] nums, int i, int[] buckets, int target) {
        if (i == nums.Length) return buckets.All(b => b == target);
        var tried = new HashSet<int>();
        for (int b = 0; b < buckets.Length; b++) {
            // Buckets with the same fill level are interchangeable: try only one of them.
            if (buckets[b] + nums[i] > target || !tried.Add(buckets[b])) continue;
            buckets[b] += nums[i];
            if (Place(nums, i + 1, buckets, target)) return true;
            buckets[b] -= nums[i];
        }
        return false;
    }
}
