/**
 * Definition for a binary tree node (provided by the judge):
 * class TreeNode {
 *     int val;
 *     TreeNode left, right;
 *     TreeNode(int val) { this.val = val; }
 * }
 */

class Codec {
    // Level order, writing "#" wherever a child is missing.
    public String serialize(TreeNode root) {
        StringBuilder sb = new StringBuilder();
        Queue<TreeNode> queue = new LinkedList<>();
        queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            if (node == null) {
                sb.append("#,");
                continue;
            }
            sb.append(node.val).append(',');
            queue.add(node.left);
            queue.add(node.right);
        }
        return sb.toString();
    }

    // Read the tokens in the same level order, handing two children to each node in turn.
    public TreeNode deserialize(String data) {
        String[] tokens = data.split(",");
        if (tokens.length == 0 || tokens[0].isEmpty() || tokens[0].equals("#")) return null;
        TreeNode root = new TreeNode(Integer.parseInt(tokens[0]));
        Queue<TreeNode> queue = new LinkedList<>();
        queue.add(root);
        int next = 1;
        while (!queue.isEmpty() && next < tokens.length) {
            TreeNode node = queue.poll();
            if (!tokens[next].equals("#")) {
                node.left = new TreeNode(Integer.parseInt(tokens[next]));
                queue.add(node.left);
            }
            next++;
            if (next < tokens.length && !tokens[next].equals("#")) {
                node.right = new TreeNode(Integer.parseInt(tokens[next]));
                queue.add(node.right);
            }
            next++;
        }
        return root;
    }
}
