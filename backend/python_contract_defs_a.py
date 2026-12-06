"""Python contracts, part A (see python_contracts.py)."""
from python_contracts import C

C(
    "Add and Search Word",
    starter=r"""
class WordDictionary:
    def __init__(self):
        # Initialize your data structure here
        pass

    def addWord(self, word: str) -> None:
        # Write your code here
        pass

    def search(self, word: str) -> bool:
        # Write your code here ('.' matches any single letter)
        return False
""",
    main=r"""
t = _drv_toks(data)
d = WordDictionary()
out = []
for i in range(0, len(t) - 1, 2):
    if t[i] == "addWord":
        d.addWord(t[i + 1])
    elif t[i] == "search":
        out.append(_drv_b(d.search(t[i + 1])))
print(" ".join(out) if out else "None")
""",
    solution=r"""
class WordDictionary:
    def __init__(self):
        # Trie node: children by letter, plus an end-of-word marker.
        self.root = {}

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True

    def search(self, word: str) -> bool:
        def dfs(node: dict, i: int) -> bool:
            if i == len(word):
                return "$" in node
            ch = word[i]
            if ch == ".":
                # A dot may stand for any letter: try every child.
                return any(dfs(child, i + 1) for key, child in node.items() if key != "$")
            return ch in node and dfs(node[ch], i + 1)

        return dfs(self.root, 0)
""",
    approaches={0: r"""
class WordDictionary:
    def __init__(self):
        self.words = []

    def addWord(self, word: str) -> None:
        self.words.append(word)

    def search(self, word: str) -> bool:
        # Compare the pattern with every stored word, letter by letter.
        for candidate in self.words:
            if len(candidate) != len(word):
                continue
            if all(p == "." or p == c for p, c in zip(word, candidate)):
                return True
        return False
"""},
)

C(
    "Binary Tree Level Order Traversal",
    needs=("TreeNode",),
    starter=r"""
def binaryTreeLevelOrderTraversal(root: Optional[TreeNode]) -> List[List[int]]:
    # Write your code here
    return []
""",
    main=r"""
print(_drv_rows(binaryTreeLevelOrderTraversal(_drv_tree(data))))
""",
    solution=r"""
def binaryTreeLevelOrderTraversal(root: Optional[TreeNode]) -> List[List[int]]:
    if not root:
        return []
    levels = []
    queue = deque([root])
    while queue:
        # Everything in the queue right now belongs to the same level.
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)
    return levels
""",
    approaches={0: r"""
def binaryTreeLevelOrderTraversal(root: Optional[TreeNode]) -> List[List[int]]:
    levels = []

    # Depth-first walk that remembers the depth of every node.
    def dfs(node: Optional[TreeNode], depth: int) -> None:
        if not node:
            return
        if depth == len(levels):
            levels.append([])
        levels[depth].append(node.val)
        dfs(node.left, depth + 1)
        dfs(node.right, depth + 1)

    dfs(root, 0)
    return levels
"""},
)

C(
    "Binary Tree Maximum Path Sum",
    needs=("TreeNode",),
    starter=r"""
def binaryTreeMaximumPathSum(root: Optional[TreeNode]) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(binaryTreeMaximumPathSum(_drv_tree(data)))
""",
    solution=r"""
def binaryTreeMaximumPathSum(root: Optional[TreeNode]) -> int:
    if not root:
        return 0
    best = -inf

    # Returns the best sum of a path that starts at `node` and goes down one side.
    def gain(node: Optional[TreeNode]) -> int:
        nonlocal best
        if not node:
            return 0
        left = max(gain(node.left), 0)    # a negative branch is not worth taking
        right = max(gain(node.right), 0)
        # Best path that bends at this node.
        best = max(best, node.val + left + right)
        return node.val + max(left, right)

    gain(root)
    return best
""",
    approaches={0: r"""
def binaryTreeMaximumPathSum(root: Optional[TreeNode]) -> int:
    if not root:
        return 0

    # Best downward path starting at `node` (recomputed from scratch on every call).
    def down(node: Optional[TreeNode]) -> int:
        if not node:
            return 0
        return node.val + max(0, down(node.left), down(node.right))

    # Try every node as the highest point of the path.
    best = -inf
    stack = [root]
    while stack:
        node = stack.pop()
        through = node.val + max(0, down(node.left)) + max(0, down(node.right))
        best = max(best, through)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return best
"""},
)

