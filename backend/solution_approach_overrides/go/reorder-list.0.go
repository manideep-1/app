// Store the nodes in a slice so they can be reached from both ends, then relink them
// alternately from the front and from the back. Time O(n), space O(n).
func reorderList(head *ListNode) {
	nodes := []*ListNode{}
	for node := head; node != nil; node = node.Next {
		nodes = append(nodes, node)
	}
	if len(nodes) == 0 {
		return
	}
	left, right := 0, len(nodes)-1
	for left < right {
		nodes[left].Next = nodes[right]
		left++
		if left == right {
			break
		}
		nodes[right].Next = nodes[left]
		right--
	}
	nodes[left].Next = nil // the node in the middle is the new tail
}
