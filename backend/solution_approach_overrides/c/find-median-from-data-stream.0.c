// Brute force: keep every number in a plain list and sort it whenever the median is asked.
typedef struct {
    int *nums;
    int size, cap;
} MedianFinder;

static int compareInts(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (x > y) - (x < y);
}

MedianFinder* medianFinderCreate(void) {
    return calloc(1, sizeof(MedianFinder));
}

void medianFinderAddNum(MedianFinder* obj, int num) {
    if (obj->size == obj->cap) {
        obj->cap = obj->cap > 0 ? obj->cap * 2 : 16;
        obj->nums = realloc(obj->nums, sizeof(int) * obj->cap);
    }
    obj->nums[obj->size++] = num;
}

double medianFinderFindMedian(MedianFinder* obj) {
    int n = obj->size;
    if (n == 0) return 0.0;
    // Sort everything seen so far and read the middle.
    qsort(obj->nums, n, sizeof(int), compareInts);
    if (n % 2 == 1) return obj->nums[n / 2];
    return ((double) obj->nums[n / 2 - 1] + obj->nums[n / 2]) / 2.0;
}

void medianFinderFree(MedianFinder* obj) {
    free(obj->nums);
    free(obj);
}
