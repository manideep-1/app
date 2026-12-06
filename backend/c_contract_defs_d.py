"""C contracts, part D: design problems (LeetCode-style Create / operations / Free APIs) and tries
(see c_contracts.py)."""
from c_contracts import C, NOTE_DESIGN, _comment

_DESIGN_DOC = _comment(NOTE_DESIGN)

# Source snippet shared by the reference solutions that need a growable int stack.
INT_STACK = r"""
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
"""

C(
    "Add and Search Word",
    starter=_DESIGN_DOC + r"""
typedef struct {
    // Add your fields here
    int unused;
} WordDictionary;

WordDictionary* wordDictionaryCreate(void) {
    WordDictionary *obj = calloc(1, sizeof(WordDictionary));
    // Initialize your data structure here
    return obj;
}

void wordDictionaryAddWord(WordDictionary* obj, char* word) {
    // Write your code here (word belongs to the judge: copy what you need to keep)
}

bool wordDictionarySearch(WordDictionary* obj, char* word) {
    // Write your code here ('.' matches any single letter)
    return false;
}

void wordDictionaryFree(WordDictionary* obj) {
    free(obj);
}
""",
    main="""
int n = 0;
char **t = drv_toks(data, &n);
WordDictionary *dict = wordDictionaryCreate();
int printed = 0;
for (int i = 0; i + 1 < n; i += 2) {
    if (strcmp(t[i], "addWord") == 0) {
        wordDictionaryAddWord(dict, t[i + 1]);
    } else if (strcmp(t[i], "search") == 0) {
        if (printed++) putchar(' ');
        fputs(wordDictionarySearch(dict, t[i + 1]) ? "true" : "false", stdout);
    }
}
puts(printed ? "" : "None");
wordDictionaryFree(dict);
drv_free_toks(t, n);
""",
    solution=r"""
#define LETTERS 26

// A trie node; the WordDictionary itself is the root node.
typedef struct WordDictionary {
    struct WordDictionary *children[LETTERS];
    bool isWord;
} WordDictionary;

WordDictionary* wordDictionaryCreate(void) {
    return calloc(1, sizeof(WordDictionary));
}

void wordDictionaryAddWord(WordDictionary* obj, char* word) {
    // Only words made of lowercase letters can be stored.
    for (const char *p = word; *p != '\0'; p++) {
        if (*p < 'a' || *p > 'z') return;
    }
    WordDictionary *node = obj;
    for (const char *p = word; *p != '\0'; p++) {
        int i = *p - 'a';
        if (node->children[i] == NULL) node->children[i] = wordDictionaryCreate();
        node = node->children[i];
    }
    node->isWord = true;
}

bool wordDictionarySearch(WordDictionary* obj, char* word) {
    if (obj == NULL) return false;
    if (*word == '\0') return obj->isWord;
    if (*word == '.') {
        // The wildcard matches any letter: try every child.
        for (int i = 0; i < LETTERS; i++) {
            if (wordDictionarySearch(obj->children[i], word + 1)) return true;
        }
        return false;
    }
    if (*word < 'a' || *word > 'z') return false;
    return wordDictionarySearch(obj->children[*word - 'a'], word + 1);
}

void wordDictionaryFree(WordDictionary* obj) {
    if (obj == NULL) return;
    for (int i = 0; i < LETTERS; i++) wordDictionaryFree(obj->children[i]);
    free(obj);
}
""",
)

