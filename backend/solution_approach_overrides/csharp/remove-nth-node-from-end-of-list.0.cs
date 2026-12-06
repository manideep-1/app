public class Solution {
    public ListNode removeNthNodeFromEndOfList(ListNode head, int n) {
        // First pass: count the nodes.
        int length = 0;
        for (ListNode node = head; node != null; node = node.next) length++;
        if (n <= 0 || n > length) return head;

        // Second pass: stop right before the node at position length - n.
        ListNode dummy = new ListNode(0, head);
        ListNode before = dummy;
        for (int i = 0; i < length - n; i++) before = before.next;
        before.next = before.next.next;
        return dummy.next;
    }
}
