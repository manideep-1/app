"""Batch 32: linked list problems."""
from extra_problems import P


def _rand_list(rng, lo_n, hi_n, lo_v, hi_v):
    return [rng.randint(lo_v, hi_v) for _ in range(rng.randint(lo_n, hi_n))]


# ---------------------------------------------------------------------------------------------
# Insert Greatest Common Divisors in Linked List
# ---------------------------------------------------------------------------------------------

def _gen_gcd(rng):
    if rng.random() < 0.1:
        return (_rand_list(rng, 1000, 2500, 1, 1000),)
    base = rng.choice([1, 2, 3, 6, 10])
    return ([base * rng.randint(1, 1000 // base) for _ in range(rng.randint(1, 40))],)


P(
    "Insert Greatest Common Divisors in Linked List",
    difficulty="medium",
    tags=["Linked List", "Math", "Number Theory"],
    companies=["Amazon", "Google"],
    description="""You are given the head of a singly linked list of positive integers.

For every pair of nodes that are next to each other, create a new node whose value is the greatest common divisor of the two values, and place it between them. Pairs are taken from the original list only (new nodes are never paired with anything).

Return the head of the resulting list.

Constraints:
- The list has between 1 and 2500 nodes.
- 1 <= Node.val <= 1000""",
    fn="insertGreatestCommonDivisors",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([12, 18, 7],), ([9],), ([4, 8, 16],)],
    example_notes=["gcd(12, 18) = 6 and gcd(18, 7) = 1.", "A single node has no neighbours, so nothing is inserted.", ""],
    cases=[([1, 1],), ([1000, 1000],), ([7, 14, 21, 28],), ([997, 991],), ([2, 3, 5, 7, 11, 13],),
           ([1000, 500, 250, 125],)],
    gen=_gen_gcd,
    hints=[
        "Walk the original list once; at each node you know both values of the pair it starts.",
        "After inserting the new node, jump two steps ahead so you never treat the inserted node as part of a pair.",
        "Euclid's algorithm computes the greatest common divisor in O(log(min(a, b))) steps.",
    ],
    approach={
        "title": "Single Pass with Euclid's Algorithm",
        "pattern": "Linked list splicing while walking the list.",
        "intuition": "Each inserted node depends only on two original neighbours, so it can be created and linked in as soon as the walk reaches the first of them.",
        "algorithm": "cur = head. While cur and cur.next exist: g = gcd(cur.val, cur.next.val); create node(g) whose next is cur.next; set cur.next to it; move cur to node.next (the next original node). Return head.",
        "complexity": "Time O(n log V) where V is the largest value, extra space O(1) besides the new nodes.",
        "time": "O(n log V)",
        "space": "O(1)",
    },
    edge_cases="A single node (unchanged); equal neighbours (the gcd is the value itself); coprime neighbours (gcd 1).",
    pitfalls="Advancing only one step after inserting, which pairs the new node with the next original node and loops forever.",
    solutions={
        "python": '''
def insertGreatestCommonDivisors(head: Optional[ListNode]) -> Optional[ListNode]:
    def gcd_of(a: int, b: int) -> int:
        while b:
            a, b = b, a % b
        return a

    cur = head
    while cur and cur.next:
        cur.next = ListNode(gcd_of(cur.val, cur.next.val), cur.next)
        cur = cur.next.next  # skip the inserted node
    return head
''',
        "javascript": '''
function insertGreatestCommonDivisors(head) {
    const gcdOf = (a, b) => {
        while (b) [a, b] = [b, a % b];
        return a;
    };
    let cur = head;
    while (cur && cur.next) {
        cur.next = new ListNode(gcdOf(cur.val, cur.next.val), cur.next);
        cur = cur.next.next; // skip the inserted node
    }
    return head;
}
''',
        "java": '''
class Solution {
    private static int gcdOf(int a, int b) {
        while (b != 0) { int t = a % b; a = b; b = t; }
        return a;
    }

    public ListNode insertGreatestCommonDivisors(ListNode head) {
        ListNode cur = head;
        while (cur != null && cur.next != null) {
            cur.next = new ListNode(gcdOf(cur.val, cur.next.val), cur.next);
            cur = cur.next.next; // skip the inserted node
        }
        return head;
    }
}
''',
        "cpp": '''
class Solution {
    static int gcdOf(int a, int b) {
        while (b != 0) { int t = a % b; a = b; b = t; }
        return a;
    }

public:
    ListNode* insertGreatestCommonDivisors(ListNode* head) {
        ListNode* cur = head;
        while (cur && cur->next) {
            cur->next = new ListNode(gcdOf(cur->val, cur->next->val), cur->next);
            cur = cur->next->next; // skip the inserted node
        }
        return head;
    }
};
''',
        "c": '''
static int gcd_of(int a, int b) {
    while (b != 0) { int t = a % b; a = b; b = t; }
    return a;
}

struct ListNode* insertGreatestCommonDivisors(struct ListNode* head) {
    struct ListNode* cur = head;
    while (cur && cur->next) {
        struct ListNode* node = malloc(sizeof(struct ListNode));
        node->val = gcd_of(cur->val, cur->next->val);
        node->next = cur->next;
        cur->next = node;
        cur = node->next; /* skip the inserted node */
    }
    return head;
}
''',
        "go": '''
func gcdOf(a, b int) int {
    for b != 0 {
        a, b = b, a%b
    }
    return a
}

func insertGreatestCommonDivisors(head *ListNode) *ListNode {
    cur := head
    for cur != nil && cur.Next != nil {
        cur.Next = &ListNode{Val: gcdOf(cur.Val, cur.Next.Val), Next: cur.Next}
        cur = cur.Next.Next // skip the inserted node
    }
    return head
}
''',
        "csharp": '''
public class Solution {
    private static int GcdOf(int a, int b) {
        while (b != 0) { int t = a % b; a = b; b = t; }
        return a;
    }

    public ListNode insertGreatestCommonDivisors(ListNode head) {
        ListNode cur = head;
        while (cur != null && cur.next != null) {
            cur.next = new ListNode(GcdOf(cur.val, cur.next.val), cur.next);
            cur = cur.next.next; // skip the inserted node
        }
        return head;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reverse Nodes in Even Length Groups
# ---------------------------------------------------------------------------------------------

def _gen_even_groups(rng):
    if rng.random() < 0.1:
        return (_rand_list(rng, 800, 3000, 0, 100000),)
    return (_rand_list(rng, 1, 60, 0, 99),)


P(
    "Reverse Nodes in Even Length Groups",
    difficulty="medium",
    tags=["Linked List"],
    companies=["Amazon", "Microsoft"],
    description="""You are given the head of a singly linked list. Split the list, from the front, into consecutive groups whose intended sizes are 1, 2, 3, 4, ... in that order. The last group may end up shorter than its intended size because the list runs out; its real size is the number of nodes it actually gets.

Reverse the order of the nodes inside every group whose real size is even, leave the other groups as they are, and return the head of the modified list.

Constraints:
- The list has between 1 and 3000 nodes.
- 0 <= Node.val <= 10^5""",
    fn="reverseEvenLengthGroups",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([10, 20, 30, 40, 50, 60, 70, 80],), ([3, 1, 4],), ([8, 6, 4, 2, 0],)],
    example_notes=[
        "Groups: [10], [20,30], [40,50,60], [70,80]. The groups of size 2 and the last group (real size 2) are reversed.",
        "Groups: [3], [1,4]; the second group is reversed.",
        "Groups: [8], [6,4], [2,0]. The last group was meant to have 3 nodes but has 2, so it is reversed too.",
    ],
    cases=[([5],), ([1, 2],), ([1, 2, 3, 4, 5, 6],), ([1, 2, 3, 4, 5, 6, 7],), ([0, 0, 0, 0],),
           ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],), (list(range(1, 16)),)],
    gen=_gen_even_groups,
    hints=[
        "The first group always has one node, so the head never changes.",
        "Before deciding whether to reverse, count how many nodes the current group really has: the last group can be cut short.",
        "Keep a pointer to the last node of the previous group; reverse a group in place and reconnect it between that node and the node after the group.",
    ],
    approach={
        "title": "Group-by-Group In-Place Reversal",
        "pattern": "Linked list segment reversal with a tail pointer to the previous segment.",
        "intuition": "Each group can be handled independently once you know its real size. Reversing a segment only needs the node before it and the node after it.",
        "algorithm": "prev = head (group 1). For size = 2, 3, ... while prev.next exists: count up to size nodes after prev, ending at node `after`. If the count is even, reverse those nodes pointing the first one to `after`, link prev to the new first node, and set prev to the old first node (now the group's tail). Otherwise move prev forward by the count.",
        "complexity": "Time O(n) (each node is counted and moved a constant number of times), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A one-node list; a final group cut short to an even size; a final group cut short to an odd size.",
    pitfalls="Using the intended size instead of the real size of the last group; losing the link to the rest of the list when reversing.",
    solutions={
        "python": '''
def reverseEvenLengthGroups(head: Optional[ListNode]) -> Optional[ListNode]:
    prev = head  # the first group has one node and never changes
    size = 2
    while prev.next:
        cnt, after = 0, prev.next
        while after and cnt < size:
            cnt += 1
            after = after.next
        if cnt % 2 == 0:
            first = prev.next
            cur, rev = first, after
            for _ in range(cnt):
                nxt = cur.next
                cur.next = rev
                rev = cur
                cur = nxt
            prev.next = rev
            prev = first  # old first node is now the tail of the group
        else:
            for _ in range(cnt):
                prev = prev.next
        size += 1
    return head
''',
        "javascript": '''
function reverseEvenLengthGroups(head) {
    let prev = head; // the first group has one node and never changes
    for (let size = 2; prev.next; size++) {
        let cnt = 0, after = prev.next;
        while (after && cnt < size) { cnt++; after = after.next; }
        if (cnt % 2 === 0) {
            const first = prev.next;
            let cur = first, rev = after;
            for (let i = 0; i < cnt; i++) {
                const nxt = cur.next;
                cur.next = rev;
                rev = cur;
                cur = nxt;
            }
            prev.next = rev;
            prev = first;
        } else {
            for (let i = 0; i < cnt; i++) prev = prev.next;
        }
    }
    return head;
}
''',
        "java": '''
class Solution {
    public ListNode reverseEvenLengthGroups(ListNode head) {
        ListNode prev = head; // the first group has one node and never changes
        for (int size = 2; prev.next != null; size++) {
            int cnt = 0;
            ListNode after = prev.next;
            while (after != null && cnt < size) { cnt++; after = after.next; }
            if (cnt % 2 == 0) {
                ListNode first = prev.next, cur = first, rev = after;
                for (int i = 0; i < cnt; i++) {
                    ListNode nxt = cur.next;
                    cur.next = rev;
                    rev = cur;
                    cur = nxt;
                }
                prev.next = rev;
                prev = first;
            } else {
                for (int i = 0; i < cnt; i++) prev = prev.next;
            }
        }
        return head;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* reverseEvenLengthGroups(ListNode* head) {
        ListNode* prev = head; // the first group has one node and never changes
        for (int size = 2; prev->next; size++) {
            int cnt = 0;
            ListNode* after = prev->next;
            while (after && cnt < size) { cnt++; after = after->next; }
            if (cnt % 2 == 0) {
                ListNode *first = prev->next, *cur = first, *rev = after;
                for (int i = 0; i < cnt; i++) {
                    ListNode* nxt = cur->next;
                    cur->next = rev;
                    rev = cur;
                    cur = nxt;
                }
                prev->next = rev;
                prev = first;
            } else {
                for (int i = 0; i < cnt; i++) prev = prev->next;
            }
        }
        return head;
    }
};
''',
        "c": '''
struct ListNode* reverseEvenLengthGroups(struct ListNode* head) {
    struct ListNode* prev = head; /* the first group has one node and never changes */
    for (int size = 2; prev->next; size++) {
        int cnt = 0;
        struct ListNode* after = prev->next;
        while (after && cnt < size) { cnt++; after = after->next; }
        if (cnt % 2 == 0) {
            struct ListNode *first = prev->next, *cur = first, *rev = after;
            for (int i = 0; i < cnt; i++) {
                struct ListNode* nxt = cur->next;
                cur->next = rev;
                rev = cur;
                cur = nxt;
            }
            prev->next = rev;
            prev = first;
        } else {
            for (int i = 0; i < cnt; i++) prev = prev->next;
        }
    }
    return head;
}
''',
        "go": '''
func reverseEvenLengthGroups(head *ListNode) *ListNode {
    prev := head // the first group has one node and never changes
    for size := 2; prev.Next != nil; size++ {
        cnt, after := 0, prev.Next
        for after != nil && cnt < size {
            cnt++
            after = after.Next
        }
        if cnt%2 == 0 {
            first := prev.Next
            cur, rev := first, after
            for i := 0; i < cnt; i++ {
                nxt := cur.Next
                cur.Next = rev
                rev = cur
                cur = nxt
            }
            prev.Next = rev
            prev = first
        } else {
            for i := 0; i < cnt; i++ {
                prev = prev.Next
            }
        }
    }
    return head
}
''',
        "csharp": '''
public class Solution {
    public ListNode reverseEvenLengthGroups(ListNode head) {
        ListNode prev = head; // the first group has one node and never changes
        for (int size = 2; prev.next != null; size++) {
            int cnt = 0;
            ListNode after = prev.next;
            while (after != null && cnt < size) { cnt++; after = after.next; }
            if (cnt % 2 == 0) {
                ListNode first = prev.next, cur = first, rev = after;
                for (int i = 0; i < cnt; i++) {
                    ListNode nxt = cur.next;
                    cur.next = rev;
                    rev = cur;
                    cur = nxt;
                }
                prev.next = rev;
                prev = first;
            } else {
                for (int i = 0; i < cnt; i++) prev = prev.next;
            }
        }
        return head;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Minimum and Maximum Number of Nodes Between Critical Points
# ---------------------------------------------------------------------------------------------

def _gen_critical(rng):
    if rng.random() < 0.1:
        return (_rand_list(rng, 1000, 5000, 1, 100000),)
    hi = rng.choice([2, 3, 5, 100])
    return (_rand_list(rng, 2, 40, 1, hi),)


P(
    "Find the Minimum and Maximum Number of Nodes Between Critical Points",
    difficulty="medium",
    tags=["Linked List"],
    companies=["Google", "Amazon"],
    description="""You are given the head of a singly linked list. Number the nodes 0, 1, 2, ... from the head.

A node is a critical point if it has a node on both sides and its value is either strictly greater than both neighbours (a peak) or strictly smaller than both neighbours (a valley). The first and last nodes are never critical points.

The distance between two nodes is the difference of their positions. Return an array [minDistance, maxDistance], where minDistance is the smallest distance between two different critical points and maxDistance is the largest such distance. If the list has fewer than two critical points, return [-1, -1].

Constraints:
- The list has between 2 and 5000 nodes.
- 1 <= Node.val <= 10^5""",
    fn="nodesBetweenCriticalPoints",
    params=[("head", "ListNode")],
    returns="int[]",
    examples=[([2, 6, 1, 1, 4, 3, 9],), ([5, 5, 5],), ([1, 7, 2, 8, 3],)],
    example_notes=[
        "Critical points are at positions 1 (peak 6), 4 (peak 4) and 5 (valley 3). Closest pair: 4 and 5; farthest: 1 and 5.",
        "No node is strictly above or below both neighbours.",
        "",
    ],
    cases=[([1, 2],), ([3, 1, 3],), ([1, 3, 2, 2, 3, 1],), ([4, 1, 4, 1, 4, 1, 4],), ([1, 2, 3, 4, 5],),
           ([2, 1, 1, 1, 2, 3, 1],), ([100000, 1, 100000, 1],)],
    gen=_gen_critical,
    hints=[
        "You only need the positions of the critical points, not the points themselves.",
        "The largest distance is always between the first and the last critical point.",
        "The smallest distance is always between two critical points that are consecutive in the list, so compare each new one with the previous one.",
    ],
    approach={
        "title": "One Pass Tracking First and Previous Critical Point",
        "pattern": "Linear scan with a sliding window of three consecutive values.",
        "intuition": "Positions of critical points come in increasing order, so the closest pair is some consecutive pair and the farthest pair is the first and the last.",
        "algorithm": "Walk the list keeping the previous value and the current position. When the current node is a peak or a valley: record it as `first` if none was seen, otherwise update best = min(best, pos - last); then set last = pos. At the end return [-1, -1] if fewer than two were found, otherwise [best, last - first].",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A list of two nodes; plateaus of equal values (not critical); exactly one critical point.",
    pitfalls="Treating equal neighbours as a peak or valley; counting the first or last node; comparing all pairs in O(k^2).",
    solutions={
        "python": '''
def nodesBetweenCriticalPoints(head: Optional[ListNode]) -> List[int]:
    prev, cur, pos = head.val, head.next, 1
    first = last = -1
    best = float("inf")
    while cur.next:
        v, nxt = cur.val, cur.next.val
        if (v > prev and v > nxt) or (v < prev and v < nxt):
            if first < 0:
                first = pos
            else:
                best = min(best, pos - last)
            last = pos
        prev, cur, pos = v, cur.next, pos + 1
    if best == float("inf"):
        return [-1, -1]
    return [best, last - first]
''',
        "javascript": '''
function nodesBetweenCriticalPoints(head) {
    let prev = head.val, cur = head.next, pos = 1;
    let first = -1, last = -1, best = Infinity;
    while (cur.next) {
        const v = cur.val, nxt = cur.next.val;
        if ((v > prev && v > nxt) || (v < prev && v < nxt)) {
            if (first < 0) first = pos;
            else best = Math.min(best, pos - last);
            last = pos;
        }
        prev = v;
        cur = cur.next;
        pos++;
    }
    return best === Infinity ? [-1, -1] : [best, last - first];
}
''',
        "java": '''
class Solution {
    public int[] nodesBetweenCriticalPoints(ListNode head) {
        int prev = head.val, pos = 1, first = -1, last = -1, best = Integer.MAX_VALUE;
        ListNode cur = head.next;
        while (cur.next != null) {
            int v = cur.val, nxt = cur.next.val;
            if ((v > prev && v > nxt) || (v < prev && v < nxt)) {
                if (first < 0) first = pos;
                else best = Math.min(best, pos - last);
                last = pos;
            }
            prev = v;
            cur = cur.next;
            pos++;
        }
        return best == Integer.MAX_VALUE ? new int[]{-1, -1} : new int[]{best, last - first};
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> nodesBetweenCriticalPoints(ListNode* head) {
        int prev = head->val, pos = 1, first = -1, last = -1, best = INT_MAX;
        ListNode* cur = head->next;
        while (cur->next) {
            int v = cur->val, nxt = cur->next->val;
            if ((v > prev && v > nxt) || (v < prev && v < nxt)) {
                if (first < 0) first = pos;
                else best = min(best, pos - last);
                last = pos;
            }
            prev = v;
            cur = cur->next;
            pos++;
        }
        if (best == INT_MAX) return {-1, -1};
        return {best, last - first};
    }
};
''',
        "c": '''
int* nodesBetweenCriticalPoints(struct ListNode* head, int* returnSize) {
    int prev = head->val, pos = 1, first = -1, last = -1, best = INT_MAX;
    struct ListNode* cur = head->next;
    while (cur->next) {
        int v = cur->val, nxt = cur->next->val;
        if ((v > prev && v > nxt) || (v < prev && v < nxt)) {
            if (first < 0) first = pos;
            else if (pos - last < best) best = pos - last;
            last = pos;
        }
        prev = v;
        cur = cur->next;
        pos++;
    }
    int* out = malloc(sizeof(int) * 2);
    if (best == INT_MAX) { out[0] = -1; out[1] = -1; }
    else { out[0] = best; out[1] = last - first; }
    *returnSize = 2;
    return out;
}
''',
        "go": '''
func nodesBetweenCriticalPoints(head *ListNode) []int {
    prev, cur, pos := head.Val, head.Next, 1
    first, last, best := -1, -1, -1
    for cur.Next != nil {
        v, nxt := cur.Val, cur.Next.Val
        if (v > prev && v > nxt) || (v < prev && v < nxt) {
            if first < 0 {
                first = pos
            } else if best < 0 || pos-last < best {
                best = pos - last
            }
            last = pos
        }
        prev, cur, pos = v, cur.Next, pos+1
    }
    if best < 0 {
        return []int{-1, -1}
    }
    return []int{best, last - first}
}
''',
        "csharp": '''
public class Solution {
    public int[] nodesBetweenCriticalPoints(ListNode head) {
        int prev = head.val, pos = 1, first = -1, last = -1, best = int.MaxValue;
        ListNode cur = head.next;
        while (cur.next != null) {
            int v = cur.val, nxt = cur.next.val;
            if ((v > prev && v > nxt) || (v < prev && v < nxt)) {
                if (first < 0) first = pos;
                else best = Math.Min(best, pos - last);
                last = pos;
            }
            prev = v;
            cur = cur.next;
            pos++;
        }
        return best == int.MaxValue ? new int[] { -1, -1 } : new int[] { best, last - first };
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Delete N Nodes After M Nodes of a Linked List
# ---------------------------------------------------------------------------------------------

def _gen_keep_delete(rng):
    if rng.random() < 0.1:
        return (_rand_list(rng, 1000, 3000, 1, 1000), rng.randint(1, 50), rng.randint(1, 50))
    vals = _rand_list(rng, 1, 40, 1, 1000)
    return (vals, rng.randint(1, 8), rng.randint(1, 8))


P(
    "Delete N Nodes After M Nodes of a Linked List",
    difficulty="easy",
    tags=["Linked List"],
    companies=["Microsoft", "Amazon"],
    description="""You are given the head of a singly linked list and two positive integers m and n.

Starting at the head, repeat the following until you reach the end of the list: keep the next m nodes, then remove the n nodes that follow them. If fewer nodes remain than a step asks for, that step simply takes all of the remaining nodes.

Return the head of the list after all removals.

Constraints:
- The list has between 1 and 3000 nodes.
- 1 <= Node.val <= 1000
- 1 <= m, n <= 50""",
    fn="keepMDeleteN",
    params=[("head", "ListNode"), ("m", "int"), ("n", "int")],
    returns="ListNode",
    examples=[([5, 9, 2, 7, 4, 8, 6, 3, 1], 2, 1), ([10, 20, 30, 40, 50], 1, 3), ([4, 4, 4], 5, 2)],
    example_notes=[
        "Keep 5, 9, drop 2; keep 7, 4, drop 8; keep 6, 3, drop 1.",
        "Keep 10, drop 20, 30, 40; keep 50.",
        "m is larger than the list, so every node is kept.",
    ],
    cases=[([1], 1, 1), ([1, 2], 1, 1), ([1, 2, 3, 4, 5, 6], 1, 1), ([1, 2, 3, 4, 5, 6], 3, 50),
           ([7, 8, 9, 10], 50, 50), ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 3, 2)],
    gen=_gen_keep_delete,
    hints=[
        "The head is always kept because m is at least 1.",
        "Walk m - 1 steps to reach the last kept node of a block, then walk n steps past the nodes to drop.",
        "Link the last kept node directly to the node after the dropped block and continue from there.",
    ],
    approach={
        "title": "Two Inner Walks per Block",
        "pattern": "Linked list traversal with skipping.",
        "intuition": "Each block consists of m kept nodes followed by n dropped nodes; dropping is just re-pointing the last kept node past the dropped ones.",
        "algorithm": "cur = head. While cur exists: move cur forward up to m - 1 times (stopping at the end); let skip = cur.next and move skip forward up to n times; set cur.next = skip and cur = skip.",
        "complexity": "Time O(L) for a list of length L, space O(1).",
        "time": "O(L)",
        "space": "O(1)",
    },
    edge_cases="m larger than the list (nothing removed); n larger than what remains; m = n = 1 (every second node removed).",
    pitfalls="Dereferencing a null node when the list ends inside a block; counting the kept node twice so blocks drift by one.",
    solutions={
        "python": '''
def keepMDeleteN(head: Optional[ListNode], m: int, n: int) -> Optional[ListNode]:
    cur = head
    while cur:
        for _ in range(m - 1):  # move to the last kept node of this block
            if not cur.next:
                break
            cur = cur.next
        skip = cur.next
        for _ in range(n):  # pass over the nodes to drop
            if not skip:
                break
            skip = skip.next
        cur.next = skip
        cur = skip
    return head
''',
        "javascript": '''
function keepMDeleteN(head, m, n) {
    let cur = head;
    while (cur) {
        for (let i = 1; i < m && cur.next; i++) cur = cur.next; // last kept node
        let skip = cur.next;
        for (let i = 0; i < n && skip; i++) skip = skip.next;   // drop n nodes
        cur.next = skip;
        cur = skip;
    }
    return head;
}
''',
        "java": '''
class Solution {
    public ListNode keepMDeleteN(ListNode head, int m, int n) {
        ListNode cur = head;
        while (cur != null) {
            for (int i = 1; i < m && cur.next != null; i++) cur = cur.next; // last kept node
            ListNode skip = cur.next;
            for (int i = 0; i < n && skip != null; i++) skip = skip.next;   // drop n nodes
            cur.next = skip;
            cur = skip;
        }
        return head;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* keepMDeleteN(ListNode* head, int m, int n) {
        ListNode* cur = head;
        while (cur) {
            for (int i = 1; i < m && cur->next; i++) cur = cur->next; // last kept node
            ListNode* skip = cur->next;
            for (int i = 0; i < n && skip; i++) skip = skip->next;    // drop n nodes
            cur->next = skip;
            cur = skip;
        }
        return head;
    }
};
''',
        "c": '''
struct ListNode* keepMDeleteN(struct ListNode* head, int m, int n) {
    struct ListNode* cur = head;
    while (cur) {
        for (int i = 1; i < m && cur->next; i++) cur = cur->next; /* last kept node */
        struct ListNode* skip = cur->next;
        for (int i = 0; i < n && skip; i++) skip = skip->next;    /* drop n nodes */
        cur->next = skip;
        cur = skip;
    }
    return head;
}
''',
        "go": '''
func keepMDeleteN(head *ListNode, m int, n int) *ListNode {
    cur := head
    for cur != nil {
        for i := 1; i < m && cur.Next != nil; i++ { // last kept node
            cur = cur.Next
        }
        skip := cur.Next
        for i := 0; i < n && skip != nil; i++ { // drop n nodes
            skip = skip.Next
        }
        cur.Next = skip
        cur = skip
    }
    return head
}
''',
        "csharp": '''
public class Solution {
    public ListNode keepMDeleteN(ListNode head, int m, int n) {
        ListNode cur = head;
        while (cur != null) {
            for (int i = 1; i < m && cur.next != null; i++) cur = cur.next; // last kept node
            ListNode skip = cur.next;
            for (int i = 0; i < n && skip != null; i++) skip = skip.next;   // drop n nodes
            cur.next = skip;
            cur = skip;
        }
        return head;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Plus One Linked List
# ---------------------------------------------------------------------------------------------

def _gen_plus_one(rng):
    r = rng.random()
    n = rng.randint(1, 1000) if r < 0.1 else rng.randint(1, 30)
    if r < 0.25:
        digits = [rng.randint(1, 9)] + [9] * (n - 1)
        if rng.random() < 0.5:
            digits = [9] * n
        return (digits,)
    digits = [rng.randint(1, 9)] + [rng.choice([0, 9, rng.randint(0, 9)]) for _ in range(n - 1)]
    return (digits,)


P(
    "Plus One Linked List",
    difficulty="medium",
    tags=["Linked List", "Math"],
    companies=["Google", "Amazon"],
    description="""A non-negative integer is stored in a singly linked list, one decimal digit per node, with the most significant digit at the head.

Add 1 to the number and return the head of the list holding the result in the same format.

The number has no leading zeros, except the number 0 itself, which is the single node [0].

Constraints:
- The list has between 1 and 1000 nodes.
- 0 <= Node.val <= 9
- The head is not 0 unless the list is exactly [0].""",
    fn="plusOneList",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([4, 0, 7],), ([2, 9, 9],), ([9, 9],)],
    example_notes=["407 + 1 = 408.", "299 + 1 = 300: the trailing 9s become 0.", "99 + 1 = 100 needs a new leading node."],
    cases=[([0],), ([9],), ([1],), ([8, 9, 9, 9],), ([1, 0, 0, 0],), ([9] * 50,), ([5, 9, 0, 9],)],
    gen=_gen_plus_one,
    hints=[
        "Only the trailing run of 9s changes besides one digit: they all become 0.",
        "Find the last node whose digit is not 9; that digit increases by one and every node after it becomes 0.",
        "If every digit is 9, put a dummy 0 node in front of the head so the same rule still works.",
    ],
    approach={
        "title": "Last Non-Nine Digit with a Sentinel",
        "pattern": "Single pass over a linked list remembering one position.",
        "intuition": "Adding 1 turns the trailing 9s into 0s and bumps the digit just before them. A sentinel 0 in front handles the all-9s case, where it becomes the new leading 1.",
        "algorithm": "Create sentinel(0) -> head. Walk the list and remember the last node with a digit other than 9 (start with the sentinel). Increase that node's digit by 1 and set every following digit to 0. Return the sentinel if its digit became 1, otherwise head.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="The number 0; all digits 9 (length grows by one); a 9 in the middle followed by a non-9.",
    pitfalls="Converting the list to a built-in integer (overflows for long lists); reversing the list twice works but is more work; forgetting the extra leading digit.",
    solutions={
        "python": '''
def plusOneList(head: Optional[ListNode]) -> Optional[ListNode]:
    sentinel = ListNode(0, head)
    last = sentinel  # last node whose digit is not 9
    cur = head
    while cur:
        if cur.val != 9:
            last = cur
        cur = cur.next
    last.val += 1
    cur = last.next
    while cur:
        cur.val = 0
        cur = cur.next
    return sentinel if sentinel.val else head
''',
        "javascript": '''
function plusOneList(head) {
    const sentinel = new ListNode(0, head);
    let last = sentinel; // last node whose digit is not 9
    for (let cur = head; cur; cur = cur.next) {
        if (cur.val !== 9) last = cur;
    }
    last.val++;
    for (let cur = last.next; cur; cur = cur.next) cur.val = 0;
    return sentinel.val ? sentinel : head;
}
''',
        "java": '''
class Solution {
    public ListNode plusOneList(ListNode head) {
        ListNode sentinel = new ListNode(0, head);
        ListNode last = sentinel; // last node whose digit is not 9
        for (ListNode cur = head; cur != null; cur = cur.next) {
            if (cur.val != 9) last = cur;
        }
        last.val++;
        for (ListNode cur = last.next; cur != null; cur = cur.next) cur.val = 0;
        return sentinel.val != 0 ? sentinel : head;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* plusOneList(ListNode* head) {
        ListNode* sentinel = new ListNode(0, head);
        ListNode* last = sentinel; // last node whose digit is not 9
        for (ListNode* cur = head; cur; cur = cur->next) {
            if (cur->val != 9) last = cur;
        }
        last->val++;
        for (ListNode* cur = last->next; cur; cur = cur->next) cur->val = 0;
        return sentinel->val ? sentinel : head;
    }
};
''',
        "c": '''
struct ListNode* plusOneList(struct ListNode* head) {
    struct ListNode* sentinel = malloc(sizeof(struct ListNode));
    sentinel->val = 0;
    sentinel->next = head;
    struct ListNode* last = sentinel; /* last node whose digit is not 9 */
    for (struct ListNode* cur = head; cur; cur = cur->next) {
        if (cur->val != 9) last = cur;
    }
    last->val++;
    for (struct ListNode* cur = last->next; cur; cur = cur->next) cur->val = 0;
    return sentinel->val ? sentinel : head;
}
''',
        "go": '''
func plusOneList(head *ListNode) *ListNode {
    sentinel := &ListNode{Val: 0, Next: head}
    last := sentinel // last node whose digit is not 9
    for cur := head; cur != nil; cur = cur.Next {
        if cur.Val != 9 {
            last = cur
        }
    }
    last.Val++
    for cur := last.Next; cur != nil; cur = cur.Next {
        cur.Val = 0
    }
    if sentinel.Val != 0 {
        return sentinel
    }
    return head
}
''',
        "csharp": '''
public class Solution {
    public ListNode plusOneList(ListNode head) {
        ListNode sentinel = new ListNode(0, head);
        ListNode last = sentinel; // last node whose digit is not 9
        for (ListNode cur = head; cur != null; cur = cur.next) {
            if (cur.val != 9) last = cur;
        }
        last.val++;
        for (ListNode cur = last.next; cur != null; cur = cur.next) cur.val = 0;
        return sentinel.val != 0 ? sentinel : head;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Convert Sorted List to Binary Search Tree
# ---------------------------------------------------------------------------------------------

def _gen_sorted_bst(rng):
    n = rng.randint(1, 1500) if rng.random() < 0.1 else rng.randint(0, 40)
    return (sorted(rng.sample(range(-100000, 100001), n)),)


P(
    "Convert Sorted List to Binary Search Tree",
    difficulty="medium",
    tags=["Linked List", "Divide and Conquer", "Tree", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Facebook", "Microsoft"],
    description="""You are given the head of a singly linked list whose values are strictly increasing. Build a height-balanced binary search tree containing exactly these values and return its root.

Many balanced trees are possible, so build this specific one: for a run of k consecutive values (0-indexed within the run), the root is the value at index floor(k / 2) of the run (the upper of the two middle values when k is even). Its left subtree is built the same way from the values before it, and its right subtree from the values after it. An empty run gives an empty subtree.

Constraints:
- The list has between 0 and 1500 nodes.
- -10^5 <= Node.val <= 10^5
- The values are strictly increasing.""",
    fn="sortedListToBST",
    params=[("head", "ListNode")],
    returns="TreeNode",
    examples=[([-7, -2, 0, 4, 11],), ([3, 8],), ([],)],
    example_notes=["The middle value 0 is the root; [-7, -2] and [4, 11] each pick their upper middle as root.",
                   "With two values the upper middle, 8, is the root.", ""],
    cases=[([5],), ([1, 2, 3],), ([1, 2, 3, 4],), ([-100000, 100000],), (list(range(1, 16)),),
           (list(range(-10, 10)),)],
    gen=_gen_sorted_bst,
    hints=[
        "In sorted order the root of a balanced tree sits in the middle; everything to its left forms the left subtree.",
        "Copying the list into an array makes the middle easy to find, but you can avoid the copy.",
        "Count the nodes, then build the tree in inorder: build the left subtree of the right size first, then consume the current list node as the root, then build the right subtree.",
    ],
    approach={
        "title": "Inorder Simulation",
        "pattern": "Divide and conquer on index ranges while consuming the list in order.",
        "intuition": "An inorder traversal of a BST visits the values in sorted order, which is exactly the order of the list. If the tree is built in inorder, the next list node is always the value of the node currently being created.",
        "algorithm": "Count n. build(lo, hi): if lo > hi return null; mid = (lo + hi + 1) / 2; left = build(lo, mid - 1); create the node from the current list node and advance the list; node.left = left; node.right = build(mid + 1, hi); return node. Answer: build(0, n - 1).",
        "complexity": "Time O(n), space O(log n) for the recursion.",
        "time": "O(n)",
        "space": "O(log n)",
    },
    edge_cases="An empty list (empty tree); one value; two values (the larger is the root).",
    pitfalls="Choosing the lower middle, which gives a different (also balanced) tree than the one asked for; repeatedly finding the middle with slow/fast pointers costs O(n log n).",
    solutions={
        "python": '''
def sortedListToBST(head: Optional[ListNode]) -> Optional[TreeNode]:
    n, cur = 0, head
    while cur:
        n += 1
        cur = cur.next
    cur = head

    def build(lo: int, hi: int) -> Optional[TreeNode]:
        nonlocal cur
        if lo > hi:
            return None
        mid = (lo + hi + 1) // 2
        left = build(lo, mid - 1)
        node = TreeNode(cur.val)  # the next list value belongs to this node (inorder)
        cur = cur.next
        node.left = left
        node.right = build(mid + 1, hi)
        return node

    return build(0, n - 1)
''',
        "javascript": '''
function sortedListToBST(head) {
    let n = 0;
    for (let p = head; p; p = p.next) n++;
    let cur = head;
    const build = (lo, hi) => {
        if (lo > hi) return null;
        const mid = (lo + hi + 1) >> 1;
        const left = build(lo, mid - 1);
        const node = new TreeNode(cur.val); // the next list value belongs to this node (inorder)
        cur = cur.next;
        node.left = left;
        node.right = build(mid + 1, hi);
        return node;
    };
    return build(0, n - 1);
}
''',
        "java": '''
class Solution {
    private ListNode cur;

    public TreeNode sortedListToBST(ListNode head) {
        int n = 0;
        for (ListNode p = head; p != null; p = p.next) n++;
        cur = head;
        return build(0, n - 1);
    }

    private TreeNode build(int lo, int hi) {
        if (lo > hi) return null;
        int mid = (lo + hi + 1) / 2;
        TreeNode left = build(lo, mid - 1);
        TreeNode node = new TreeNode(cur.val); // the next list value belongs to this node (inorder)
        cur = cur.next;
        node.left = left;
        node.right = build(mid + 1, hi);
        return node;
    }
}
''',
        "cpp": '''
class Solution {
    ListNode* cur = nullptr;

    TreeNode* build(int lo, int hi) {
        if (lo > hi) return nullptr;
        int mid = (lo + hi + 1) / 2;
        TreeNode* left = build(lo, mid - 1);
        TreeNode* node = new TreeNode(cur->val); // the next list value belongs to this node (inorder)
        cur = cur->next;
        node->left = left;
        node->right = build(mid + 1, hi);
        return node;
    }

public:
    TreeNode* sortedListToBST(ListNode* head) {
        int n = 0;
        for (ListNode* p = head; p; p = p->next) n++;
        cur = head;
        return build(0, n - 1);
    }
};
''',
        "c": '''
static struct TreeNode* build_range(struct ListNode** cur, int lo, int hi) {
    if (lo > hi) return NULL;
    int mid = (lo + hi + 1) / 2;
    struct TreeNode* left = build_range(cur, lo, mid - 1);
    struct TreeNode* node = malloc(sizeof(struct TreeNode));
    node->val = (*cur)->val; /* the next list value belongs to this node (inorder) */
    *cur = (*cur)->next;
    node->left = left;
    node->right = build_range(cur, mid + 1, hi);
    return node;
}

struct TreeNode* sortedListToBST(struct ListNode* head) {
    int n = 0;
    for (struct ListNode* p = head; p; p = p->next) n++;
    struct ListNode* cur = head;
    return build_range(&cur, 0, n - 1);
}
''',
        "go": '''
func sortedListToBST(head *ListNode) *TreeNode {
    n := 0
    for p := head; p != nil; p = p.Next {
        n++
    }
    cur := head
    var build func(lo, hi int) *TreeNode
    build = func(lo, hi int) *TreeNode {
        if lo > hi {
            return nil
        }
        mid := (lo + hi + 1) / 2
        left := build(lo, mid-1)
        node := &TreeNode{Val: cur.Val} // the next list value belongs to this node (inorder)
        cur = cur.Next
        node.Left = left
        node.Right = build(mid+1, hi)
        return node
    }
    return build(0, n-1)
}
''',
        "csharp": '''
public class Solution {
    private ListNode cur;

    public TreeNode sortedListToBST(ListNode head) {
        int n = 0;
        for (ListNode p = head; p != null; p = p.next) n++;
        cur = head;
        return Build(0, n - 1);
    }

    private TreeNode Build(int lo, int hi) {
        if (lo > hi) return null;
        int mid = (lo + hi + 1) / 2;
        TreeNode left = Build(lo, mid - 1);
        TreeNode node = new TreeNode(cur.val); // the next list value belongs to this node (inorder)
        cur = cur.next;
        node.left = left;
        node.right = Build(mid + 1, hi);
        return node;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove Duplicates From an Unsorted Linked List
# ---------------------------------------------------------------------------------------------

def _gen_unsorted_dups(rng):
    if rng.random() < 0.1:
        return (_rand_list(rng, 1000, 3000, 1, rng.choice([500, 100000])),)
    hi = rng.choice([3, 10, 50, 100000])
    return (_rand_list(rng, 1, 30, 1, hi),)


P(
    "Remove Duplicates From an Unsorted Linked List",
    difficulty="medium",
    tags=["Linked List", "Hash Table"],
    companies=["Amazon", "Microsoft"],
    description="""You are given the head of a singly linked list whose values are in no particular order.

Remove every node whose value occurs more than once in the list (all copies of such a value are removed, not just the extra ones). Keep the remaining nodes in their original order and return the head of the result. If every node is removed, return an empty list.

Constraints:
- The list has between 1 and 3000 nodes.
- 1 <= Node.val <= 10^5""",
    fn="deleteDuplicatesUnsorted",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([4, 7, 4, 9, 2],), ([6, 6, 1, 1],), ([5, 3, 8],)],
    example_notes=["4 occurs twice, so both copies go.", "Every value repeats, so the result is empty.", ""],
    cases=[([1],), ([2, 2],), ([1, 2, 1, 2, 3],), ([100000, 1, 100000],), ([9, 8, 7, 8, 9, 6],),
           ([3, 3, 3, 3, 3, 4],)],
    gen=_gen_unsorted_dups,
    hints=[
        "Whether a node survives depends on how often its value appears in the whole list, including nodes after it.",
        "Make one pass to count every value, then a second pass to unlink the nodes whose count is above 1.",
        "A dummy node in front of the head makes removing the head no different from removing any other node.",
    ],
    approach={
        "title": "Count, then Filter",
        "pattern": "Two passes with a hash map of frequencies.",
        "intuition": "A single forward pass cannot know whether a value will appear again later, so count first and decide afterwards.",
        "algorithm": "Count the occurrences of each value. Then walk from a dummy node placed before head: if the next node's value has count > 1, skip it (prev.next = prev.next.next), otherwise advance prev. Return dummy.next.",
        "complexity": "Time O(n), space O(n) for the counts.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All nodes removed (empty result); the head is removed; no duplicates at all.",
    pitfalls="Keeping one copy of each repeated value (that is a different problem); advancing prev after unlinking a node, which skips checking the next one.",
    solutions={
        "python": '''
def deleteDuplicatesUnsorted(head: Optional[ListNode]) -> Optional[ListNode]:
    counts = Counter()
    cur = head
    while cur:
        counts[cur.val] += 1
        cur = cur.next
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next:
        if counts[prev.next.val] > 1:
            prev.next = prev.next.next  # unlink, stay on prev
        else:
            prev = prev.next
    return dummy.next
''',
        "javascript": '''
function deleteDuplicatesUnsorted(head) {
    const counts = new Map();
    for (let cur = head; cur; cur = cur.next) counts.set(cur.val, (counts.get(cur.val) || 0) + 1);
    const dummy = new ListNode(0, head);
    let prev = dummy;
    while (prev.next) {
        if (counts.get(prev.next.val) > 1) prev.next = prev.next.next; // unlink, stay on prev
        else prev = prev.next;
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode deleteDuplicatesUnsorted(ListNode head) {
        Map<Integer, Integer> counts = new HashMap<>();
        for (ListNode cur = head; cur != null; cur = cur.next) counts.merge(cur.val, 1, Integer::sum);
        ListNode dummy = new ListNode(0, head), prev = dummy;
        while (prev.next != null) {
            if (counts.get(prev.next.val) > 1) prev.next = prev.next.next; // unlink, stay on prev
            else prev = prev.next;
        }
        return dummy.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* deleteDuplicatesUnsorted(ListNode* head) {
        unordered_map<int, int> counts;
        for (ListNode* cur = head; cur; cur = cur->next) counts[cur->val]++;
        ListNode dummy(0, head);
        ListNode* prev = &dummy;
        while (prev->next) {
            if (counts[prev->next->val] > 1) prev->next = prev->next->next; // unlink, stay on prev
            else prev = prev->next;
        }
        return dummy.next;
    }
};
''',
        "c": '''
struct ListNode* deleteDuplicatesUnsorted(struct ListNode* head) {
    int* counts = calloc(100001, sizeof(int)); /* values are in [1, 10^5] */
    for (struct ListNode* cur = head; cur; cur = cur->next) counts[cur->val]++;
    struct ListNode dummy;
    dummy.next = head;
    struct ListNode* prev = &dummy;
    while (prev->next) {
        if (counts[prev->next->val] > 1) prev->next = prev->next->next; /* unlink, stay on prev */
        else prev = prev->next;
    }
    free(counts);
    return dummy.next;
}
''',
        "go": '''
func deleteDuplicatesUnsorted(head *ListNode) *ListNode {
    counts := map[int]int{}
    for cur := head; cur != nil; cur = cur.Next {
        counts[cur.Val]++
    }
    dummy := &ListNode{Next: head}
    prev := dummy
    for prev.Next != nil {
        if counts[prev.Next.Val] > 1 {
            prev.Next = prev.Next.Next // unlink, stay on prev
        } else {
            prev = prev.Next
        }
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode deleteDuplicatesUnsorted(ListNode head) {
        var counts = new Dictionary<int, int>();
        for (ListNode cur = head; cur != null; cur = cur.next) {
            counts.TryGetValue(cur.val, out int c);
            counts[cur.val] = c + 1;
        }
        ListNode dummy = new ListNode(0, head), prev = dummy;
        while (prev.next != null) {
            if (counts[prev.next.val] > 1) prev.next = prev.next.next; // unlink, stay on prev
            else prev = prev.next;
        }
        return dummy.next;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Spiral Matrix IV
# ---------------------------------------------------------------------------------------------

def _gen_spiral(rng):
    if rng.random() < 0.1:
        m, n = rng.randint(20, 50), rng.randint(20, 50)
    else:
        m, n = rng.randint(1, 8), rng.randint(1, 8)
    k = rng.randint(1, m * n)
    return (m, n, _rand_list(rng, k, k, 0, 1000))


P(
    "Spiral Matrix IV",
    difficulty="medium",
    tags=["Array", "Linked List", "Matrix", "Simulation"],
    companies=["Microsoft", "Amazon"],
    description="""You are given two integers m and n and the head of a singly linked list of non-negative integers.

Create an m x n grid and write the list values into it, in list order, along a clockwise spiral that starts at the top-left cell and first moves to the right: go right until you hit the border or a filled cell, then turn down, then left, then up, and so on. Every cell that receives no value holds -1.

Return the grid.

Constraints:
- 1 <= m, n <= 50
- The list has between 1 and m * n nodes.
- 0 <= Node.val <= 1000""",
    fn="spiralMatrix",
    params=[("m", "int"), ("n", "int"), ("head", "ListNode")],
    returns="int[][]",
    examples=[(3, 4, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]), (2, 2, [7, 0, 5, 3]), (1, 5, [8, 2])],
    example_notes=[
        "The spiral covers the first row, the right column, the bottom row from right to left, then turns up; the last two cells stay -1.",
        "",
        "",
    ],
    cases=[(1, 1, [0]), (4, 1, [1, 2, 3]), (1, 4, [4, 3, 2, 1]), (3, 3, [1, 2, 3, 4, 5, 6, 7, 8, 9]),
           (4, 4, [5] * 16), (5, 3, [1000, 0, 1000, 0, 1000, 0, 1000])],
    gen=_gen_spiral,
    hints=[
        "Start with every cell set to -1; the values are non-negative, so -1 also marks a cell as still empty.",
        "Keep the current cell and a direction (right, down, left, up). Before stepping, check whether the next cell is outside the grid or already filled.",
        "When the next cell is blocked, turn clockwise once; it is always free while values remain.",
    ],
    approach={
        "title": "Direction Simulation",
        "pattern": "Matrix spiral traversal driven by a direction vector.",
        "intuition": "A spiral is just walking straight and turning right whenever the way ahead is blocked by the border or by a cell already written.",
        "algorithm": "Fill the grid with -1. r = c = 0, direction = right. For each list value: write it at (r, c); if more values follow, look at the next cell in the current direction; if it is outside or not -1, turn clockwise; step to the next cell.",
        "complexity": "Time O(m * n) to create the grid, space O(1) besides the output.",
        "time": "O(m * n)",
        "space": "O(1)",
    },
    edge_cases="A single row or single column; a list shorter than the grid (rest stays -1); a list that fills every cell.",
    pitfalls="Turning after the last value even when no cell is free (index out of range); using 0 as the empty marker although 0 is a valid value.",
    solutions={
        "python": '''
def spiralMatrix(m: int, n: int, head: Optional[ListNode]) -> List[List[int]]:
    grid = [[-1] * n for _ in range(m)]
    dr, dc = (0, 1, 0, -1), (1, 0, -1, 0)  # right, down, left, up
    r = c = d = 0
    cur = head
    while cur:
        grid[r][c] = cur.val
        cur = cur.next
        if not cur:
            break
        nr, nc = r + dr[d], c + dc[d]
        if not (0 <= nr < m and 0 <= nc < n) or grid[nr][nc] != -1:
            d = (d + 1) % 4  # blocked: turn clockwise
            nr, nc = r + dr[d], c + dc[d]
        r, c = nr, nc
    return grid
''',
        "javascript": '''
function spiralMatrix(m, n, head) {
    const grid = Array.from({ length: m }, () => new Array(n).fill(-1));
    const dr = [0, 1, 0, -1], dc = [1, 0, -1, 0]; // right, down, left, up
    let r = 0, c = 0, d = 0;
    for (let cur = head; cur; cur = cur.next) {
        grid[r][c] = cur.val;
        if (!cur.next) break;
        let nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr][nc] !== -1) {
            d = (d + 1) % 4; // blocked: turn clockwise
            nr = r + dr[d];
            nc = c + dc[d];
        }
        r = nr;
        c = nc;
    }
    return grid;
}
''',
        "java": '''
class Solution {
    public int[][] spiralMatrix(int m, int n, ListNode head) {
        int[][] grid = new int[m][n];
        for (int[] row : grid) Arrays.fill(row, -1);
        int[] dr = {0, 1, 0, -1}, dc = {1, 0, -1, 0}; // right, down, left, up
        int r = 0, c = 0, d = 0;
        for (ListNode cur = head; cur != null; cur = cur.next) {
            grid[r][c] = cur.val;
            if (cur.next == null) break;
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr][nc] != -1) {
                d = (d + 1) % 4; // blocked: turn clockwise
                nr = r + dr[d];
                nc = c + dc[d];
            }
            r = nr;
            c = nc;
        }
        return grid;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> spiralMatrix(int m, int n, ListNode* head) {
        vector<vector<int>> grid(m, vector<int>(n, -1));
        const int dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0}; // right, down, left, up
        int r = 0, c = 0, d = 0;
        for (ListNode* cur = head; cur; cur = cur->next) {
            grid[r][c] = cur->val;
            if (!cur->next) break;
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr][nc] != -1) {
                d = (d + 1) % 4; // blocked: turn clockwise
                nr = r + dr[d];
                nc = c + dc[d];
            }
            r = nr;
            c = nc;
        }
        return grid;
    }
};
''',
        "c": '''
int** spiralMatrix(int m, int n, struct ListNode* head, int* returnSize, int** returnColumnSizes) {
    int** grid = malloc(sizeof(int*) * m);
    *returnColumnSizes = malloc(sizeof(int) * m);
    for (int i = 0; i < m; i++) {
        grid[i] = malloc(sizeof(int) * n);
        for (int j = 0; j < n; j++) grid[i][j] = -1;
        (*returnColumnSizes)[i] = n;
    }
    *returnSize = m;
    const int dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0}; /* right, down, left, up */
    int r = 0, c = 0, d = 0;
    for (struct ListNode* cur = head; cur; cur = cur->next) {
        grid[r][c] = cur->val;
        if (!cur->next) break;
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr][nc] != -1) {
            d = (d + 1) % 4; /* blocked: turn clockwise */
            nr = r + dr[d];
            nc = c + dc[d];
        }
        r = nr;
        c = nc;
    }
    return grid;
}
''',
        "go": '''
func spiralMatrix(m int, n int, head *ListNode) [][]int {
    grid := make([][]int, m)
    for i := range grid {
        grid[i] = make([]int, n)
        for j := range grid[i] {
            grid[i][j] = -1
        }
    }
    dr, dc := [4]int{0, 1, 0, -1}, [4]int{1, 0, -1, 0} // right, down, left, up
    r, c, d := 0, 0, 0
    for cur := head; cur != nil; cur = cur.Next {
        grid[r][c] = cur.Val
        if cur.Next == nil {
            break
        }
        nr, nc := r+dr[d], c+dc[d]
        if nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr][nc] != -1 {
            d = (d + 1) % 4 // blocked: turn clockwise
            nr, nc = r+dr[d], c+dc[d]
        }
        r, c = nr, nc
    }
    return grid
}
''',
        "csharp": '''
public class Solution {
    public int[][] spiralMatrix(int m, int n, ListNode head) {
        int[][] grid = new int[m][];
        for (int i = 0; i < m; i++) {
            grid[i] = new int[n];
            Array.Fill(grid[i], -1);
        }
        int[] dr = { 0, 1, 0, -1 }, dc = { 1, 0, -1, 0 }; // right, down, left, up
        int r = 0, c = 0, d = 0;
        for (ListNode cur = head; cur != null; cur = cur.next) {
            grid[r][c] = cur.val;
            if (cur.next == null) break;
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr][nc] != -1) {
                d = (d + 1) % 4; // blocked: turn clockwise
                nr = r + dr[d];
                nc = c + dc[d];
            }
            r = nr;
            c = nc;
        }
        return grid;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Linked List in Binary Tree
# ---------------------------------------------------------------------------------------------

def _rand_tree(rng, size, lo, hi):
    """Random binary tree as a level-order list with None for missing children."""
    out = [rng.randint(lo, hi)]
    made = 1
    while made < size:
        if rng.random() < 0.75:
            out.append(rng.randint(lo, hi))
            made += 1
        else:
            out.append(None)
    return out


def _tree_children(vals):
    """For a level-order list, return {index: (left_index or None, right_index or None)} of real nodes."""
    kids = {0: [None, None]}
    queue, head, i = [0], 0, 1
    while head < len(queue) and i < len(vals):
        node = queue[head]
        head += 1
        for side in (0, 1):
            if i < len(vals) and vals[i] is not None:
                kids[node][side] = i
                kids[i] = [None, None]
                queue.append(i)
            i += 1
    return kids


def _gen_subpath(rng):
    hi = rng.choice([2, 3, 5])
    size = rng.randint(200, 1000) if rng.random() < 0.1 else rng.randint(1, 60)
    vals = _rand_tree(rng, size, 1, hi)
    if rng.random() < 0.6:
        kids = _tree_children(vals)
        t = rng.choice(sorted(kids))
        path = [vals[t]]
        want = rng.randint(1, 8)
        while len(path) < want:
            nxt = [k for k in kids[t] if k is not None]
            if not nxt:
                break
            t = rng.choice(nxt)
            path.append(vals[t])
        if len(path) > 1 and rng.random() < 0.3:
            path[-1] = path[-1] % hi + 1  # likely breaks the match
        return (path, vals)
    return (_rand_list(rng, 1, 6, 1, hi), vals)


def _left_chain(n, v):
    out = [v]
    for _ in range(n - 1):
        out += [v, None]
    return out


P(
    "Linked List in Binary Tree",
    difficulty="medium",
    tags=["Linked List", "Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Google"],
    description="""You are given the head of a singly linked list and the root of a binary tree.

Return true if the sequence of list values, from head to the last node, can be read along some downward path in the tree: the path may start at any tree node and each next step goes from a node to one of its children. Otherwise return false.

Constraints:
- The tree has between 1 and 1000 nodes.
- The list has between 1 and 50 nodes.
- 1 <= Node.val <= 100 for both the list and the tree.""",
    fn="isSubPath",
    params=[("head", "ListNode"), ("root", "TreeNode")],
    returns="bool",
    examples=[([2, 5, 3], [1, 2, 7, 5, None, None, 2, 3, 4]), ([7, 1], [7, 3, 1]), ([4], [6, 4, 9])],
    example_notes=[
        "Start at the 2 below the root, go to its child 5, then to 3.",
        "1 is a child of 3, not of 7, so 7 -> 1 is not a downward path.",
        "",
    ],
    cases=[([1], [1]), ([2], [1]), ([1, 1, 1, 2], _left_chain(300, 1) + [2]),
           ([1, 1, 1, 2], _left_chain(300, 1)), ([5, 6], [5, None, 6]), ([3, 3], [3, 4, 3, None, None, 3]),
           ([1, 2, 1, 2, 1, 3], [1, 2, None, 1, None, 2, None, 1, None, 2, None, 1, None, 3])],
    gen=_gen_subpath,
    hints=[
        "Split the problem in two: can the list be matched starting exactly at a given tree node, and which tree nodes should be tried as starting points?",
        "Matching from a fixed node is a short recursion: the values must agree, then the rest of the list must match from the left or the right child.",
        "Try every tree node as a start. A failed attempt from one node says nothing about its children, so restart the match there with the full list.",
    ],
    approach={
        "title": "DFS with a Match Check at Every Node",
        "pattern": "Tree traversal combined with a second, bounded traversal from each node.",
        "intuition": "A downward path starts at some node; for each candidate start, following the list either succeeds within at most L steps or fails early.",
        "algorithm": "match(l, t): if l is null return true; if t is null or t.val != l.val return false; return match(l.next, t.left) or match(l.next, t.right). Visit every tree node t (DFS or with a stack) and return true as soon as match(head, t) is true; otherwise false.",
        "complexity": "Time O(N * min(L, H)) for N tree nodes, list length L and tree height H; space O(H + L) for recursion.",
        "time": "O(N * min(L, H))",
        "space": "O(H + L)",
    },
    edge_cases="A one-node list; the match starting at the root; a long chain where the mismatch only appears at the end of the list.",
    pitfalls="Continuing a partial match into a child after a mismatch instead of restarting from the head of the list; allowing the path to go back up or across siblings.",
    solutions={
        "python": '''
def isSubPath(head: Optional[ListNode], root: Optional[TreeNode]) -> bool:
    def match(lnode, tnode) -> bool:  # depth bounded by the list length
        if lnode is None:
            return True
        if tnode is None or tnode.val != lnode.val:
            return False
        return match(lnode.next, tnode.left) or match(lnode.next, tnode.right)

    stack = [root] if root else []
    while stack:  # try every tree node as the start of the path
        t = stack.pop()
        if match(head, t):
            return True
        if t.left:
            stack.append(t.left)
        if t.right:
            stack.append(t.right)
    return False
''',
        "javascript": '''
function isSubPath(head, root) {
    const match = (l, t) => {
        if (!l) return true;
        if (!t || t.val !== l.val) return false;
        return match(l.next, t.left) || match(l.next, t.right);
    };
    const stack = root ? [root] : [];
    while (stack.length) { // try every tree node as the start of the path
        const t = stack.pop();
        if (match(head, t)) return true;
        if (t.left) stack.push(t.left);
        if (t.right) stack.push(t.right);
    }
    return false;
}
''',
        "java": '''
class Solution {
    private boolean match(ListNode l, TreeNode t) {
        if (l == null) return true;
        if (t == null || t.val != l.val) return false;
        return match(l.next, t.left) || match(l.next, t.right);
    }

    public boolean isSubPath(ListNode head, TreeNode root) {
        Deque<TreeNode> stack = new ArrayDeque<>();
        if (root != null) stack.push(root);
        while (!stack.isEmpty()) { // try every tree node as the start of the path
            TreeNode t = stack.pop();
            if (match(head, t)) return true;
            if (t.left != null) stack.push(t.left);
            if (t.right != null) stack.push(t.right);
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
    bool match(ListNode* l, TreeNode* t) {
        if (!l) return true;
        if (!t || t->val != l->val) return false;
        return match(l->next, t->left) || match(l->next, t->right);
    }

public:
    bool isSubPath(ListNode* head, TreeNode* root) {
        vector<TreeNode*> stack;
        if (root) stack.push_back(root);
        while (!stack.empty()) { // try every tree node as the start of the path
            TreeNode* t = stack.back();
            stack.pop_back();
            if (match(head, t)) return true;
            if (t->left) stack.push_back(t->left);
            if (t->right) stack.push_back(t->right);
        }
        return false;
    }
};
''',
        "c": '''
static bool match_from(struct ListNode* l, struct TreeNode* t) {
    if (!l) return true;
    if (!t || t->val != l->val) return false;
    return match_from(l->next, t->left) || match_from(l->next, t->right);
}

bool isSubPath(struct ListNode* head, struct TreeNode* root) {
    if (!root) return false;
    /* try every tree node as the start of the path */
    return match_from(head, root) || isSubPath(head, root->left) || isSubPath(head, root->right);
}
''',
        "go": '''
func matchFrom(l *ListNode, t *TreeNode) bool {
    if l == nil {
        return true
    }
    if t == nil || t.Val != l.Val {
        return false
    }
    return matchFrom(l.Next, t.Left) || matchFrom(l.Next, t.Right)
}

func isSubPath(head *ListNode, root *TreeNode) bool {
    stack := []*TreeNode{}
    if root != nil {
        stack = append(stack, root)
    }
    for len(stack) > 0 { // try every tree node as the start of the path
        t := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if matchFrom(head, t) {
            return true
        }
        if t.Left != nil {
            stack = append(stack, t.Left)
        }
        if t.Right != nil {
            stack = append(stack, t.Right)
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    private bool Match(ListNode l, TreeNode t) {
        if (l == null) return true;
        if (t == null || t.val != l.val) return false;
        return Match(l.next, t.left) || Match(l.next, t.right);
    }

    public bool isSubPath(ListNode head, TreeNode root) {
        var stack = new Stack<TreeNode>();
        if (root != null) stack.Push(root);
        while (stack.Count > 0) { // try every tree node as the start of the path
            TreeNode t = stack.Pop();
            if (Match(head, t)) return true;
            if (t.left != null) stack.Push(t.left);
            if (t.right != null) stack.Push(t.right);
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Delete Nodes From Linked List Present in Array
# ---------------------------------------------------------------------------------------------

def _gen_listed(rng):
    big = rng.random() < 0.1
    hi = rng.choice([10, 100, 100000])
    nums = _rand_list(rng, 1, 2000 if big else 10, 1, hi)
    vals = _rand_list(rng, 1000 if big else 1, 2000 if big else 30, 1, hi)
    return (nums, vals)


P(
    "Delete Nodes From Linked List Present in Array",
    difficulty="medium",
    tags=["Array", "Hash Table", "Linked List"],
    companies=["Google", "Amazon"],
    description="""You are given an integer array nums and the head of a singly linked list.

Remove every node whose value appears anywhere in nums, keep the other nodes in their original order, and return the head of the resulting list. If no node is left, return an empty list.

Constraints:
- 1 <= nums.length <= 2000
- The list has between 1 and 2000 nodes.
- 1 <= nums[i], Node.val <= 10^5
- nums may contain repeated values.""",
    fn="deleteListedValues",
    params=[("nums", "int[]"), ("head", "ListNode")],
    returns="ListNode",
    examples=[([3, 8], [8, 1, 3, 5, 8]), ([2], [4, 6, 9]), ([1, 7], [7, 1, 7])],
    example_notes=["Both 8s and the 3 are removed.", "2 is not in the list, so nothing changes.", "Every node is removed."],
    cases=[([1], [1]), ([5], [1]), ([100000, 1], [1, 2, 100000, 3]), ([4, 4, 4], [4, 5, 4, 6]),
           ([9, 8, 7], [6, 7, 8, 9, 10]), ([2, 3], [1, 1, 2, 2, 3, 3, 1])],
    gen=_gen_listed,
    hints=[
        "Checking each node against the whole array costs O(n * k). How can a membership test be made O(1)?",
        "Put the values of nums into a hash set first.",
        "Use a dummy node before head and unlink the next node whenever its value is in the set; only advance when you keep a node.",
    ],
    approach={
        "title": "Hash Set and a Dummy Node",
        "pattern": "Linked list filtering with constant-time membership tests.",
        "intuition": "Whether a node is deleted depends only on its own value, so one pass with a fast lookup is enough; a dummy node removes the special case of deleting the head.",
        "algorithm": "Build a set from nums. prev = dummy (dummy.next = head). While prev.next exists: if its value is in the set, set prev.next = prev.next.next; otherwise prev = prev.next. Return dummy.next.",
        "complexity": "Time O(k + n) for k = nums.length and n list nodes, space O(k).",
        "time": "O(k + n)",
        "space": "O(k)",
    },
    edge_cases="Every node removed; the head removed; repeated values in nums; values of nums missing from the list.",
    pitfalls="Advancing prev after unlinking a node, which skips the following node; scanning nums for every node (quadratic).",
    solutions={
        "python": '''
def deleteListedValues(nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
    banned = set(nums)
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next:
        if prev.next.val in banned:
            prev.next = prev.next.next  # unlink, stay on prev
        else:
            prev = prev.next
    return dummy.next
''',
        "javascript": '''
function deleteListedValues(nums, head) {
    const banned = new Set(nums);
    const dummy = new ListNode(0, head);
    let prev = dummy;
    while (prev.next) {
        if (banned.has(prev.next.val)) prev.next = prev.next.next; // unlink, stay on prev
        else prev = prev.next;
    }
    return dummy.next;
}
''',
        "java": '''
class Solution {
    public ListNode deleteListedValues(int[] nums, ListNode head) {
        Set<Integer> banned = new HashSet<>();
        for (int x : nums) banned.add(x);
        ListNode dummy = new ListNode(0, head), prev = dummy;
        while (prev.next != null) {
            if (banned.contains(prev.next.val)) prev.next = prev.next.next; // unlink, stay on prev
            else prev = prev.next;
        }
        return dummy.next;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* deleteListedValues(vector<int>& nums, ListNode* head) {
        unordered_set<int> banned(nums.begin(), nums.end());
        ListNode dummy(0, head);
        ListNode* prev = &dummy;
        while (prev->next) {
            if (banned.count(prev->next->val)) prev->next = prev->next->next; // unlink, stay on prev
            else prev = prev->next;
        }
        return dummy.next;
    }
};
''',
        "c": '''
struct ListNode* deleteListedValues(int* nums, int numsSize, struct ListNode* head) {
    bool* banned = calloc(100001, sizeof(bool)); /* values are in [1, 10^5] */
    for (int i = 0; i < numsSize; i++) banned[nums[i]] = true;
    struct ListNode dummy;
    dummy.next = head;
    struct ListNode* prev = &dummy;
    while (prev->next) {
        if (banned[prev->next->val]) prev->next = prev->next->next; /* unlink, stay on prev */
        else prev = prev->next;
    }
    free(banned);
    return dummy.next;
}
''',
        "go": '''
func deleteListedValues(nums []int, head *ListNode) *ListNode {
    banned := make(map[int]bool, len(nums))
    for _, x := range nums {
        banned[x] = true
    }
    dummy := &ListNode{Next: head}
    prev := dummy
    for prev.Next != nil {
        if banned[prev.Next.Val] {
            prev.Next = prev.Next.Next // unlink, stay on prev
        } else {
            prev = prev.Next
        }
    }
    return dummy.Next
}
''',
        "csharp": '''
public class Solution {
    public ListNode deleteListedValues(int[] nums, ListNode head) {
        var banned = new HashSet<int>(nums);
        ListNode dummy = new ListNode(0, head), prev = dummy;
        while (prev.next != null) {
            if (banned.Contains(prev.next.val)) prev.next = prev.next.next; // unlink, stay on prev
            else prev = prev.next;
        }
        return dummy.next;
    }
}
''',
    },
)
