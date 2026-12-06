public class Solution {
    public bool linkedListCycle(ListNode head) {
        // Remember every node we walked over; meeting one again means there is a cycle.
        var visited = new List<ListNode>();
        for (ListNode node = head; node != null; node = node.next) {
            foreach (ListNode seen in visited) {
                if (ReferenceEquals(seen, node)) return true;
            }
            visited.Add(node);
        }
        return false;
    }
}