C(
    "Clone Graph",
    needs=("Node",),
    starter=r"""
def cloneGraph(node: Optional['Node']) -> Optional['Node']:
    # Write your code here
    return None
""",
    main=r"""
# Input: undirected edges as "u v" pairs (a single value is a one-node graph).
# The driver clones from the first node, checks the copy is deep, and prints the graph back.
t = _drv_ints(data)
if not t:
    print("")
    return
nodes = {}
for v in t:
    if v not in nodes:
        nodes[v] = Node(v)

def link(a, b):
    if not any(x is b for x in a.neighbors):
        a.neighbors.append(b)

for i in range(0, len(t) - 1, 2):
    link(nodes[t[i]], nodes[t[i + 1]])
    link(nodes[t[i + 1]], nodes[t[i]])
start = nodes[t[0]]
clone = cloneGraph(start)
if clone is None:
    print("null")
    return
# Walk the original and the copy together: same values and neighbor order, but no shared objects.
originals = {id(n) for n in nodes.values()}
match = {id(start): clone}
queue = [start]
head = 0
while head < len(queue):
    o = queue[head]
    head += 1
    c = match[id(o)]
    neighbors = getattr(c, "neighbors", None)
    if c is None or id(c) in originals or getattr(c, "val", None) != o.val or neighbors is None or len(neighbors) != len(o.neighbors):
        print("not a deep copy")
        return
    for on, cn in zip(o.neighbors, neighbors):
        if id(on) not in match:
            match[id(on)] = cn
            queue.append(on)
        elif match[id(on)] is not cn:
            print("not a deep copy")
            return
print(data.strip())
""",
    solution=r"""
def cloneGraph(node: Optional['Node']) -> Optional['Node']:
    if not node:
        return None
    copies = {}  # original node -> its copy

    def clone(original: 'Node') -> 'Node':
        if original in copies:
            return copies[original]
        copy = Node(original.val)
        # Register the copy before recursing so cycles end here.
        copies[original] = copy
        for neighbor in original.neighbors:
            copy.neighbors.append(clone(neighbor))
        return copy

    return clone(node)
""",
    approaches={0: r"""
def cloneGraph(node: Optional['Node']) -> Optional['Node']:
    if not node:
        return None
    # Pass 1: collect every reachable node and create an empty copy of it.
    originals = [node]
    copies = [Node(node.val)]
    i = 0
    while i < len(originals):
        for neighbor in originals[i].neighbors:
            if not any(neighbor is seen for seen in originals):
                originals.append(neighbor)
                copies.append(Node(neighbor.val))
        i += 1
    # Pass 2: wire the copies, looking each neighbor up by scanning the list.
    for original, copy in zip(originals, copies):
        for neighbor in original.neighbors:
            for j, seen in enumerate(originals):
                if seen is neighbor:
                    copy.neighbors.append(copies[j])
                    break
    return copies[0]
"""},
)

