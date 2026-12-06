/**
 * Definition for a binary tree node (provided by the judge):
 * public class TreeNode {
 *     public int val;
 *     public TreeNode left, right;
 *     public TreeNode(int val = 0, TreeNode left = null, TreeNode right = null) { ... }
 * }
 */

public class Codec {
    // Level-order traversal, writing "#" wherever a child is missing.
    public string serialize(TreeNode root) {
        var tokens = new List<string>();
        var queue = new Queue<TreeNode>();
        queue.Enqueue(root);
        while (queue.Count > 0) {
            TreeNode node = queue.Dequeue();
            if (node == null) {
                tokens.Add("#");
                continue;
            }
            tokens.Add(node.val.ToString());
            queue.Enqueue(node.left);
            queue.Enqueue(node.right);
        }
        return string.Join(",", tokens);
    }

    // Rebuild level by level: the next two tokens are the children of the next node in the queue.
    public TreeNode deserialize(string data) {
        string[] tokens = data.Split(',');
        if (tokens[0] == "#" || tokens[0].Length == 0) return null;
        TreeNode root = new TreeNode(int.Parse(tokens[0]));
        var queue = new Queue<TreeNode>();
        queue.Enqueue(root);
        int i = 1;
        while (queue.Count > 0 && i < tokens.Length) {
            TreeNode node = queue.Dequeue();
            if (tokens[i] != "#") {
                node.left = new TreeNode(int.Parse(tokens[i]));
                queue.Enqueue(node.left);
            }
            i++;
            if (i < tokens.Length && tokens[i] != "#") {
                node.right = new TreeNode(int.Parse(tokens[i]));
                queue.Enqueue(node.right);
            }
            i++;
        }
        return root;
    }
}
