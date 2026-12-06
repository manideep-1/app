class Solution {
    public boolean linkedListCycle(ListNode head) {
        // Remember every node we walked over; meeting one again means there is a cycle.
        List<ListNode> visited = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) {
            for (ListNode seen : visited) {
                if (seen == node) return true;
            }
            visited.add(node);
        }
        return false;
    }
}