C(
    "Combination Sum",
    starter=r"""
def combinationSum(candidates: List[int], target: int) -> List[List[int]]:
    # Write your code here
    return []
""",
    main=r"""
candidates = _drv_ints(_drv_line(L, 0))
target = _drv_int(_drv_line(L, 1))
print(_drv_canonical_rows(combinationSum(candidates, target), True))
""",
    solution=r"""
def combinationSum(candidates: List[int], target: int) -> List[List[int]]:
    candidates = sorted(c for c in candidates if c > 0)
    result = []
    path = []

    def backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break  # sorted: every later candidate is too big as well
            path.append(candidates[i])
            backtrack(i, remaining - candidates[i])  # i again: a number may be reused
            path.pop()

    backtrack(0, target)
    return result
""",
    approaches={0: r"""
def combinationSum(candidates: List[int], target: int) -> List[List[int]]:
    candidates = [c for c in candidates if c > 0]
    found = set()

    # Try every candidate at every step; `picked` holds the positions of the chosen candidates.
    # The same choice reached in a different order is dropped by sorting the positions.
    def build(picked: List[int], total: int) -> None:
        if total == target:
            found.add(tuple(sorted(picked)))
            return
        for i, c in enumerate(candidates):
            if total + c <= target:
                picked.append(i)
                build(picked, total + c)
                picked.pop()

    build([], 0)
    return [[candidates[i] for i in combo] for combo in sorted(found)]
"""},
)

C(
    "Count of Smaller Numbers After Self",
    starter=r"""
def countOfSmallerNumbersAfterSelf(nums: List[int]) -> List[int]:
    # Write your code here
    return []
""",
    main=r"""
print(_drv_join(countOfSmallerNumbersAfterSelf(_drv_ints(_drv_line(L, 0)))))
""",
    solution=r"""
def countOfSmallerNumbersAfterSelf(nums: List[int]) -> List[int]:
    counts = [0] * len(nums)

    # Merge sort on indexes: when an element of the left half is placed, every element already
    # taken from the right half is smaller than it and originally stood to its right.
    def sort(indexes: List[int]) -> List[int]:
        if len(indexes) <= 1:
            return indexes
        mid = len(indexes) // 2
        left, right = sort(indexes[:mid]), sort(indexes[mid:])
        merged = []
        j = 0
        for i in left:
            while j < len(right) and nums[right[j]] < nums[i]:
                merged.append(right[j])
                j += 1
            counts[i] += j
            merged.append(i)
        merged.extend(right[j:])
        return merged

    sort(list(range(len(nums))))
    return counts
""",
    approaches={0: r"""
def countOfSmallerNumbersAfterSelf(nums: List[int]) -> List[int]:
    counts = []
    for i in range(len(nums)):
        # Count the smaller values to the right of position i.
        smaller = 0
        for j in range(i + 1, len(nums)):
            if nums[j] < nums[i]:
                smaller += 1
        counts.append(smaller)
    return counts
"""},
)

C(
    "Course Schedule",
    starter=r"""
def courseSchedule(numCourses: int, prerequisites: List[List[int]]) -> bool:
    # Write your code here
    return False
""",
    main=r"""
numCourses = _drv_int(_drv_line(L, 0))
prerequisites = _drv_pairs(_drv_ints(_drv_line(L, 1)))
print(_drv_b(courseSchedule(numCourses, prerequisites)))
""",
    solution=r"""
def courseSchedule(numCourses: int, prerequisites: List[List[int]]) -> bool:
    # Kahn's algorithm: repeatedly take a course that has no unmet prerequisite.
    graph = defaultdict(list)
    indegree = defaultdict(int)
    courses = set(range(numCourses))
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        indegree[course] += 1
        courses.update((course, prereq))

    queue = deque(c for c in courses if indegree[c] == 0)
    taken = 0
    while queue:
        prereq = queue.popleft()
        taken += 1
        for course in graph[prereq]:
            indegree[course] -= 1
            if indegree[course] == 0:
                queue.append(course)
    # Courses stuck on a cycle are never taken.
    return taken == len(courses)
""",
    approaches={0: r"""
def courseSchedule(numCourses: int, prerequisites: List[List[int]]) -> bool:
    graph = defaultdict(list)
    for course, prereq in prerequisites:
        graph[course].append(prereq)

    # For every course, follow its prerequisites and see whether we come back to it.
    def depends_on_itself(start: int) -> bool:
        seen = set()
        stack = list(graph[start])
        while stack:
            course = stack.pop()
            if course == start:
                return True
            if course not in seen:
                seen.add(course)
                stack.extend(graph[course])
        return False

    return not any(depends_on_itself(course) for course in list(graph))
"""},
)

