// Record the path from the root to p and to q; the last node the two paths share is the
// lowest common ancestor. Time O(height), space O(height).
func lowestCommonAncestorOfABst(root *TreeNode, p *TreeNode, q *TreeNode) *TreeNode {
	// pathTo follows the BST ordering from the root down to the given value.
	pathTo := func(value int) []*TreeNode {
		path := []*TreeNode{}
		for node := root; node != nil; {
			path = append(path, node)
			if value == node.Val {
				break
			}
			if value < node.Val {
				node = node.Left
			} else {
				node = node.Right
			}
		}
		return path
	}

	pathP, pathQ := pathTo(p.Val), pathTo(q.Val)
	var ancestor *TreeNode
	for i := 0; i < len(pathP) && i < len(pathQ) && pathP[i] == pathQ[i]; i++ {
		ancestor = pathP[i]
	}
	return ancestor
}
