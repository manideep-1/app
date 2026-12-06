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
    // Path from the root towards a value, following the BST ordering.
    vector<TreeNode*> pathTo(TreeNode* root, int value) {
        vector<TreeNode*> path;
        TreeNode* node = root;
        while (node) {
            path.push_back(node);
            if (value == node->val) break;
            node = value < node->val ? node->left : node->right;
        }
        return path;
    }

public:
    TreeNode* lowestCommonAncestorOfABst(TreeNode* root, TreeNode* p, TreeNode* q) {
        vector<TreeNode*> pathP = pathTo(root, p->val);
        vector<TreeNode*> pathQ = pathTo(root, q->val);
        // The last node shared by both paths is the lowest common ancestor.
        TreeNode* ancestor = nullptr;
        for (size_t i = 0; i < pathP.size() && i < pathQ.size(); i++) {
            if (pathP[i] != pathQ[i]) break;
            ancestor = pathP[i];
        }
        return ancestor;
    }
};