C(
    "Find Median from Data Stream",
    starter=_DESIGN_DOC + r"""
typedef struct {
    // Add your fields here
    int unused;
} MedianFinder;

MedianFinder* medianFinderCreate(void) {
    MedianFinder *obj = calloc(1, sizeof(MedianFinder));
    // Initialize your data structure here
    return obj;
}

void medianFinderAddNum(MedianFinder* obj, int num) {
    // Write your code here
}

double medianFinderFindMedian(MedianFinder* obj) {
    // Write your code here
    return 0.0;
}

void medianFinderFree(MedianFinder* obj) {
    free(obj);
}
""",
    main="""
int n = 0;
char **t = drv_toks(data, &n);
MedianFinder *mf = medianFinderCreate();
int count = 0, printed = 0;
for (int i = 0; i < n; i++) {
    if (strcmp(t[i], "addNum") == 0 && i + 1 < n) {
        medianFinderAddNum(mf, drv_int(t[++i]));
        count++;
    } else if (strcmp(t[i], "findMedian") == 0 && count > 0) {
        if (printed++) putchar(' ');
        drv_print_double(medianFinderFindMedian(mf));
    }
}
putchar('\\n');
medianFinderFree(mf);
drv_free_toks(t, n);
""",
    solution=r"""
// Binary heap of ints. sign = +1 makes it a min-heap, sign = -1 a max-heap.
typedef struct {
    int *items;
    int size, cap;
    int sign;
} Heap;

// True when a must be closer to the top than b.
static bool above(const Heap *h, int a, int b) {
    return (long long) h->sign * a < (long long) h->sign * b;
}

static void swapItems(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

static void heapPush(Heap *h, int x) {
    if (h->size == h->cap) {
        h->cap = h->cap > 0 ? h->cap * 2 : 16;
        h->items = realloc(h->items, sizeof(int) * h->cap);
    }
    int i = h->size++;
    h->items[i] = x;
    while (i > 0 && above(h, h->items[i], h->items[(i - 1) / 2])) {
        swapItems(&h->items[i], &h->items[(i - 1) / 2]);
        i = (i - 1) / 2;
    }
}

static int heapPop(Heap *h) {
    int top = h->items[0];
    h->items[0] = h->items[--h->size];
    int i = 0;
    for (;;) {
        int best = i, left = 2 * i + 1, right = 2 * i + 2;
        if (left < h->size && above(h, h->items[left], h->items[best])) best = left;
        if (right < h->size && above(h, h->items[right], h->items[best])) best = right;
        if (best == i) break;
        swapItems(&h->items[i], &h->items[best]);
        i = best;
    }
    return top;
}

typedef struct {
    Heap low;    // max-heap with the smaller half of the numbers
    Heap high;   // min-heap with the larger half
} MedianFinder;

MedianFinder* medianFinderCreate(void) {
    MedianFinder *obj = calloc(1, sizeof(MedianFinder));
    obj->low.sign = -1;
    obj->high.sign = 1;
    return obj;
}

void medianFinderAddNum(MedianFinder* obj, int num) {
    // Pass the number through `low` so that everything in low <= everything in high.
    heapPush(&obj->low, num);
    heapPush(&obj->high, heapPop(&obj->low));
    // Keep the halves balanced; low holds the extra element when the count is odd.
    if (obj->high.size > obj->low.size) heapPush(&obj->low, heapPop(&obj->high));
}

double medianFinderFindMedian(MedianFinder* obj) {
    if (obj->low.size == 0) return 0.0;
    if (obj->low.size > obj->high.size) return obj->low.items[0];
    return ((double) obj->low.items[0] + obj->high.items[0]) / 2.0;
}

void medianFinderFree(MedianFinder* obj) {
    free(obj->low.items);
    free(obj->high.items);
    free(obj);
}
""",
)

C(
    "Implement Queue using Stacks",
    starter=_DESIGN_DOC + r"""
typedef struct {
    // Add your fields here
    int unused;
} MyQueue;

MyQueue* myQueueCreate(void) {
    MyQueue *obj = calloc(1, sizeof(MyQueue));
    // Initialize your data structure here
    return obj;
}

void myQueuePush(MyQueue* obj, int x) {
    // Write your code here
}

int myQueuePop(MyQueue* obj) {
    // Write your code here
    return 0;
}

int myQueuePeek(MyQueue* obj) {
    // Write your code here
    return 0;
}

bool myQueueEmpty(MyQueue* obj) {
    // Write your code here
    return true;
}

void myQueueFree(MyQueue* obj) {
    free(obj);
}
""",
    main="""
int n = 0;
char **t = drv_toks(data, &n);
MyQueue *q = myQueueCreate();
int size = 0, printed = 0;
for (int i = 0; i < n; i++) {
    if (strcmp(t[i], "push") == 0) {
        if (i + 1 < n) { myQueuePush(q, drv_int(t[++i])); size++; }
    } else if (strcmp(t[i], "peek") == 0) {
        if (printed++) putchar(' ');
        if (size > 0) printf("%d", myQueuePeek(q)); else fputs("None", stdout);
    } else if (strcmp(t[i], "pop") == 0) {
        if (printed++) putchar(' ');
        if (size > 0) { printf("%d", myQueuePop(q)); size--; } else fputs("None", stdout);
    }
}
puts(printed ? "" : "None");
myQueueFree(q);
drv_free_toks(t, n);
""",
    solution=INT_STACK + r"""
typedef struct {
    IntStack in;     // receives every push
    IntStack out;    // holds the elements in queue order (oldest on top)
} MyQueue;

MyQueue* myQueueCreate(void) {
    return calloc(1, sizeof(MyQueue));
}

void myQueuePush(MyQueue* obj, int x) {
    stackPush(&obj->in, x);
}

// Pouring `in` into `out` reverses the order, so the oldest element ends up on top.
// Every element is moved at most once: O(1) amortized per operation.
static void refill(MyQueue *obj) {
    if (obj->out.size > 0) return;
    while (obj->in.size > 0) stackPush(&obj->out, obj->in.items[--obj->in.size]);
}

int myQueuePop(MyQueue* obj) {
    refill(obj);
    return obj->out.items[--obj->out.size];
}

int myQueuePeek(MyQueue* obj) {
    refill(obj);
    return obj->out.items[obj->out.size - 1];
}

bool myQueueEmpty(MyQueue* obj) {
    return obj->in.size == 0 && obj->out.size == 0;
}

void myQueueFree(MyQueue* obj) {
    free(obj->in.items);
    free(obj->out.items);
    free(obj);
}
""",
)

