"""Batch 03: linked list problems."""
from extra_problems import P


def _rand_digits(rng, max_len=100):
    n = rng.randint(1, max_len)
    digits = [rng.randint(0, 9) for _ in range(n)]
    if n > 1 and digits[-1] == 0:
        digits[-1] = rng.randint(1, 9)
    return digits


def _gen_add_two(rng):
    if rng.random() < 0.15:
        n = rng.randint(1, 100)
        return ([9] * n, [9] * rng.randint(1, 100))
    return (_rand_digits(rng), _rand_digits(rng))


P(
    "Add Two Numbers",
    difficulty="medium",
    tags=["Linked List", "Math", "Recursion"],
    companies=["Amazon", "Microsoft", "Bloomberg"],
    description="""Two non-negative integers are stored in the linked lists l1 and l2, one decimal digit per node, with the ones digit first (the digits appear in reverse order).

Return their sum as a linked list in the same format: ones digit first, one digit per node.

Neither number has leading zeros, except the number 0 itself, which is a single node with value 0.

Constraints:
- Each list has between 1 and 100 nodes.
- 0 <= Node.val <= 9
- The last node of a list is not 0 unless the list is exactly [0].""",
    fn="addTwoNumbers",
    params=[("l1", "ListNode"), ("l2", "ListNode")],
    returns="ListNode",
    examples=[([4, 1, 7], [8, 3]), ([0], [0]), ([9, 9, 9], [1])],
    example_notes=["714 + 38 = 752, stored as 2 -> 5 -> 7.", "", "999 + 1 = 1000; the final carry adds a new node."],
    cases=[([5], [5]), ([1], [9, 9, 9, 9]), ([0], [3, 2, 1]), ([2, 4, 3], [5, 6, 4]),
           ([9] * 100, [9] * 100), ([1] + [0] * 98 + [1], [9])],
    gen=_gen_add_two,
    hints=[
        "Because the ones digit comes first, you can add the lists the way you add numbers on paper, from left to right here.",
        "Keep a carry. Continue while either list still has nodes or the carry is not zero.",
    ],
    approach={
        "title": "Digit-by-Digit Addition with Carry",
        "pattern": "Simultaneous traversal of two lists with a dummy head for the result.",
        "intuition": "The lists already start at the least significant digit, which is exactly the order in which column addition is done. Each step adds two digits and the carry, emits one digit and passes the carry on.",
        "algorithm": "dummy = tail = new node; carry = 0. While l1 or l2 or carry: s = carry + (l1 value or 0) + (l2 value or 0); advance the non-null lists; append node s % 10; carry = s / 10. Return dummy.next.",
        "complexity": "Time O(max(m, n)), space O(max(m, n)) for the output list.",
        "time": "O(max(m, n))",
        "space": "O(max(m, n))",
    },
    edge_cases="Lists of different lengths; a carry left after both lists end (999 + 1); both numbers 0.",
    pitfalls="Stopping the loop when both lists end and forgetting the last carry; converting to built-in integers, which overflow for 100 digits.",
    solutions={
        "python": '''
def addTwoNumbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = tail = ListNode()
    carry = 0
    while l1 or l2 or carry:
        s = carry
        if l1:
            s += l1.val
            l1 = l1.next
        if l2:
            s += l2.val
            l2 = l2.next
        carry, digit = divmod(s, 10)
        tail.next = ListNode(digit)
        tail = tail.next
    return dummy.next
''',
        "javascript": '''
function addTwoNumbers(l1, l2) {
    const dummy = new ListNode(0);
    let tail = dummy, carry = 0;
    while (l1 || l2 || carry) {
        let s = carry;
        if (l1) { s += l1.val; l1 = l1.next; }
        if (l2) { s += l2.val; l2 = l2.next; }
        carry = Math.floor(s / 10);
        tail.next = new ListNode(s % 10);
        tail = tail.next;
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode dummy = new ListNode(0), tail = dummy;
        int carry = 0;
        while (l1 != null || l2 != null || carry != 0) {
            int s = carry;
            if (l1 != null) { s += l1.val; l1 = l1.next; }
            if (l2 != null) { s += l2.val; l2 = l2.next; }
            carry = s / 10;
            tail.next = new ListNode(s % 10);
            tail = tail.next;
        }
        return dummy.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode dummy(0);
        ListNode* tail = &dummy;
        int carry = 0;
        while (l1 || l2 || carry) {
            int s = carry;
            if (l1) { s += l1->val; l1 = l1->next; }
            if (l2) { s += l2->val; l2 = l2->next; }
            carry = s / 10;
            tail->next = new ListNode(s % 10);
            tail = tail->next;
        }
        return dummy.next;
    }
};
''',
        "c": '''
struct ListNode* addTwoNumbers(struct ListNode* l1, struct ListNode* l2) {
    struct ListNode dummy = {0, NULL};
    struct ListNode* tail = &dummy;
    int carry = 0;
    while (l1 || l2 || carry) {
        int s = carry;
        if (l1) { s += l1->val; l1 = l1->next; }
        if (l2) { s += l2->val; l2 = l2->next; }
        carry = s / 10;
        struct ListNode* node = malloc(sizeof(struct ListNode));
        node->val = s % 10;
        node->next = NULL;
        tail->next = node;
        tail = node;
    }
    return dummy.next;
}
''',
        "go": '''
func addTwoNumbers(l1 *ListNode, l2 *ListNode) *ListNode {
    dummy := &ListNode{}
    tail := dummy
    carry := 0
    for l1 != nil || l2 != nil || carry != 0 {
        s := carry
        if l1 != nil {
            s += l1.Val
            l1 = l1.Next
        }
        if l2 != nil {
            s += l2.Val
            l2 = l2.Next
        }
        carry = s / 10
        tail.Next = &ListNode{Val: s % 10}
        tail = tail.Next
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode dummy = new ListNode(0), tail = dummy;
        int carry = 0;
        while (l1 != null || l2 != null || carry != 0) {
            int s = carry;
            if (l1 != null) { s += l1.val; l1 = l1.next; }
            if (l2 != null) { s += l2.val; l2 = l2.next; }
            carry = s / 10;
            tail.next = new ListNode(s % 10);
            tail = tail.next;
        }
        return dummy.next;
    }
}
''',
    },
)


