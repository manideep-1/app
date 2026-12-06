// Brute force: remember every node we walked over and compare each new node with all of
// them; meeting one again means there is a cycle. Time O(n^2), space O(n).
func linkedListCycle(head *ListNode) bool {
	visited := []*ListNode{}
	for node := head; node != nil; node = node.Next {
		for _, seen := range visited {
			if seen == node {
				return true
			}
		}
		visited = append(visited, node)
	}
	return false
}
