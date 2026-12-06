int largestRectangleInHistogram(int* heights, int heightsSize) {
    int best = 0;
    for (int i = 0; i < heightsSize; i++) {
        // Extend the rectangle to the right, keeping the lowest bar seen so far.
        int lowest = heights[i];
        for (int j = i; j < heightsSize; j++) {
            if (heights[j] < lowest) lowest = heights[j];
            int area = lowest * (j - i + 1);
            if (area > best) best = area;
        }
    }
    return best;
}
