// Fewest coins needed to pay `remaining`, trying every coin as the next one. INT_MAX = impossible.
static int fewest(const int *coins, int coinsSize, int remaining) {
    if (remaining == 0) return 0;
    int best = INT_MAX;
    for (int i = 0; i < coinsSize; i++) {
        if (coins[i] <= 0 || coins[i] > remaining) continue;
        int rest = fewest(coins, coinsSize, remaining - coins[i]);
        if (rest != INT_MAX && rest + 1 < best) best = rest + 1;
    }
    return best;
}

int coinChange(int* coins, int coinsSize, int amount) {
    if (amount < 0) return -1;
    int result = fewest(coins, coinsSize, amount);
    return result == INT_MAX ? -1 : result;
}
