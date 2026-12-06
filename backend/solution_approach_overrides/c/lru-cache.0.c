// Brute force: a plain array of pairs, least recently used first; every operation scans it.
typedef struct {
    int capacity, size;
    int *keys;
    int *values;
} LRUCache;

static int find(const LRUCache *obj, int key) {
    for (int i = 0; i < obj->size; i++) {
        if (obj->keys[i] == key) return i;
    }
    return -1;
}

// Removes the pair at position i by shifting the later pairs one step left.
static void removeAt(LRUCache *obj, int i) {
    for (int k = i + 1; k < obj->size; k++) {
        obj->keys[k - 1] = obj->keys[k];
        obj->values[k - 1] = obj->values[k];
    }
    obj->size--;
}

static void append(LRUCache *obj, int key, int value) {
    obj->keys[obj->size] = key;
    obj->values[obj->size++] = value;
}

LRUCache* lRUCacheCreate(int capacity) {
    LRUCache *obj = calloc(1, sizeof(LRUCache));
    obj->capacity = capacity;
    obj->keys = malloc(sizeof(int) * (capacity > 0 ? capacity : 1));
    obj->values = malloc(sizeof(int) * (capacity > 0 ? capacity : 1));
    return obj;
}

int lRUCacheGet(LRUCache* obj, int key) {
    int i = find(obj, key);
    if (i == -1) return -1;
    // Move the pair to the end: it is now the most recently used.
    int value = obj->values[i];
    removeAt(obj, i);
    append(obj, key, value);
    return value;
}

void lRUCachePut(LRUCache* obj, int key, int value) {
    if (obj->capacity <= 0) return;
    int i = find(obj, key);
    if (i != -1) {
        removeAt(obj, i);
    } else if (obj->size >= obj->capacity) {
        removeAt(obj, 0);              // evict the least recently used pair
    }
    append(obj, key, value);
}

void lRUCacheFree(LRUCache* obj) {
    free(obj->keys);
    free(obj->values);
    free(obj);
}
