typedef struct {
    int *items;     // every pushed value, bottom to top
    int size, cap;
} MinStack;

MinStack* minStackCreate(void) {
    return calloc(1, sizeof(MinStack));
}

void minStackPush(MinStack* obj, int val) {
    if (obj->size == obj->cap) {
        obj->cap = obj->cap > 0 ? obj->cap * 2 : 16;
        obj->items = realloc(obj->items, sizeof(int) * obj->cap);
    }
    obj->items[obj->size++] = val;
}

void minStackPop(MinStack* obj) {
    obj->size--;
}

int minStackTop(MinStack* obj) {
    return obj->items[obj->size - 1];
}

int minStackGetMin(MinStack* obj) {
    // Brute force: scan the whole stack every time the minimum is asked for.
    int smallest = obj->items[0];
    for (int i = 1; i < obj->size; i++) {
        if (obj->items[i] < smallest) smallest = obj->items[i];
    }
    return smallest;
}

void minStackFree(MinStack* obj) {
    free(obj->items);
    free(obj);
}
