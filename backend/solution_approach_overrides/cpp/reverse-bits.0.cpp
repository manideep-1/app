class Solution {
public:
    uint32_t reverseBits(uint32_t n) {
        uint32_t result = 0;
        // Move the bits one at a time: the lowest bit of n becomes the next bit of result.
        for (int i = 0; i < 32; i++) {
            result = (result << 1) | (n & 1);
            n >>= 1;
        }
        return result;
    }
};
