/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */

bool symmetricTree(struct TreeNode* root) {
    if (root == NULL) return true;
    // Read the tree level by level, keeping NULL for missing children:
    // every level must read the same from both ends.
    int size = 1;
    struct TreeNode **level = malloc(sizeof(struct TreeNode *));
    level[0] = root;
    bool symmetric = true;
    while (size > 0 && symmetric) {
        for (int i = 0, j = size - 1; i < j; i++, j--) {
            struct TreeNode *a = level[i], *b = level[j];
            if ((a == NULL) != (b == NULL) || (a != NULL && a->val != b->val)) {
                symmetric = false;
                break;
            }
        }
        // The next level: both children (even missing ones) of every real node.
        struct TreeNode **next = malloc(sizeof(struct TreeNode *) * (2 * size));
        int nextSize = 0;
        for (int i = 0; i < size; i++) {
            if (level[i] == NULL) continue;
            next[nextSize++] = level[i]->left;
            next[nextSize++] = level[i]->right;
        }
        free(level);
        level = next;
        size = nextSize;
    }
    free(level);
    return symmetric;
}
