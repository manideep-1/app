// Look at every bit position: if bit i is set in n, set the mirrored bit 31-i in the result.
// Time O(32), space O(1).
func reverseBits(n uint32) uint32 {
	var result uint32
	for i := 0; i < 32; i++ {
		if n&(1<<i) != 0 {
			result |= 1 << (31 - i)
		}
	}
	return result
}
