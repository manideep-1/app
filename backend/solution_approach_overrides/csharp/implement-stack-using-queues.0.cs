public class MyStack {
    private Queue<int> main = new Queue<int>();
    private Queue<int> helper = new Queue<int>();

    public MyStack() {
    }

    public void Push(int x) {
        main.Enqueue(x);
    }

    public int Pop() {
        // Move all but the last element to the helper queue; the last one is the stack top.
        while (main.Count > 1) helper.Enqueue(main.Dequeue());
        int value = main.Dequeue();
        (main, helper) = (helper, main);
        return value;
    }

    public int Top() {
        int value = Pop();
        main.Enqueue(value);
        return value;
    }

    public bool Empty() {
        return main.Count == 0;
    }
}
