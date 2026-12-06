public class Solution {
    public TreeNode lowestCommonAncestorOfABst(TreeNode root, TreeNode p, TreeNode q) {
        List<TreeNode> pathP = PathTo(root, p.val);
        List<TreeNode> pathQ = PathTo(root, q.val);
        // The last node shared by both paths is the lowest common ancestor.
        TreeNode ancestor = null;
        for (int i = 0; i < pathP.Count && i < pathQ.Count; i++) {
            if (pathP[i] != pathQ[i]) break;
            ancestor = pathP[i];
        }
        return ancestor;
    }

    // Path from the root towards a value, following the BST ordering.
    private List<TreeNode> PathTo(TreeNode root, int value) {
        var path = new List<TreeNode>();
        TreeNode node = root;
        while (node != null) {
            path.Add(node);
            if (value == node.val) break;
            node = value < node.val ? node.left : node.right;
        }
        return path;
    }
}
