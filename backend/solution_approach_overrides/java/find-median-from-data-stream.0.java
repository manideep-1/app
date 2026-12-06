class MedianFinder {
    private final List<Integer> nums = new ArrayList<>();

    public MedianFinder() {
    }

    public void addNum(int num) {
        nums.add(num);
    }

    public double findMedian() {
        // Sort everything seen so far and read the middle.
        List<Integer> ordered = new ArrayList<>(nums);
        Collections.sort(ordered);
        int n = ordered.size();
        if (n % 2 == 1) return ordered.get(n / 2);
        return (ordered.get(n / 2 - 1) + ordered.get(n / 2)) / 2.0;
    }
}