def _gen_palindrome(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(1, 3000)])
    if rng.random() < 0.5:
        half = [rng.randint(0, 9) for _ in range(n // 2)]
        mid = [rng.randint(0, 9)] if n % 2 else []
        vals = half + mid + half[::-1]
        if rng.random() < 0.3 and n > 1:
            i = rng.randrange(n)
            vals[i] = (vals[i] + rng.randint(1, 9)) % 10
        return (vals,)
    return ([rng.randint(0, 2) for _ in range(n)],)


P(
    "Palindrome Linked List",
    difficulty="easy",
    tags=["Linked List", "Two Pointers", "Stack", "Recursion"],
    companies=["Amazon", "Facebook", "Microsoft"],
    description="""Given the head of a singly linked list, return true if the sequence of values reads the same from front to back as from back to front, and false otherwise.

Constraints:
- The list has between 1 and 3000 nodes.
- 0 <= Node.val <= 9

Follow-up: can you do it in O(n) time and O(1) extra space?""",
    fn="isPalindrome",
    params=[("head", "ListNode")],
    returns="bool",
    examples=[([3, 5, 5, 3],), ([7, 2, 7, 2],), ([4],)],
    cases=[([1, 2],), ([6, 6],), ([1, 2, 1],), ([1, 2, 3, 2, 2],), ([0] * 2999,),
           ([5, 4, 3, 2, 1, 2, 3, 4, 5],), ([1, 0, 0],)],
    gen=_gen_palindrome,
    hints=[
        "Copying the values into an array makes the check easy, but uses O(n) extra memory.",
        "Find the middle with slow and fast pointers, then reverse the second half in place.",
        "Walk the first half and the reversed second half together and compare values.",
    ],
    approach={
        "title": "Reverse the Second Half",
        "pattern": "Slow/fast pointers plus in-place reversal.",
        "intuition": "A palindrome's second half, read backwards, equals its first half. Reversing the second half in place lets you read both halves forward at the same time.",
        "algorithm": "Move slow one step and fast two steps until fast reaches the end; slow is the start of the second half (the middle node is skipped for odd lengths by stepping slow once more when fast is not null). Reverse the list from slow. Compare nodes from head and from the reversed half until the reversed half ends.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single node; two equal or different nodes; odd length with a lone middle value.",
    pitfalls="Comparing past the end of the shorter half; mismatching the middle on odd lengths.",
    solutions={
        "python": '''
def isPalindrome(head: Optional[ListNode]) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    if fast:  # odd length: skip the middle node
        slow = slow.next
    prev = None
    while slow:
        slow.next, prev, slow = prev, slow, slow.next
    a, b = head, prev
    while b:
        if a.val != b.val:
            return False
        a, b = a.next, b.next
    return True
''',
        "javascript": '''
function isPalindrome(head) {
    let slow = head, fast = head;
    while (fast && fast.next) {
        slow = slow.next;
        fast = fast.next.next;
    }
    if (fast) slow = slow.next; // odd length: skip the middle node
    let prev = null;
    while (slow) {
        const nxt = slow.next;
        slow.next = prev;
        prev = slow;
        slow = nxt;
    }
    let a = head, b = prev;
    while (b) {
        if (a.val !== b.val) return false;
        a = a.next;
        b = b.next;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean isPalindrome(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        if (fast != null) slow = slow.next; // odd length: skip the middle node
        ListNode prev = null;
        while (slow != null) {
            ListNode nxt = slow.next;
            slow.next = prev;
            prev = slow;
            slow = nxt;
        }
        ListNode a = head, b = prev;
        while (b != null) {
            if (a.val != b.val) return false;
            a = a.next;
            b = b.next;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isPalindrome(ListNode* head) {
        ListNode *slow = head, *fast = head;
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
        }
        if (fast) slow = slow->next; // odd length: skip the middle node
        ListNode* prev = nullptr;
        while (slow) {
            ListNode* nxt = slow->next;
            slow->next = prev;
            prev = slow;
            slow = nxt;
        }
        for (ListNode *a = head, *b = prev; b; a = a->next, b = b->next)
            if (a->val != b->val) return false;
        return true;
    }
};
''',
        "c": '''
bool isPalindrome(struct ListNode* head) {
    struct ListNode *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    if (fast) slow = slow->next; /* odd length: skip the middle node */
    struct ListNode* prev = NULL;
    while (slow) {
        struct ListNode* nxt = slow->next;
        slow->next = prev;
        prev = slow;
        slow = nxt;
    }
    for (struct ListNode *a = head, *b = prev; b; a = a->next, b = b->next)
        if (a->val != b->val) return false;
    return true;
}
''',
        "go": '''
func isPalindrome(head *ListNode) bool {
    slow, fast := head, head
    for fast != nil && fast.Next != nil {
        slow = slow.Next
        fast = fast.Next.Next
    }
    if fast != nil { // odd length: skip the middle node
        slow = slow.Next
    }
    var prev *ListNode
    for slow != nil {
        nxt := slow.Next
        slow.Next = prev
        prev = slow
        slow = nxt
    }
    for a, b := head, prev; b != nil; a, b = a.Next, b.Next {
        if a.Val != b.Val {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool isPalindrome(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        if (fast != null) slow = slow.next; // odd length: skip the middle node
        ListNode prev = null;
        while (slow != null) {
            ListNode nxt = slow.next;
            slow.next = prev;
            prev = slow;
            slow = nxt;
        }
        for (ListNode a = head, b = prev; b != null; a = a.next, b = b.next)
            if (a.val != b.val) return false;
        return true;
    }
}
''',
    },
)


def _gen_sorted_dups(rng):
    n = rng.randint(0, 300)
    return (sorted(rng.randint(-100, 100) if rng.random() < 0.5 else rng.randint(-5, 5) for _ in range(n)),)


P(
    "Remove Duplicates from Sorted List",
    difficulty="easy",
    tags=["Linked List"],
    companies=["Amazon", "Apple"],
    description="""You are given the head of a linked list whose values are in non-decreasing order. Remove nodes so that each distinct value appears only once, and return the head of the resulting list (still sorted).

The list may be empty; an empty list is an empty line.

Constraints:
- The list has between 0 and 300 nodes.
- -100 <= Node.val <= 100
- The values are sorted in non-decreasing order.""",
    fn="deleteDuplicates",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([2, 2, 5],), ([-1, 0, 0, 0, 3, 3, 8],)],
    cases=[([],), ([7],), ([4, 4, 4, 4],), ([1, 2, 3],), ([-100, -100, 100, 100],),
           ([0] * 300,)],
    gen=_gen_sorted_dups,
    hints=[
        "Since the list is sorted, equal values are always next to each other.",
        "At each node, skip over following nodes that have the same value before moving on.",
    ],
    approach={
        "title": "Single Pass Unlinking",
        "pattern": "In-place linked list traversal.",
        "intuition": "Duplicates of a value form one consecutive run. Keep the first node of each run and link it directly to the first node with a different value.",
        "algorithm": "cur = head. While cur and cur.next: if cur.next.val == cur.val, set cur.next = cur.next.next; otherwise move cur forward. Return head.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="An empty list; all nodes equal; no duplicates at all.",
    pitfalls="Advancing cur right after removing a node, which misses a third copy of the same value.",
    solutions={
        "python": '''
def deleteDuplicates(head: Optional[ListNode]) -> Optional[ListNode]:
    cur = head
    while cur and cur.next:
        if cur.next.val == cur.val:
            cur.next = cur.next.next
        else:
            cur = cur.next
    return head
''',
        "javascript": '''
function deleteDuplicates(head) {
    let cur = head;
    while (cur && cur.next) {
        if (cur.next.val === cur.val) cur.next = cur.next.next;
        else cur = cur.next;
    }
    return head;
}
''',
        "java": '''
class Solution {
    public ListNode deleteDuplicates(ListNode head) {
        ListNode cur = head;
        while (cur != null && cur.next != null) {
            if (cur.next.val == cur.val) cur.next = cur.next.next;
            else cur = cur.next;
        }
        return head;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        ListNode* cur = head;
        while (cur && cur->next) {
            if (cur->next->val == cur->val) cur->next = cur->next->next;
            else cur = cur->next;
        }
        return head;
    }
};
''',
        "c": '''
struct ListNode* deleteDuplicates(struct ListNode* head) {
    struct ListNode* cur = head;
    while (cur && cur->next) {
        if (cur->next->val == cur->val) cur->next = cur->next->next;
        else cur = cur->next;
    }
    return head;
}
''',
        "go": '''
func deleteDuplicates(head *ListNode) *ListNode {
    cur := head
    for cur != nil && cur.Next != nil {
        if cur.Next.Val == cur.Val {
            cur.Next = cur.Next.Next
        } else {
            cur = cur.Next
        }
    }
    return head
}
''',
        "csharp": '''
public class Solution {
    public ListNode deleteDuplicates(ListNode head) {
        ListNode cur = head;
        while (cur != null && cur.next != null) {
            if (cur.next.val == cur.val) cur.next = cur.next.next;
            else cur = cur.next;
        }
        return head;
    }
}
''',
    },
)


P(
    "Swap Nodes in Pairs",
    difficulty="medium",
    tags=["Linked List", "Recursion"],
    companies=["Microsoft", "Amazon", "Bloomberg"],
    description="""Given the head of a linked list, swap every two neighbouring nodes (the 1st with the 2nd, the 3rd with the 4th, and so on) and return the new head. If the length is odd, the last node stays where it is.

Swap the nodes themselves by relinking them; do not just exchange the stored values.

The list may be empty; an empty list is an empty line.

Constraints:
- The list has between 0 and 100 nodes.
- 0 <= Node.val <= 100""",
    fn="swapPairs",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([10, 20, 30, 40],), ([5, 6, 7],), ([],)],
    cases=[([1],), ([1, 2],), ([0, 0, 1, 1],), (list(range(100)),), (list(range(99)),)],
    gen=lambda rng: ([rng.randint(0, 100) for _ in range(rng.randint(0, 100))],),
    hints=[
        "A dummy node before the head means the first pair is handled like every other pair.",
        "For a pair (a, b) after node prev: prev.next = b, a.next = b.next, b.next = a; then prev = a.",
    ],
    approach={
        "title": "Iterative Relinking with a Dummy Head",
        "pattern": "Pointer manipulation with a sentinel node.",
        "intuition": "Each swap only touches three links: the one into the pair, the one inside it, and the one leaving it. A sentinel before the head gives every pair a predecessor.",
        "algorithm": "dummy.next = head; prev = dummy. While prev.next and prev.next.next: a = prev.next, b = a.next; prev.next = b; a.next = b.next; b.next = a; prev = a. Return dummy.next.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Empty list; a single node; odd length (last node unchanged).",
    pitfalls="Losing the rest of the list by overwriting b.next before saving it into a.next.",
    solutions={
        "python": '''
def swapPairs(head: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next and prev.next.next:
        a = prev.next
        b = a.next
        prev.next = b
        a.next = b.next
        b.next = a
        prev = a
    return dummy.next
''',
        "javascript": '''
function swapPairs(head) {
    const dummy = new ListNode(0, head);
    let prev = dummy;
    while (prev.next && prev.next.next) {
        const a = prev.next, b = a.next;
        prev.next = b;
        a.next = b.next;
        b.next = a;
        prev = a;
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode swapPairs(ListNode head) {
        ListNode dummy = new ListNode(0, head), prev = dummy;
        while (prev.next != null && prev.next.next != null) {
            ListNode a = prev.next, b = a.next;
            prev.next = b;
            a.next = b.next;
            b.next = a;
            prev = a;
        }
        return dummy.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* swapPairs(ListNode* head) {
        ListNode dummy(0, head);
        ListNode* prev = &dummy;
        while (prev->next && prev->next->next) {
            ListNode *a = prev->next, *b = a->next;
            prev->next = b;
            a->next = b->next;
            b->next = a;
            prev = a;
        }
        return dummy.next;
    }
};
''',
        "c": '''
struct ListNode* swapPairs(struct ListNode* head) {
    struct ListNode dummy = {0, head};
    struct ListNode* prev = &dummy;
    while (prev->next && prev->next->next) {
        struct ListNode *a = prev->next, *b = a->next;
        prev->next = b;
        a->next = b->next;
        b->next = a;
        prev = a;
    }
    return dummy.next;
}
''',
        "go": '''
func swapPairs(head *ListNode) *ListNode {
    dummy := &ListNode{Next: head}
    prev := dummy
    for prev.Next != nil && prev.Next.Next != nil {
        a := prev.Next
        b := a.Next
        prev.Next = b
        a.Next = b.Next
        b.Next = a
        prev = a
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode swapPairs(ListNode head) {
        ListNode dummy = new ListNode(0, head), prev = dummy;
        while (prev.next != null && prev.next.next != null) {
            ListNode a = prev.next, b = a.next;
            prev.next = b;
            a.next = b.next;
            b.next = a;
            prev = a;
        }
        return dummy.next;
    }
}
''',
    },
)


def _gen_rotate(rng):
    n = rng.randint(0, 500)
    vals = [rng.randint(-100, 100) for _ in range(n)]
    k = rng.choice([rng.randint(0, 2 * max(n, 1)), rng.randint(0, 2 * 10**9)])
    return (vals, k)


P(
    "Rotate List",
    difficulty="medium",
    tags=["Linked List", "Two Pointers"],
    companies=["Microsoft", "Amazon", "LinkedIn"],
    description="""Given the head of a linked list and a non-negative integer k, rotate the list to the right by k places: k times, the last node is moved to the front. Return the head of the rotated list.

The list may be empty; an empty list is an empty line.

Constraints:
- The list has between 0 and 500 nodes.
- -100 <= Node.val <= 100
- 0 <= k <= 2 * 10^9""",
    fn="rotateRight",
    params=[("head", "ListNode"), ("k", "int")],
    returns="ListNode",
    examples=[([6, 7, 8, 9, 10], 2), ([3, 1, 4], 5)],
    example_notes=["After two rotations the last two nodes, 9 and 10, are in front.", "Rotating by 5 is the same as rotating by 5 mod 3 = 2."],
    cases=[([], 0), ([], 7), ([1], 2000000000), ([1, 2], 0), ([1, 2], 2), ([1, 2, 3], 3),
           ([5, -5, 5, -5], 1), (list(range(-100, 101)) + list(range(100, -100, -1)) + list(range(99)), 1999999999)],
    gen=_gen_rotate,
    hints=[
        "Rotating a list of length n by n places gives the same list, so only k mod n matters.",
        "Link the tail to the head to form a ring, then cut it at the right place.",
    ],
    approach={
        "title": "Close the Ring and Cut",
        "pattern": "Length counting and pointer rewiring.",
        "intuition": "Rotating right by k makes the node at position n - k (0-based) the new head. Joining the tail to the head turns the list into a ring, and cutting the ring just before that node yields the answer.",
        "algorithm": "If the list is empty, return it. Count n and find the tail. k %= n; if k == 0 return head. tail.next = head; walk n - k - 1 steps from head to newTail; newHead = newTail.next; newTail.next = null; return newHead.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Empty list; k = 0; k a multiple of the length; k far larger than the length.",
    pitfalls="Simulating k single rotations (k can be two billion); forgetting the empty-list case before taking k mod n.",
    solutions={
        "python": '''
def rotateRight(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    if not head:
        return head
    n, tail = 1, head
    while tail.next:
        tail = tail.next
        n += 1
    k %= n
    if k == 0:
        return head
    tail.next = head  # close the ring
    new_tail = head
    for _ in range(n - k - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None
    return new_head
''',
        "javascript": '''
function rotateRight(head, k) {
    if (!head) return head;
    let n = 1, tail = head;
    while (tail.next) { tail = tail.next; n++; }
    k %= n;
    if (k === 0) return head;
    tail.next = head; // close the ring
    let newTail = head;
    for (let i = 0; i < n - k - 1; i++) newTail = newTail.next;
    const newHead = newTail.next;
    newTail.next = null;
    return newHead;
}
''',
        "java": '''
class Solution {
    public ListNode rotateRight(ListNode head, int k) {
        if (head == null) return head;
        int n = 1;
        ListNode tail = head;
        while (tail.next != null) { tail = tail.next; n++; }
        k %= n;
        if (k == 0) return head;
        tail.next = head; // close the ring
        ListNode newTail = head;
        for (int i = 0; i < n - k - 1; i++) newTail = newTail.next;
        ListNode newHead = newTail.next;
        newTail.next = null;
        return newHead;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* rotateRight(ListNode* head, int k) {
        if (!head) return head;
        int n = 1;
        ListNode* tail = head;
        while (tail->next) { tail = tail->next; n++; }
        k %= n;
        if (k == 0) return head;
        tail->next = head; // close the ring
        ListNode* newTail = head;
        for (int i = 0; i < n - k - 1; i++) newTail = newTail->next;
        ListNode* newHead = newTail->next;
        newTail->next = nullptr;
        return newHead;
    }
};
''',
        "c": '''
struct ListNode* rotateRight(struct ListNode* head, int k) {
    if (!head) return head;
    int n = 1;
    struct ListNode* tail = head;
    while (tail->next) { tail = tail->next; n++; }
    k %= n;
    if (k == 0) return head;
    tail->next = head; /* close the ring */
    struct ListNode* newTail = head;
    for (int i = 0; i < n - k - 1; i++) newTail = newTail->next;
    struct ListNode* newHead = newTail->next;
    newTail->next = NULL;
    return newHead;
}
''',
        "go": '''
func rotateRight(head *ListNode, k int) *ListNode {
    if head == nil {
        return head
    }
    n, tail := 1, head
    for tail.Next != nil {
        tail = tail.Next
        n++
    }
    k %= n
    if k == 0 {
        return head
    }
    tail.Next = head // close the ring
    newTail := head
    for i := 0; i < n-k-1; i++ {
        newTail = newTail.Next
    }
    newHead := newTail.Next
    newTail.Next = nil
    return newHead
}
''',
        "csharp": '''
public class Solution {
    public ListNode rotateRight(ListNode head, int k) {
        if (head == null) return head;
        int n = 1;
        ListNode tail = head;
        while (tail.next != null) { tail = tail.next; n++; }
        k %= n;
        if (k == 0) return head;
        tail.next = head; // close the ring
        ListNode newTail = head;
        for (int i = 0; i < n - k - 1; i++) newTail = newTail.next;
        ListNode newHead = newTail.next;
        newTail.next = null;
        return newHead;
    }
}
''',
    },
)


def _gen_remove_elements(rng):
    n = rng.choice([rng.randint(0, 20), rng.randint(0, 3000)])
    hi = rng.choice([3, 10, 50])
    return ([rng.randint(1, hi) for _ in range(n)], rng.randint(1, hi))


P(
    "Remove Linked List Elements",
    difficulty="easy",
    tags=["Linked List", "Recursion"],
    companies=["Amazon", "Apple"],
    description="""Given the head of a linked list and an integer val, delete every node whose value equals val and return the head of what remains.

The list may be empty, and it may become empty; an empty list is an empty line.

Constraints:
- The list has between 0 and 3000 nodes.
- 1 <= Node.val <= 50
- 1 <= val <= 50""",
    fn="removeElements",
    params=[("head", "ListNode"), ("val", "int")],
    returns="ListNode",
    examples=[([4, 9, 4, 2, 4], 4), ([8, 8, 8], 8), ([], 3)],
    cases=[([1], 1), ([1], 2), ([2, 1, 1, 1], 1), ([1, 1, 2, 1, 1], 1), ([50] * 3000, 50),
           ([1, 2, 3, 4, 5], 6)],
    gen=_gen_remove_elements,
    hints=[
        "Removing the head is the awkward case. A dummy node placed before it removes that special case.",
        "Look one node ahead: if cur.next has the value, unlink it and stay; otherwise move on.",
    ],
    approach={
        "title": "Sentinel Node and Look-Ahead",
        "pattern": "Linked list deletion with a dummy head.",
        "intuition": "To delete a node you need its predecessor. With a dummy in front, every real node has one, including the head.",
        "algorithm": "dummy.next = head; cur = dummy. While cur.next: if cur.next.val == val, cur.next = cur.next.next; else cur = cur.next. Return dummy.next.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Every node removed; the head and the tail removed; val absent.",
    pitfalls="Advancing after a deletion and skipping a second consecutive match; returning the old head when it was deleted.",
    solutions={
        "python": '''
def removeElements(head: Optional[ListNode], val: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    cur = dummy
    while cur.next:
        if cur.next.val == val:
            cur.next = cur.next.next
        else:
            cur = cur.next
    return dummy.next
''',
        "javascript": '''
function removeElements(head, val) {
    const dummy = new ListNode(0, head);
    let cur = dummy;
    while (cur.next) {
        if (cur.next.val === val) cur.next = cur.next.next;
        else cur = cur.next;
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode removeElements(ListNode head, int val) {
        ListNode dummy = new ListNode(0, head), cur = dummy;
        while (cur.next != null) {
            if (cur.next.val == val) cur.next = cur.next.next;
            else cur = cur.next;
        }
        return dummy.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* removeElements(ListNode* head, int val) {
        ListNode dummy(0, head);
        ListNode* cur = &dummy;
        while (cur->next) {
            if (cur->next->val == val) cur->next = cur->next->next;
            else cur = cur->next;
        }
        return dummy.next;
    }
};
''',
        "c": '''
struct ListNode* removeElements(struct ListNode* head, int val) {
    struct ListNode dummy = {0, head};
    struct ListNode* cur = &dummy;
    while (cur->next) {
        if (cur->next->val == val) cur->next = cur->next->next;
        else cur = cur->next;
    }
    return dummy.next;
}
''',
        "go": '''
func removeElements(head *ListNode, val int) *ListNode {
    dummy := &ListNode{Next: head}
    cur := dummy
    for cur.Next != nil {
        if cur.Next.Val == val {
            cur.Next = cur.Next.Next
        } else {
            cur = cur.Next
        }
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode removeElements(ListNode head, int val) {
        ListNode dummy = new ListNode(0, head), cur = dummy;
        while (cur.next != null) {
            if (cur.next.val == val) cur.next = cur.next.next;
            else cur = cur.next;
        }
        return dummy.next;
    }
}
''',
    },
)


P(
    "Odd Even Linked List",
    difficulty="medium",
    tags=["Linked List"],
    companies=["Microsoft", "Amazon", "Facebook"],
    description="""Given the head of a linked list, regroup it so that all nodes at odd positions come first, followed by all nodes at even positions, and return the new head. Positions are counted from 1 (the head is position 1, so it is odd).

Inside each group, keep the nodes in their original relative order. Positions are what matter here, not the values stored in the nodes.

The list may be empty; an empty list is an empty line.

Constraints:
- The list has between 0 and 5000 nodes.
- -10^6 <= Node.val <= 10^6

Follow-up: solve it in O(1) extra space and O(n) time.""",
    fn="oddEvenList",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([10, 20, 30, 40, 50],), ([7, 4, 9, 2, 8, 1],)],
    cases=[([],), ([1],), ([1, 2],), ([3, 2, 1],), ([-1000000, 1000000, 0, 5],),
           ([5] * 7,)],
    gen=lambda rng: ([rng.randint(-10**6, 10**6) for _ in range(rng.choice([rng.randint(0, 30), rng.randint(0, 5000)]))],),
    hints=[
        "Build two chains as you walk: one for odd positions and one for even positions.",
        "At the end, link the tail of the odd chain to the head of the even chain.",
    ],
    approach={
        "title": "Two Interleaved Chains",
        "pattern": "In-place list splitting and joining.",
        "intuition": "Odd and even positions alternate, so each odd node's next-next is the following odd node and likewise for even nodes. Rewiring those links splits the list into two chains in one pass.",
        "algorithm": "If the list has fewer than 2 nodes return it. odd = head, even = evenHead = head.next. While even and even.next: odd.next = even.next; odd = odd.next; even.next = odd.next; even = even.next. odd.next = evenHead. Return head.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Empty list; one or two nodes; odd and even lengths.",
    pitfalls="Grouping by value parity instead of by position; losing the head of the even chain before joining.",
    solutions={
        "python": '''
def oddEvenList(head: Optional[ListNode]) -> Optional[ListNode]:
    if not head or not head.next:
        return head
    odd, even = head, head.next
    even_head = even
    while even and even.next:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next
    odd.next = even_head
    return head
''',
        "javascript": '''
function oddEvenList(head) {
    if (!head || !head.next) return head;
    let odd = head, even = head.next;
    const evenHead = even;
    while (even && even.next) {
        odd.next = even.next;
        odd = odd.next;
        even.next = odd.next;
        even = even.next;
    }
    odd.next = evenHead;
    return head;
}
''',
        "java": '''
class Solution {
    public ListNode oddEvenList(ListNode head) {
        if (head == null || head.next == null) return head;
        ListNode odd = head, even = head.next, evenHead = even;
        while (even != null && even.next != null) {
            odd.next = even.next;
            odd = odd.next;
            even.next = odd.next;
            even = even.next;
        }
        odd.next = evenHead;
        return head;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* oddEvenList(ListNode* head) {
        if (!head || !head->next) return head;
        ListNode *odd = head, *even = head->next, *evenHead = even;
        while (even && even->next) {
            odd->next = even->next;
            odd = odd->next;
            even->next = odd->next;
            even = even->next;
        }
        odd->next = evenHead;
        return head;
    }
};
''',
        "c": '''
struct ListNode* oddEvenList(struct ListNode* head) {
    if (!head || !head->next) return head;
    struct ListNode *odd = head, *even = head->next, *evenHead = even;
    while (even && even->next) {
        odd->next = even->next;
        odd = odd->next;
        even->next = odd->next;
        even = even->next;
    }
    odd->next = evenHead;
    return head;
}
''',
        "go": '''
func oddEvenList(head *ListNode) *ListNode {
    if head == nil || head.Next == nil {
        return head
    }
    odd, even := head, head.Next
    evenHead := even
    for even != nil && even.Next != nil {
        odd.Next = even.Next
        odd = odd.Next
        even.Next = odd.Next
        even = even.Next
    }
    odd.Next = evenHead
    return head
}
''',
        "csharp": '''
public class Solution {
    public ListNode oddEvenList(ListNode head) {
        if (head == null || head.next == null) return head;
        ListNode odd = head, even = head.next, evenHead = even;
        while (even != null && even.next != null) {
            odd.next = even.next;
            odd = odd.next;
            even.next = odd.next;
            even = even.next;
        }
        odd.next = evenHead;
        return head;
    }
}
''',
    },
)


def _gen_reverse_between(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 500)])
    left = rng.randint(1, n)
    right = rng.randint(left, n)
    return ([rng.randint(-500, 500) for _ in range(n)], left, right)


P(
    "Reverse Linked List II",
    difficulty="medium",
    tags=["Linked List"],
    companies=["Facebook", "Amazon", "Microsoft"],
    description="""You are given the head of a linked list and two integers left and right with left <= right. Positions are counted from 1. Reverse the nodes from position left through position right (inclusive), leave the rest of the list as it is, and return the head of the list.

Constraints:
- The list has n nodes, 1 <= n <= 500.
- -500 <= Node.val <= 500
- 1 <= left <= right <= n

Follow-up: can you do it in a single pass?""",
    fn="reverseBetween",
    params=[("head", "ListNode"), ("left", "int"), ("right", "int")],
    returns="ListNode",
    examples=[([11, 22, 33, 44, 55, 66], 2, 5), ([8], 1, 1), ([4, 3, 2, 1], 1, 4)],
    cases=[([1, 2], 1, 2), ([1, 2], 2, 2), ([1, 2, 3], 1, 2), ([1, 2, 3], 2, 3),
           ([5, 6, 7, 8, 9], 3, 3), (list(range(-250, 250)), 1, 500), (list(range(500)), 250, 499)],
    gen=_gen_reverse_between,
    hints=[
        "Walk to the node just before position left; call it prev. A dummy head handles left = 1.",
        "Repeatedly take the node right after the current segment's first node and move it to the front of the segment (right - left times).",
    ],
    approach={
        "title": "Head Insertion Inside the Segment",
        "pattern": "In-place sublist reversal with a sentinel.",
        "intuition": "Keep prev fixed before the segment and the segment's original first node (start) fixed too. Each step moves the node after start to directly after prev, which grows the reversed prefix one node at a time.",
        "algorithm": "dummy.next = head; prev = dummy; move prev left - 1 steps. start = prev.next. Repeat right - left times: moved = start.next; start.next = moved.next; moved.next = prev.next; prev.next = moved. Return dummy.next.",
        "complexity": "Time O(n), space O(1), one pass.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="left = right (nothing changes); left = 1 (the head changes); right = n.",
    pitfalls="Losing the node after the segment so the tail gets cut off; not handling left = 1 without a dummy head.",
    solutions={
        "python": '''
def reverseBetween(head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    prev = dummy
    for _ in range(left - 1):
        prev = prev.next
    start = prev.next
    for _ in range(right - left):
        moved = start.next
        start.next = moved.next
        moved.next = prev.next
        prev.next = moved
    return dummy.next
''',
        "javascript": '''
function reverseBetween(head, left, right) {
    const dummy = new ListNode(0, head);
    let prev = dummy;
    for (let i = 1; i < left; i++) prev = prev.next;
    const start = prev.next;
    for (let i = 0; i < right - left; i++) {
        const moved = start.next;
        start.next = moved.next;
        moved.next = prev.next;
        prev.next = moved;
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode reverseBetween(ListNode head, int left, int right) {
        ListNode dummy = new ListNode(0, head), prev = dummy;
        for (int i = 1; i < left; i++) prev = prev.next;
        ListNode start = prev.next;
        for (int i = 0; i < right - left; i++) {
            ListNode moved = start.next;
            start.next = moved.next;
            moved.next = prev.next;
            prev.next = moved;
        }
        return dummy.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* reverseBetween(ListNode* head, int left, int right) {
        ListNode dummy(0, head);
        ListNode* prev = &dummy;
        for (int i = 1; i < left; i++) prev = prev->next;
        ListNode* start = prev->next;
        for (int i = 0; i < right - left; i++) {
            ListNode* moved = start->next;
            start->next = moved->next;
            moved->next = prev->next;
            prev->next = moved;
        }
        return dummy.next;
    }
};
''',
        "c": '''
struct ListNode* reverseBetween(struct ListNode* head, int left, int right) {
    struct ListNode dummy = {0, head};
    struct ListNode* prev = &dummy;
    for (int i = 1; i < left; i++) prev = prev->next;
    struct ListNode* start = prev->next;
    for (int i = 0; i < right - left; i++) {
        struct ListNode* moved = start->next;
        start->next = moved->next;
        moved->next = prev->next;
        prev->next = moved;
    }
    return dummy.next;
}
''',
        "go": '''
func reverseBetween(head *ListNode, left int, right int) *ListNode {
    dummy := &ListNode{Next: head}
    prev := dummy
    for i := 1; i < left; i++ {
        prev = prev.Next
    }
    start := prev.Next
    for i := 0; i < right-left; i++ {
        moved := start.Next
        start.Next = moved.Next
        moved.Next = prev.Next
        prev.Next = moved
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode reverseBetween(ListNode head, int left, int right) {
        ListNode dummy = new ListNode(0, head), prev = dummy;
        for (int i = 1; i < left; i++) prev = prev.next;
        ListNode start = prev.next;
        for (int i = 0; i < right - left; i++) {
            ListNode moved = start.next;
            start.next = moved.next;
            moved.next = prev.next;
            prev.next = moved;
        }
        return dummy.next;
    }
}
''',
    },
)


def _gen_sort_list(rng):
    n = rng.choice([rng.randint(0, 30), rng.randint(0, 5000)])
    spread = rng.choice([5, 1000, 10**5])
    return ([rng.randint(-spread, spread) for _ in range(n)],)


P(
    "Sort List",
    difficulty="medium",
    tags=["Linked List", "Two Pointers", "Divide and Conquer", "Sorting", "Merge Sort"],
    companies=["Amazon", "Microsoft", "Bloomberg"],
    description="""Given the head of a linked list, sort its nodes in ascending order of value and return the head of the sorted list.

The list may be empty; an empty list is an empty line.

Constraints:
- The list has between 0 and 5000 nodes.
- -10^5 <= Node.val <= 10^5

Follow-up: can you sort in O(n log n) time with O(1) extra memory?""",
    fn="sortList",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([7, -2, 5, 0],), ([3, 3, 1, 2, 1],), ([],)],
    cases=[([1],), ([2, 1],), ([1, 2],), ([0] * 50,), (list(range(5000, 0, -1)),),
           ([100000, -100000, 0, 99999, -99999],)],
    gen=_gen_sort_list,
    hints=[
        "Merge sort suits linked lists: merging two sorted lists needs no extra array.",
        "Split the list in half with slow and fast pointers, sort each half recursively, then merge.",
        "For O(1) extra memory, merge bottom-up: runs of size 1, 2, 4, ... until one run covers the list.",
    ],
    approach={
        "title": "Bottom-Up Merge Sort",
        "pattern": "Merge sort on a linked list without recursion.",
        "intuition": "Merging sorted runs only relinks nodes. Doubling the run length each pass sorts the list in log n passes and needs no recursion stack.",
        "algorithm": "Count n. For size = 1, 2, 4, ... while size < n: walk the list from a dummy head; repeatedly cut off two runs of length size (left, right), merge them, attach the result after the current tail and move the tail to the end of the merged run. Return dummy.next.",
        "complexity": "Time O(n log n), space O(1).",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="Empty or one-node list; already sorted; reverse sorted; many equal values.",
    pitfalls="Not cutting runs with a null next, which makes the merge run into the rest of the list; a middle split that leaves a 2-node list unsplit and recurses forever.",
    solutions={
        "python": '''
def sortList(head: Optional[ListNode]) -> Optional[ListNode]:
    def split(node, size):
        # Cut off the first size nodes starting at node; return the rest.
        for _ in range(size - 1):
            if not node:
                break
            node = node.next
        if not node:
            return None
        rest = node.next
        node.next = None
        return rest

    def merge(a, b, tail):
        # Merge sorted a and b after tail; return the new tail.
        while a and b:
            if a.val <= b.val:
                tail.next, a = a, a.next
            else:
                tail.next, b = b, b.next
            tail = tail.next
        tail.next = a or b
        while tail.next:
            tail = tail.next
        return tail

    n, node = 0, head
    while node:
        n += 1
        node = node.next
    dummy = ListNode(0, head)
    size = 1
    while size < n:
        cur, tail = dummy.next, dummy
        while cur:
            left = cur
            right = split(left, size)
            cur = split(right, size)
            tail = merge(left, right, tail)
        size *= 2
    return dummy.next
''',
        "javascript": '''
function sortList(head) {
    const split = (node, size) => {
        for (let i = 1; node && i < size; i++) node = node.next;
        if (!node) return null;
        const rest = node.next;
        node.next = null;
        return rest;
    };
    const merge = (a, b, tail) => {
        while (a && b) {
            if (a.val <= b.val) { tail.next = a; a = a.next; }
            else { tail.next = b; b = b.next; }
            tail = tail.next;
        }
        tail.next = a || b;
        while (tail.next) tail = tail.next;
        return tail;
    };
    let n = 0;
    for (let node = head; node; node = node.next) n++;
    const dummy = new ListNode(0, head);
    for (let size = 1; size < n; size *= 2) {
        let cur = dummy.next, tail = dummy;
        while (cur) {
            const left = cur;
            const right = split(left, size);
            cur = split(right, size);
            tail = merge(left, right, tail);
        }
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode sortList(ListNode head) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        ListNode dummy = new ListNode(0, head);
        for (int size = 1; size < n; size *= 2) {
            ListNode cur = dummy.next, tail = dummy;
            while (cur != null) {
                ListNode left = cur;
                ListNode right = split(left, size);
                cur = split(right, size);
                tail = merge(left, right, tail);
            }
        }
        return dummy.next;
    }

    // Cut off the first size nodes starting at node; return the rest.
    private ListNode split(ListNode node, int size) {
        for (int i = 1; node != null && i < size; i++) node = node.next;
        if (node == null) return null;
        ListNode rest = node.next;
        node.next = null;
        return rest;
    }

    // Merge sorted a and b after tail; return the new tail.
    private ListNode merge(ListNode a, ListNode b, ListNode tail) {
        while (a != null && b != null) {
            if (a.val <= b.val) { tail.next = a; a = a.next; }
            else { tail.next = b; b = b.next; }
            tail = tail.next;
        }
        tail.next = a != null ? a : b;
        while (tail.next != null) tail = tail.next;
        return tail;
    }
}
''',
        "cpp": '''
class Solution {
    // Cut off the first size nodes starting at node; return the rest.
    ListNode* split(ListNode* node, int size) {
        for (int i = 1; node && i < size; i++) node = node->next;
        if (!node) return nullptr;
        ListNode* rest = node->next;
        node->next = nullptr;
        return rest;
    }

    // Merge sorted a and b after tail; return the new tail.
    ListNode* merge(ListNode* a, ListNode* b, ListNode* tail) {
        while (a && b) {
            if (a->val <= b->val) { tail->next = a; a = a->next; }
            else { tail->next = b; b = b->next; }
            tail = tail->next;
        }
        tail->next = a ? a : b;
        while (tail->next) tail = tail->next;
        return tail;
    }

public:
    ListNode* sortList(ListNode* head) {
        int n = 0;
        for (ListNode* node = head; node; node = node->next) n++;
        ListNode dummy(0, head);
        for (int size = 1; size < n; size *= 2) {
            ListNode *cur = dummy.next, *tail = &dummy;
            while (cur) {
                ListNode* left = cur;
                ListNode* right = split(left, size);
                cur = split(right, size);
                tail = merge(left, right, tail);
            }
        }
        return dummy.next;
    }
};
''',
        "c": '''
/* Cut off the first size nodes starting at node; return the rest. */
static struct ListNode* split(struct ListNode* node, int size) {
    for (int i = 1; node && i < size; i++) node = node->next;
    if (!node) return NULL;
    struct ListNode* rest = node->next;
    node->next = NULL;
    return rest;
}

/* Merge sorted a and b after tail; return the new tail. */
static struct ListNode* merge(struct ListNode* a, struct ListNode* b, struct ListNode* tail) {
    while (a && b) {
        if (a->val <= b->val) { tail->next = a; a = a->next; }
        else { tail->next = b; b = b->next; }
        tail = tail->next;
    }
    tail->next = a ? a : b;
    while (tail->next) tail = tail->next;
    return tail;
}

struct ListNode* sortList(struct ListNode* head) {
    int n = 0;
    for (struct ListNode* node = head; node; node = node->next) n++;
    struct ListNode dummy = {0, head};
    for (int size = 1; size < n; size *= 2) {
        struct ListNode *cur = dummy.next, *tail = &dummy;
        while (cur) {
            struct ListNode* left = cur;
            struct ListNode* right = split(left, size);
            cur = split(right, size);
            tail = merge(left, right, tail);
        }
    }
    return dummy.next;
}
''',
        "go": '''
func sortList(head *ListNode) *ListNode {
    // Cut off the first size nodes starting at node; return the rest.
    split := func(node *ListNode, size int) *ListNode {
        for i := 1; node != nil && i < size; i++ {
            node = node.Next
        }
        if node == nil {
            return nil
        }
        rest := node.Next
        node.Next = nil
        return rest
    }
    // Merge sorted a and b after tail; return the new tail.
    merge := func(a, b, tail *ListNode) *ListNode {
        for a != nil && b != nil {
            if a.Val <= b.Val {
                tail.Next, a = a, a.Next
            } else {
                tail.Next, b = b, b.Next
            }
            tail = tail.Next
        }
        if a != nil {
            tail.Next = a
        } else {
            tail.Next = b
        }
        for tail.Next != nil {
            tail = tail.Next
        }
        return tail
    }
    n := 0
    for node := head; node != nil; node = node.Next {
        n++
    }
    dummy := &ListNode{Next: head}
    for size := 1; size < n; size *= 2 {
        cur, tail := dummy.Next, dummy
        for cur != nil {
            left := cur
            right := split(left, size)
            cur = split(right, size)
            tail = merge(left, right, tail)
        }
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode sortList(ListNode head) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        ListNode dummy = new ListNode(0, head);
        for (int size = 1; size < n; size *= 2) {
            ListNode cur = dummy.next, tail = dummy;
            while (cur != null) {
                ListNode left = cur;
                ListNode right = Split(left, size);
                cur = Split(right, size);
                tail = Merge(left, right, tail);
            }
        }
        return dummy.next;
    }

    // Cut off the first size nodes starting at node; return the rest.
    private ListNode Split(ListNode node, int size) {
        for (int i = 1; node != null && i < size; i++) node = node.next;
        if (node == null) return null;
        ListNode rest = node.next;
        node.next = null;
        return rest;
    }

    // Merge sorted a and b after tail; return the new tail.
    private ListNode Merge(ListNode a, ListNode b, ListNode tail) {
        while (a != null && b != null) {
            if (a.val <= b.val) { tail.next = a; a = a.next; }
            else { tail.next = b; b = b.next; }
            tail = tail.next;
        }
        tail.next = a ?? b;
        while (tail.next != null) tail = tail.next;
        return tail;
    }
}
''',
    },
)


def _gen_partition(rng):
    n = rng.randint(0, 200)
    vals = [rng.randint(-100, 100) for _ in range(n)]
    x = rng.choice(vals) if vals and rng.random() < 0.6 else rng.randint(-200, 200)
    return (vals, x)


P(
    "Partition List",
    difficulty="medium",
    tags=["Linked List", "Two Pointers"],
    companies=["Amazon", "Microsoft", "Adobe"],
    description="""Given the head of a linked list and an integer x, rearrange the list so that every node with a value less than x comes before every node with a value greater than or equal to x. Return the head of the rearranged list.

The order must be stable: nodes within each of the two groups keep their original relative order.

The list may be empty; an empty list is an empty line.

Constraints:
- The list has between 0 and 200 nodes.
- -100 <= Node.val <= 100
- -200 <= x <= 200""",
    fn="partition",
    params=[("head", "ListNode"), ("x", "int")],
    returns="ListNode",
    examples=[([5, 1, 8, 3, 6, 2], 5), ([4, 4, 1], 4), ([], 0)],
    cases=[([1], 0), ([1], 2), ([3, 2, 1], 2), ([1, 2, 3], 4), ([1, 2, 3], -200),
           ([-100, 100, -100, 100], 0), ([7] * 10, 7)],
    gen=_gen_partition,
    hints=[
        "Build two separate lists while walking the original: one for small values, one for the rest.",
        "Dummy heads for both lists avoid special cases. Remember to end the second list with null.",
    ],
    approach={
        "title": "Two Dummy-Headed Lists",
        "pattern": "Stable split of a linked list.",
        "intuition": "Appending each node to the end of one of two lists keeps the original order inside each list, which is exactly the stability requirement.",
        "algorithm": "Create dummies lessHead and moreHead with tails. For each node: append to less if node.val < x else to more. moreTail.next = null; lessTail.next = moreHead.next. Return lessHead.next.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All values smaller than x, or none; empty list; values equal to x (they go to the second group).",
    pitfalls="Leaving the last node of the second list pointing to an old successor, which creates a cycle.",
    solutions={
        "python": '''
def partition(head: Optional[ListNode], x: int) -> Optional[ListNode]:
    less = less_tail = ListNode()
    more = more_tail = ListNode()
    while head:
        if head.val < x:
            less_tail.next = head
            less_tail = head
        else:
            more_tail.next = head
            more_tail = head
        head = head.next
    more_tail.next = None
    less_tail.next = more.next
    return less.next
''',
        "javascript": '''
function partition(head, x) {
    const less = new ListNode(0), more = new ListNode(0);
    let lessTail = less, moreTail = more;
    for (; head; head = head.next) {
        if (head.val < x) { lessTail.next = head; lessTail = head; }
        else { moreTail.next = head; moreTail = head; }
    }
    moreTail.next = null;
    lessTail.next = more.next;
    return less.next;
}
''',
        "java": '''
class Solution {
    public ListNode partition(ListNode head, int x) {
        ListNode less = new ListNode(0), more = new ListNode(0);
        ListNode lessTail = less, moreTail = more;
        for (; head != null; head = head.next) {
            if (head.val < x) { lessTail.next = head; lessTail = head; }
            else { moreTail.next = head; moreTail = head; }
        }
        moreTail.next = null;
        lessTail.next = more.next;
        return less.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* partition(ListNode* head, int x) {
        ListNode less(0), more(0);
        ListNode *lessTail = &less, *moreTail = &more;
        for (; head; head = head->next) {
            if (head->val < x) { lessTail->next = head; lessTail = head; }
            else { moreTail->next = head; moreTail = head; }
        }
        moreTail->next = nullptr;
        lessTail->next = more.next;
        return less.next;
    }
};
''',
        "c": '''
struct ListNode* partition(struct ListNode* head, int x) {
    struct ListNode less = {0, NULL}, more = {0, NULL};
    struct ListNode *lessTail = &less, *moreTail = &more;
    for (; head; head = head->next) {
        if (head->val < x) { lessTail->next = head; lessTail = head; }
        else { moreTail->next = head; moreTail = head; }
    }
    moreTail->next = NULL;
    lessTail->next = more.next;
    return less.next;
}
''',
        "go": '''
func partition(head *ListNode, x int) *ListNode {
    less, more := &ListNode{}, &ListNode{}
    lessTail, moreTail := less, more
    for ; head != nil; head = head.Next {
        if head.Val < x {
            lessTail.Next = head
            lessTail = head
        } else {
            moreTail.Next = head
            moreTail = head
        }
    }
    moreTail.Next = nil
    lessTail.Next = more.Next
    return less.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode partition(ListNode head, int x) {
        ListNode less = new ListNode(0), more = new ListNode(0);
        ListNode lessTail = less, moreTail = more;
        for (; head != null; head = head.next) {
            if (head.val < x) { lessTail.next = head; lessTail = head; }
            else { moreTail.next = head; moreTail = head; }
        }
        moreTail.next = null;
        lessTail.next = more.next;
        return less.next;
    }
}
''',
    },
)


def _gen_sorted_dups2(rng):
    n = rng.randint(0, 300)
    spread = rng.choice([3, 20, 100])
    return (sorted(rng.randint(-spread, spread) for _ in range(n)),)


P(
    "Remove Duplicates from Sorted List II",
    difficulty="medium",
    tags=["Linked List", "Two Pointers"],
    companies=["Amazon", "Microsoft", "Bloomberg"],
    description="""You are given the head of a linked list sorted in non-decreasing order. Delete every node whose value occurs more than once in the list, keeping only values that occur exactly once. Return the head of the resulting list, which stays sorted.

The list may be empty, and it may become empty; an empty list is an empty line.

Constraints:
- The list has between 0 and 300 nodes.
- -100 <= Node.val <= 100
- The values are sorted in non-decreasing order.""",
    fn="deleteDuplicates",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([1, 3, 3, 4, 6, 6, 6, 9],), ([2, 2, 2, 5],), ([4, 4],)],
    example_notes=["3 and 6 appear more than once, so all of their nodes go.", "", "Every node is removed, so the result is empty."],
    cases=[([],), ([7],), ([1, 2, 3],), ([1, 1, 2, 3, 3],), ([-100, -100, 0, 100, 100],),
           ([5] * 300,), ([1, 2, 2],)],
    gen=_gen_sorted_dups2,
    hints=[
        "Because the head itself may be deleted, start from a dummy node placed before it.",
        "Keep prev at the last node that is definitely kept. If the run starting at prev.next has length greater than 1, link prev past the whole run.",
    ],
    approach={
        "title": "Skip Whole Runs from a Sentinel",
        "pattern": "Sentinel node plus run detection in a sorted list.",
        "intuition": "Equal values form one consecutive run. A run of length 1 is kept, anything longer is cut out entirely, and prev only moves forward over kept nodes.",
        "algorithm": "dummy.next = head; prev = dummy. While prev.next: cur = prev.next; if cur.next and cur.next.val == cur.val, advance cur to the last node of the run and set prev.next = cur.next; otherwise prev = cur. Return dummy.next.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All nodes duplicated (empty result); the head's run duplicated; a duplicated run at the tail.",
    pitfalls="Keeping one copy of a duplicated value (that is the easier version of this problem); moving prev after cutting a run.",
    solutions={
        "python": '''
def deleteDuplicates(head: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next:
        cur = prev.next
        if cur.next and cur.next.val == cur.val:
            while cur.next and cur.next.val == cur.val:
                cur = cur.next
            prev.next = cur.next  # drop the whole run
        else:
            prev = cur
    return dummy.next
''',
        "javascript": '''
function deleteDuplicates(head) {
    const dummy = new ListNode(0, head);
    let prev = dummy;
    while (prev.next) {
        let cur = prev.next;
        if (cur.next && cur.next.val === cur.val) {
            while (cur.next && cur.next.val === cur.val) cur = cur.next;
            prev.next = cur.next; // drop the whole run
        } else {
            prev = cur;
        }
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode deleteDuplicates(ListNode head) {
        ListNode dummy = new ListNode(0, head), prev = dummy;
        while (prev.next != null) {
            ListNode cur = prev.next;
            if (cur.next != null && cur.next.val == cur.val) {
                while (cur.next != null && cur.next.val == cur.val) cur = cur.next;
                prev.next = cur.next; // drop the whole run
            } else {
                prev = cur;
            }
        }
        return dummy.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        ListNode dummy(0, head);
        ListNode* prev = &dummy;
        while (prev->next) {
            ListNode* cur = prev->next;
            if (cur->next && cur->next->val == cur->val) {
                while (cur->next && cur->next->val == cur->val) cur = cur->next;
                prev->next = cur->next; // drop the whole run
            } else {
                prev = cur;
            }
        }
        return dummy.next;
    }
};
''',
        "c": '''
struct ListNode* deleteDuplicates(struct ListNode* head) {
    struct ListNode dummy = {0, head};
    struct ListNode* prev = &dummy;
    while (prev->next) {
        struct ListNode* cur = prev->next;
        if (cur->next && cur->next->val == cur->val) {
            while (cur->next && cur->next->val == cur->val) cur = cur->next;
            prev->next = cur->next; /* drop the whole run */
        } else {
            prev = cur;
        }
    }
    return dummy.next;
}
''',
        "go": '''
func deleteDuplicates(head *ListNode) *ListNode {
    dummy := &ListNode{Next: head}
    prev := dummy
    for prev.Next != nil {
        cur := prev.Next
        if cur.Next != nil && cur.Next.Val == cur.Val {
            for cur.Next != nil && cur.Next.Val == cur.Val {
                cur = cur.Next
            }
            prev.Next = cur.Next // drop the whole run
        } else {
            prev = cur
        }
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode deleteDuplicates(ListNode head) {
        ListNode dummy = new ListNode(0, head), prev = dummy;
        while (prev.next != null) {
            ListNode cur = prev.next;
            if (cur.next != null && cur.next.val == cur.val) {
                while (cur.next != null && cur.next.val == cur.val) cur = cur.next;
                prev.next = cur.next; // drop the whole run
            } else {
                prev = cur;
            }
        }
        return dummy.next;
    }
}
''',
    },
)


P(
    "Delete the Middle Node of a Linked List",
    difficulty="medium",
    tags=["Linked List", "Two Pointers"],
    companies=["Amazon", "Google"],
    description="""Given the head of a linked list with n nodes, remove its middle node and return the head of the modified list.

The middle node is the one at 0-based index floor(n / 2): for n = 1, 2, 3, 4, 5 that is index 0, 1, 1, 2, 2. If the list has a single node the result is empty, printed as an empty line.

Constraints:
- The list has between 1 and 5000 nodes.
- 1 <= Node.val <= 10^5""",
    fn="deleteMiddle",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([2, 9, 4, 7, 1],), ([6, 3, 8, 5],), ([42],)],
    example_notes=["n = 5, so the node at index 2 (value 4) is removed.", "n = 4, so the node at index 2 (value 8) is removed.", ""],
    cases=[([1, 2],), ([1, 2, 3],), ([5, 5, 5],), ([100000] * 5000,), (list(range(1, 4000)),)],
    gen=lambda rng: ([rng.randint(1, 10**5) for _ in range(rng.choice([rng.randint(1, 12), rng.randint(1, 5000)]))],),
    hints=[
        "To delete a node you need the node before it.",
        "Start a fast pointer two steps ahead of a slow pointer (or start slow at a dummy node). When fast reaches the end, slow sits just before the middle.",
    ],
    approach={
        "title": "Slow and Fast Pointers with an Offset",
        "pattern": "Two pointers at different speeds.",
        "intuition": "If slow starts one step behind where it would for finding the middle, it ends on the middle's predecessor, which is exactly what deletion needs.",
        "algorithm": "If head.next is null, return null. slow = head; fast = head.next.next. While fast and fast.next: slow = slow.next; fast = fast.next.next. slow.next = slow.next.next. Return head.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One node (empty result); two nodes (the second is removed).",
    pitfalls="Removing the lower middle for even lengths; dereferencing head.next.next when the list has one node.",
    solutions={
        "python": '''
def deleteMiddle(head: Optional[ListNode]) -> Optional[ListNode]:
    if not head.next:
        return None
    slow, fast = head, head.next.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    slow.next = slow.next.next
    return head
''',
        "javascript": '''
function deleteMiddle(head) {
    if (!head.next) return null;
    let slow = head, fast = head.next.next;
    while (fast && fast.next) {
        slow = slow.next;
        fast = fast.next.next;
    }
    slow.next = slow.next.next;
    return head;
}
''',
        "java": '''
class Solution {
    public ListNode deleteMiddle(ListNode head) {
        if (head.next == null) return null;
        ListNode slow = head, fast = head.next.next;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        slow.next = slow.next.next;
        return head;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* deleteMiddle(ListNode* head) {
        if (!head->next) return nullptr;
        ListNode *slow = head, *fast = head->next->next;
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
        }
        slow->next = slow->next->next;
        return head;
    }
};
''',
        "c": '''
struct ListNode* deleteMiddle(struct ListNode* head) {
    if (!head->next) return NULL;
    struct ListNode *slow = head, *fast = head->next->next;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    slow->next = slow->next->next;
    return head;
}
''',
        "go": '''
func deleteMiddle(head *ListNode) *ListNode {
    if head.Next == nil {
        return nil
    }
    slow, fast := head, head.Next.Next
    for fast != nil && fast.Next != nil {
        slow = slow.Next
        fast = fast.Next.Next
    }
    slow.Next = slow.Next.Next
    return head
}
''',
        "csharp": '''
public class Solution {
    public ListNode deleteMiddle(ListNode head) {
        if (head.next == null) return null;
        ListNode slow = head, fast = head.next.next;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        slow.next = slow.next.next;
        return head;
    }
}
''',
    },
)


def _gen_k_group(rng):
    n = rng.choice([rng.randint(1, 15), rng.randint(1, 5000)])
    k = rng.choice([rng.randint(1, n), rng.randint(1, min(n, 6))])
    return ([rng.randint(0, 1000) for _ in range(n)], k)


P(
    "Reverse Nodes in k-Group",
    difficulty="hard",
    tags=["Linked List", "Recursion"],
    companies=["Microsoft", "Amazon", "Facebook"],
    description="""Given the head of a linked list and a positive integer k, split the list into consecutive blocks of k nodes from the front and reverse the order of nodes inside each block. If fewer than k nodes remain at the end, leave those nodes in their original order. Return the head of the modified list.

Relink the nodes themselves; do not only swap stored values.

Constraints:
- The list has n nodes, 1 <= n <= 5000.
- 0 <= Node.val <= 1000
- 1 <= k <= n

Follow-up: can you use only O(1) extra memory?""",
    fn="reverseKGroup",
    params=[("head", "ListNode"), ("k", "int")],
    returns="ListNode",
    examples=[([1, 2, 3, 4, 5, 6, 7], 3), ([9, 8, 7, 6], 2), ([5, 10, 15], 1)],
    example_notes=["Blocks [1,2,3] and [4,5,6] are reversed; 7 is left alone.", "", "With k = 1 nothing changes."],
    cases=[([1], 1), ([1, 2], 2), ([1, 2, 3], 2), ([1, 2, 3], 3), (list(range(5000)), 5000),
           (list(range(1000)), 7), ([0, 0, 1, 1, 0], 4)],
    gen=_gen_k_group,
    hints=[
        "Count the nodes first so you know how many full blocks there are.",
        "Reverse one block at a time. Keep the node just before the block; after reversing, the block's old first node becomes its last and is the 'node before' for the next block.",
    ],
    approach={
        "title": "Iterative Block Reversal",
        "pattern": "Sentinel node plus in-place sublist reversal, repeated.",
        "intuition": "Each full block is an independent sublist reversal. Knowing the total length tells you up front how many blocks to reverse, so the tail shorter than k is never touched.",
        "algorithm": "Count n. dummy.next = head; prev = dummy. While n >= k: start = prev.next; repeat k - 1 times: moved = start.next; start.next = moved.next; moved.next = prev.next; prev.next = moved. prev = start; n -= k. Return dummy.next.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k = 1 (unchanged); k = n (whole list reversed); n a multiple of k; a short leftover block.",
    pitfalls="Reversing the final partial block; losing the link between consecutive blocks.",
    solutions={
        "python": '''
def reverseKGroup(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    n, node = 0, head
    while node:
        n += 1
        node = node.next
    dummy = ListNode(0, head)
    prev = dummy
    while n >= k:
        start = prev.next
        for _ in range(k - 1):
            moved = start.next
            start.next = moved.next
            moved.next = prev.next
            prev.next = moved
        prev = start
        n -= k
    return dummy.next
''',
        "javascript": '''
function reverseKGroup(head, k) {
    let n = 0;
    for (let node = head; node; node = node.next) n++;
    const dummy = new ListNode(0, head);
    let prev = dummy;
    for (; n >= k; n -= k) {
        const start = prev.next;
        for (let i = 1; i < k; i++) {
            const moved = start.next;
            start.next = moved.next;
            moved.next = prev.next;
            prev.next = moved;
        }
        prev = start;
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode reverseKGroup(ListNode head, int k) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        ListNode dummy = new ListNode(0, head), prev = dummy;
        for (; n >= k; n -= k) {
            ListNode start = prev.next;
            for (int i = 1; i < k; i++) {
                ListNode moved = start.next;
                start.next = moved.next;
                moved.next = prev.next;
                prev.next = moved;
            }
            prev = start;
        }
        return dummy.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* reverseKGroup(ListNode* head, int k) {
        int n = 0;
        for (ListNode* node = head; node; node = node->next) n++;
        ListNode dummy(0, head);
        ListNode* prev = &dummy;
        for (; n >= k; n -= k) {
            ListNode* start = prev->next;
            for (int i = 1; i < k; i++) {
                ListNode* moved = start->next;
                start->next = moved->next;
                moved->next = prev->next;
                prev->next = moved;
            }
            prev = start;
        }
        return dummy.next;
    }
};
''',
        "c": '''
struct ListNode* reverseKGroup(struct ListNode* head, int k) {
    int n = 0;
    for (struct ListNode* node = head; node; node = node->next) n++;
    struct ListNode dummy = {0, head};
    struct ListNode* prev = &dummy;
    for (; n >= k; n -= k) {
        struct ListNode* start = prev->next;
        for (int i = 1; i < k; i++) {
            struct ListNode* moved = start->next;
            start->next = moved->next;
            moved->next = prev->next;
            prev->next = moved;
        }
        prev = start;
    }
    return dummy.next;
}
''',
        "go": '''
func reverseKGroup(head *ListNode, k int) *ListNode {
    n := 0
    for node := head; node != nil; node = node.Next {
        n++
    }
    dummy := &ListNode{Next: head}
    prev := dummy
    for ; n >= k; n -= k {
        start := prev.Next
        for i := 1; i < k; i++ {
            moved := start.Next
            start.Next = moved.Next
            moved.Next = prev.Next
            prev.Next = moved
        }
        prev = start
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode reverseKGroup(ListNode head, int k) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        ListNode dummy = new ListNode(0, head), prev = dummy;
        for (; n >= k; n -= k) {
            ListNode start = prev.next;
            for (int i = 1; i < k; i++) {
                ListNode moved = start.next;
                start.next = moved.next;
                moved.next = prev.next;
                prev.next = moved;
            }
            prev = start;
        }
        return dummy.next;
    }
}
''',
    },
)


def _rand_digits_msf(rng):
    n = rng.randint(1, 100)
    digits = [rng.randint(0, 9) for _ in range(n)]
    if n > 1 and digits[0] == 0:
        digits[0] = rng.randint(1, 9)
    return digits


def _gen_add_two_ii(rng):
    if rng.random() < 0.15:
        return ([9] * rng.randint(1, 100), [rng.randint(1, 9)])
    return (_rand_digits_msf(rng), _rand_digits_msf(rng))


P(
    "Add Two Numbers II",
    difficulty="medium",
    tags=["Linked List", "Math", "Stack"],
    companies=["Microsoft", "Amazon", "Bloomberg"],
    description="""Two non-negative integers are stored in the linked lists l1 and l2, one decimal digit per node, with the most significant digit first.

Return their sum as a linked list in the same format: most significant digit first, one digit per node, without leading zeros (the sum 0 is a single node 0).

Neither input has leading zeros, except the number 0 itself, which is the single node 0.

Constraints:
- Each list has between 1 and 100 nodes.
- 0 <= Node.val <= 9
- The first node of a list is not 0 unless the list is exactly [0].""",
    fn="addTwoNumbers",
    params=[("l1", "ListNode"), ("l2", "ListNode")],
    returns="ListNode",
    examples=[([6, 2, 5, 8], [4, 9, 1]), ([0], [0]), ([9, 9], [1])],
    example_notes=["6258 + 491 = 6749.", "", "99 + 1 = 100; the result is one digit longer."],
    cases=[([5], [5]), ([1], [9, 9, 9, 9]), ([0], [1, 2, 3]), ([7, 2, 4, 3], [5, 6, 4]),
           ([9] * 100, [9] * 100), ([1] + [0] * 99, [9] * 99)],
    gen=_gen_add_two_ii,
    hints=[
        "Addition starts at the ones digit, which is at the end of these lists.",
        "Either push the digits onto two stacks or reverse both lists, so you can process digits from least significant to most.",
        "Build the result by inserting each new digit at the front; then it comes out most significant first with no final reversal.",
    ],
    approach={
        "title": "Reverse the Inputs, Prepend the Output",
        "pattern": "In-place reversal plus head insertion.",
        "intuition": "After reversing both inputs, the problem becomes the ordinary ones-digit-first addition. Putting each new digit at the front of the result produces the most-significant-first order directly.",
        "algorithm": "Reverse l1 and l2. result = null; carry = 0. While l1 or l2 or carry: s = carry + digits; advance; node = new node(s % 10) with node.next = result; result = node; carry = s / 10. Return result.",
        "complexity": "Time O(m + n), space O(1) besides the output.",
        "time": "O(m + n)",
        "space": "O(1)",
    },
    edge_cases="Different lengths; a carry that adds a new leading digit; both numbers 0.",
    pitfalls="Aligning the lists by their first nodes (the most significant digits) instead of their last; leaving a leading zero in the result.",
    solutions={
        "python": '''
def addTwoNumbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    def reverse(node):
        prev = None
        while node:
            node.next, prev, node = prev, node, node.next
        return prev

    l1, l2 = reverse(l1), reverse(l2)
    result, carry = None, 0
    while l1 or l2 or carry:
        s = carry
        if l1:
            s += l1.val
            l1 = l1.next
        if l2:
            s += l2.val
            l2 = l2.next
        carry, digit = divmod(s, 10)
        result = ListNode(digit, result)  # prepend
    return result
''',
        "javascript": '''
function addTwoNumbers(l1, l2) {
    const reverse = (node) => {
        let prev = null;
        while (node) {
            const nxt = node.next;
            node.next = prev;
            prev = node;
            node = nxt;
        }
        return prev;
    };
    l1 = reverse(l1);
    l2 = reverse(l2);
    let result = null, carry = 0;
    while (l1 || l2 || carry) {
        let s = carry;
        if (l1) { s += l1.val; l1 = l1.next; }
        if (l2) { s += l2.val; l2 = l2.next; }
        carry = Math.floor(s / 10);
        result = new ListNode(s % 10, result); // prepend
    }
    return result;
}
''',
        "java": '''
class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        l1 = reverse(l1);
        l2 = reverse(l2);
        ListNode result = null;
        int carry = 0;
        while (l1 != null || l2 != null || carry != 0) {
            int s = carry;
            if (l1 != null) { s += l1.val; l1 = l1.next; }
            if (l2 != null) { s += l2.val; l2 = l2.next; }
            carry = s / 10;
            result = new ListNode(s % 10, result); // prepend
        }
        return result;
    }

    private ListNode reverse(ListNode node) {
        ListNode prev = null;
        while (node != null) {
            ListNode nxt = node.next;
            node.next = prev;
            prev = node;
            node = nxt;
        }
        return prev;
    }
}
''',
        "cpp": '''
class Solution {
    ListNode* reverse(ListNode* node) {
        ListNode* prev = nullptr;
        while (node) {
            ListNode* nxt = node->next;
            node->next = prev;
            prev = node;
            node = nxt;
        }
        return prev;
    }

public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        l1 = reverse(l1);
        l2 = reverse(l2);
        ListNode* result = nullptr;
        int carry = 0;
        while (l1 || l2 || carry) {
            int s = carry;
            if (l1) { s += l1->val; l1 = l1->next; }
            if (l2) { s += l2->val; l2 = l2->next; }
            carry = s / 10;
            result = new ListNode(s % 10, result); // prepend
        }
        return result;
    }
};
''',
        "c": '''
static struct ListNode* reverse(struct ListNode* node) {
    struct ListNode* prev = NULL;
    while (node) {
        struct ListNode* nxt = node->next;
        node->next = prev;
        prev = node;
        node = nxt;
    }
    return prev;
}

struct ListNode* addTwoNumbers(struct ListNode* l1, struct ListNode* l2) {
    l1 = reverse(l1);
    l2 = reverse(l2);
    struct ListNode* result = NULL;
    int carry = 0;
    while (l1 || l2 || carry) {
        int s = carry;
        if (l1) { s += l1->val; l1 = l1->next; }
        if (l2) { s += l2->val; l2 = l2->next; }
        carry = s / 10;
        struct ListNode* node = malloc(sizeof(struct ListNode));
        node->val = s % 10;
        node->next = result; /* prepend */
        result = node;
    }
    return result;
}
''',
        "go": '''
func addTwoNumbers(l1 *ListNode, l2 *ListNode) *ListNode {
    reverse := func(node *ListNode) *ListNode {
        var prev *ListNode
        for node != nil {
            nxt := node.Next
            node.Next = prev
            prev = node
            node = nxt
        }
        return prev
    }
    l1, l2 = reverse(l1), reverse(l2)
    var result *ListNode
    carry := 0
    for l1 != nil || l2 != nil || carry != 0 {
        s := carry
        if l1 != nil {
            s += l1.Val
            l1 = l1.Next
        }
        if l2 != nil {
            s += l2.Val
            l2 = l2.Next
        }
        carry = s / 10
        result = &ListNode{Val: s % 10, Next: result} // prepend
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        l1 = Reverse(l1);
        l2 = Reverse(l2);
        ListNode result = null;
        int carry = 0;
        while (l1 != null || l2 != null || carry != 0) {
            int s = carry;
            if (l1 != null) { s += l1.val; l1 = l1.next; }
            if (l2 != null) { s += l2.val; l2 = l2.next; }
            carry = s / 10;
            result = new ListNode(s % 10, result); // prepend
        }
        return result;
    }

    private ListNode Reverse(ListNode node) {
        ListNode prev = null;
        while (node != null) {
            ListNode nxt = node.next;
            node.next = prev;
            prev = node;
            node = nxt;
        }
        return prev;
    }
}
''',
    },
)


def _gen_twin(rng):
    n = 2 * rng.choice([rng.randint(1, 10), rng.randint(1, 2500)])
    hi = rng.choice([10, 10**5])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Maximum Twin Sum of a Linked List",
    difficulty="medium",
    tags=["Linked List", "Two Pointers", "Stack"],
    companies=["Amazon", "Microsoft"],
    description="""You are given the head of a linked list with an even number of nodes n. Using 0-based positions, the node at position i and the node at position n - 1 - i are twins (for 0 <= i < n / 2), and their twin sum is the sum of their values.

Return the largest twin sum in the list.

Constraints:
- n is even and 2 <= n <= 5000.
- 1 <= Node.val <= 10^5""",
    fn="pairSum",
    params=[("head", "ListNode")],
    returns="int",
    examples=[([3, 8, 1, 6],), ([2, 2],), ([7, 1, 1, 9, 2, 5],)],
    example_notes=["Twin sums are 3 + 6 = 9 and 8 + 1 = 9, so the answer is 9.", "", "Twin sums are 12, 3 and 10."],
    cases=[([1, 1],), ([100000, 100000],), ([1, 100000, 1, 1],), (list(range(1, 5001)),),
           ([5, 4, 3, 2, 1, 9],)],
    gen=_gen_twin,
    hints=[
        "Twins pair the first half with the second half read backwards.",
        "Find the middle with slow and fast pointers, reverse the second half, then walk both halves together.",
    ],
    approach={
        "title": "Reverse the Second Half",
        "pattern": "Slow/fast pointers plus in-place reversal.",
        "intuition": "After reversing the second half, the twin of the i-th node of the first half is the i-th node of the reversed half, so one simultaneous walk visits every twin pair.",
        "algorithm": "slow = fast = head; while fast and fast.next: slow = slow.next, fast = fast.next.next. Reverse the list starting at slow into prev. Walk a = head and b = prev together while b exists, tracking the maximum of a.val + b.val.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Two nodes (one pair); all values equal; the maximum at the outermost or innermost pair.",
    pitfalls="Pairing neighbouring nodes instead of mirrored ones.",
    solutions={
        "python": '''
def pairSum(head: Optional[ListNode]) -> int:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    prev = None
    while slow:
        slow.next, prev, slow = prev, slow, slow.next
    best, a, b = 0, head, prev
    while b:
        best = max(best, a.val + b.val)
        a, b = a.next, b.next
    return best
''',
        "javascript": '''
function pairSum(head) {
    let slow = head, fast = head;
    while (fast && fast.next) {
        slow = slow.next;
        fast = fast.next.next;
    }
    let prev = null;
    while (slow) {
        const nxt = slow.next;
        slow.next = prev;
        prev = slow;
        slow = nxt;
    }
    let best = 0;
    for (let a = head, b = prev; b; a = a.next, b = b.next) best = Math.max(best, a.val + b.val);
    return best;
}
''',
        "java": '''
class Solution {
    public int pairSum(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        ListNode prev = null;
        while (slow != null) {
            ListNode nxt = slow.next;
            slow.next = prev;
            prev = slow;
            slow = nxt;
        }
        int best = 0;
        for (ListNode a = head, b = prev; b != null; a = a.next, b = b.next) best = Math.max(best, a.val + b.val);
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int pairSum(ListNode* head) {
        ListNode *slow = head, *fast = head;
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
        }
        ListNode* prev = nullptr;
        while (slow) {
            ListNode* nxt = slow->next;
            slow->next = prev;
            prev = slow;
            slow = nxt;
        }
        int best = 0;
        for (ListNode *a = head, *b = prev; b; a = a->next, b = b->next) best = max(best, a->val + b->val);
        return best;
    }
};
''',
        "c": '''
int pairSum(struct ListNode* head) {
    struct ListNode *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    struct ListNode* prev = NULL;
    while (slow) {
        struct ListNode* nxt = slow->next;
        slow->next = prev;
        prev = slow;
        slow = nxt;
    }
    int best = 0;
    for (struct ListNode *a = head, *b = prev; b; a = a->next, b = b->next)
        if (a->val + b->val > best) best = a->val + b->val;
    return best;
}
''',
        "go": '''
func pairSum(head *ListNode) int {
    slow, fast := head, head
    for fast != nil && fast.Next != nil {
        slow = slow.Next
        fast = fast.Next.Next
    }
    var prev *ListNode
    for slow != nil {
        nxt := slow.Next
        slow.Next = prev
        prev = slow
        slow = nxt
    }
    best := 0
    for a, b := head, prev; b != nil; a, b = a.Next, b.Next {
        if a.Val+b.Val > best {
            best = a.Val + b.Val
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int pairSum(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        ListNode prev = null;
        while (slow != null) {
            ListNode nxt = slow.next;
            slow.next = prev;
            prev = slow;
            slow = nxt;
        }
        int best = 0;
        for (ListNode a = head, b = prev; b != null; a = a.next, b = b.next) best = Math.Max(best, a.val + b.val);
        return best;
    }
}
''',
    },
)


def _gen_binary(rng):
    n = rng.randint(1, 30)
    bits = [rng.randint(0, 1) for _ in range(n)]
    if n > 1:
        bits[0] = 1
    return (bits,)


P(
    "Convert Binary Number in a Linked List to Integer",
    difficulty="easy",
    tags=["Linked List", "Math", "Bit Manipulation"],
    companies=["Amazon", "Apple"],
    description="""Each node of a linked list holds a single bit, 0 or 1. Read from head to tail, the bits form the binary representation of a non-negative integer, most significant bit first. Return that integer in decimal.

Constraints:
- The list has between 1 and 30 nodes.
- Node.val is 0 or 1.
- The first node is 1 unless the list is exactly [0].""",
    fn="getDecimalValue",
    params=[("head", "ListNode")],
    returns="int",
    examples=[([1, 1, 0, 1],), ([0],), ([1, 0, 0, 0, 0],)],
    example_notes=["Binary 1101 is 8 + 4 + 1 = 13.", "", "Binary 10000 is 16."],
    cases=[([1],), ([1, 0],), ([1] * 30,), ([1] + [0] * 29,), ([1, 0, 1, 0, 1, 0, 1],)],
    gen=_gen_binary,
    hints=[
        "Reading one more bit shifts everything read so far one place to the left.",
        "Keep a running value: value = value * 2 + bit for each node.",
    ],
    approach={
        "title": "Horner's Rule Over the List",
        "pattern": "Single pass accumulation.",
        "intuition": "Appending bit b to a binary number v gives 2v + b, so the value can be built while walking the list without knowing its length.",
        "algorithm": "value = 0. For each node: value = (value << 1) | node.val. Return value.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="The single node 0; thirty 1 bits (2^30 - 1).",
    pitfalls="Treating the head as the least significant bit.",
    solutions={
        "python": '''
def getDecimalValue(head: Optional[ListNode]) -> int:
    value = 0
    while head:
        value = (value << 1) | head.val
        head = head.next
    return value
''',
        "javascript": '''
function getDecimalValue(head) {
    let value = 0;
    for (; head; head = head.next) value = (value << 1) | head.val;
    return value;
}
''',
        "java": '''
class Solution {
    public int getDecimalValue(ListNode head) {
        int value = 0;
        for (; head != null; head = head.next) value = (value << 1) | head.val;
        return value;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int getDecimalValue(ListNode* head) {
        int value = 0;
        for (; head; head = head->next) value = (value << 1) | head->val;
        return value;
    }
};
''',
        "c": '''
int getDecimalValue(struct ListNode* head) {
    int value = 0;
    for (; head; head = head->next) value = (value << 1) | head->val;
    return value;
}
''',
        "go": '''
func getDecimalValue(head *ListNode) int {
    value := 0
    for ; head != nil; head = head.Next {
        value = value<<1 | head.Val
    }
    return value
}
''',
        "csharp": '''
public class Solution {
    public int getDecimalValue(ListNode head) {
        int value = 0;
        for (; head != null; head = head.next) value = (value << 1) | head.val;
        return value;
    }
}
''',
    },
)