C(
    "Implement Stack using Queues",
    starter=_DESIGN_DOC + r"""
typedef struct {
    // Add your fields here
    int unused;
} MyStack;

MyStack* myStackCreate(void) {
    MyStack *obj = calloc(1, sizeof(MyStack));
    // Initialize your data structure here
    return obj;
}

void myStackPush(MyStack* obj, int x) {
    // Write your code here
}

int myStackPop(MyStack* obj) {
    // Write your code here
    return 0;
}

int myStackTop(MyStack* obj) {
    // Write your code here
    return 0;
}

bool myStackEmpty(MyStack* obj) {
    // Write your code here
    return true;
}

void myStackFree(MyStack* obj) {
    free(obj);
}
""",
    main="""
int n = 0;
char **t = drv_toks(data, &n);
MyStack *st = myStackCreate();
int size = 0, printed = 0;
for (int i = 0; i < n; i++) {
    if (strcmp(t[i], "push") == 0) {
        if (i + 1 < n) { myStackPush(st, drv_int(t[++i])); size++; }
    } else if (strcmp(t[i], "pop") == 0 && size > 0) {
        printf(printed++ ? " %d" : "%d", myStackPop(st));
        size--;
    } else if (strcmp(t[i], "top") == 0 && size > 0) {
        printf(printed++ ? " %d" : "%d", myStackTop(st));
    }
}
putchar('\\n');
myStackFree(st);
drv_free_toks(t, n);
""",
    solution=r"""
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
    IntQueue queue;   // the front of the queue is always the top of the stack
} MyStack;

MyStack* myStackCreate(void) {
    return calloc(1, sizeof(MyStack));
}

void myStackPush(MyStack* obj, int x) {
    enqueue(&obj->queue, x);
    // Rotate the older elements behind the new one, so the newest is at the front.
    for (int i = 0; i < obj->queue.size - 1; i++) enqueue(&obj->queue, dequeue(&obj->queue));
}

int myStackPop(MyStack* obj) {
    return dequeue(&obj->queue);
}

int myStackTop(MyStack* obj) {
    return obj->queue.items[obj->queue.head];
}

bool myStackEmpty(MyStack* obj) {
    return obj->queue.size == 0;
}

void myStackFree(MyStack* obj) {
    free(obj->queue.items);
    free(obj);
}
""",
)

