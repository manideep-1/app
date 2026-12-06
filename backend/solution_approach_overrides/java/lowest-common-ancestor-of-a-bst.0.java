class Solution {
    public TreeNode lowestCommonAncestorOfABst(TreeNode root, TreeNode p, TreeNode q) {
        List<TreeNode> pathP = pathTo(root, p.val);
        List<TreeNode> pathQ = pathTo(root, q.val);
        // The last node shared by both paths is the lowest common ancestor.
        TreeNode ancestor = null;
        for (int i = 0; i < Math.min(pathP.size(), pathQ.size()); i++) {
            if (pathP.get(i) != pathQ.get(i)) break;
            ancestor = pathP.get(i);
        }
        return ancestor;
    }

    // Path from the root towards a value, following the BST ordering.
    private List<TreeNode> pathTo(TreeNode root, int value) {
        List<TreeNode> path = new ArrayList<>();
        TreeNode node = root;
        while (node != null) {
            path.add(node);
            if (value == node.val) break;
            node = value < node.val ? node.left : node.right;
        }
        return path;
    }
}
