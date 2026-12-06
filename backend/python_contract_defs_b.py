"""Python contracts, part B (see python_contracts.py)."""
from python_contracts import C

C(
    "Insert Interval",
    starter=r"""
def insert(intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
    # Write your code here
    return []
""",
    main=r"""
intervals = _drv_pairs(_drv_ints(_drv_line(L, 0)))
newInterval = [0, 0]
nv = _drv_ints(_drv_line(L, 1))
if len(nv) >= 2:
    newInterval = nv[:2]
print(_drv_rows(insert(intervals, newInterval)))
""",
    solution=r"""
def insert(intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
    start, end = newInterval
    result = []
    i, n = 0, len(intervals)
    # 1. Intervals that end before the new one starts.
    while i < n and intervals[i][1] < start:
        result.append(intervals[i])
        i += 1
    # 2. Intervals that overlap the new one are absorbed into it.
    while i < n and intervals[i][0] <= end:
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    result.append([start, end])
    # 3. Intervals that start after the new one ends.
    result.extend(intervals[i:])
    return result
""",
    approaches={0: r"""
def insert(intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
    # Put the new interval at its place in the list (ordered by start)...
    position = 0
    while position < len(intervals) and intervals[position][0] <= newInterval[0]:
        position += 1
    everything = intervals[:position] + [newInterval] + intervals[position:]
    # ...then walk the list once more and merge neighbours that overlap.
    merged = []
    for start, end in everything:
        if merged and start <= merged[-1][1] and merged[-1][0] <= end:
            merged[-1] = [min(merged[-1][0], start), max(merged[-1][1], end)]
        else:
            merged.append([start, end])
    return merged
"""},
)

C(
    "Invert Binary Tree",
    needs=("TreeNode",),
    starter=r"""
def invertBinaryTree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    # Write your code here
    return root
""",
    main=r"""
res = invertBinaryTree(_drv_tree(data))
# Printed as the values in level order (missing children are skipped).
out = []
queue = [res] if res is not None else []
head = 0
while head < len(queue) and len(out) < 200000:
    node = queue[head]
    head += 1
    out.append(node.val)
    if node.left is not None:
        queue.append(node.left)
    if node.right is not None:
        queue.append(node.right)
print(_drv_join(out))
""",
    solution=r"""
def invertBinaryTree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    # Level by level: swap the two children of every node.
    queue = deque([root] if root else [])
    while queue:
        node = queue.popleft()
        node.left, node.right = node.right, node.left
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return root
""",
    approaches={0: r"""
def invertBinaryTree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if not root:
        return None
    # Invert both subtrees, then swap them.
    left = invertBinaryTree(root.left)
    right = invertBinaryTree(root.right)
    root.left, root.right = right, left
    return root
"""},
)

C(
    "K Closest Points to Origin",
    starter=r"""
def kClosestPointsToOrigin(points: List[List[int]], k: int) -> List[List[int]]:
    # Write your code here
    return []
""",
    main=r"""
if len(L) >= 2:
    points = _drv_pairs(_drv_ints(_drv_line(L, 0)))
    k = _drv_int(_drv_line(L, 1))
else:
    flat, k = _drv_split_last(_drv_ints(data))
    points = _drv_pairs(flat)
res = kClosestPointsToOrigin(points, min(k, len(points)))
if res is None:
    print("None")
    return
# Any order is accepted: printed closest first (ties by x, then y).
ordered = sorted(res, key=lambda p: (p[0] * p[0] + p[1] * p[1], p[0], p[1]))
print(_drv_rows(ordered))
""",
    solution=r"""
def kClosestPointsToOrigin(points: List[List[int]], k: int) -> List[List[int]]:
    if k <= 0:
        return []
    # Max-heap (negated distance) holding the k closest points seen so far.
    heap = []
    for x, y in points:
        dist = x * x + y * y
        if len(heap) < k:
            heappush(heap, (-dist, x, y))
        elif -heap[0][0] > dist:
            # Closer than the farthest point we kept: swap them.
            heapreplace(heap, (-dist, x, y))
    return [[x, y] for _, x, y in heap]
""",
    approaches={0: r"""
def kClosestPointsToOrigin(points: List[List[int]], k: int) -> List[List[int]]:
    # Sort every point by its squared distance and take the first k.
    ordered = sorted(points, key=lambda p: p[0] * p[0] + p[1] * p[1])
    return ordered[:max(k, 0)]
"""},
)

