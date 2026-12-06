public class Solution {
    public int evaluateReversePolishNotation(string[] tokens) {
        var items = new List<string>(tokens);
        // Repeatedly find the first operator and replace "a b op" with its value.
        while (items.Count > 1) {
            int i = items.FindIndex(IsOperator);
            if (i < 2) break;
            int a = int.Parse(items[i - 2]), b = int.Parse(items[i - 1]);
            int value;
            switch (items[i]) {
                case "+": value = a + b; break;
                case "-": value = a - b; break;
                case "*": value = a * b; break;
                default: value = a / b; break; // truncates toward zero
            }
            items.RemoveRange(i - 2, 3);
            items.Insert(i - 2, value.ToString());
        }
        return items.Count == 0 ? 0 : int.Parse(items[items.Count - 1]);
    }

    private bool IsOperator(string token) {
        return token == "+" || token == "-" || token == "*" || token == "/";
    }
}
