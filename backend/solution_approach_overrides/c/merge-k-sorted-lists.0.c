/**
 * Definition for a singly-linked list node (provided by the judge):
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */

static int byValue(const void *a, const void *b) {
    int x = (*(struct ListNode *const *) a)->val, y = (*(struct ListNode *const *) b)->val;
    return (x > y) - (x < y);
}

struct ListNode* mergeKSortedLists(struct ListNode** lists, int listsSize) {
    // Collect every node of every list into one array...
    int total = 0;
    for (int i = 0; i < listsSize; i++) {
        for (struct ListNode *node = lists[i]; node != NULL; node = node->next) total++;
    }
    if (total == 0) return NULL;
    struct ListNode **nodes = malloc(sizeof(struct ListNode *) * total);
    int count = 0;
    for (int i = 0; i < listsSize; i++) {
        for (struct ListNode *node = lists[i]; node != NULL; node = node->next) nodes[count++] = node;
    }

    // ...sort the array by value, then relink the nodes in that order.
    qsort(nodes, total, sizeof(struct ListNode *), byValue);
    for (int i = 0; i + 1 < total; i++) nodes[i]->next = nodes[i + 1];
    nodes[total - 1]->next = NULL;

    struct ListNode *head = nodes[0];
    free(nodes);
    return head;
}
