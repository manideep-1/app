public class Solution {
    public uint reverseBits(uint n) {
        uint result = 0;
        // Bit i of the input becomes bit 31 - i of the result.
        for (int i = 0; i < 32; i++) {
            uint bit = (n >> i) & 1;
            result |= bit << (31 - i);
        }
        return result;
    }
}
