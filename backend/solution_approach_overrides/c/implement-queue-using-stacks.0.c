/* Growable stack of ints. */
typedef struct {
    int *items;
    int size, cap;
} IntStack;

static void stackPush(IntStack *s, int x) {
    if (s->size == s->cap) {
        s->cap = s->cap > 0 ? s->cap * 2 : 16;
        s->items = realloc(s->items, sizeof(int) * s->cap);
    }
    s->items[s->size++] = x;
}

typedef struct {
    IntStack stack;    // the oldest element is always on top
    IntStack helper;   // only used while pushing
} MyQueue;

MyQueue* myQueueCreate(void) {
    return calloc(1, sizeof(MyQueue));
}

void myQueuePush(MyQueue* obj, int x) {
    // Move everything aside, put x at the bottom, then move everything back: O(n) per push.
    while (obj->stack.size > 0) stackPush(&obj->helper, obj->stack.items[--obj->stack.size]);
    stackPush(&obj->stack, x);
    while (obj->helper.size > 0) stackPush(&obj->stack, obj->helper.items[--obj->helper.size]);
}

int myQueuePop(MyQueue* obj) {
    return obj->stack.items[--obj->stack.size];
}

int myQueuePeek(MyQueue* obj) {
    return obj->stack.items[obj->stack.size - 1];
}

bool myQueueEmpty(MyQueue* obj) {
    return obj->stack.size == 0;
}

void myQueueFree(MyQueue* obj) {
    free(obj->stack.items);
    free(obj->helper.items);
    free(obj);
}