C(
    "Decode Ways",
    starter=r"""
def decodeWays(s: str) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(decodeWays(_drv_line(L, 0).strip()))
""",
    solution=r"""
def decodeWays(s: str) -> int:
    if not s or s[0] == "0":
        return 0
    # prev2 / prev1 = number of ways to decode the prefix ending two / one characters back.
    prev2, prev1 = 1, 1
    for i in range(1, len(s)):
        current = 0
        if s[i] != "0":
            current += prev1                    # s[i] decoded on its own
        if 10 <= int(s[i - 1:i + 1]) <= 26:
            current += prev2                    # s[i-1..i] decoded as one letter
        prev2, prev1 = prev1, current
    return prev1
""",
    approaches={0: r"""
def decodeWays(s: str) -> int:
    if not s:
        return 0

    # Number of ways to decode s[i:], trying a one-digit and a two-digit letter at every step.
    def ways(i: int) -> int:
        if i == len(s):
            return 1
        if s[i] == "0":
            return 0
        total = ways(i + 1)
        if i + 1 < len(s) and int(s[i:i + 2]) <= 26:
            total += ways(i + 2)
        return total

    return ways(0)
"""},
)

C(
    "Edit Distance",
    starter=r"""
def editDistance(word1: str, word2: str) -> int:
    # Write your code here
    return 0
""",
    main=r"""
t = _drv_toks(data) + ["", ""]
print(editDistance(t[0], t[1]))
""",
    solution=r"""
def editDistance(word1: str, word2: str) -> int:
    m, n = len(word1), len(word2)
    # prev[j] = edit distance between the processed prefix of word1 and word2[:j].
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        cur = [i] + [0] * n
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                cur[j] = prev[j - 1]
            else:
                # replace, delete from word1, insert into word1
                cur[j] = 1 + min(prev[j - 1], prev[j], cur[j - 1])
        prev = cur
    return prev[n]
""",
    approaches={0: r"""
def editDistance(word1: str, word2: str) -> int:
    # Try every operation at every position; remembering the answers keeps the recursion fast.
    @lru_cache(maxsize=None)
    def solve(i: int, j: int) -> int:
        if i == len(word1):
            return len(word2) - j      # insert what is left of word2
        if j == len(word2):
            return len(word1) - i      # delete what is left of word1
        if word1[i] == word2[j]:
            return solve(i + 1, j + 1)
        return 1 + min(
            solve(i + 1, j + 1),       # replace
            solve(i + 1, j),           # delete
            solve(i, j + 1),           # insert
        )

    return solve(0, 0)
"""},
)

C(
    "Evaluate Reverse Polish Notation",
    starter=r"""
def evaluateReversePolishNotation(tokens: List[str]) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(evaluateReversePolishNotation(_drv_toks(data)))
""",
    solution=r"""
def evaluateReversePolishNotation(tokens: List[str]) -> int:
    stack = []
    for token in tokens:
        if token in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:
                # Division truncates toward zero (// would round down for negatives).
                q = abs(a) // abs(b)
                stack.append(q if (a < 0) == (b < 0) else -q)
        else:
            stack.append(int(token))
    return stack[-1] if stack else 0
""",
    approaches={0: r"""
def evaluateReversePolishNotation(tokens: List[str]) -> int:
    operators = ("+", "-", "*", "/")
    items = list(tokens)
    # Repeatedly find the first operator and replace "a b op" with its value.
    while len(items) > 1:
        i = next((k for k, tok in enumerate(items) if tok in operators), -1)
        if i < 2:
            break
        a, b, op = int(items[i - 2]), int(items[i - 1]), items[i]
        if op == "+":
            value = a + b
        elif op == "-":
            value = a - b
        elif op == "*":
            value = a * b
        else:
            q = abs(a) // abs(b)
            value = q if (a < 0) == (b < 0) else -q
        items[i - 2:i + 1] = [str(value)]
    return int(items[-1]) if items else 0
"""},
)

