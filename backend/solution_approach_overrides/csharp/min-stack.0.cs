public class MinStack {
    private readonly List<int> stack = new List<int>();

    public MinStack() {
    }

    public void Push(int val) {
        stack.Add(val);
    }

    public void Pop() {
        stack.RemoveAt(stack.Count - 1);
    }

    public int Top() {
        return stack[stack.Count - 1];
    }

    public int GetMin() {
        // Scan the whole stack every time the minimum is asked for.
        int min = stack[0];
        foreach (int val in stack) min = Math.Min(min, val);
        return min;
    }
}
