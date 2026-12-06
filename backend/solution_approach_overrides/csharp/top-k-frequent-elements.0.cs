public class Solution {
    public int[] topKFrequentElements(int[] nums, int k) {
        // Count every value...
        var counts = new Dictionary<int, int>();
        foreach (int num in nums) counts[num] = counts.GetValueOrDefault(num) + 1;
        // ...sort the distinct values by frequency (ties keep first-appearance order), take the first k.
        return nums.Distinct()
            .OrderByDescending(value => counts[value])
            .Take(k)
            .ToArray();
    }
}