C(
    "Kth Largest Element in an Array",
    starter=r"""
def kthLargestElementInAnArray(nums: List[int], k: int) -> int:
    # Write your code here
    return 0
""",
    main=r"""
nums, k = _drv_split_last(_drv_ints(data))
print(kthLargestElementInAnArray(nums, k))
""",
    solution=r"""
def kthLargestElementInAnArray(nums: List[int], k: int) -> int:
    # Min-heap with the k largest values seen so far; its root is the kth largest.
    heap = []
    for num in nums:
        if len(heap) < k:
            heappush(heap, num)
        elif num > heap[0]:
            heapreplace(heap, num)
    return heap[0]
""",
    approaches={0: r"""
def kthLargestElementInAnArray(nums: List[int], k: int) -> int:
    # Sort in descending order and read position k - 1.
    return sorted(nums, reverse=True)[k - 1]
"""},
)

C(
    "LRU Cache",
    starter=r"""
class LRUCache:
    def __init__(self, capacity: int):
        # Initialize your data structure here
        pass

    def get(self, key: int) -> int:
        # Write your code here (return -1 when the key is missing)
        return -1

    def put(self, key: int, value: int) -> None:
        # Write your code here
        pass
""",
    main=r"""
t = _drv_toks(data)
if not t:
    print("0")
    return
cache = LRUCache(_drv_int(t[0]))
out = []
i = 1
while i < len(t):
    if t[i] == "put" and i + 2 < len(t):
        cache.put(_drv_int(t[i + 1]), _drv_int(t[i + 2]))
        i += 3
    elif t[i] == "get" and i + 1 < len(t):
        out.append(str(cache.get(_drv_int(t[i + 1]))))
        i += 2
    else:
        i += 1
print(" ".join(out))
""",
    solution=r"""
class DLinkedNode:
    def __init__(self, key: int = 0, value: int = 0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    # Hash map (key -> node) + doubly linked list ordered from most to least recently used.
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.nodes = {}
        self.head = DLinkedNode()  # sentinel before the most recently used node
        self.tail = DLinkedNode()  # sentinel after the least recently used node
        self.head.next = self.tail
        self.tail.prev = self.head

    def _unlink(self, node: DLinkedNode) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _push_front(self, node: DLinkedNode) -> None:
        node.prev, node.next = self.head, self.head.next
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        node = self.nodes.get(key)
        if node is None:
            return -1
        # A read makes the key the most recently used one.
        self._unlink(node)
        self._push_front(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        node = self.nodes.get(key)
        if node is not None:
            node.value = value
            self._unlink(node)
            self._push_front(node)
            return
        if self.capacity <= 0:
            return
        if len(self.nodes) >= self.capacity:
            # Evict the least recently used key (the node right before the tail sentinel).
            lru = self.tail.prev
            self._unlink(lru)
            del self.nodes[lru.key]
        node = DLinkedNode(key, value)
        self.nodes[key] = node
        self._push_front(node)
""",
    approaches={0: r"""
class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.items = []  # [key, value] pairs, least recently used first

    def _find(self, key: int) -> int:
        for i, item in enumerate(self.items):
            if item[0] == key:
                return i
        return -1

    def get(self, key: int) -> int:
        i = self._find(key)
        if i == -1:
            return -1
        # Move the pair to the end: it is now the most recently used.
        item = self.items.pop(i)
        self.items.append(item)
        return item[1]

    def put(self, key: int, value: int) -> None:
        i = self._find(key)
        if i != -1:
            self.items.pop(i)
        elif self.capacity <= 0:
            return
        elif len(self.items) >= self.capacity:
            self.items.pop(0)  # evict the least recently used pair
        self.items.append([key, value])
"""},
)

