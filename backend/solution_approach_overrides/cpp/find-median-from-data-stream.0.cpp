class MedianFinder {
    vector<int> nums;

public:
    MedianFinder() {}

    void addNum(int num) {
        nums.push_back(num);
    }

    double findMedian() {
        // Sort everything seen so far and read the middle.
        vector<int> ordered = nums;
        sort(ordered.begin(), ordered.end());
        int n = ordered.size();
        if (n == 0) return 0.0;
        if (n % 2 == 1) return ordered[n / 2];
        return (ordered[n / 2 - 1] + (double)ordered[n / 2]) / 2.0;
    }
};
