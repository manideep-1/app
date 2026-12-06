/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */

int maximumDepthOfBinaryTree(struct TreeNode* root) {
    if (root == NULL) return 0;
    // The depth of a tree is one more than the depth of its deeper subtree.
    int left = maximumDepthOfBinaryTree(root->left);
    int right = maximumDepthOfBinaryTree(root->right);
    return 1 + (left > right ? left : right);
}
