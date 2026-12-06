public class Solution {
    public List<string> removeInvalidParentheses(string s) {
        int parentheses = s.Count(c => c == '(' || c == ')');
        // Try removing 0, 1, 2, ... parentheses in every possible way.
        for (int removals = 0; removals <= parentheses; removals++) {
            var found = new HashSet<string>();
            Remove(s, 0, removals, new StringBuilder(), found);
            if (found.Count > 0) {
                var result = found.ToList();
                result.Sort(string.CompareOrdinal);
                return result;
            }
        }
        return new List<string> { "" };
    }

    // Build every string that drops exactly `removals` parentheses from s[index..].
    private void Remove(string s, int index, int removals, StringBuilder kept, HashSet<string> found) {
        if (index == s.Length) {
            if (removals == 0 && IsValid(kept)) found.Add(kept.ToString());
            return;
        }
        char c = s[index];
        if (removals > 0 && (c == '(' || c == ')')) {
            Remove(s, index + 1, removals - 1, kept, found); // drop this parenthesis
        }
        kept.Append(c);                                      // keep this character
        Remove(s, index + 1, removals, kept, found);
        kept.Length--;
    }

    private bool IsValid(StringBuilder text) {
        int balance = 0;
        for (int i = 0; i < text.Length; i++) {
            if (text[i] == '(') balance++;
            else if (text[i] == ')' && --balance < 0) return false;
        }
        return balance == 0;
    }
}