C(
    "Largest Rectangle in Histogram",
    starter=r"""
def largestRectangleInHistogram(heights: List[int]) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(largestRectangleInHistogram(_drv_ints(data)))
""",
    solution=r"""
def largestRectangleInHistogram(heights: List[int]) -> int:
    best = 0
    stack = []  # indexes of bars with increasing heights
    # A final bar of height 0 flushes everything that is still on the stack.
    for i, h in enumerate(heights + [0]):
        while stack and heights[stack[-1]] >= h:
            height = heights[stack.pop()]
            # The popped bar extends from the bar below it on the stack up to i - 1.
            left = stack[-1] + 1 if stack else 0
            best = max(best, height * (i - left))
        stack.append(i)
    return best
""",
    approaches={0: r"""
def largestRectangleInHistogram(heights: List[int]) -> int:
    best = 0
    for i in range(len(heights)):
        # Extend the rectangle to the right, keeping the lowest bar seen so far.
        lowest = heights[i]
        for j in range(i, len(heights)):
            lowest = min(lowest, heights[j])
            best = max(best, lowest * (j - i + 1))
    return best
"""},
)

C(
    "Letter Combinations of a Phone Number",
    starter=r"""
def letterCombinationsOfAPhoneNumber(digits: str) -> List[str]:
    # Write your code here
    return []
""",
    main=r"""
res = letterCombinationsOfAPhoneNumber(_drv_line(L, 0).strip())
print("None" if res is None else "\n".join(res))
""",
    solution=r"""
def letterCombinationsOfAPhoneNumber(digits: str) -> List[str]:
    if not digits:
        return []
    letters = {
        "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
    }
    result = []
    path = []

    def backtrack(i: int) -> None:
        if i == len(digits):
            result.append("".join(path))
            return
        for ch in letters.get(digits[i], ""):
            path.append(ch)
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return result
""",
    approaches={0: r"""
def letterCombinationsOfAPhoneNumber(digits: str) -> List[str]:
    if not digits:
        return []
    letters = {
        "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
    }
    # Grow the list digit by digit: every partial word gets every letter of the next digit.
    combos = [""]
    for digit in digits:
        combos = [prefix + ch for prefix in combos for ch in letters.get(digit, "")]
    return combos
"""},
)

C(
    "Linked List Cycle",
    needs=("ListNode",),
    starter=r"""
def linkedListCycle(head: Optional[ListNode]) -> bool:
    # Write your code here
    return False
""",
    main=r"""
# Line 1: node values. Line 2: index (0-based) the tail links back to, or -1 for no cycle.
vals = _drv_ints(_drv_line(L, 0))
pos = -1
if len(L) > 1 and L[1].strip() != "":
    pos = _drv_int(L[1])
head = _drv_list(vals)
if 0 <= pos < len(vals):
    target = head
    for _ in range(pos):
        target = target.next
    tail = head
    while tail.next is not None:
        tail = tail.next
    tail.next = target
print(_drv_b(linkedListCycle(head)))
""",
    solution=r"""
def linkedListCycle(head: Optional[ListNode]) -> bool:
    # Floyd's tortoise and hare: the fast pointer catches the slow one only inside a cycle.
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
""",
    approaches={0: r"""
def linkedListCycle(head: Optional[ListNode]) -> bool:
    # Remember every node we walked over; meeting one again means there is a cycle.
    visited = []
    node = head
    while node:
        if any(node is seen for seen in visited):
            return True
        visited.append(node)
        node = node.next
    return False
"""},
)

