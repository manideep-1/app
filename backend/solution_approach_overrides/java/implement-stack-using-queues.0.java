class MyStack {
    private Queue<Integer> main = new LinkedList<>();
    private Queue<Integer> helper = new LinkedList<>();

    public MyStack() {
    }

    public void push(int x) {
        main.add(x);
    }

    public int pop() {
        // Move all but the last element to the helper queue; the last one is the stack top.
        while (main.size() > 1) helper.add(main.poll());
        int value = main.poll();
        Queue<Integer> tmp = main;
        main = helper;
        helper = tmp;
        return value;
    }

    public int top() {
        int value = pop();
        main.add(value);
        return value;
    }

    public boolean empty() {
        return main.isEmpty();
    }
}
