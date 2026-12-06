/**
 * Definition for a singly-linked list node (provided by the judge):
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */

struct ListNode* reverseLinkedList(struct ListNode* head) {
    int count = 0;
    for (struct ListNode *node = head; node != NULL; node = node->next) count++;
    if (count < 2) return head;

    // Copy the values into an array (O(n) extra space) ...
    int *values = malloc(sizeof(int) * count);
    int i = 0;
    for (struct ListNode *node = head; node != NULL; node = node->next) values[i++] = node->val;

    // ... and write them back into the nodes from the last value to the first.
    for (struct ListNode *node = head; node != NULL; node = node->next) node->val = values[--i];
    free(values);
    return head;
}