C(
    "Longest Common Subsequence",
    starter=r"""
def longestCommonSubsequence(text1: str, text2: str) -> int:
    # Write your code here
    return 0
""",
    main=r"""
t = _drv_toks(data) + ["", ""]
print(longestCommonSubsequence(t[0], t[1]))
""",
    solution=r"""
def longestCommonSubsequence(text1: str, text2: str) -> int:
    # prev[j] = LCS length of the processed prefix of text1 and text2[:j].
    prev = [0] * (len(text2) + 1)
    for a in text1:
        cur = [0]
        for j, b in enumerate(text2, 1):
            if a == b:
                cur.append(prev[j - 1] + 1)        # extend the common subsequence
            else:
                cur.append(max(prev[j], cur[j - 1]))  # drop a character from one side
        prev = cur
    return prev[-1]
""",
    approaches={0: r"""
def longestCommonSubsequence(text1: str, text2: str) -> int:
    # Try both choices at every pair of positions; remembering the answers keeps the recursion fast.
    @lru_cache(maxsize=None)
    def solve(i: int, j: int) -> int:
        if i == len(text1) or j == len(text2):
            return 0
        if text1[i] == text2[j]:
            return 1 + solve(i + 1, j + 1)
        return max(solve(i + 1, j), solve(i, j + 1))

    return solve(0, 0)
"""},
)

C(
    "Longest Increasing Subsequence",
    starter=r"""
def longestIncreasingSubsequence(nums: List[int]) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(longestIncreasingSubsequence(_drv_ints(_drv_line(L, 0))))
""",
    solution=r"""
def longestIncreasingSubsequence(nums: List[int]) -> int:
    # tails[k] = smallest possible last value of an increasing subsequence of length k + 1.
    tails = []
    for num in nums:
        i = bisect_left(tails, num)
        if i == len(tails):
            tails.append(num)   # num extends the longest subsequence found so far
        else:
            tails[i] = num      # num is a better (smaller) ending for length i + 1
    return len(tails)
""",
    approaches={0: r"""
def longestIncreasingSubsequence(nums: List[int]) -> int:
    n = len(nums)
    # best[i] = length of the longest increasing subsequence that ends at position i.
    best = [1] * n
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                best[i] = max(best[i], best[j] + 1)
    return max(best, default=0)
"""},
)

C(
    "Longest Repeating Character Replacement",
    starter=r"""
def longestRepeatingCharacterReplacement(s: str, k: int) -> int:
    # Write your code here
    return 0
""",
    main=r"""
s = _drv_line(L, 0)
k = _drv_int(_drv_line(L, 1))
print(longestRepeatingCharacterReplacement(s, k))
""",
    solution=r"""
def longestRepeatingCharacterReplacement(s: str, k: int) -> int:
    counts = defaultdict(int)
    left = 0
    most = 0   # highest count of a single character inside any window so far
    best = 0
    for right, ch in enumerate(s):
        counts[ch] += 1
        most = max(most, counts[ch])
        # The window is valid when everything except the most common character fits in k replacements.
        if (right - left + 1) - most > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best
""",
    approaches={0: r"""
def longestRepeatingCharacterReplacement(s: str, k: int) -> int:
    best = 0
    for i in range(len(s)):
        counts = defaultdict(int)
        most = 0
        # Grow the substring that starts at i while it can still be fixed with k replacements.
        for j in range(i, len(s)):
            counts[s[j]] += 1
            most = max(most, counts[s[j]])
            if (j - i + 1) - most <= k:
                best = max(best, j - i + 1)
    return best
"""},
)

