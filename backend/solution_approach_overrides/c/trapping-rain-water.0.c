int trappingRainWater(int* height, int heightSize) {
    int water = 0;
    for (int i = 0; i < heightSize; i++) {
        // The water above bar i is limited by the tallest bar on each side (bar i included).
        int leftMax = 0, rightMax = 0;
        for (int j = 0; j <= i; j++) {
            if (height[j] > leftMax) leftMax = height[j];
        }
        for (int j = i; j < heightSize; j++) {
            if (height[j] > rightMax) rightMax = height[j];
        }
        water += (leftMax < rightMax ? leftMax : rightMax) - height[i];
    }
    return water;
}
