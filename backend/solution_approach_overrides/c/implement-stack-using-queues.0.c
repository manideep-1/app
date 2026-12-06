// FIFO queue of ints in a circular buffer.
typedef struct {
    int *items;
    int head, size, cap;
} IntQueue;

static void enqueue(IntQueue *q, int x) {
    if (q->size == q->cap) {
        // Grow and straighten the buffer so that the oldest element sits at index 0.
        int newCap = q->cap > 0 ? q->cap * 2 : 16;
        int *bigger = malloc(sizeof(int) * newCap);
        for (int i = 0; i < q->size; i++) bigger[i] = q->items[(q->head + i) % q->cap];
        free(q->items);
        q->items = bigger;
        q->head = 0;
        q->cap = newCap;
    }
    q->items[(q->head + q->size++) % q->cap] = x;
}

static int dequeue(IntQueue *q) {
    int x = q->items[q->head];
    q->head = (q->head + 1) % q->cap;
    q->size--;
    return x;
}

typedef struct {
    IntQueue main;     // elements in the order they were pushed
    IntQueue helper;   // only used while popping
} MyStack;

MyStack* myStackCreate(void) {
    return calloc(1, sizeof(MyStack));
}

void myStackPush(MyStack* obj, int x) {
    enqueue(&obj->main, x);
}

int myStackPop(MyStack* obj) {
    // Move all but the last element to the helper queue; the last one is the stack top.
    while (obj->main.size > 1) enqueue(&obj->helper, dequeue(&obj->main));
    int value = dequeue(&obj->main);
    IntQueue swap = obj->main;
    obj->main = obj->helper;
    obj->helper = swap;
    return value;
}

int myStackTop(MyStack* obj) {
    int value = myStackPop(obj);
    enqueue(&obj->main, value);      // put it back: it is still the newest element
    return value;
}

bool myStackEmpty(MyStack* obj) {
    return obj->main.size == 0;
}

void myStackFree(MyStack* obj) {
    free(obj->main.items);
    free(obj->helper.items);
    free(obj);
}
