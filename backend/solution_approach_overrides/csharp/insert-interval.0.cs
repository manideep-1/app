public class Solution {
    public int[][] insert(int[][] intervals, int[] newInterval) {
        // Put the new interval at its place in the list (ordered by start)...
        var everything = new List<int[]>(intervals);
        int position = 0;
        while (position < everything.Count && everything[position][0] <= newInterval[0]) position++;
        everything.Insert(position, newInterval);

        // ...then walk the list once more and merge neighbours that overlap.
        var merged = new List<int[]>();
        foreach (int[] interval in everything) {
            int[] last = merged.Count > 0 ? merged[merged.Count - 1] : null;
            if (last != null && interval[0] <= last[1] && last[0] <= interval[1]) {
                last[0] = Math.Min(last[0], interval[0]);
                last[1] = Math.Max(last[1], interval[1]);
            } else {
                merged.Add(new int[] { interval[0], interval[1] });
            }
        }
        return merged.ToArray();
    }
}