C(
    "Find First and Last Position of Element in Sorted Array",
    starter=r"""
def findFirstAndLastPositionOfElementInSortedArray(nums: List[int], target: int) -> List[int]:
    # Write your code here
    return [-1, -1]
""",
    main=r"""
nums = _drv_ints(_drv_line(L, 0))
target = _drv_int(_drv_line(L, 1))
print(_drv_join(findFirstAndLastPositionOfElementInSortedArray(nums, target)))
""",
    solution=r"""
def findFirstAndLastPositionOfElementInSortedArray(nums: List[int], target: int) -> List[int]:
    # First index whose value is >= x.
    def lower_bound(x: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < x:
                lo = mid + 1
            else:
                hi = mid
        return lo

    first = lower_bound(target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    # The last occurrence sits right before the first value greater than target.
    return [first, lower_bound(target + 1) - 1]
""",
    approaches={0: r"""
def findFirstAndLastPositionOfElementInSortedArray(nums: List[int], target: int) -> List[int]:
    first, last = -1, -1
    # Scan everything, remembering the first and the latest match.
    for i, value in enumerate(nums):
        if value == target:
            if first == -1:
                first = i
            last = i
    return [first, last]
"""},
)

C(
    "Find Median from Data Stream",
    starter=r"""
class MedianFinder:
    def __init__(self):
        # Initialize your data structure here
        pass

    def addNum(self, num: int) -> None:
        # Write your code here
        pass

    def findMedian(self) -> float:
        # Write your code here
        return 0.0
""",
    main=r"""
t = _drv_toks(data)
mf = MedianFinder()
out = []
count = 0
i = 0
while i < len(t):
    if t[i] == "addNum" and i + 1 < len(t):
        i += 1
        mf.addNum(_drv_int(t[i]))
        count += 1
    elif t[i] == "findMedian" and count > 0:
        out.append(_drv_d(mf.findMedian()))
    i += 1
print(" ".join(out))
""",
    solution=r"""
class MedianFinder:
    def __init__(self):
        self.small = []  # max-heap (values negated) with the smaller half
        self.large = []  # min-heap with the larger half

    def addNum(self, num: int) -> None:
        # Push through `small` so that everything in `small` <= everything in `large`.
        heappush(self.small, -num)
        heappush(self.large, -heappop(self.small))
        # Keep `small` the same size as `large`, or one bigger.
        if len(self.large) > len(self.small):
            heappush(self.small, -heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2
""",
    approaches={0: r"""
class MedianFinder:
    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        self.nums.append(num)

    def findMedian(self) -> float:
        # Sort everything seen so far and read the middle.
        ordered = sorted(self.nums)
        n = len(ordered)
        if n % 2 == 1:
            return float(ordered[n // 2])
        return (ordered[n // 2 - 1] + ordered[n // 2]) / 2
"""},
)

C(
    "Find the Duplicate Number",
    starter=r"""
def findTheDuplicateNumber(nums: List[int]) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(findTheDuplicateNumber(_drv_ints(data)))
""",
    solution=r"""
def findTheDuplicateNumber(nums: List[int]) -> int:
    if len(nums) < 2:
        return nums[0] if nums else 0
    # Treat index -> nums[index] as a linked list: the duplicate is where its cycle begins.
    slow = fast = nums[0]
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    # Floyd: a pointer from the start and one from the meeting point meet at the cycle entry.
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow
""",
    approaches={0: r"""
def findTheDuplicateNumber(nums: List[int]) -> int:
    # Compare every pair of positions.
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return nums[i]
    return nums[0] if nums else 0
"""},
)

