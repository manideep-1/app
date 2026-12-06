/**
 * Definition for a graph node (provided by the judge):
 * struct Node {
 *     int val;
 *     int numNeighbors;
 *     struct Node **neighbors;
 * };
 */

// Position of `node` in originals[0..count-1], or -1 (plain linear scan, no hash map).
static int indexOf(struct Node **originals, int count, const struct Node *node) {
    for (int i = 0; i < count; i++) {
        if (originals[i] == node) return i;
    }
    return -1;
}

struct Node* cloneGraph(struct Node* s) {
    if (s == NULL) return NULL;
    int count = 0, cap = 16;
    struct Node **originals = malloc(sizeof(struct Node *) * cap);
    struct Node **copies = malloc(sizeof(struct Node *) * cap);

    // Pass 1: collect every reachable node and create an empty copy of it.
    originals[count++] = s;
    for (int i = 0; i < count; i++) {
        struct Node *node = originals[i];
        for (int e = 0; e < node->numNeighbors; e++) {
            if (indexOf(originals, count, node->neighbors[e]) >= 0) continue;
            if (count == cap) {
                cap *= 2;
                originals = realloc(originals, sizeof(struct Node *) * cap);
                copies = realloc(copies, sizeof(struct Node *) * cap);
            }
            originals[count++] = node->neighbors[e];
        }
    }
    for (int i = 0; i < count; i++) {
        int degree = originals[i]->numNeighbors;
        copies[i] = malloc(sizeof(struct Node));
        copies[i]->val = originals[i]->val;
        copies[i]->numNeighbors = degree;
        copies[i]->neighbors = malloc(sizeof(struct Node *) * (degree > 0 ? degree : 1));
    }

    // Pass 2: wire the copies, looking each neighbor up by scanning the list.
    for (int i = 0; i < count; i++) {
        for (int e = 0; e < originals[i]->numNeighbors; e++) {
            copies[i]->neighbors[e] = copies[indexOf(originals, count, originals[i]->neighbors[e])];
        }
    }

    struct Node *result = copies[0];
    free(originals);
    free(copies);
    return result;
}
