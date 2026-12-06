/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 * };
 */
class Solution {
    // Best downward path starting at `node` (recomputed from scratch on every call).
    int down(TreeNode* node) {
        if (!node) return 0;
        return node->val + max(0, max(down(node->left), down(node->right)));
    }

public:
    int binaryTreeMaximumPathSum(TreeNode* root) {
        if (!root) return 0;
        int best = INT_MIN;
        // Try every node as the highest point of the path.
        vector<TreeNode*> pending = {root};
        while (!pending.empty()) {
            TreeNode* node = pending.back();
            pending.pop_back();
            int through = node->val + max(0, down(node->left)) + max(0, down(node->right));
            best = max(best, through);
            if (node->left) pending.push_back(node->left);
            if (node->right) pending.push_back(node->right);
        }
        return best;
    }
};