C(
    "Lowest Common Ancestor of a BST",
    needs=("TreeNode",),
    starter=r"""
def lowestCommonAncestorOfABst(root: Optional[TreeNode], p: TreeNode, q: TreeNode) -> Optional[TreeNode]:
    # Write your code here
    return None
""",
    main=r"""
# Line 1: BST in level order. Line 2: value of p. Line 3: value of q.
root = _drv_tree(_drv_line(L, 0))
pv, qv = _drv_int(_drv_line(L, 1)), _drv_int(_drv_line(L, 2))
p = _drv_find_node(root, pv) or TreeNode(pv)
q = _drv_find_node(root, qv) or TreeNode(qv)
res = lowestCommonAncestorOfABst(root, p, q)
print("None" if res is None else res.val)
""",
    solution=r"""
def lowestCommonAncestorOfABst(root: Optional[TreeNode], p: TreeNode, q: TreeNode) -> Optional[TreeNode]:
    low, high = min(p.val, q.val), max(p.val, q.val)
    node = root
    while node:
        if high < node.val:
            node = node.left      # both targets are in the left subtree
        elif low > node.val:
            node = node.right     # both targets are in the right subtree
        else:
            return node           # the targets split here (or one of them is this node)
    return None
""",
    approaches={0: r"""
def lowestCommonAncestorOfABst(root: Optional[TreeNode], p: TreeNode, q: TreeNode) -> Optional[TreeNode]:
    # Path from the root towards a value, following the BST ordering.
    def path_to(value: int) -> List[TreeNode]:
        path = []
        node = root
        while node:
            path.append(node)
            if value == node.val:
                break
            node = node.left if value < node.val else node.right
        return path

    # The last node shared by both paths is the lowest common ancestor.
    ancestor = None
    for a, b in zip(path_to(p.val), path_to(q.val)):
        if a is not b:
            break
        ancestor = a
    return ancestor
"""},
)

C(
    "Maximum Depth of Binary Tree",
    needs=("TreeNode",),
    starter=r"""
def maximumDepthOfBinaryTree(root: Optional[TreeNode]) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(maximumDepthOfBinaryTree(_drv_tree(data)))
""",
    solution=r"""
def maximumDepthOfBinaryTree(root: Optional[TreeNode]) -> int:
    # Breadth-first: count how many levels the tree has.
    depth = 0
    queue = deque([root] if root else [])
    while queue:
        depth += 1
        for _ in range(len(queue)):
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return depth
""",
    approaches={0: r"""
def maximumDepthOfBinaryTree(root: Optional[TreeNode]) -> int:
    if not root:
        return 0
    # The depth of a tree is one more than the depth of its deeper subtree.
    return 1 + max(maximumDepthOfBinaryTree(root.left), maximumDepthOfBinaryTree(root.right))
"""},
)

C(
    "Maximum Product of Word Lengths",
    starter=r"""
def maximumProductOfWordLengths(words: List[str]) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(maximumProductOfWordLengths(_drv_toks(data)))
""",
    solution=r"""
def maximumProductOfWordLengths(words: List[str]) -> int:
    # One bitmask per word: bit i is set when the word contains the i-th distinct character.
    bit_of = {}
    masks = []
    for word in words:
        mask = 0
        for ch in word:
            mask |= 1 << bit_of.setdefault(ch, len(bit_of))
        masks.append(mask)

    best = 0
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            # No common bit means no common letter.
            if masks[i] & masks[j] == 0:
                best = max(best, len(words[i]) * len(words[j]))
    return best
""",
    approaches={0: r"""
def maximumProductOfWordLengths(words: List[str]) -> int:
    best = 0
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            # Compare the letters of both words directly.
            if not any(ch in words[j] for ch in words[i]):
                best = max(best, len(words[i]) * len(words[j]))
    return best
"""},
)

