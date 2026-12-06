class MyQueue {
    private final Deque<Integer> stack = new ArrayDeque<>();
    private final Deque<Integer> helper = new ArrayDeque<>();

    public MyQueue() {
    }

    public void push(int x) {
        // Move everything aside, put x at the bottom, then move everything back:
        // the oldest element always stays on top.
        while (!stack.isEmpty()) helper.push(stack.pop());
        stack.push(x);
        while (!helper.isEmpty()) stack.push(helper.pop());
    }

    public int pop() {
        return stack.pop();
    }

    public int peek() {
        return stack.peek();
    }

    public boolean empty() {
        return stack.isEmpty();
    }
}
