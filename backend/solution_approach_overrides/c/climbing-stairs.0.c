// Counts the ways to climb the remaining steps by trying a 1-step and a 2-step move.
static int climb(int remaining) {
    if (remaining == 0) return 1;      // reached the top: one valid way
    if (remaining < 0) return 0;       // overshot
    return climb(remaining - 1) + climb(remaining - 2);
}

int climbStairs(int n) {
    return climb(n);
}
