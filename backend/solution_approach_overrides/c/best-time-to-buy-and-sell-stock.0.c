int maxProfit(int* prices, int pricesSize) {
    int best = 0;
    // Try every buy day i with every later sell day j.
    for (int i = 0; i < pricesSize; i++) {
        for (int j = i + 1; j < pricesSize; j++) {
            int profit = prices[j] - prices[i];
            if (profit > best) best = profit;
        }
    }
    return best;
}
