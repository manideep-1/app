public class Solution {
    public void nextPermutation(int[] nums) {
        int[] current = (int[])nums.Clone();
        int[] sorted = (int[])nums.Clone();
        Array.Sort(sorted);
        // Walk through the permutations in sorted order and stop at the first one that is larger.
        // If none is larger, nums is the largest arrangement and the answer is the sorted one.
        int[] candidate = new int[nums.Length];
        if (!FindLarger(sorted, current, candidate, new bool[nums.Length], 0)) {
            candidate = sorted;
        }
        Array.Copy(candidate, nums, nums.Length);
    }

    // Builds permutations of sorted in lexicographic order; true once one is larger than current.
    private bool FindLarger(int[] sorted, int[] current, int[] candidate, bool[] used, int index) {
        if (index == sorted.Length) return Compare(candidate, current) > 0;
        for (int i = 0; i < sorted.Length; i++) {
            if (used[i]) continue;
            used[i] = true;
            candidate[index] = sorted[i];
            if (FindLarger(sorted, current, candidate, used, index + 1)) return true;
            used[i] = false;
        }
        return false;
    }

    private int Compare(int[] a, int[] b) {
        for (int i = 0; i < a.Length; i++) {
            if (a[i] != b[i]) return a[i].CompareTo(b[i]);
        }
        return 0;
    }
}
