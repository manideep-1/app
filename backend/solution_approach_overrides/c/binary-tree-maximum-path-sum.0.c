/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */

// Best downward path starting at `node` (recomputed from scratch on every call).
static int down(const struct TreeNode *node) {
    if (node == NULL) return 0;
    int left = down(node->left), right = down(node->right);
    int best = left > right ? left : right;
    return node->val + (best > 0 ? best : 0);
}

// Try every node as the highest point of the path.
static void tryEveryTop(const struct TreeNode *node, int *best) {
    if (node == NULL) return;
    int left = down(node->left), right = down(node->right);
    int through = node->val + (left > 0 ? left : 0) + (right > 0 ? right : 0);
    if (through > *best) *best = through;
    tryEveryTop(node->left, best);
    tryEveryTop(node->right, best);
}

int binaryTreeMaximumPathSum(struct TreeNode* root) {
    if (root == NULL) return 0;
    int best = INT_MIN;
    tryEveryTop(root, &best);
    return best;
}
