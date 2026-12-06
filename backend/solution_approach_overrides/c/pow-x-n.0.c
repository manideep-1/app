double powxN(double x, int n) {
    long long times = n;            // 64 bits so that -INT_MIN does not overflow
    if (times < 0) {
        x = 1 / x;
        times = -times;
    }
    double result = 1.0;
    // Multiply x into the result n times.
    for (long long i = 0; i < times; i++) {
        double next = result * x;
        if (next == result) break;  // stuck at 0, 1 or infinity: nothing changes anymore
        result = next;
    }
    return result;
}
