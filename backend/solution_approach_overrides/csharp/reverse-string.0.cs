public class Solution {
    public void reverseString(char[] s) {
        // Copy the characters in reverse order, then write them back.
        char[] reversed = new char[s.Length];
        for (int i = 0; i < s.Length; i++) {
            reversed[i] = s[s.Length - 1 - i];
        }
        for (int i = 0; i < s.Length; i++) {
            s[i] = reversed[i];
        }
    }
}
