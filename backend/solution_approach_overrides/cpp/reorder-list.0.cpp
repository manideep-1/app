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
    void reorderList(ListNode* head) {
        // Store the nodes in an array so they can be reached from both ends.
        vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) {
            nodes.push_back(node);
        }
        if (nodes.empty()) return;
        // Link alternately: first, last, second, second to last, ...
        int left = 0, right = (int)nodes.size() - 1;
        while (left < right) {
            nodes[left]->next = nodes[right];
            left++;
            if (left == right) break;
            nodes[right]->next = nodes[left];
            right--;
        }
        nodes[left]->next = nullptr;
    }
};