C(
    "First Bad Version",
    needs=("isBadVersion",),
    starter=r"""
def firstBadVersion(n: int) -> int:
    # Write your code here
    return 0
""",
    main=r"""
n = _drv_int(_drv_line(L, 0))
globals()["_drv_first_bad"] = _drv_int(_drv_line(L, 1))
print(firstBadVersion(n))
""",
    solution=r"""
def firstBadVersion(n: int) -> int:
    lo, hi = 1, n
    while lo < hi:
        mid = (lo + hi) // 2
        if isBadVersion(mid):
            hi = mid          # mid may be the first bad one
        else:
            lo = mid + 1      # the first bad one is after mid
    return lo
""",
    approaches={0: r"""
def firstBadVersion(n: int) -> int:
    # Check the versions one by one.
    for version in range(1, n + 1):
        if isBadVersion(version):
            return version
    return n
"""},
)

C(
    "Generate Parentheses",
    starter=r"""
def generateParentheses(n: int) -> List[str]:
    # Write your code here
    return []
""",
    main=r"""
res = generateParentheses(_drv_int(data))
print("None" if res is None else "\n".join(res))
""",
    solution=r"""
def generateParentheses(n: int) -> List[str]:
    result = []
    path = []

    def backtrack(opened: int, closed: int) -> None:
        if len(path) == 2 * n:
            result.append("".join(path))
            return
        if opened < n:
            path.append("(")
            backtrack(opened + 1, closed)
            path.pop()
        if closed < opened:  # only close what is open
            path.append(")")
            backtrack(opened, closed + 1)
            path.pop()

    backtrack(0, 0)
    return result
""",
    approaches={0: r"""
def generateParentheses(n: int) -> List[str]:
    def is_valid(s: str) -> bool:
        balance = 0
        for ch in s:
            balance += 1 if ch == "(" else -1
            if balance < 0:
                return False
        return balance == 0

    # Build every string of 2n parentheses and keep the balanced ones.
    result = []
    for chars in product("()", repeat=2 * n):
        s = "".join(chars)
        if is_valid(s):
            result.append(s)
    return result
"""},
)

C(
    "Implement Queue using Stacks",
    starter=r"""
class MyQueue:
    def __init__(self):
        # Initialize your data structure here
        pass

    def push(self, x: int) -> None:
        # Write your code here
        pass

    def pop(self) -> int:
        # Write your code here
        return 0

    def peek(self) -> int:
        # Write your code here
        return 0

    def empty(self) -> bool:
        # Write your code here
        return True
""",
    main=r"""
t = _drv_toks(data)
q = MyQueue()
out = []
size = 0
i = 0
while i < len(t):
    if t[i] == "push":
        if i + 1 < len(t):
            i += 1
            q.push(_drv_int(t[i]))
            size += 1
    elif t[i] == "peek":
        out.append(str(q.peek()) if size > 0 else "None")
    elif t[i] == "pop":
        if size > 0:
            out.append(str(q.pop()))
            size -= 1
        else:
            out.append("None")
    i += 1
print(" ".join(out) if out else "None")
""",
    solution=r"""
class MyQueue:
    def __init__(self):
        self.inbox = []   # receives pushes
        self.outbox = []  # holds the elements in queue order (front on top)

    def push(self, x: int) -> None:
        self.inbox.append(x)

    def _refill(self) -> None:
        # Only move when the outbox is empty: every element is moved at most once (amortized O(1)).
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def pop(self) -> int:
        self._refill()
        return self.outbox.pop()

    def peek(self) -> int:
        self._refill()
        return self.outbox[-1]

    def empty(self) -> bool:
        return not self.inbox and not self.outbox
""",
    approaches={0: r"""
class MyQueue:
    def __init__(self):
        self.stack = []
        self.helper = []

    def push(self, x: int) -> None:
        # Move everything aside, put x at the bottom, then move everything back:
        # the oldest element always stays on top.
        while self.stack:
            self.helper.append(self.stack.pop())
        self.stack.append(x)
        while self.helper:
            self.stack.append(self.helper.pop())

    def pop(self) -> int:
        return self.stack.pop()

    def peek(self) -> int:
        return self.stack[-1]

    def empty(self) -> bool:
        return not self.stack
"""},
)

