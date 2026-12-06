public class Solution {
    public bool isAnagram(string s, string t) {
        // Anagrams become the same string once their letters are sorted.
        char[] a = s.ToCharArray();
        char[] b = t.ToCharArray();
        Array.Sort(a);
        Array.Sort(b);
        return new string(a) == new string(b);
    }
}
