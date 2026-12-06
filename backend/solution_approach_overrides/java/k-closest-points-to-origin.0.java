class Solution {
    public int[][] kClosestPointsToOrigin(int[][] points, int k) {
        // Sort every point by its squared distance and take the first k.
        int[][] ordered = points.clone();
        Arrays.sort(ordered, (a, b) -> Long.compare(dist(a), dist(b)));
        return Arrays.copyOfRange(ordered, 0, Math.max(0, Math.min(k, ordered.length)));
    }

    private long dist(int[] p) {
        return (long) p[0] * p[0] + (long) p[1] * p[1];
    }
}
