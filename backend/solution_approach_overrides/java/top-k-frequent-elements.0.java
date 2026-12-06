class Solution {
    public int[] topKFrequentElements(int[] nums, int k) {
        // Count every value, sort the distinct values by frequency, take the first k.
        Map<Integer, Integer> counts = new LinkedHashMap<>(); // keeps first-appearance order for ties
        for (int num : nums) counts.merge(num, 1, Integer::sum);
        List<Integer> ordered = new ArrayList<>(counts.keySet());
        ordered.sort((a, b) -> Integer.compare(counts.get(b), counts.get(a)));
        int size = Math.max(0, Math.min(k, ordered.size()));
        int[] result = new int[size];
        for (int i = 0; i < size; i++) result[i] = ordered.get(i);
        return result;
    }
}
