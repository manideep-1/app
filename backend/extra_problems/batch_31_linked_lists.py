"""Batch 31: more linked list problems."""
from extra_problems import P


def _gen_insertion_sort(rng):
    r = rng.random()
    if r < 0.1:
        n = rng.randint(500, 1000)
    else:
        n = rng.randint(1, 60)
    lo, hi = rng.choice([(-5000, 5000), (-10, 10), (0, 3)])
    vals = [rng.randint(lo, hi) for _ in range(n)]
    if rng.random() < 0.15:
        vals.sort(reverse=rng.random() < 0.5)
    return (vals,)


P(
    "Insertion Sort List",
    difficulty="medium",
    tags=["Linked List", "Sorting"],
    companies=["Microsoft", "Amazon"],
    description="""You are given the head of a singly linked list of integers. Rearrange the nodes so the values appear in non-decreasing order, using insertion sort, and return the head of the sorted list.

Insertion sort builds a sorted list one node at a time: it detaches the next unsorted node and links it into the correct spot of the already-sorted part, until no unsorted nodes remain.

Constraints:
- The list has between 1 and 1000 nodes.
- -5000 <= Node.val <= 5000""",
    fn="insertionSortList",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([7, 2, 9, 4],), ([-3, 8, 0, 8, -6],)],
    example_notes=["Each node is moved into place in front of the first larger value of the sorted part."],
    cases=[([1],), ([5, 5, 5],), ([2, 1],), ([1, 2, 3, 4, 5],), ([9, 7, 5, 3, 1],), ([-5000, 5000, 0],),
           (list(range(1000, 0, -1)),)],
    gen=_gen_insertion_sort,
    hints=[
        "Use a dummy node in front of the sorted part so inserting at the very front needs no special case.",
        "For each node taken from the input, walk the sorted part from the dummy until the next value is larger, then splice the node in there.",
        "Remember the following input node before you relink the current one.",
    ],
    approach={
        "title": "Splice Into a Sorted Dummy List",
        "pattern": "Insertion sort on a linked list with a dummy head.",
        "intuition": "Linked lists make insertion cheap once the position is known: two pointer updates. Only finding the position costs a scan of the sorted part.",
        "algorithm": "dummy = new node. cur = head. While cur: nxt = cur.next; prev = dummy; while prev.next and prev.next.val <= cur.val: prev = prev.next; cur.next = prev.next; prev.next = cur; cur = nxt. Return dummy.next.",
        "complexity": "Time O(n^2) in the worst case, space O(1).",
        "time": "O(n^2)",
        "space": "O(1)",
    },
    edge_cases="A single node; all values equal; already sorted or reverse-sorted input.",
    pitfalls="Losing the rest of the input list by overwriting cur.next before saving it.",
    solutions={
        "python": '''
def insertionSortList(head: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode(0)
    cur = head
    while cur:
        nxt = cur.next
        prev = dummy
        while prev.next and prev.next.val <= cur.val:
            prev = prev.next
        cur.next = prev.next
        prev.next = cur
        cur = nxt
    return dummy.next
''',
        "javascript": '''
function insertionSortList(head) {
    const dummy = new ListNode(0);
    let cur = head;
    while (cur) {
        const nxt = cur.next;
        let prev = dummy;
        while (prev.next && prev.next.val <= cur.val) prev = prev.next;
        cur.next = prev.next;
        prev.next = cur;
        cur = nxt;
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode insertionSortList(ListNode head) {
        ListNode dummy = new ListNode(0);
        ListNode cur = head;
        while (cur != null) {
            ListNode nxt = cur.next;
            ListNode prev = dummy;
            while (prev.next != null && prev.next.val <= cur.val) prev = prev.next;
            cur.next = prev.next;
            prev.next = cur;
            cur = nxt;
        }
        return dummy.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* insertionSortList(ListNode* head) {
        ListNode dummy(0);
        ListNode* cur = head;
        while (cur) {
            ListNode* nxt = cur->next;
            ListNode* prev = &dummy;
            while (prev->next && prev->next->val <= cur->val) prev = prev->next;
            cur->next = prev->next;
            prev->next = cur;
            cur = nxt;
        }
        return dummy.next;
    }
};
''',
        "c": '''
struct ListNode* insertionSortList(struct ListNode* head) {
    struct ListNode dummy = {0, NULL};
    struct ListNode* cur = head;
    while (cur) {
        struct ListNode* nxt = cur->next;
        struct ListNode* prev = &dummy;
        while (prev->next && prev->next->val <= cur->val) prev = prev->next;
        cur->next = prev->next;
        prev->next = cur;
        cur = nxt;
    }
    return dummy.next;
}
''',
        "go": '''
func insertionSortList(head *ListNode) *ListNode {
    dummy := &ListNode{}
    cur := head
    for cur != nil {
        nxt := cur.Next
        prev := dummy
        for prev.Next != nil && prev.Next.Val <= cur.Val {
            prev = prev.Next
        }
        cur.Next = prev.Next
        prev.Next = cur
        cur = nxt
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode insertionSortList(ListNode head) {
        var dummy = new ListNode(0);
        ListNode cur = head;
        while (cur != null) {
            ListNode nxt = cur.next;
            ListNode prev = dummy;
            while (prev.next != null && prev.next.val <= cur.val) prev = prev.next;
            cur.next = prev.next;
            prev.next = cur;
            cur = nxt;
        }
        return dummy.next;
    }
}
''',
    },
)


def _gen_merge_between(rng):
    n = rng.randint(3, 1000 if rng.random() < 0.1 else 40)
    a = rng.randint(1, n - 2)
    b = rng.randint(a, n - 2)
    m = rng.randint(1, 1000 if rng.random() < 0.1 else 30)
    list1 = [rng.randint(0, 10**6) for _ in range(n)]
    list2 = [rng.randint(0, 10**6) for _ in range(m)]
    return (list1, a, b, list2)


