public class Solution {
    public int[][] merge(int[][] intervals) {
        var merged = new List<int[]>();
        foreach (int[] interval in intervals) merged.Add(new int[] { interval[0], interval[1] });

        // Keep merging any two intervals that overlap until no pair overlaps anymore.
        bool changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < merged.Count && !changed; i++) {
                for (int j = i + 1; j < merged.Count; j++) {
                    int[] a = merged[i], b = merged[j];
                    if (a[0] <= b[1] && b[0] <= a[1]) {
                        a[0] = Math.Min(a[0], b[0]);
                        a[1] = Math.Max(a[1], b[1]);
                        merged.RemoveAt(j);
                        changed = true;
                        break;
                    }
                }
            }
        }
        return merged.OrderBy(x => x[0]).ToArray();
    }
}
