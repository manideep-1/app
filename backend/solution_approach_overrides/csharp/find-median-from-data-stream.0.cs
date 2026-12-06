public class MedianFinder {
    private readonly List<int> nums = new List<int>();

    public MedianFinder() {
    }

    public void AddNum(int num) {
        nums.Add(num);
    }

    public double FindMedian() {
        // Sort everything seen so far and read the middle.
        var ordered = new List<int>(nums);
        ordered.Sort();
        int n = ordered.Count;
        if (n % 2 == 1) return ordered[n / 2];
        return ((double)ordered[n / 2 - 1] + ordered[n / 2]) / 2.0;
    }
}