P(
    "Merge In Between Linked Lists",
    difficulty="medium",
    tags=["Linked List"],
    companies=["Amazon"],
    description="""You are given two singly linked lists, list1 and list2, and two indices a and b (0-based positions in list1).

Cut the nodes at positions a through b (inclusive) out of list1 and splice the whole of list2 into the gap, so the node before position a is followed by the first node of list2 and the last node of list2 is followed by the node after position b. Return the head of the resulting list.

Constraints:
- 3 <= list1.length <= 1000
- 1 <= a <= b <= list1.length - 2
- 1 <= list2.length <= 1000
- 0 <= Node.val <= 10^6""",
    fn="mergeInBetween",
    params=[("list1", "ListNode"), ("a", "int"), ("b", "int"), ("list2", "ListNode")],
    returns="ListNode",
    examples=[([4, 8, 15, 16, 23], 1, 2, [100, 200]), ([1, 2, 3], 1, 1, [7])],
    example_notes=["Positions 1 and 2 (values 8 and 15) are replaced by 100 -> 200."],
    cases=[([5, 6, 7], 1, 1, [9, 9, 9, 9]), ([1, 2, 3, 4, 5, 6], 1, 4, [0]), ([0, 0, 0, 0], 2, 2, [10**6]),
           ([3, 1, 4, 1, 5, 9, 2, 6], 3, 3, [8, 8]), (list(range(1000)), 1, 998, list(range(1000)))],
    gen=_gen_merge_between,
    hints=[
        "You need two anchors in list1: the node just before position a and the node just after position b.",
        "Find the tail of list2 so you can attach the remainder of list1 to it.",
    ],
    approach={
        "title": "Find the Two Anchors and Relink",
        "pattern": "Pointer walking and splicing.",
        "intuition": "Only two links change in list1 and one link at the end of list2; everything else stays where it is.",
        "algorithm": "Walk a - 1 steps from list1 to get before. Walk b - a + 2 more steps from before to get after. Set before.next = list2, walk to the tail of list2, set tail.next = after. Return list1.",
        "complexity": "Time O(n + m), space O(1).",
        "time": "O(n + m)",
        "space": "O(1)",
    },
    edge_cases="a == b (a single node removed); the cut reaches the second-to-last node; list2 has one node.",
    pitfalls="Off-by-one errors when counting steps: the anchor before the cut is at position a - 1 and the one after it at b + 1.",
    solutions={
        "python": '''
def mergeInBetween(list1: Optional[ListNode], a: int, b: int, list2: Optional[ListNode]) -> Optional[ListNode]:
    before = list1
    for _ in range(a - 1):
        before = before.next
    after = before
    for _ in range(b - a + 2):
        after = after.next
    before.next = list2
    tail = list2
    while tail.next:
        tail = tail.next
    tail.next = after
    return list1
''',
        "javascript": '''
function mergeInBetween(list1, a, b, list2) {
    let before = list1;
    for (let i = 0; i < a - 1; i++) before = before.next;
    let after = before;
    for (let i = 0; i < b - a + 2; i++) after = after.next;
    before.next = list2;
    let tail = list2;
    while (tail.next) tail = tail.next;
    tail.next = after;
    return list1;
}
''',
        "java": '''
class Solution {
    public ListNode mergeInBetween(ListNode list1, int a, int b, ListNode list2) {
        ListNode before = list1;
        for (int i = 0; i < a - 1; i++) before = before.next;
        ListNode after = before;
        for (int i = 0; i < b - a + 2; i++) after = after.next;
        before.next = list2;
        ListNode tail = list2;
        while (tail.next != null) tail = tail.next;
        tail.next = after;
        return list1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* mergeInBetween(ListNode* list1, int a, int b, ListNode* list2) {
        ListNode* before = list1;
        for (int i = 0; i < a - 1; i++) before = before->next;
        ListNode* after = before;
        for (int i = 0; i < b - a + 2; i++) after = after->next;
        before->next = list2;
        ListNode* tail = list2;
        while (tail->next) tail = tail->next;
        tail->next = after;
        return list1;
    }
};
''',
        "c": '''
struct ListNode* mergeInBetween(struct ListNode* list1, int a, int b, struct ListNode* list2) {
    struct ListNode* before = list1;
    for (int i = 0; i < a - 1; i++) before = before->next;
    struct ListNode* after = before;
    for (int i = 0; i < b - a + 2; i++) after = after->next;
    before->next = list2;
    struct ListNode* tail = list2;
    while (tail->next) tail = tail->next;
    tail->next = after;
    return list1;
}
''',
        "go": '''
func mergeInBetween(list1 *ListNode, a int, b int, list2 *ListNode) *ListNode {
    before := list1
    for i := 0; i < a-1; i++ {
        before = before.Next
    }
    after := before
    for i := 0; i < b-a+2; i++ {
        after = after.Next
    }
    before.Next = list2
    tail := list2
    for tail.Next != nil {
        tail = tail.Next
    }
    tail.Next = after
    return list1
}
''',
        "csharp": '''
public class Solution {
    public ListNode mergeInBetween(ListNode list1, int a, int b, ListNode list2) {
        ListNode before = list1;
        for (int i = 0; i < a - 1; i++) before = before.next;
        ListNode after = before;
        for (int i = 0; i < b - a + 2; i++) after = after.next;
        before.next = list2;
        ListNode tail = list2;
        while (tail.next != null) tail = tail.next;
        tail.next = after;
        return list1;
    }
}
''',
    },
)


def _gen_zero_sum(rng):
    n = rng.randint(1, 1000 if rng.random() < 0.1 else 40)
    if rng.random() < 0.2:
        vals = [rng.randint(-1000, 1000) for _ in range(n)]
    else:
        k = rng.randint(1, 4)
        vals = [rng.randint(-k, k) for _ in range(n)]
    return (vals,)