C(
    "Implement Trie",
    starter=_DESIGN_DOC + r"""
typedef struct {
    // Add your fields here
    int unused;
} Trie;

Trie* trieCreate(void) {
    Trie *obj = calloc(1, sizeof(Trie));
    // Initialize your data structure here
    return obj;
}

void trieInsert(Trie* obj, char* word) {
    // Write your code here (word belongs to the judge: copy what you need to keep)
}

bool trieSearch(Trie* obj, char* word) {
    // Write your code here
    return false;
}

bool trieStartsWith(Trie* obj, char* prefix) {
    // Write your code here
    return false;
}

void trieFree(Trie* obj) {
    free(obj);
}
""",
    main="""
int n = 0;
char **t = drv_toks(data, &n);
Trie *trie = trieCreate();
int printed = 0;
for (int i = 0; i + 1 < n; i += 2) {
    if (strcmp(t[i], "insert") == 0) {
        trieInsert(trie, t[i + 1]);
    } else if (strcmp(t[i], "search") == 0) {
        if (printed++) putchar(' ');
        fputs(trieSearch(trie, t[i + 1]) ? "true" : "false", stdout);
    } else if (strcmp(t[i], "startsWith") == 0) {
        if (printed++) putchar(' ');
        fputs(trieStartsWith(trie, t[i + 1]) ? "true" : "false", stdout);
    } else {
        i--;
    }
}
puts(printed ? "" : "None");
trieFree(trie);
drv_free_toks(t, n);
""",
    solution=r"""
#define LETTERS 26

// A trie node; the Trie itself is the root node.
typedef struct Trie {
    struct Trie *children[LETTERS];
    bool isWord;
} Trie;

Trie* trieCreate(void) {
    return calloc(1, sizeof(Trie));
}

void trieInsert(Trie* obj, char* word) {
    // Only words made of lowercase letters can be stored.
    for (const char *p = word; *p != '\0'; p++) {
        if (*p < 'a' || *p > 'z') return;
    }
    Trie *node = obj;
    for (const char *p = word; *p != '\0'; p++) {
        int i = *p - 'a';
        if (node->children[i] == NULL) node->children[i] = trieCreate();
        node = node->children[i];
    }
    node->isWord = true;
}

// Node reached by following `text` from the root, or NULL when the path does not exist.
static Trie *walk(Trie *node, const char *text) {
    for (const char *p = text; *p != '\0' && node != NULL; p++) {
        if (*p < 'a' || *p > 'z') return NULL;
        node = node->children[*p - 'a'];
    }
    return node;
}

bool trieSearch(Trie* obj, char* word) {
    Trie *node = walk(obj, word);
    return node != NULL && node->isWord;
}

bool trieStartsWith(Trie* obj, char* prefix) {
    return walk(obj, prefix) != NULL;
}

void trieFree(Trie* obj) {
    if (obj == NULL) return;
    for (int i = 0; i < LETTERS; i++) trieFree(obj->children[i]);
    free(obj);
}
""",
)

C(
    "LRU Cache",
    starter=_DESIGN_DOC + r"""
typedef struct {
    // Add your fields here
    int capacity;
} LRUCache;

LRUCache* lRUCacheCreate(int capacity) {
    LRUCache *obj = calloc(1, sizeof(LRUCache));
    obj->capacity = capacity;
    // Initialize your data structure here
    return obj;
}

int lRUCacheGet(LRUCache* obj, int key) {
    // Write your code here (return -1 when the key is missing)
    return -1;
}

void lRUCachePut(LRUCache* obj, int key, int value) {
    // Write your code here
}

void lRUCacheFree(LRUCache* obj) {
    free(obj);
}
""",
    main="""
int n = 0;
char **t = drv_toks(data, &n);
if (n == 0) { puts("0"); return 0; }
LRUCache *cache = lRUCacheCreate(drv_int(t[0]));
int printed = 0, i = 1;
while (i < n) {
    if (strcmp(t[i], "put") == 0 && i + 2 < n) {
        lRUCachePut(cache, drv_int(t[i + 1]), drv_int(t[i + 2]));
        i += 3;
    } else if (strcmp(t[i], "get") == 0 && i + 1 < n) {
        printf(printed++ ? " %d" : "%d", lRUCacheGet(cache, drv_int(t[i + 1])));
        i += 2;
    } else {
        i++;
    }
}
putchar('\\n');
lRUCacheFree(cache);
drv_free_toks(t, n);
""",
    solution=r"""
typedef struct Entry {
    int key, value;
    struct Entry *prev, *next;   // neighbours in the recency list
    struct Entry *chain;         // next entry in the same hash bucket
} Entry;

typedef struct {
    int capacity, size;
    Entry head;                  // sentinel: head.next is the most recently used entry
    Entry tail;                  // sentinel: tail.prev is the least recently used entry
    Entry **buckets;             // hash table: key -> entry
    int bucketCount;
} LRUCache;

static int bucketOf(const LRUCache *obj, int key) {
    return (int) (((unsigned) key * 2654435761u) % (unsigned) obj->bucketCount);
}

static Entry *find(const LRUCache *obj, int key) {
    Entry *e = obj->buckets[bucketOf(obj, key)];
    while (e != NULL && e->key != key) e = e->chain;
    return e;
}

static void unlinkEntry(Entry *e) {
    e->prev->next = e->next;
    e->next->prev = e->prev;
}

static void addFirst(LRUCache *obj, Entry *e) {
    e->next = obj->head.next;
    e->prev = &obj->head;
    obj->head.next->prev = e;
    obj->head.next = e;
}

LRUCache* lRUCacheCreate(int capacity) {
    LRUCache *obj = calloc(1, sizeof(LRUCache));
    obj->capacity = capacity;
    obj->bucketCount = capacity > 0 ? 2 * capacity + 1 : 1;
    obj->buckets = calloc(obj->bucketCount, sizeof(Entry *));
    obj->head.next = &obj->tail;
    obj->tail.prev = &obj->head;
    return obj;
}

int lRUCacheGet(LRUCache* obj, int key) {
    Entry *e = find(obj, key);
    if (e == NULL) return -1;
    unlinkEntry(e);              // using an entry makes it the most recent one
    addFirst(obj, e);
    return e->value;
}

void lRUCachePut(LRUCache* obj, int key, int value) {
    if (obj->capacity <= 0) return;
    Entry *e = find(obj, key);
    if (e != NULL) {
        e->value = value;
        unlinkEntry(e);
        addFirst(obj, e);
        return;
    }
    if (obj->size == obj->capacity) {
        // Evict the least recently used entry: out of the list and out of its bucket.
        Entry *lru = obj->tail.prev;
        unlinkEntry(lru);
        Entry **link = &obj->buckets[bucketOf(obj, lru->key)];
        while (*link != lru) link = &(*link)->chain;
        *link = lru->chain;
        free(lru);
        obj->size--;
    }
    e = malloc(sizeof(Entry));
    e->key = key;
    e->value = value;
    int b = bucketOf(obj, key);
    e->chain = obj->buckets[b];
    obj->buckets[b] = e;
    addFirst(obj, e);
    obj->size++;
}

void lRUCacheFree(LRUCache* obj) {
    Entry *e = obj->head.next;
    while (e != &obj->tail) {
        Entry *next = e->next;
        free(e);
        e = next;
    }
    free(obj->buckets);
    free(obj);
}
""",
)

