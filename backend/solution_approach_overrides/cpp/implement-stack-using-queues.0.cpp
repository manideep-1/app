class MyStack {
    queue<int> items;
    queue<int> helper;

public:
    MyStack() {}

    void push(int x) {
        items.push(x);
    }

    int pop() {
        // Move all but the last element to the helper queue; the last one is the stack top.
        while (items.size() > 1) {
            helper.push(items.front());
            items.pop();
        }
        int value = items.front();
        items.pop();
        swap(items, helper);
        return value;
    }

    int top() {
        // Take the top off, then put it straight back.
        int value = pop();
        items.push(value);
        return value;
    }

    bool empty() {
        return items.empty();
    }
};
