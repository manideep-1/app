class Solution {
    public int coinChange(int[] coins, int amount) {
        int result = fewest(coins, amount, 0);
        return result == Integer.MAX_VALUE ? -1 : result;
    }

    // Try every coin for the remaining amount and keep the smallest count.
    private int fewest(int[] coins, int remaining, int count) {
        if (remaining == 0) return count;
        if (remaining < 0) return Integer.MAX_VALUE;
        int best = Integer.MAX_VALUE;
        for (int coin : coins) {
            best = Math.min(best, fewest(coins, remaining - coin, count + 1));
        }
        return best;
    }
}
