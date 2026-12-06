class MyQueue {
    stack<int> items;   // oldest element on top
    stack<int> helper;

public:
    MyQueue() {}

    void push(int x) {
        // Move everything aside, put x at the bottom, then move everything back.
        while (!items.empty()) {
            helper.push(items.top());
            items.pop();
        }
        items.push(x);
        while (!helper.empty()) {
            items.push(helper.top());
            helper.pop();
        }
    }

    int pop() {
        int front = items.top();
        items.pop();
        return front;
    }

    int peek() {
        return items.top();
    }

    bool empty() {
        return items.empty();
    }
};
