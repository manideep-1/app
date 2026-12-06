/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */

static int countNodes(const struct TreeNode *node) {
    if (node == NULL) return 0;
    return 1 + countNodes(node->left) + countNodes(node->right);
}

/** Encodes a tree to a single string. */
char* serialize(struct TreeNode* root) {
    // Level order: every node writes "value," and every missing child writes "#,".
    int n = countNodes(root);
    int slots = 2 * n + 1;                                  // n nodes and n + 1 missing children
    struct TreeNode **queue = malloc(sizeof(struct TreeNode *) * slots);
    char *out = malloc((size_t) slots * 12 + 1);            // "-2147483648," is 12 characters
    int head = 0, tail = 0, len = 0;
    queue[tail++] = root;
    while (head < tail) {
        struct TreeNode *node = queue[head++];
        if (node == NULL) {
            out[len++] = '#';
            out[len++] = ',';
            continue;
        }
        len += sprintf(out + len, "%d,", node->val);
        queue[tail++] = node->left;
        queue[tail++] = node->right;
    }
    out[len] = '\0';
    free(queue);
    return out;
}

// Reads the token at *cursor ("value," or "#,") and moves *cursor past it.
// Returns a new node, or NULL for "#" and at the end of the data.
static struct TreeNode *readToken(char **cursor) {
    if (**cursor == '\0') return NULL;
    struct TreeNode *node = NULL;
    if (**cursor != '#') {
        node = malloc(sizeof(struct TreeNode));
        node->val = (int) strtol(*cursor, cursor, 10);
        node->left = node->right = NULL;
    }
    while (**cursor != '\0' && **cursor != ',') (*cursor)++;
    if (**cursor == ',') (*cursor)++;
    return node;
}

/** Decodes your encoded data to a tree. */
struct TreeNode* deserialize(char* data) {
    // The tokens come in level order: after the root, they are the two children of each
    // node, in the order in which the nodes themselves were read.
    struct TreeNode **queue = malloc(sizeof(struct TreeNode *) * (strlen(data) + 1));
    int head = 0, tail = 0;
    char *cursor = data;
    struct TreeNode *root = readToken(&cursor);
    if (root != NULL) queue[tail++] = root;
    while (head < tail) {
        struct TreeNode *node = queue[head++];
        node->left = readToken(&cursor);
        if (node->left != NULL) queue[tail++] = node->left;
        node->right = readToken(&cursor);
        if (node->right != NULL) queue[tail++] = node->right;
    }
    free(queue);
    return root;
}
