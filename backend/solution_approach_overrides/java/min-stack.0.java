class MinStack {
    private final List<Integer> stack = new ArrayList<>();

    public MinStack() {
    }

    public void push(int val) {
        stack.add(val);
    }

    public void pop() {
        stack.remove(stack.size() - 1);
    }

    public int top() {
        return stack.get(stack.size() - 1);
    }

    public int getMin() {
        // Scan the whole stack every time the minimum is asked for.
        int min = stack.get(0);
        for (int val : stack) min = Math.min(min, val);
        return min;
    }
}
