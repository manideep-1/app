/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 * };
 */
class Codec {
    // Rebuild in the same preorder: value, left subtree, right subtree.
    TreeNode* build(const string& data, size_t& pos) {
        size_t comma = data.find(',', pos);
        if (comma == string::npos) comma = data.size();
        string token = data.substr(pos, comma - pos);
        pos = min(comma + 1, data.size());
        if (token.empty() || token == "#") return nullptr;
        TreeNode* node = new TreeNode(stoi(token));
        node->left = build(data, pos);
        node->right = build(data, pos);
        return node;
    }

public:
    // Encodes a tree to a single string.
    string serialize(TreeNode* root) {
        // Preorder traversal, writing "#" wherever a child is missing.
        if (!root) return "#";
        return to_string(root->val) + "," + serialize(root->left) + "," + serialize(root->right);
    }

    // Decodes your encoded data to a tree.
    TreeNode* deserialize(string data) {
        size_t pos = 0;
        return build(data, pos);
    }
};
