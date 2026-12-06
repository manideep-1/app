class Solution {
    public int[][] merge(int[][] intervals) {
        List<int[]> merged = new ArrayList<>();
        for (int[] interval : intervals) merged.add(interval.clone());
        // Keep merging any two intervals that overlap until no pair overlaps anymore.
        boolean changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < merged.size() && !changed; i++) {
                for (int j = i + 1; j < merged.size(); j++) {
                    int[] a = merged.get(i), b = merged.get(j);
                    if (a[0] <= b[1] && b[0] <= a[1]) {
                        a[0] = Math.min(a[0], b[0]);
                        a[1] = Math.max(a[1], b[1]);
                        merged.remove(j);
                        changed = true;
                        break;
                    }
                }
            }
        }
        merged.sort((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));
        return merged.toArray(new int[0][]);
    }
}
