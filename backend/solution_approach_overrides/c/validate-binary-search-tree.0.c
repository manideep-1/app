/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */

// True when every value in the subtree is smaller than `limit`.
static bool allSmaller(const struct TreeNode *node, int limit) {
    if (node == NULL) return true;
    return node->val < limit && allSmaller(node->left, limit) && allSmaller(node->right, limit);
}

// True when every value in the subtree is larger than `limit`.
static bool allLarger(const struct TreeNode *node, int limit) {
    if (node == NULL) return true;
    return node->val > limit && allLarger(node->left, limit) && allLarger(node->right, limit);
}

bool validateBinarySearchTree(struct TreeNode* root) {
    if (root == NULL) return true;
    // Compare this node with all the values of its left and right subtrees ...
    if (!allSmaller(root->left, root->val) || !allLarger(root->right, root->val)) return false;
    // ... and repeat the same check for every node below it.
    return validateBinarySearchTree(root->left) && validateBinarySearchTree(root->right);
}
