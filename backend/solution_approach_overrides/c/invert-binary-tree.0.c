/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */

struct TreeNode* invertBinaryTree(struct TreeNode* root) {
    if (root == NULL) return NULL;
    // Invert both subtrees, then swap them.
    struct TreeNode *left = invertBinaryTree(root->left);
    struct TreeNode *right = invertBinaryTree(root->right);
    root->left = right;
    root->right = left;
    return root;
}