C(
    "Maximum XOR of Two Numbers in an Array",
    starter=r"""
def maximumXorOfTwoNumbersInAnArray(nums: List[int]) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(maximumXorOfTwoNumbersInAnArray(_drv_ints(data)))
""",
    solution=r"""
def maximumXorOfTwoNumbersInAnArray(nums: List[int]) -> int:
    if len(nums) < 2:
        return 0
    bits = max(max(nums).bit_length(), 1)

    # Binary trie: every number is stored as a path of bits, highest bit first.
    root = {}
    for num in nums:
        node = root
        for b in range(bits - 1, -1, -1):
            node = node.setdefault((num >> b) & 1, {})

    best = 0
    for num in nums:
        node = root
        current = 0
        for b in range(bits - 1, -1, -1):
            bit = (num >> b) & 1
            # Prefer the opposite bit: it makes this bit of the XOR a 1.
            if (1 - bit) in node:
                current |= 1 << b
                node = node[1 - bit]
            else:
                node = node[bit]
        best = max(best, current)
    return best
""",
    approaches={0: r"""
def maximumXorOfTwoNumbersInAnArray(nums: List[int]) -> int:
    best = 0
    # XOR every pair and keep the largest result.
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            best = max(best, nums[i] ^ nums[j])
    return best
"""},
)

C(
    "Merge Intervals",
    starter=r"""
def merge(intervals: List[List[int]]) -> List[List[int]]:
    # Write your code here
    return []
""",
    main=r"""
print(_drv_rows(merge(_drv_pairs(_drv_ints(data)))))
""",
    solution=r"""
def merge(intervals: List[List[int]]) -> List[List[int]]:
    merged = []
    # After sorting by start, an interval can only overlap the last merged one.
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
""",
    approaches={0: r"""
def merge(intervals: List[List[int]]) -> List[List[int]]:
    merged = [list(interval) for interval in intervals]
    # Keep merging any two intervals that overlap until no pair overlaps anymore.
    changed = True
    while changed:
        changed = False
        for i in range(len(merged)):
            for j in range(i + 1, len(merged)):
                a, b = merged[i], merged[j]
                if a[0] <= b[1] and b[0] <= a[1]:
                    merged[i] = [min(a[0], b[0]), max(a[1], b[1])]
                    merged.pop(j)
                    changed = True
                    break
            if changed:
                break
    return sorted(merged)
"""},
)

C(
    "Merge Two Sorted Lists",
    needs=("ListNode",),
    starter=r"""
def mergeTwoLists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    # Write your code here
    return None
""",
    main=r"""
# Line 1: first sorted list. Line 2: second sorted list.
l1 = _drv_list(_drv_ints(_drv_line(L, 0)))
l2 = _drv_list(_drv_ints(_drv_line(L, 1)))
print(_drv_list_str(mergeTwoLists(l1, l2)))
""",
    solution=r"""
def mergeTwoLists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy
    # Always link the smaller head; "<=" keeps equal values in their original order.
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next, l1 = l1, l1.next
        else:
            tail.next, l2 = l2, l2.next
        tail = tail.next
    # At most one list still has nodes: attach it as is.
    tail.next = l1 or l2
    return dummy.next
""",
    approaches={0: r"""
def mergeTwoLists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    # Collect every value, sort them, and build a new list.
    values = []
    for node in (l1, l2):
        while node:
            values.append(node.val)
            node = node.next
    values.sort()
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next
"""},
)

C(
    "Merge k Sorted Lists",
    needs=("ListNode",),
    starter=r"""
def mergeKSortedLists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    # Write your code here
    return None
""",
    main=r"""
# Line 1: k. Next k lines: one sorted list per line.
k = _drv_int(_drv_line(L, 0))
lists = [_drv_list(_drv_ints(_drv_line(L, i + 1))) for i in range(k)]
print(_drv_list_str(mergeKSortedLists(lists)))
""",
    solution=r"""
def mergeKSortedLists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    # Min-heap with the current head of every list; the index breaks ties between equal values.
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
    heapify(heap)
    dummy = ListNode()
    tail = dummy
    while heap:
        _, i, node = heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heappush(heap, (node.next.val, i, node.next))
    return dummy.next
""",
    approaches={0: r"""
def mergeKSortedLists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    # Collect every value, sort them, and build a new list.
    values = []
    for node in lists:
        while node:
            values.append(node.val)
            node = node.next
    values.sort()
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next
"""},
)
