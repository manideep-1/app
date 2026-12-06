/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */

bool sameTree(struct TreeNode* p, struct TreeNode* q) {
    if (p == NULL && q == NULL) return true;        // both missing
    if (p == NULL || q == NULL) return false;       // only one missing
    if (p->val != q->val) return false;
    // Same root: both pairs of subtrees must match as well.
    return sameTree(p->left, q->left) && sameTree(p->right, q->right);
}