P(
    "Remove Zero Sum Consecutive Nodes from Linked List",
    difficulty="medium",
    tags=["Linked List", "Hash Table", "Prefix Sum"],
    companies=["Amazon", "Microsoft"],
    description="""You are given the head of a singly linked list of integers. Delete runs of consecutive nodes whose values add up to 0 until no such run is left, and return the head of what remains (it may be empty).

Several deletion orders are possible, so use exactly this rule. Let P0 = 0 and let Pi be the sum of the first i node values (nodes numbered 1..n). Start at position i = 0 and repeat:
- find the largest j >= i with Pj = Pi; nodes i+1 .. j (if any) are deleted, because their sum is Pj - Pi = 0;
- if j = n, stop; otherwise node j+1 is kept and you continue from position i = j+1.

The kept nodes, in their original order, form the answer. An empty answer is printed as an empty line.

Constraints:
- The list has between 1 and 1000 nodes.
- -1000 <= Node.val <= 1000""",
    fn="removeZeroSumSublists",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([2, 5, -5, 4, -2, 6],), ([3, -3, 0],), ([1, 2, -2, 7],)],
    example_notes=[
        "Prefix sums are 0, 2, 7, 2, 6, 4, 10. From position 0 nothing repeats, keep 2; from position 1 (sum 2) jump to position 3, deleting 5 and -5; keep 4, -2 and 6.",
    ],
    cases=[([0],), ([5],), ([1, -1],), ([0, 0, 0, 7],), ([1, 2, 3, -6],), ([4, -4, 4, -4, 4],),
           ([1, 3, 2, -3, -2, 5, 5, -5, 1],), ([1000, -1000, 1000],)],
    gen=_gen_zero_sum,
    hints=[
        "A run of nodes sums to zero exactly when the prefix sums before and after it are equal.",
        "Record, for every prefix sum, the last node at which it appears.",
        "Walk the list again from a dummy node and link each kept node straight to the node after the last occurrence of its prefix sum.",
    ],
    approach={
        "title": "Prefix Sums with Last Occurrence",
        "pattern": "Prefix sum + hash map, two passes.",
        "intuition": "If prefix sum s appears at positions i < j, everything between them sums to zero. Jumping from the first occurrence straight to the last one removes the longest such run in one step.",
        "algorithm": "Put a dummy node with value 0 before head. Pass 1: running sum s; last[s] = node (later nodes overwrite). Pass 2: running sum s again; node.next = last[s].next; move to node.next. Return dummy.next.",
        "complexity": "Time O(n), space O(n) for the map.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="The whole list sums to zero (empty result); single zero nodes; a zero-sum run starting at the head.",
    pitfalls="Forgetting the dummy node, so runs that start at the head (prefix sum 0) are never removed.",
    solutions={
        "python": '''
def removeZeroSumSublists(head: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    last = {}
    s, node = 0, dummy
    while node:
        s += node.val
        last[s] = node
        node = node.next
    s, node = 0, dummy
    while node:
        s += node.val
        node.next = last[s].next
        node = node.next
    return dummy.next
''',
        "javascript": '''
function removeZeroSumSublists(head) {
    const dummy = new ListNode(0, head);
    const last = new Map();
    let s = 0;
    for (let node = dummy; node; node = node.next) {
        s += node.val;
        last.set(s, node);
    }
    s = 0;
    for (let node = dummy; node; node = node.next) {
        s += node.val;
        node.next = last.get(s).next;
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode removeZeroSumSublists(ListNode head) {
        ListNode dummy = new ListNode(0, head);
        Map<Integer, ListNode> last = new HashMap<>();
        int s = 0;
        for (ListNode node = dummy; node != null; node = node.next) {
            s += node.val;
            last.put(s, node);
        }
        s = 0;
        for (ListNode node = dummy; node != null; node = node.next) {
            s += node.val;
            node.next = last.get(s).next;
        }
        return dummy.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* removeZeroSumSublists(ListNode* head) {
        ListNode dummy(0, head);
        unordered_map<int, ListNode*> last;
        int s = 0;
        for (ListNode* node = &dummy; node; node = node->next) {
            s += node->val;
            last[s] = node;
        }
        s = 0;
        for (ListNode* node = &dummy; node; node = node->next) {
            s += node->val;
            node->next = last[s]->next;
        }
        return dummy.next;
    }
};
''',
        "c": '''
#define ZS_CAP 4096

static int zsKeys[ZS_CAP];
static struct ListNode* zsVals[ZS_CAP];
static bool zsUsed[ZS_CAP];

/* Open-addressing slot for a prefix sum (at most 1001 distinct sums). */
static int zsSlot(int key) {
    unsigned h = ((unsigned) key * 2654435761u) & (ZS_CAP - 1);
    while (zsUsed[h] && zsKeys[h] != key) h = (h + 1) & (ZS_CAP - 1);
    return (int) h;
}

struct ListNode* removeZeroSumSublists(struct ListNode* head) {
    memset(zsUsed, 0, sizeof(zsUsed));
    struct ListNode dummy = {0, head};
    int s = 0;
    for (struct ListNode* node = &dummy; node; node = node->next) {
        s += node->val;
        int h = zsSlot(s);
        zsUsed[h] = true;
        zsKeys[h] = s;
        zsVals[h] = node;
    }
    s = 0;
    for (struct ListNode* node = &dummy; node; node = node->next) {
        s += node->val;
        node->next = zsVals[zsSlot(s)]->next;
    }
    return dummy.next;
}
''',
        "go": '''
func removeZeroSumSublists(head *ListNode) *ListNode {
    dummy := &ListNode{Val: 0, Next: head}
    last := map[int]*ListNode{}
    s := 0
    for node := dummy; node != nil; node = node.Next {
        s += node.Val
        last[s] = node
    }
    s = 0
    for node := dummy; node != nil; node = node.Next {
        s += node.Val
        node.Next = last[s].Next
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode removeZeroSumSublists(ListNode head) {
        var dummy = new ListNode(0, head);
        var last = new Dictionary<int, ListNode>();
        int s = 0;
        for (ListNode node = dummy; node != null; node = node.next) {
            s += node.val;
            last[s] = node;
        }
        s = 0;
        for (ListNode node = dummy; node != null; node = node.next) {
            s += node.val;
            node.next = last[s].next;
        }
        return dummy.next;
    }
}
''',
    },
)


def _gen_swap_nodes(rng):
    n = rng.randint(1, 1000 if rng.random() < 0.1 else 50)
    vals = [rng.randint(0, 100) for _ in range(n)]
    return (vals, rng.randint(1, n))


