public class Solution {
    public bool isValid(string s) {
        // Keep deleting adjacent matching pairs; a valid string shrinks to nothing.
        while (true) {
            string reduced = s.Replace("()", "").Replace("[]", "").Replace("{}", "");
            if (reduced.Length == s.Length) break;
            s = reduced;
        }
        return s.Length == 0;
    }
}
