public class Solution {
    public int coinChange(int[] coins, int amount) {
        int result = Backtrack(coins, amount, 0);
        return result == int.MaxValue ? -1 : result;
    }

    // Try every coin at every step and keep the smallest number of coins that reaches 0.
    private int Backtrack(int[] coins, int remaining, int count) {
        if (remaining == 0) return count;
        if (remaining < 0) return int.MaxValue;
        int minCount = int.MaxValue;
        foreach (int coin in coins) {
            minCount = Math.Min(minCount, Backtrack(coins, remaining - coin, count + 1));
        }
        return minCount;
    }
}