P(
    "Swapping Nodes in a Linked List",
    difficulty="medium",
    tags=["Linked List", "Two Pointers"],
    companies=["Amazon", "Facebook"],
    description="""You are given the head of a singly linked list and an integer k. Exchange the value of the k-th node counted from the start (1-based) with the value of the k-th node counted from the end, and return the head of the list.

If both counts land on the same node, the list is unchanged.

Constraints:
- The list has n nodes, 1 <= n <= 1000.
- 1 <= k <= n
- 0 <= Node.val <= 100""",
    fn="swapNodes",
    params=[("head", "ListNode"), ("k", "int")],
    returns="ListNode",
    examples=[([10, 20, 30, 40, 50, 60], 2), ([8, 1, 6], 2)],
    example_notes=["The 2nd node from the start holds 20 and the 2nd from the end holds 50; they trade values."],
    cases=[([7], 1), ([1, 2], 1), ([1, 2], 2), ([3, 3, 3, 3], 3), ([5, 4, 3, 2, 1], 5), ([0, 100, 0, 100], 1)],
    gen=_gen_swap_nodes,
    hints=[
        "Reaching the k-th node from the start is a simple walk of k - 1 steps.",
        "Start a second pointer at head when the first is at the k-th node; move both until the first reaches the last node. Where is the second one?",
    ],
    approach={
        "title": "Gap of k Between Two Pointers",
        "pattern": "Two pointers with a fixed gap.",
        "intuition": "Once a leading pointer sits on the k-th node, a trailing pointer that starts at head stays k - 1 nodes behind it; when the leader reaches the tail, the trailer is k-th from the end.",
        "algorithm": "first = head moved k - 1 steps. lead = first, second = head; while lead.next: advance both. Swap first.val and second.val. Return head.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single node; k = 1 or k = n (head and tail trade values); both positions are the middle node.",
    pitfalls="Counting the k-th node from the end as n - k instead of n - k + 1 (1-based).",
    solutions={
        "python": '''
def swapNodes(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    first = head
    for _ in range(k - 1):
        first = first.next
    lead, second = first, head
    while lead.next:
        lead = lead.next
        second = second.next
    first.val, second.val = second.val, first.val
    return head
''',
        "javascript": '''
function swapNodes(head, k) {
    let first = head;
    for (let i = 0; i < k - 1; i++) first = first.next;
    let lead = first, second = head;
    while (lead.next) {
        lead = lead.next;
        second = second.next;
    }
    [first.val, second.val] = [second.val, first.val];
    return head;
}
''',
        "java": '''
class Solution {
    public ListNode swapNodes(ListNode head, int k) {
        ListNode first = head;
        for (int i = 0; i < k - 1; i++) first = first.next;
        ListNode lead = first, second = head;
        while (lead.next != null) {
            lead = lead.next;
            second = second.next;
        }
        int t = first.val;
        first.val = second.val;
        second.val = t;
        return head;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* swapNodes(ListNode* head, int k) {
        ListNode* first = head;
        for (int i = 0; i < k - 1; i++) first = first->next;
        ListNode *lead = first, *second = head;
        while (lead->next) {
            lead = lead->next;
            second = second->next;
        }
        swap(first->val, second->val);
        return head;
    }
};
''',
        "c": '''
struct ListNode* swapNodes(struct ListNode* head, int k) {
    struct ListNode* first = head;
    for (int i = 0; i < k - 1; i++) first = first->next;
    struct ListNode *lead = first, *second = head;
    while (lead->next) {
        lead = lead->next;
        second = second->next;
    }
    int t = first->val;
    first->val = second->val;
    second->val = t;
    return head;
}
''',
        "go": '''
func swapNodes(head *ListNode, k int) *ListNode {
    first := head
    for i := 0; i < k-1; i++ {
        first = first.Next
    }
    lead, second := first, head
    for lead.Next != nil {
        lead = lead.Next
        second = second.Next
    }
    first.Val, second.Val = second.Val, first.Val
    return head
}
''',
        "csharp": '''
public class Solution {
    public ListNode swapNodes(ListNode head, int k) {
        ListNode first = head;
        for (int i = 0; i < k - 1; i++) first = first.next;
        ListNode lead = first, second = head;
        while (lead.next != null) {
            lead = lead.next;
            second = second.next;
        }
        (first.val, second.val) = (second.val, first.val);
        return head;
    }
}
''',
    },
)


def _gen_split_parts(rng):
    n = rng.randint(1, 1000 if rng.random() < 0.1 else 40)
    vals = [rng.randint(0, 1000) for _ in range(n)]
    return (vals, rng.randint(1, 50))


P(
    "Split Linked List in Parts",
    difficulty="medium",
    tags=["Linked List"],
    companies=["Amazon", "Google"],
    description="""You are given the head of a singly linked list and an integer k. Cut the list into exactly k consecutive parts and return the values of each part, one part per row, in list order.

The part sizes must be as equal as possible: any two parts differ in length by at most 1, and a part is never shorter than a part after it. So with n nodes, the first n mod k parts get floor(n / k) + 1 nodes and the rest get floor(n / k) nodes. When k > n some parts are empty; an empty part is printed as an empty line.

Constraints:
- The list has between 1 and 1000 nodes.
- 0 <= Node.val <= 1000
- 1 <= k <= 50""",
    fn="splitListToParts",
    params=[("head", "ListNode"), ("k", "int")],
    returns="int[][]",
    examples=[([4, 7, 1, 9, 3, 6, 2], 3), ([5, 8], 4)],
    example_notes=["7 nodes in 3 parts: 7 = 3 + 2 + 2, so the first part takes one extra node."],
    cases=[([1], 1), ([1], 3), ([1, 2, 3, 4], 2), ([1, 2, 3, 4], 4), ([9, 9, 9, 9, 9], 1),
           (list(range(1, 11)), 3), (list(range(1000)), 50), ([0, 0, 0], 50)],
    gen=_gen_split_parts,
    hints=[
        "Count the nodes first.",
        "Part i has n // k nodes plus one extra when i < n % k. Walk the list taking that many values for each part.",
    ],
    approach={
        "title": "Count, Then Divide",
        "pattern": "Two passes over a linked list.",
        "intuition": "Once n is known, the size of every part is fixed by integer division; the remainder is spread one node at a time over the first parts.",
        "algorithm": "n = length. base, extra = n // k, n % k. cur = head. For i in 0..k-1: size = base + (i < extra); collect size values from cur, moving cur forward; append the row.",
        "complexity": "Time O(n + k), space O(1) besides the output.",
        "time": "O(n + k)",
        "space": "O(1)",
    },
    edge_cases="k = 1 (one part with everything); k > n (trailing empty parts); n divisible by k.",
    pitfalls="Giving the extra nodes to the last parts instead of the first ones.",
    solutions={
        "python": '''
def splitListToParts(head: Optional[ListNode], k: int) -> List[List[int]]:
    n, node = 0, head
    while node:
        n += 1
        node = node.next
    base, extra = divmod(n, k)
    parts, cur = [], head
    for i in range(k):
        size = base + (1 if i < extra else 0)
        row = []
        for _ in range(size):
            row.append(cur.val)
            cur = cur.next
        parts.append(row)
    return parts
''',
        "javascript": '''
function splitListToParts(head, k) {
    let n = 0;
    for (let node = head; node; node = node.next) n++;
    const base = Math.floor(n / k), extra = n % k;
    const parts = [];
    let cur = head;
    for (let i = 0; i < k; i++) {
        const size = base + (i < extra ? 1 : 0);
        const row = [];
        for (let j = 0; j < size; j++) {
            row.push(cur.val);
            cur = cur.next;
        }
        parts.push(row);
    }
    return parts;
}
''',
        "java": '''
class Solution {
    public int[][] splitListToParts(ListNode head, int k) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        int base = n / k, extra = n % k;
        int[][] parts = new int[k][];
        ListNode cur = head;
        for (int i = 0; i < k; i++) {
            int size = base + (i < extra ? 1 : 0);
            parts[i] = new int[size];
            for (int j = 0; j < size; j++) {
                parts[i][j] = cur.val;
                cur = cur.next;
            }
        }
        return parts;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> splitListToParts(ListNode* head, int k) {
        int n = 0;
        for (ListNode* node = head; node; node = node->next) n++;
        int base = n / k, extra = n % k;
        vector<vector<int>> parts(k);
        ListNode* cur = head;
        for (int i = 0; i < k; i++) {
            int size = base + (i < extra ? 1 : 0);
            for (int j = 0; j < size; j++) {
                parts[i].push_back(cur->val);
                cur = cur->next;
            }
        }
        return parts;
    }
};
''',
        "c": '''
int** splitListToParts(struct ListNode* head, int k, int* returnSize, int** returnColumnSizes) {
    int n = 0;
    for (struct ListNode* node = head; node; node = node->next) n++;
    int base = n / k, extra = n % k;
    int** parts = malloc(sizeof(int*) * k);
    int* cols = malloc(sizeof(int) * k);
    struct ListNode* cur = head;
    for (int i = 0; i < k; i++) {
        int size = base + (i < extra ? 1 : 0);
        parts[i] = malloc(sizeof(int) * (size > 0 ? size : 1));
        cols[i] = size;
        for (int j = 0; j < size; j++) {
            parts[i][j] = cur->val;
            cur = cur->next;
        }
    }
    *returnSize = k;
    *returnColumnSizes = cols;
    return parts;
}
''',
        "go": '''
func splitListToParts(head *ListNode, k int) [][]int {
    n := 0
    for node := head; node != nil; node = node.Next {
        n++
    }
    base, extra := n/k, n%k
    parts := make([][]int, k)
    cur := head
    for i := 0; i < k; i++ {
        size := base
        if i < extra {
            size++
        }
        row := make([]int, 0, size)
        for j := 0; j < size; j++ {
            row = append(row, cur.Val)
            cur = cur.Next
        }
        parts[i] = row
    }
    return parts
}
''',
        "csharp": '''
public class Solution {
    public int[][] splitListToParts(ListNode head, int k) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        int baseSize = n / k, extra = n % k;
        var parts = new int[k][];
        ListNode cur = head;
        for (int i = 0; i < k; i++) {
            int size = baseSize + (i < extra ? 1 : 0);
            parts[i] = new int[size];
            for (int j = 0; j < size; j++) {
                parts[i][j] = cur.val;
                cur = cur.next;
            }
        }
        return parts;
    }
}
''',
    },
)


def _gen_next_greater(rng):
    n = rng.randint(1, 2000 if rng.random() < 0.1 else 40)
    hi = rng.choice([5, 100, 10**9])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Next Greater Node In Linked List",
    difficulty="medium",
    tags=["Array", "Linked List", "Stack", "Monotonic Stack"],
    companies=["Amazon", "Google"],
    description="""You are given the head of a singly linked list with n nodes. For each node, find the value of the closest node after it whose value is strictly larger than its own.

Return an integer array of length n where position i (0-based, in list order) holds that larger value for the i-th node, or 0 if no later node is larger.

Constraints:
- 1 <= n <= 2000
- 1 <= Node.val <= 10^9""",
    fn="nextLargerNodes",
    params=[("head", "ListNode")],
    returns="int[]",
    examples=[([3, 1, 4, 1, 5],), ([6, 6, 2],)],
    example_notes=["After 3 the first larger value is 4; after 1 it is 4; after 4 it is 5; nothing after 5 is larger."],
    cases=[([1],), ([7, 7, 7, 7],), ([1, 2, 3, 4],), ([4, 3, 2, 1],), ([2, 9, 1, 8, 3, 7],),
           ([10**9, 1, 10**9],), (list(range(2000, 0, -1)),)],
    gen=_gen_next_greater,
    hints=[
        "Copy the values into an array so you can refer to positions.",
        "Keep a stack of positions still waiting for a larger value; their values are non-increasing from bottom to top.",
        "When a new value arrives, it answers every waiting position on top of the stack whose value is smaller.",
    ],
    approach={
        "title": "Monotonic Stack of Waiting Indices",
        "pattern": "Monotonic stack.",
        "intuition": "A node that has not yet seen a larger value blocks nothing; the first larger value to arrive resolves all smaller waiting nodes at once, and they never need to be looked at again.",
        "algorithm": "vals = list values; ans = [0] * n; stack = []. For i, v in vals: while stack and vals[stack[-1]] < v: ans[stack.pop()] = v. Push i. Return ans.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Strictly decreasing list (all zeros); equal values (equal is not larger).",
    pitfalls="Using <= in the pop condition, which treats an equal value as larger.",
    solutions={
        "python": '''
def nextLargerNodes(head: Optional[ListNode]) -> List[int]:
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    ans = [0] * len(vals)
    stack = []
    for i, v in enumerate(vals):
        while stack and vals[stack[-1]] < v:
            ans[stack.pop()] = v
        stack.append(i)
    return ans
''',
        "javascript": '''
function nextLargerNodes(head) {
    const vals = [];
    for (let node = head; node; node = node.next) vals.push(node.val);
    const ans = new Array(vals.length).fill(0);
    const stack = [];
    for (let i = 0; i < vals.length; i++) {
        while (stack.length && vals[stack[stack.length - 1]] < vals[i]) ans[stack.pop()] = vals[i];
        stack.push(i);
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int[] nextLargerNodes(ListNode head) {
        List<Integer> vals = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) vals.add(node.val);
        int n = vals.size();
        int[] ans = new int[n];
        int[] stack = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int v = vals.get(i);
            while (top > 0 && vals.get(stack[top - 1]) < v) ans[stack[--top]] = v;
            stack[top++] = i;
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> nextLargerNodes(ListNode* head) {
        vector<int> vals;
        for (ListNode* node = head; node; node = node->next) vals.push_back(node->val);
        vector<int> ans(vals.size(), 0), stk;
        for (int i = 0; i < (int) vals.size(); i++) {
            while (!stk.empty() && vals[stk.back()] < vals[i]) {
                ans[stk.back()] = vals[i];
                stk.pop_back();
            }
            stk.push_back(i);
        }
        return ans;
    }
};
''',
        "c": '''
int* nextLargerNodes(struct ListNode* head, int* returnSize) {
    int n = 0;
    for (struct ListNode* node = head; node; node = node->next) n++;
    int* vals = malloc(sizeof(int) * (n > 0 ? n : 1));
    int* ans = calloc(n > 0 ? n : 1, sizeof(int));
    int* stack = malloc(sizeof(int) * (n > 0 ? n : 1));
    int i = 0, top = 0;
    for (struct ListNode* node = head; node; node = node->next) vals[i++] = node->val;
    for (i = 0; i < n; i++) {
        while (top > 0 && vals[stack[top - 1]] < vals[i]) ans[stack[--top]] = vals[i];
        stack[top++] = i;
    }
    free(vals);
    free(stack);
    *returnSize = n;
    return ans;
}
''',
        "go": '''
func nextLargerNodes(head *ListNode) []int {
    vals := []int{}
    for node := head; node != nil; node = node.Next {
        vals = append(vals, node.Val)
    }
    ans := make([]int, len(vals))
    stack := []int{}
    for i, v := range vals {
        for len(stack) > 0 && vals[stack[len(stack)-1]] < v {
            ans[stack[len(stack)-1]] = v
            stack = stack[:len(stack)-1]
        }
        stack = append(stack, i)
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int[] nextLargerNodes(ListNode head) {
        var vals = new List<int>();
        for (ListNode node = head; node != null; node = node.next) vals.Add(node.val);
        var ans = new int[vals.Count];
        var stack = new Stack<int>();
        for (int i = 0; i < vals.Count; i++) {
            while (stack.Count > 0 && vals[stack.Peek()] < vals[i]) ans[stack.Pop()] = vals[i];
            stack.Push(i);
        }
        return ans;
    }
}
''',
    },
)


def _gen_components(rng):
    n = rng.randint(1, 2000 if rng.random() < 0.1 else 40)
    perm = list(range(n))
    rng.shuffle(perm)
    m = rng.randint(1, n)
    nums = rng.sample(range(n), m)
    return (perm, nums)


P(
    "Linked List Components",
    difficulty="medium",
    tags=["Array", "Hash Table", "Linked List"],
    companies=["Google"],
    description="""You are given the head of a singly linked list with n nodes whose values are the distinct integers 0 .. n-1 in some order, and an array nums holding some of those values (each at most once).

A group is a maximal run of consecutive nodes in the list whose values all appear in nums. Return the number of groups.

Constraints:
- 1 <= n <= 2000
- The node values are a permutation of 0 .. n-1.
- 1 <= nums.length <= n
- The values in nums are distinct and lie in 0 .. n-1.""",
    fn="numComponents",
    params=[("head", "ListNode"), ("nums", "int[]")],
    returns="int",
    examples=[([2, 0, 4, 1, 3], [0, 2, 1]), ([0, 1, 2, 3], [3, 0])],
    example_notes=["Nodes 2 -> 0 form one group and node 1 forms another; 4 separates them."],
    cases=[([0], [0]), ([0, 1, 2], [0, 1, 2]), ([1, 0], [1]), ([0, 1, 2, 3, 4, 5], [0, 2, 4]),
           ([5, 4, 3, 2, 1, 0], [5, 3, 1, 4]), (list(range(2000)), list(range(0, 2000, 2)))],
    gen=_gen_components,
    hints=[
        "Put the values of nums in a set for O(1) membership checks.",
        "Count the nodes that are in the set and whose next node is either missing or not in the set; each group ends at exactly one such node.",
    ],
    approach={
        "title": "Count Group Ends",
        "pattern": "Hash set + single pass.",
        "intuition": "Every group has exactly one last node, so counting nodes that end a group counts the groups.",
        "algorithm": "inSet = set(nums). count = 0. For each node: if node.val in inSet and (node.next is null or node.next.val not in inSet): count += 1. Return count.",
        "complexity": "Time O(n + m), space O(m) (or O(n) with a boolean array).",
        "time": "O(n + m)",
        "space": "O(n)",
    },
    edge_cases="nums contains every value (one group); no two chosen values adjacent (each is its own group).",
    pitfalls="Counting the values of nums that are adjacent in nums itself instead of adjacent in the list.",
    solutions={
        "python": '''
def numComponents(head: Optional[ListNode], nums: List[int]) -> int:
    chosen = set(nums)
    count = 0
    while head:
        if head.val in chosen and (head.next is None or head.next.val not in chosen):
            count += 1
        head = head.next
    return count
''',
        "javascript": '''
function numComponents(head, nums) {
    const chosen = new Set(nums);
    let count = 0;
    for (let node = head; node; node = node.next) {
        if (chosen.has(node.val) && (!node.next || !chosen.has(node.next.val))) count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int numComponents(ListNode head, int[] nums) {
        Set<Integer> chosen = new HashSet<>();
        for (int x : nums) chosen.add(x);
        int count = 0;
        for (ListNode node = head; node != null; node = node.next) {
            if (chosen.contains(node.val) && (node.next == null || !chosen.contains(node.next.val))) count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numComponents(ListNode* head, vector<int>& nums) {
        unordered_set<int> chosen(nums.begin(), nums.end());
        int count = 0;
        for (ListNode* node = head; node; node = node->next) {
            if (chosen.count(node->val) && (!node->next || !chosen.count(node->next->val))) count++;
        }
        return count;
    }
};
''',
        "c": '''
int numComponents(struct ListNode* head, int* nums, int numsSize) {
    int n = 0;
    for (struct ListNode* node = head; node; node = node->next) n++;
    bool* chosen = calloc(n > 0 ? n : 1, sizeof(bool));
    for (int i = 0; i < numsSize; i++) chosen[nums[i]] = true;
    int count = 0;
    for (struct ListNode* node = head; node; node = node->next) {
        if (chosen[node->val] && (!node->next || !chosen[node->next->val])) count++;
    }
    free(chosen);
    return count;
}
''',
        "go": '''
func numComponents(head *ListNode, nums []int) int {
    chosen := make(map[int]bool, len(nums))
    for _, x := range nums {
        chosen[x] = true
    }
    count := 0
    for node := head; node != nil; node = node.Next {
        if chosen[node.Val] && (node.Next == nil || !chosen[node.Next.Val]) {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int numComponents(ListNode head, int[] nums) {
        var chosen = new HashSet<int>(nums);
        int count = 0;
        for (ListNode node = head; node != null; node = node.next) {
            if (chosen.Contains(node.val) && (node.next == null || !chosen.Contains(node.next.val))) count++;
        }
        return count;
    }
}
''',
    },
)


def _gen_double(rng):
    n = rng.randint(1, 5000 if rng.random() < 0.1 else 40)
    pool = rng.choice([range(10), range(5, 10), range(0, 5)])
    digits = [rng.choice(pool) for _ in range(n)]
    if digits[0] == 0:
        digits[0] = rng.randint(1, 9) if n > 1 else 0
    return (digits,)


P(
    "Double a Number Represented as a Linked List",
    difficulty="medium",
    tags=["Linked List", "Math"],
    companies=["Google", "Amazon"],
    description="""A non-negative integer is stored in a singly linked list, one decimal digit per node, with the most significant digit at the head. The number has no leading zeros, except that the number 0 itself is a single node holding 0.

Return the head of a linked list that stores twice the number in the same format.

Constraints:
- The list has between 1 and 5000 nodes.
- 0 <= Node.val <= 9
- The head is not 0 unless the list has exactly one node.""",
    fn="doubleIt",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([2, 7, 4],), ([9, 0, 5],)],
    example_notes=["274 * 2 = 548."],
    cases=[([0],), ([5],), ([1],), ([9, 9, 9, 9],), ([4, 9, 9],), ([5, 0, 0],), ([1, 0, 0, 0, 0, 0],), ([9] * 5000,)],
    gen=_gen_double,
    hints=[
        "Doubling a digit produces a carry of at most 1, and that carry comes only from the next (less significant) digit.",
        "The next digit sends a carry exactly when it is 5 or more.",
        "If the head digit is 5 or more, the result gains a new leading node.",
    ],
    approach={
        "title": "Look-Ahead Carry",
        "pattern": "Single pass with one node of look-ahead.",
        "intuition": "2 * d + 1 <= 19, so each position receives a carry of 0 or 1, and it is 1 exactly when the digit to its right is at least 5. That can be decided from left to right without reversing the list.",
        "algorithm": "If head.val >= 5, prepend a node with 0. For each node: node.val = (2 * node.val) % 10 + (1 if node.next and node.next.val >= 5 else 0). Return the (possibly new) head.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="The number 0; all nines (the result grows by one digit); a leading digit of exactly 5.",
    pitfalls="Converting the list to a built-in integer type: 5000 digits overflow every fixed-width type.",
    solutions={
        "python": '''
def doubleIt(head: Optional[ListNode]) -> Optional[ListNode]:
    if head.val >= 5:
        head = ListNode(0, head)
    node = head
    while node:
        carry = 1 if node.next and node.next.val >= 5 else 0
        node.val = node.val * 2 % 10 + carry
        node = node.next
    return head
''',
        "javascript": '''
function doubleIt(head) {
    if (head.val >= 5) head = new ListNode(0, head);
    for (let node = head; node; node = node.next) {
        const carry = node.next && node.next.val >= 5 ? 1 : 0;
        node.val = (node.val * 2) % 10 + carry;
    }
    return head;
}
''',
        "java": '''
class Solution {
    public ListNode doubleIt(ListNode head) {
        if (head.val >= 5) head = new ListNode(0, head);
        for (ListNode node = head; node != null; node = node.next) {
            int carry = node.next != null && node.next.val >= 5 ? 1 : 0;
            node.val = (node.val * 2) % 10 + carry;
        }
        return head;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* doubleIt(ListNode* head) {
        if (head->val >= 5) head = new ListNode(0, head);
        for (ListNode* node = head; node; node = node->next) {
            int carry = node->next && node->next->val >= 5 ? 1 : 0;
            node->val = (node->val * 2) % 10 + carry;
        }
        return head;
    }
};
''',
        "c": '''
struct ListNode* doubleIt(struct ListNode* head) {
    if (head->val >= 5) {
        struct ListNode* front = malloc(sizeof(struct ListNode));
        front->val = 0;
        front->next = head;
        head = front;
    }
    for (struct ListNode* node = head; node; node = node->next) {
        int carry = node->next && node->next->val >= 5 ? 1 : 0;
        node->val = (node->val * 2) % 10 + carry;
    }
    return head;
}
''',
        "go": '''
func doubleIt(head *ListNode) *ListNode {
    if head.Val >= 5 {
        head = &ListNode{Val: 0, Next: head}
    }
    for node := head; node != nil; node = node.Next {
        carry := 0
        if node.Next != nil && node.Next.Val >= 5 {
            carry = 1
        }
        node.Val = node.Val*2%10 + carry
    }
    return head
}
''',
        "csharp": '''
public class Solution {
    public ListNode doubleIt(ListNode head) {
        if (head.val >= 5) head = new ListNode(0, head);
        for (ListNode node = head; node != null; node = node.next) {
            int carry = node.next != null && node.next.val >= 5 ? 1 : 0;
            node.val = (node.val * 2) % 10 + carry;
        }
        return head;
    }
}
''',
    },
)


def _gen_remove_nodes(rng):
    n = rng.randint(1, 5000 if rng.random() < 0.1 else 40)
    hi = rng.choice([3, 50, 10**5])
    vals = [rng.randint(1, hi) for _ in range(n)]
    if rng.random() < 0.15:
        vals.sort(reverse=True)
    return (vals,)


P(
    "Remove Nodes From Linked List",
    difficulty="medium",
    tags=["Linked List", "Stack", "Monotonic Stack", "Recursion"],
    companies=["Amazon", "Microsoft"],
    description="""You are given the head of a singly linked list. Delete every node that has some node with a strictly larger value anywhere after it in the list, and return the head of the remaining list.

The remaining nodes keep their original order.

Constraints:
- The list has between 1 and 5000 nodes.
- 1 <= Node.val <= 10^5""",
    fn="removeNodes",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([6, 3, 8, 2, 5, 1],), ([4, 4, 4],)],
    example_notes=["6 and 3 are followed by 8, and 2 is followed by 5, so they go; 8, 5 and 1 stay."],
    cases=[([1],), ([1, 2],), ([2, 1],), ([1, 2, 3, 4, 5],), ([5, 4, 3, 2, 1],), ([3, 1, 3, 1, 3],),
           ([100000, 1, 100000],), (list(range(1, 5001)),)],
    gen=_gen_remove_nodes,
    hints=[
        "A node survives exactly when its value is at least the maximum of everything after it.",
        "That maximum is easy to track while walking from the tail toward the head. How can you walk a singly linked list backwards?",
        "Reverse the list, keep nodes that are >= the running maximum, then reverse the result back.",
    ],
    approach={
        "title": "Reverse, Filter by Running Maximum, Reverse",
        "pattern": "List reversal + running maximum (equivalently, a monotonic stack).",
        "intuition": "Seen from the tail, a node is kept iff it is not smaller than every value already seen. Reversing the list turns that suffix maximum into a prefix maximum.",
        "algorithm": "rev = reverseList(head). best = 0; walk rev, keeping a node when node.val >= best (then best = node.val) and unlinking it otherwise. Return reverseList(rev).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Strictly increasing list (only the last node remains); non-increasing list (nothing is removed); equal values (equal is not larger, so they stay).",
    pitfalls="Removing nodes whose value equals a later one: only strictly larger values cause deletion.",
    solutions={
        "python": '''
def removeNodes(head: Optional[ListNode]) -> Optional[ListNode]:
    def reverseList(node):
        prev = None
        while node:
            node.next, prev, node = prev, node, node.next
        return prev

    rev = reverseList(head)
    best = rev.val
    tail = rev
    node = rev.next
    while node:
        if node.val >= best:
            best = node.val
            tail.next = node
            tail = node
        node = node.next
    tail.next = None
    return reverseList(rev)
''',
        "javascript": '''
function reverseList(node) {
    let prev = null;
    while (node) {
        const nxt = node.next;
        node.next = prev;
        prev = node;
        node = nxt;
    }
    return prev;
}

function removeNodes(head) {
    const rev = reverseList(head);
    let best = rev.val, tail = rev;
    for (let node = rev.next; node; node = node.next) {
        if (node.val >= best) {
            best = node.val;
            tail.next = node;
            tail = node;
        }
    }
    tail.next = null;
    return reverseList(rev);
}
''',
        "java": '''
class Solution {
    public ListNode removeNodes(ListNode head) {
        ListNode rev = reverseList(head);
        int best = rev.val;
        ListNode tail = rev;
        for (ListNode node = rev.next; node != null; node = node.next) {
            if (node.val >= best) {
                best = node.val;
                tail.next = node;
                tail = node;
            }
        }
        tail.next = null;
        return reverseList(rev);
    }

    private ListNode reverseList(ListNode node) {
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
    ListNode* reverseList(ListNode* node) {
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
    ListNode* removeNodes(ListNode* head) {
        ListNode* rev = reverseList(head);
        int best = rev->val;
        ListNode* tail = rev;
        for (ListNode* node = rev->next; node; node = node->next) {
            if (node->val >= best) {
                best = node->val;
                tail->next = node;
                tail = node;
            }
        }
        tail->next = nullptr;
        return reverseList(rev);
    }
};
''',
        "c": '''
static struct ListNode* reverseList(struct ListNode* node) {
    struct ListNode* prev = NULL;
    while (node) {
        struct ListNode* nxt = node->next;
        node->next = prev;
        prev = node;
        node = nxt;
    }
    return prev;
}

struct ListNode* removeNodes(struct ListNode* head) {
    struct ListNode* rev = reverseList(head);
    int best = rev->val;
    struct ListNode* tail = rev;
    for (struct ListNode* node = rev->next; node; node = node->next) {
        if (node->val >= best) {
            best = node->val;
            tail->next = node;
            tail = node;
        }
    }
    tail->next = NULL;
    return reverseList(rev);
}
''',
        "go": '''
func reverseList(node *ListNode) *ListNode {
    var prev *ListNode
    for node != nil {
        nxt := node.Next
        node.Next = prev
        prev = node
        node = nxt
    }
    return prev
}

func removeNodes(head *ListNode) *ListNode {
    rev := reverseList(head)
    best, tail := rev.Val, rev
    for node := rev.Next; node != nil; node = node.Next {
        if node.Val >= best {
            best = node.Val
            tail.Next = node
            tail = node
        }
    }
    tail.Next = nil
    return reverseList(rev)
}
''',
        "csharp": '''
public class Solution {
    public ListNode removeNodes(ListNode head) {
        ListNode rev = ReverseList(head);
        int best = rev.val;
        ListNode tail = rev;
        for (ListNode node = rev.next; node != null; node = node.next) {
            if (node.val >= best) {
                best = node.val;
                tail.next = node;
                tail = node;
            }
        }
        tail.next = null;
        return ReverseList(rev);
    }

    private ListNode ReverseList(ListNode node) {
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


def _gen_merge_zeros(rng):
    groups = rng.randint(1, 300 if rng.random() < 0.1 else 10)
    hi = rng.choice([5, 100, 1000])
    vals = [0]
    for _ in range(groups):
        vals.extend(rng.randint(1, hi) for _ in range(rng.randint(1, 8)))
        vals.append(0)
    return (vals,)


P(
    "Merge Nodes in Between Zeros",
    difficulty="medium",
    tags=["Linked List", "Simulation"],
    companies=["Amazon", "Google"],
    description="""You are given the head of a singly linked list of non-negative integers. The first and the last node hold 0, and no two zeros are adjacent, so the zeros split the other nodes into one or more non-empty segments.

Replace each segment, together with the zeros around it, by a single node holding the sum of the segment. Return the head of the new list; it contains no zeros.

Constraints:
- The list has between 3 and 3000 nodes.
- 0 <= Node.val <= 1000
- The first and last values are 0, and no two consecutive values are both 0.""",
    fn="mergeNodes",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([0, 4, 2, 0, 7, 0],), ([0, 5, 0, 1, 1, 1, 0],)],
    example_notes=["The segments are [4, 2] and [7], so the result is 6 -> 7."],
    cases=[([0, 1, 0],), ([0, 1000, 0],), ([0, 1, 2, 3, 4, 5, 0],), ([0, 3, 0, 3, 0, 3, 0],),
           ([0] + [1000] * 2000 + [0],), ([0, 9, 0] + [8, 0] * 1000,)],
    gen=_gen_merge_zeros,
    hints=[
        "Walk the list once, adding values to a running sum.",
        "Every zero after the first one closes a segment: emit the sum as a node and reset it.",
    ],
    approach={
        "title": "Running Sum Between Zeros",
        "pattern": "Single pass with a dummy output head.",
        "intuition": "The segments are separated by zeros, so the sum of a segment is complete exactly when the next zero is reached.",
        "algorithm": "dummy = tail = new node; s = 0. For each node after head: if node.val == 0: append a node with s to tail, s = 0; else s += node.val. Return dummy.next.",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single segment; segments of length one.",
    pitfalls="Emitting a node for the leading zero, which produces an extra 0 at the front.",
    solutions={
        "python": '''
def mergeNodes(head: Optional[ListNode]) -> Optional[ListNode]:
    dummy = tail = ListNode(0)
    s = 0
    node = head.next
    while node:
        if node.val == 0:
            tail.next = ListNode(s)
            tail = tail.next
            s = 0
        else:
            s += node.val
        node = node.next
    return dummy.next
''',
        "javascript": '''
function mergeNodes(head) {
    const dummy = new ListNode(0);
    let tail = dummy, s = 0;
    for (let node = head.next; node; node = node.next) {
        if (node.val === 0) {
            tail.next = new ListNode(s);
            tail = tail.next;
            s = 0;
        } else {
            s += node.val;
        }
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode mergeNodes(ListNode head) {
        ListNode dummy = new ListNode(0), tail = dummy;
        int s = 0;
        for (ListNode node = head.next; node != null; node = node.next) {
            if (node.val == 0) {
                tail.next = new ListNode(s);
                tail = tail.next;
                s = 0;
            } else {
                s += node.val;
            }
        }
        return dummy.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* mergeNodes(ListNode* head) {
        ListNode dummy(0);
        ListNode* tail = &dummy;
        int s = 0;
        for (ListNode* node = head->next; node; node = node->next) {
            if (node->val == 0) {
                tail->next = new ListNode(s);
                tail = tail->next;
                s = 0;
            } else {
                s += node->val;
            }
        }
        return dummy.next;
    }
};
''',
        "c": '''
struct ListNode* mergeNodes(struct ListNode* head) {
    struct ListNode dummy = {0, NULL};
    struct ListNode* tail = &dummy;
    int s = 0;
    for (struct ListNode* node = head->next; node; node = node->next) {
        if (node->val == 0) {
            struct ListNode* fresh = malloc(sizeof(struct ListNode));
            fresh->val = s;
            fresh->next = NULL;
            tail->next = fresh;
            tail = fresh;
            s = 0;
        } else {
            s += node->val;
        }
    }
    return dummy.next;
}
''',
        "go": '''
func mergeNodes(head *ListNode) *ListNode {
    dummy := &ListNode{}
    tail := dummy
    s := 0
    for node := head.Next; node != nil; node = node.Next {
        if node.Val == 0 {
            tail.Next = &ListNode{Val: s}
            tail = tail.Next
            s = 0
        } else {
            s += node.Val
        }
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode mergeNodes(ListNode head) {
        var dummy = new ListNode(0);
        ListNode tail = dummy;
        int s = 0;
        for (ListNode node = head.next; node != null; node = node.next) {
            if (node.val == 0) {
                tail.next = new ListNode(s);
                tail = tail.next;
                s = 0;
            } else {
                s += node.val;
            }
        }
        return dummy.next;
    }
}
''',
    },
)