C(
    "Implement Stack using Queues",
    starter=r"""
class MyStack:
    def __init__(self):
        # Initialize your data structure here
        pass

    def push(self, x: int) -> None:
        # Write your code here
        pass

    def pop(self) -> int:
        # Write your code here
        return 0

    def top(self) -> int:
        # Write your code here
        return 0

    def empty(self) -> bool:
        # Write your code here
        return True
""",
    main=r"""
t = _drv_toks(data)
st = MyStack()
out = []
size = 0
i = 0
while i < len(t):
    if t[i] == "push":
        if i + 1 < len(t):
            i += 1
            st.push(_drv_int(t[i]))
            size += 1
    elif t[i] == "pop" and size > 0:
        out.append(str(st.pop()))
        size -= 1
    elif t[i] == "top" and size > 0:
        out.append(str(st.top()))
    i += 1
print(" ".join(out))
""",
    solution=r"""
class MyStack:
    def __init__(self):
        self.queue = deque()

    def push(self, x: int) -> None:
        # Append, then rotate the older elements behind x so the newest is always at the front.
        self.queue.append(x)
        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())

    def pop(self) -> int:
        return self.queue.popleft()

    def top(self) -> int:
        return self.queue[0]

    def empty(self) -> bool:
        return not self.queue
""",
    approaches={0: r"""
class MyStack:
    def __init__(self):
        self.main = deque()
        self.helper = deque()

    def push(self, x: int) -> None:
        self.main.append(x)

    def pop(self) -> int:
        # Move all but the last element to the helper queue; the last one is the stack top.
        while len(self.main) > 1:
            self.helper.append(self.main.popleft())
        value = self.main.popleft()
        self.main, self.helper = self.helper, self.main
        return value

    def top(self) -> int:
        value = self.pop()
        self.main.append(value)
        return value

    def empty(self) -> bool:
        return not self.main
"""},
)

C(
    "Implement Trie",
    starter=r"""
class Trie:
    def __init__(self):
        # Initialize your data structure here
        pass

    def insert(self, word: str) -> None:
        # Write your code here
        pass

    def search(self, word: str) -> bool:
        # Write your code here
        return False

    def startsWith(self, prefix: str) -> bool:
        # Write your code here
        return False
""",
    main=r"""
t = _drv_toks(data)
trie = Trie()
out = []
i = 0
while i + 1 < len(t):
    if t[i] == "insert":
        trie.insert(t[i + 1])
    elif t[i] == "search":
        out.append(_drv_b(trie.search(t[i + 1])))
    elif t[i] == "startsWith":
        out.append(_drv_b(trie.startsWith(t[i + 1])))
    else:
        i -= 1
    i += 2
print(" ".join(out) if out else "None")
""",
    solution=r"""
class Trie:
    def __init__(self):
        # Each node is a dict of children; the key "$" marks the end of a word.
        self.root = {}

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True

    def _walk(self, text: str) -> Optional[dict]:
        node = self.root
        for ch in text:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and "$" in node

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None
""",
    approaches={0: r"""
class Trie:
    def __init__(self):
        self.words = []

    def insert(self, word: str) -> None:
        if word not in self.words:
            self.words.append(word)

    def search(self, word: str) -> bool:
        # Linear scan over every stored word.
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        return any(word.startswith(prefix) for word in self.words)
"""},
)
