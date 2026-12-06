/**
 * Definition for a singly-linked list node (provided by the judge):
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */

bool linkedListCycle(struct ListNode* head) {
    // Remember every node we walked over; meeting one again means there is a cycle.
    int count = 0, cap = 16;
    struct ListNode **visited = malloc(sizeof(struct ListNode *) * cap);
    bool cycle = false;
    for (struct ListNode *node = head; node != NULL && !cycle; node = node->next) {
        for (int i = 0; i < count && !cycle; i++) {
            cycle = visited[i] == node;
        }
        if (count == cap) {
            cap *= 2;
            visited = realloc(visited, sizeof(struct ListNode *) * cap);
        }
        visited[count++] = node;
    }
    free(visited);
    return cycle;
}
