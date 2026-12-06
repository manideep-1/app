/**
 * Definition for a singly-linked list node (provided by the judge):
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */

void reorderList(struct ListNode* head) {
    int count = 0;
    for (struct ListNode *node = head; node != NULL; node = node->next) count++;
    if (count < 3) return;      // nothing to reorder

    // Store the nodes in an array so they can be reached from both ends.
    struct ListNode **nodes = malloc(sizeof(struct ListNode *) * count);
    int i = 0;
    for (struct ListNode *node = head; node != NULL; node = node->next) nodes[i++] = node;

    // Link first -> last -> second -> second last -> ...
    int left = 0, right = count - 1;
    while (left < right) {
        nodes[left]->next = nodes[right];
        left++;
        if (left == right) break;
        nodes[right]->next = nodes[left];
        right--;
    }
    nodes[left]->next = NULL;   // the middle node is the new tail
    free(nodes);
}
