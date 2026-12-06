public class Solution {
    public int binaryTreeMaximumPathSum(TreeNode root) {
        if (root == null) return 0;
        // Try every node as the highest point of the path.
        int best = int.MinValue;
        var stack = new Stack<TreeNode>();
        stack.Push(root);
        while (stack.Count > 0) {
            TreeNode node = stack.Pop();
            int through = node.val + Math.Max(0, Down(node.left)) + Math.Max(0, Down(node.right));
            best = Math.Max(best, through);
            if (node.left != null) stack.Push(node.left);
            if (node.right != null) stack.Push(node.right);
        }
        return best;
    }

    // Best downward path starting at node (recomputed from scratch on every call).
    private int Down(TreeNode node) {
        if (node == null) return 0;
        return node.val + Math.Max(0, Math.Max(Down(node.left), Down(node.right)));
    }
}
