public class MyQueue {
    private readonly Stack<int> stack = new Stack<int>();
    private readonly Stack<int> helper = new Stack<int>();

    public MyQueue() {
    }

    public void Push(int x) {
        // Move everything aside, put x at the bottom, then move everything back:
        // the oldest element always stays on top.
        while (stack.Count > 0) helper.Push(stack.Pop());
        stack.Push(x);
        while (helper.Count > 0) stack.Push(helper.Pop());
    }

    public int Pop() {
        return stack.Pop();
    }

    public int Peek() {
        return stack.Peek();
    }

    public bool Empty() {
        return stack.Count == 0;
    }
}