C(
    "Min Stack",
    starter=_DESIGN_DOC + r"""
typedef struct {
    // Add your fields here
    int unused;
} MinStack;

MinStack* minStackCreate(void) {
    MinStack *obj = calloc(1, sizeof(MinStack));
    // Initialize your data structure here
    return obj;
}

void minStackPush(MinStack* obj, int val) {
    // Write your code here
}

void minStackPop(MinStack* obj) {
    // Write your code here
}

int minStackTop(MinStack* obj) {
    // Write your code here
    return 0;
}

int minStackGetMin(MinStack* obj) {
    // Write your code here
    return 0;
}

void minStackFree(MinStack* obj) {
    free(obj);
}
""",
    main="""
int n = 0;
char **t = drv_toks(data, &n);
MinStack *st = minStackCreate();
int size = 0, printed = 0;
for (int i = 0; i < n; i++) {
    if (strcmp(t[i], "push") == 0) {
        if (i + 1 < n) { minStackPush(st, drv_int(t[++i])); size++; }
    } else if (strcmp(t[i], "pop") == 0) {
        if (size > 0) { minStackPop(st); size--; }
    } else if (strcmp(t[i], "top") == 0) {
        if (size > 0) printf(printed++ ? " %d" : "%d", minStackTop(st));
    } else if (strcmp(t[i], "getMin") == 0) {
        if (size > 0) printf(printed++ ? " %d" : "%d", minStackGetMin(st));
    }
}
putchar('\\n');
minStackFree(st);
drv_free_toks(t, n);
""",
    solution=INT_STACK + r"""
typedef struct {
    IntStack values;
    IntStack mins;      // mins.items[i] = smallest value among values.items[0..i]
} MinStack;

MinStack* minStackCreate(void) {
    return calloc(1, sizeof(MinStack));
}

void minStackPush(MinStack* obj, int val) {
    int currentMin = obj->mins.size > 0 ? obj->mins.items[obj->mins.size - 1] : val;
    stackPush(&obj->values, val);
    stackPush(&obj->mins, val < currentMin ? val : currentMin);
}

void minStackPop(MinStack* obj) {
    obj->values.size--;
    obj->mins.size--;
}

int minStackTop(MinStack* obj) {
    return obj->values.items[obj->values.size - 1];
}

int minStackGetMin(MinStack* obj) {
    return obj->mins.items[obj->mins.size - 1];
}

void minStackFree(MinStack* obj) {
    free(obj->values.items);
    free(obj->mins.items);
    free(obj);
}
""",
)
