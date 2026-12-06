/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */

static int height(const struct TreeNode *node) {
    if (node == NULL) return 0;
    int left = height(node->left), right = height(node->right);
    return 1 + (left > right ? left : right);
}

// First walk: count how many nodes sit on every depth.
static void countLevels(const struct TreeNode *node, int depth, int *sizes) {
    if (node == NULL) return;
    sizes[depth]++;
    countLevels(node->left, depth + 1, sizes);
    countLevels(node->right, depth + 1, sizes);
}

// Second walk: depth-first, left before right, appending each value to the row of its depth.
static void fillLevels(const struct TreeNode *node, int depth, int **levels, int *filled) {
    if (node == NULL) return;
    levels[depth][filled[depth]++] = node->val;
    fillLevels(node->left, depth + 1, levels, filled);
    fillLevels(node->right, depth + 1, levels, filled);
}

int** binaryTreeLevelOrderTraversal(struct TreeNode* root, int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (root == NULL) return NULL;

    int depthCount = height(root);
    int *sizes = calloc(depthCount, sizeof(int));
    countLevels(root, 0, sizes);

    int **levels = malloc(sizeof(int *) * depthCount);
    for (int d = 0; d < depthCount; d++) levels[d] = malloc(sizeof(int) * sizes[d]);
    int *filled = calloc(depthCount, sizeof(int));
    fillLevels(root, 0, levels, filled);
    free(filled);

    *returnSize = depthCount;
    *returnColumnSizes = sizes;
    return levels;
}
