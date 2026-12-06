public class Solution {
    public int[][] kClosestPointsToOrigin(int[][] points, int k) {
        // Sort every point by its squared distance and take the first k.
        return points
            .OrderBy(p => (long)p[0] * p[0] + (long)p[1] * p[1])
            .Take(k)
            .ToArray();
    }
}
