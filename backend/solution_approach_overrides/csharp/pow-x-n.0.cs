public class Solution {
    public double powxN(double x, int n) {
        long times = n; // long so that -int.MinValue does not overflow
        if (times < 0) {
            x = 1 / x;
            times = -times;
        }
        double result = 1.0;
        // Multiply x into the result n times.
        for (long i = 0; i < times; i++) {
            result *= x;
            if (result == 0 || double.IsInfinity(result)) break; // nothing changes anymore
        }
        return result;
    }
}
