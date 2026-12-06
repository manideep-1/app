/**
 * Definition for a singly-linked list node (provided by the judge):
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode(int x) : val(x), next(nullptr) {}
 * };
 */
class Solution {
public:
    bool linkedListCycle(ListNode* head) {
        // Remember every node we walked over; meeting one again means there is a cycle.
        vector<ListNode*> visited;
        for (ListNode* node = head; node != nullptr; node = node->next) {
            for (ListNode* seen : visited) {
                if (seen == node) return true;
            }
            visited.push_back(node);
        }
        return false;
    }
};
