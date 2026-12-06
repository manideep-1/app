/**
 * Definition for a singly-linked list node (provided by the judge):
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */

struct ListNode* removeNthNodeFromEndOfList(struct ListNode* head, int n) {
    // First pass: count the nodes.
    int length = 0;
    for (struct ListNode *node = head; node != NULL; node = node->next) length++;
    if (n <= 0 || n > length) return head;

    // Second pass: stop right before the node at position length - n and unlink it.
    struct ListNode dummy = {0, head};     // makes removing the head a normal case
    struct ListNode *node = &dummy;
    for (int i = 0; i < length - n; i++) node = node->next;
    node->next = node->next->next;
    return dummy.next;
}
