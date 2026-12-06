/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */

// Writes the path from the root towards `value` (following the BST ordering) into path
// when it is not NULL, and returns the number of nodes on it.
static int pathTo(struct TreeNode *root, int value, struct TreeNode **path) {
    int length = 0;
    for (struct TreeNode *node = root; node != NULL; ) {
        if (path != NULL) path[length] = node;
        length++;
        if (value == node->val) break;
        node = value < node->val ? node->left : node->right;
    }
    return length;
}

struct TreeNode* lowestCommonAncestorOfABst(struct TreeNode* root, struct TreeNode* p, struct TreeNode* q) {
    // 1. Store the path from the root to p and the path from the root to q.
    int lengthP = pathTo(root, p->val, NULL), lengthQ = pathTo(root, q->val, NULL);
    struct TreeNode **pathP = malloc(sizeof(struct TreeNode *) * (lengthP > 0 ? lengthP : 1));
    struct TreeNode **pathQ = malloc(sizeof(struct TreeNode *) * (lengthQ > 0 ? lengthQ : 1));
    pathTo(root, p->val, pathP);
    pathTo(root, q->val, pathQ);

    // 2. The last node shared by both paths is the lowest common ancestor.
    struct TreeNode *ancestor = NULL;
    for (int i = 0; i < lengthP && i < lengthQ && pathP[i] == pathQ[i]; i++) {
        ancestor = pathP[i];
    }
    free(pathP);
    free(pathQ);
    return ancestor;
}
