class Solution {
    // Fewest coins needed to make `remaining`, trying every coin as the next one.
    int fewest(const vector<int>& coins, int remaining) {
        if (remaining == 0) return 0;
        int best = INT_MAX;
        for (int coin : coins) {
            if (coin <= 0 || coin > remaining) continue;
            int rest = fewest(coins, remaining - coin);
            if (rest != INT_MAX) best = min(best, rest + 1);
        }
        return best;  // INT_MAX means "cannot be made"
    }

public:
    int coinChange(vector<int>& coins, int amount) {
        int result = fewest(coins, amount);
        return result == INT_MAX ? -1 : result;
    }
};
