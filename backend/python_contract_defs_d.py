"""Python contracts, part D (see python_contracts.py)."""
from python_contracts import C

C(
    "Rotate Image",
    starter=r"""
def rotateImage(matrix: List[List[int]]) -> None:
    # Modify matrix in place; do not return anything
    pass
""",
    main=r"""
# Line 1: n. Then n rows. Rotate in place; the driver prints the matrix afterwards.
n = _drv_int(_drv_line(L, 0))
matrix = _drv_matrix(L, 1, 1 + n)
rotateImage(matrix)
print(_drv_rows(matrix))
""",
    solution=r"""
def rotateImage(matrix: List[List[int]]) -> None:
    n = len(matrix)
    # 1. Transpose: mirror the matrix over its main diagonal.
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    # 2. Reverse every row: together this is a 90-degree clockwise rotation.
    for row in matrix:
        row.reverse()
""",
    approaches={0: r"""
def rotateImage(matrix: List[List[int]]) -> None:
    n = len(matrix)
    # Fill a second matrix: the cell (r, c) moves to (c, n - 1 - r).
    rotated = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            rotated[c][n - 1 - r] = matrix[r][c]
    # Copy the result back, because the caller looks at `matrix`.
    for r in range(n):
        matrix[r][:] = rotated[r]
"""},
)

C(
    "Same Tree",
    needs=("TreeNode",),
    starter=r"""
def sameTree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    # Write your code here
    return False
""",
    main=r"""
print(_drv_b(sameTree(_drv_tree(_drv_line(L, 0)), _drv_tree(_drv_line(L, 1)))))
""",
    solution=r"""
def sameTree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    # Walk both trees together with one explicit stack of node pairs.
    stack = [(p, q)]
    while stack:
        a, b = stack.pop()
        if not a and not b:
            continue
        if not a or not b or a.val != b.val:
            return False
        stack.append((a.left, b.left))
        stack.append((a.right, b.right))
    return True
""",
    approaches={0: r"""
def sameTree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    if not p and not q:
        return True
    if not p or not q or p.val != q.val:
        return False
    # Same root: both pairs of subtrees must match as well.
    return sameTree(p.left, q.left) and sameTree(p.right, q.right)
"""},
)

C(
    "Search a 2D Matrix",
    starter=r"""
def searchA2dMatrix(matrix: List[List[int]], target: int) -> bool:
    # Write your code here
    return False
""",
    main=r"""
# One matrix row per line; the last line is the target.
matrix = _drv_matrix(L, 0, len(L) - 1)
target = _drv_int(_drv_line(L, len(L) - 1))
print(_drv_b(searchA2dMatrix(matrix, target)))
""",
    solution=r"""
def searchA2dMatrix(matrix: List[List[int]], target: int) -> bool:
    if not matrix or not matrix[0]:
        return False
    rows, cols = len(matrix), len(matrix[0])
    # The rows laid end to end form one sorted list: binary search it,
    # translating a flat index into (row, column).
    lo, hi = 0, rows * cols - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        value = matrix[mid // cols][mid % cols]
        if value == target:
            return True
        if value < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False
""",
    approaches={0: r"""
def searchA2dMatrix(matrix: List[List[int]], target: int) -> bool:
    # Look at every cell.
    for row in matrix:
        for value in row:
            if value == target:
                return True
    return False
"""},
)

C(
    "Search a 2D Matrix II",
    starter=r"""
def searchA2dMatrixIi(matrix: List[List[int]], target: int) -> bool:
    # Write your code here
    return False
""",
    main=r"""
# One matrix row per line; the last line is the target.
matrix = _drv_matrix(L, 0, len(L) - 1)
target = _drv_int(_drv_line(L, len(L) - 1))
print(_drv_b(searchA2dMatrixIi(matrix, target)))
""",
    solution=r"""
def searchA2dMatrixIi(matrix: List[List[int]], target: int) -> bool:
    if not matrix or not matrix[0]:
        return False
    # Start in the top-right corner: everything to the left is smaller, everything below is larger.
    r, c = 0, len(matrix[0]) - 1
    while r < len(matrix) and c >= 0:
        value = matrix[r][c]
        if value == target:
            return True
        if value > target:
            c -= 1   # this whole column is too large
        else:
            r += 1   # this whole row is too small
    return False
""",
    approaches={0: r"""
def searchA2dMatrixIi(matrix: List[List[int]], target: int) -> bool:
    # Look at every cell.
    for row in matrix:
        for value in row:
            if value == target:
                return True
    return False
"""},
)

C(
    "Serialize and Deserialize Binary Tree",
    needs=("TreeNode",),
    starter=r"""
class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        # Encodes a tree to a single string.
        return ""

    def deserialize(self, data: str) -> Optional[TreeNode]:
        # Decodes your encoded data to a tree.
        return None
""",
    main=r"""
# The driver runs deserialize(serialize(tree)) and prints the resulting tree in level order.
root = _drv_tree(data)
ser, deser = Codec(), Codec()
out = _drv_tree_str(deser.deserialize(ser.serialize(root)))
print(out if out else "[]")
""",
    solution=r"""
class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        # Level order with "#" for a missing child; trailing markers carry no information.
        out = []
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node is None:
                out.append("#")
                continue
            out.append(str(node.val))
            queue.append(node.left)
            queue.append(node.right)
        while out and out[-1] == "#":
            out.pop()
        return ",".join(out)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        tokens = data.split(",")
        root = TreeNode(int(tokens[0]))
        queue = deque([root])
        i = 1
        # Every node taken from the queue consumes the next two tokens as its children.
        while queue and i < len(tokens):
            node = queue.popleft()
            if tokens[i] != "#":
                node.left = TreeNode(int(tokens[i]))
                queue.append(node.left)
            i += 1
            if i < len(tokens) and tokens[i] != "#":
                node.right = TreeNode(int(tokens[i]))
                queue.append(node.right)
            i += 1
        return root
""",
    approaches={0: r"""
class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        # Preorder traversal, writing "#" wherever a child is missing.
        out = []

        def walk(node: Optional[TreeNode]) -> None:
            if node is None:
                out.append("#")
                return
            out.append(str(node.val))
            walk(node.left)
            walk(node.right)

        walk(root)
        return ",".join(out)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        tokens = iter(data.split(","))

        # Rebuild in the same preorder: value, left subtree, right subtree.
        def build() -> Optional[TreeNode]:
            token = next(tokens, "#")
            if token == "#" or token == "":
                return None
            node = TreeNode(int(token))
            node.left = build()
            node.right = build()
            return node

        return build()
"""},
)

C(
    "Set Matrix Zeroes",
    starter=r"""
def setMatrixZeroes(matrix: List[List[int]]) -> None:
    # Modify matrix in place; do not return anything
    pass
""",
    main=r"""
# Line 1: "rows cols". Then the matrix. Modify in place; the driver prints the matrix afterwards.
rows = _drv_ints(_drv_line(L, 0))[0]
matrix = _drv_matrix(L, 1, 1 + rows)
setMatrixZeroes(matrix)
print(_drv_rows(matrix))
""",
    solution=r"""
def setMatrixZeroes(matrix: List[List[int]]) -> None:
    if not matrix or not matrix[0]:
        return
    rows, cols = len(matrix), len(matrix[0])
    # The first row and column will hold the markers, so remember whether they contain a zero themselves.
    first_row_zero = any(matrix[0][c] == 0 for c in range(cols))
    first_col_zero = any(matrix[r][0] == 0 for r in range(rows))
    # Mark: a zero at (r, c) flags the start of its row and of its column.
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = 0
                matrix[0][c] = 0
    # Clear every inner cell whose row or column is flagged.
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0
    if first_row_zero:
        for c in range(cols):
            matrix[0][c] = 0
    if first_col_zero:
        for r in range(rows):
            matrix[r][0] = 0
""",
    approaches={0: r"""
def setMatrixZeroes(matrix: List[List[int]]) -> None:
    # First pass: remember which rows and columns contain a zero.
    zero_rows, zero_cols = set(), set()
    for r, row in enumerate(matrix):
        for c, value in enumerate(row):
            if value == 0:
                zero_rows.add(r)
                zero_cols.add(c)
    # Second pass: clear every cell of those rows and columns.
    for r, row in enumerate(matrix):
        for c in range(len(row)):
            if r in zero_rows or c in zero_cols:
                row[c] = 0
"""},
)

C(
    "Sliding Window Maximum",
    starter=r"""
def slidingWindowMaximum(nums: List[int], k: int) -> List[int]:
    # Write your code here
    return []
""",
    main=r"""
nums = _drv_ints(_drv_line(L, 0))
k = _drv_int(_drv_line(L, 1))
print(_drv_join(slidingWindowMaximum(nums, k)))
""",
    solution=r"""
def slidingWindowMaximum(nums: List[int], k: int) -> List[int]:
    if not nums or k <= 0:
        return []
    k = min(k, len(nums))
    result = []
    window = deque()  # indexes whose values are in decreasing order; the front is the maximum
    for i, num in enumerate(nums):
        # Smaller values before num can never be a maximum again.
        while window and nums[window[-1]] <= num:
            window.pop()
        window.append(i)
        # Drop the front once it has slid out of the window.
        if window[0] <= i - k:
            window.popleft()
        if i >= k - 1:
            result.append(nums[window[0]])
    return result
""",
    approaches={0: r"""
def slidingWindowMaximum(nums: List[int], k: int) -> List[int]:
    if not nums or k <= 0:
        return []
    k = min(k, len(nums))
    # Take the maximum of every window separately.
    return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]
"""},
)

C(
    "Spiral Matrix",
    starter=r"""
def spiralMatrix(matrix: List[List[int]]) -> List[int]:
    # Write your code here
    return []
""",
    main=r"""
# Line 1: "rows cols". Then the matrix, one row per line.
dims = _drv_ints(_drv_line(L, 0))
rows = dims[0]
matrix = _drv_matrix(L, 1, 1 + rows)
if len(dims) > 1:
    matrix = [row[:dims[1]] if len(row) > dims[1] else row for row in matrix]
print(_drv_join(spiralMatrix(matrix)))
""",
    solution=r"""
def spiralMatrix(matrix: List[List[int]]) -> List[int]:
    if not matrix or not matrix[0]:
        return []
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):            # top row, left to right
            result.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):            # right column, downwards
            result.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):    # bottom row, right to left
                result.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):    # left column, upwards
                result.append(matrix[r][left])
            left += 1
    return result
""",
    approaches={0: r"""
def spiralMatrix(matrix: List[List[int]]) -> List[int]:
    if not matrix or not matrix[0]:
        return []
    rows, cols = len(matrix), len(matrix[0])
    seen = [[False] * cols for _ in range(rows)]
    result = []
    # Walk cell by cell, turning right whenever the next cell is outside or already visited.
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    r = c = d = 0
    for _ in range(rows * cols):
        result.append(matrix[r][c])
        seen[r][c] = True
        nr, nc = r + directions[d][0], c + directions[d][1]
        if not (0 <= nr < rows and 0 <= nc < cols) or seen[nr][nc]:
            d = (d + 1) % 4
            nr, nc = r + directions[d][0], c + directions[d][1]
        r, c = nr, nc
    return result
"""},
)

C(
    "Subarray Sum Equals K",
    starter=r"""
def subarraySumEqualsK(nums: List[int], k: int) -> int:
    # Write your code here
    return 0
""",
    main=r"""
nums = _drv_ints(_drv_line(L, 0))
k = _drv_int(_drv_line(L, 1))
print(subarraySumEqualsK(nums, k))
""",
    solution=r"""
def subarraySumEqualsK(nums: List[int], k: int) -> int:
    count = 0
    prefix = 0
    seen = defaultdict(int)  # prefix sum -> how many times it occurred
    seen[0] = 1              # the empty prefix
    for num in nums:
        prefix += num
        # A subarray ending here sums to k when an earlier prefix equals prefix - k.
        count += seen[prefix - k]
        seen[prefix] += 1
    return count
""",
    approaches={0: r"""
def subarraySumEqualsK(nums: List[int], k: int) -> int:
    count = 0
    for start in range(len(nums)):
        # Extend the subarray that begins at `start`, keeping a running sum.
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            if total == k:
                count += 1
    return count
"""},
)

C(
    "Subsets",
    starter=r"""
def subsets(nums: List[int]) -> List[List[int]]:
    # Write your code here
    return []
""",
    main=r"""
# Any order is accepted. Each subset is printed in the order its values appear in the input.
nums = _drv_ints(data)
position = {}
for i, v in enumerate(nums):
    position.setdefault(v, i)
res = subsets(nums)
if res is None:
    print("None")
    return
# Canonical order: by the bitmask of chosen positions (empty set first).
items = []
for s in res:
    row = sorted(s, key=lambda v: position.get(v, len(nums)))
    mask = 0
    for v in row:
        mask |= 1 << position.get(v, len(nums))
    items.append((mask, row))
items.sort(key=lambda it: it[0])
print(_drv_rows([row for _, row in items]))
""",
    solution=r"""
def subsets(nums: List[int]) -> List[List[int]]:
    result = []
    path = []

    def backtrack(start: int) -> None:
        # Every partial choice is a subset of its own.
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return result
""",
    approaches={0: r"""
def subsets(nums: List[int]) -> List[List[int]]:
    n = len(nums)
    result = []
    # Every number from 0 to 2^n - 1 describes one subset: bit i set = take nums[i].
    for mask in range(1 << n):
        result.append([nums[i] for i in range(n) if mask & (1 << i)])
    return result
"""},
)

C(
    "Symmetric Tree",
    needs=("TreeNode",),
    starter=r"""
def symmetricTree(root: Optional[TreeNode]) -> bool:
    # Write your code here
    return False
""",
    main=r"""
print(_drv_b(symmetricTree(_drv_tree(data))))
""",
    solution=r"""
def symmetricTree(root: Optional[TreeNode]) -> bool:
    # Two subtrees mirror each other when their roots match and
    # the outer children and the inner children mirror each other.
    def mirror(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
        if not a and not b:
            return True
        if not a or not b or a.val != b.val:
            return False
        return mirror(a.left, b.right) and mirror(a.right, b.left)

    return root is None or mirror(root.left, root.right)
""",
    approaches={0: r"""
def symmetricTree(root: Optional[TreeNode]) -> bool:
    # Read the tree level by level (keeping the gaps): every level must be a palindrome.
    level = [root]
    while any(node is not None for node in level):
        values = [node.val if node else None for node in level]
        if values != values[::-1]:
            return False
        next_level = []
        for node in level:
            if node:
                next_level.append(node.left)
                next_level.append(node.right)
        level = next_level
    return True
"""},
)

C(
    "Target Sum",
    starter=r"""
def targetSum(nums: List[int], target: int) -> int:
    # Write your code here
    return 0
""",
    main=r"""
nums, target = _drv_split_last(_drv_ints(data))
print(targetSum(nums, target))
""",
    solution=r"""
def targetSum(nums: List[int], target: int) -> int:
    # ways[s] = number of sign assignments of the numbers seen so far that add up to s.
    ways = {0: 1}
    for num in nums:
        nxt = defaultdict(int)
        for total, count in ways.items():
            nxt[total + num] += count
            nxt[total - num] += count
        ways = nxt
    return ways.get(target, 0)
""",
    approaches={0: r"""
def targetSum(nums: List[int], target: int) -> int:
    # Try both signs for every number and count the assignments that hit the target.
    def count(i: int, total: int) -> int:
        if i == len(nums):
            return 1 if total == target else 0
        return count(i + 1, total + nums[i]) + count(i + 1, total - nums[i])

    return count(0, 0)
"""},
)

C(
    "Top K Frequent Elements",
    starter=r"""
def topKFrequentElements(nums: List[int], k: int) -> List[int]:
    # Write your code here
    return []
""",
    main=r"""
# Line 1: nums. Line 2: k. Any order is accepted: printed most frequent first (ties by first appearance).
nums = _drv_ints(_drv_line(L, 0))
k = _drv_int(_drv_line(L, 1))
res = topKFrequentElements(nums, k)
if res is None:
    print("None")
    return
freq = {}
first = {}
for i, v in enumerate(nums):
    freq[v] = freq.get(v, 0) + 1
    first.setdefault(v, i)
ordered = sorted(res, key=lambda v: (-freq.get(v, 0), first.get(v, len(nums) + 1)))
print(_drv_join(ordered))
""",
    solution=r"""
def topKFrequentElements(nums: List[int], k: int) -> List[int]:
    if k <= 0:
        return []
    counts = Counter(nums)
    # Min-heap of (frequency, value) that never grows beyond k entries:
    # the least frequent of the current top k sits at the root and is replaced first.
    heap = []
    for value, freq in counts.items():
        if len(heap) < k:
            heappush(heap, (freq, value))
        elif freq > heap[0][0]:
            heapreplace(heap, (freq, value))
    return [value for _, value in sorted(heap, reverse=True)]
""",
    approaches={0: r"""
def topKFrequentElements(nums: List[int], k: int) -> List[int]:
    # Count every value, sort the distinct values by frequency, take the first k.
    counts = {}
    for num in nums:
        counts[num] = counts.get(num, 0) + 1
    ordered = sorted(counts, key=lambda value: counts[value], reverse=True)
    return ordered[:max(k, 0)]
"""},
)

C(
    "Trapping Rain Water",
    starter=r"""
def trappingRainWater(height: List[int]) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(trappingRainWater(_drv_ints(data)))
""",
    solution=r"""
def trappingRainWater(height: List[int]) -> int:
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    # The lower side is the one that limits the water level, so settle that side and move inwards.
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water
""",
    approaches={0: r"""
def trappingRainWater(height: List[int]) -> int:
    water = 0
    for i in range(len(height)):
        # The water above bar i is limited by the tallest bar on each side
        # (a wall is never lower than the ground, level 0).
        left_max = max(0, max(height[:i + 1]))
        right_max = max(0, max(height[i:]))
        water += min(left_max, right_max) - height[i]
    return water
"""},
)

C(
    "Unique Binary Search Trees",
    starter=r"""
def uniqueBinarySearchTrees(n: int) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(uniqueBinarySearchTrees(_drv_int(data)))
""",
    solution=r"""
def uniqueBinarySearchTrees(n: int) -> int:
    # trees[i] = number of distinct BSTs with i nodes.
    trees = [1] * (n + 1)
    for size in range(2, n + 1):
        total = 0
        # Pick the root: `left` nodes go to the left subtree, the rest to the right one.
        for left in range(size):
            total += trees[left] * trees[size - 1 - left]
        trees[size] = total
    return trees[n]
""",
    approaches={0: r"""
def uniqueBinarySearchTrees(n: int) -> int:
    # Count the trees that can be built from `size` consecutive values:
    # try every value as the root and combine the counts of both sides.
    def count(size: int) -> int:
        if size <= 1:
            return 1
        total = 0
        for left in range(size):
            total += count(left) * count(size - 1 - left)
        return total

    return count(n)
"""},
)

C(
    "Validate Binary Search Tree",
    needs=("TreeNode",),
    starter=r"""
def validateBinarySearchTree(root: Optional[TreeNode]) -> bool:
    # Write your code here
    return False
""",
    main=r"""
print(_drv_b(validateBinarySearchTree(_drv_tree(data))))
""",
    solution=r"""
def validateBinarySearchTree(root: Optional[TreeNode]) -> bool:
    # Every node must lie strictly inside the (low, high) range set by its ancestors.
    def valid(node: Optional[TreeNode], low: float, high: float) -> bool:
        if not node:
            return True
        if not (low < node.val < high):
            return False
        return valid(node.left, low, node.val) and valid(node.right, node.val, high)

    return valid(root, -inf, inf)
""",
    approaches={0: r"""
def validateBinarySearchTree(root: Optional[TreeNode]) -> bool:
    def values(node: Optional[TreeNode]) -> List[int]:
        if not node:
            return []
        return values(node.left) + [node.val] + values(node.right)

    # Compare every node with all the values of its left and right subtrees.
    def valid(node: Optional[TreeNode]) -> bool:
        if not node:
            return True
        if any(v >= node.val for v in values(node.left)):
            return False
        if any(v <= node.val for v in values(node.right)):
            return False
        return valid(node.left) and valid(node.right)

    return valid(root)
"""},
)

C(
    "Word Break II",
    starter=r"""
def wordBreakIi(s: str, wordDict: List[str]) -> List[str]:
    # Write your code here
    return []
""",
    main=r"""
# Line 1: s. Line 2: dictionary words. Any order is accepted: sentences are printed sorted, one per line.
s = _drv_line(L, 0).strip()
wordDict = _drv_toks(_drv_line(L, 1))
print("\n".join(_drv_sorted_set(wordBreakIi(s, wordDict))))
""",
    solution=r"""
def wordBreakIi(s: str, wordDict: List[str]) -> List[str]:
    words = set(wordDict)
    lengths = sorted({len(w) for w in words})

    # All sentences that can be built from s[start:], computed once per start position.
    @lru_cache(maxsize=None)
    def sentences(start: int) -> tuple:
        if start == len(s):
            return ("",)
        result = []
        for length in lengths:
            word = s[start:start + length]
            if len(word) == length and word in words:
                for rest in sentences(start + length):
                    result.append(word + (" " + rest if rest else ""))
        return tuple(result)

    return list(sentences(0))
""",
    approaches={0: r"""
def wordBreakIi(s: str, wordDict: List[str]) -> List[str]:
    result = []

    # Try every dictionary word at the current position and keep going with the rest.
    def build(start: int, chosen: List[str]) -> None:
        if start == len(s):
            result.append(" ".join(chosen))
            return
        for word in wordDict:
            if word and s.startswith(word, start):
                chosen.append(word)
                build(start + len(word), chosen)
                chosen.pop()

    build(0, [])
    return result
"""},
)

C(
    "Word Search II",
    starter=r"""
def wordSearchIi(board: List[List[str]], words: List[str]) -> List[str]:
    # Write your code here
    return []
""",
    main=r"""
# One board row per line (letters separated by spaces); the last line is the word list.
# Any order is accepted: found words are printed in word-list order.
board = [[c[0] for c in _drv_toks(L[i])] for i in range(len(L) - 1)]
words = _drv_toks(_drv_line(L, len(L) - 1))
found = set(wordSearchIi(board, words) or [])
out = []
for w in words:
    if w in found:
        found.discard(w)
        out.append(w)
print(" ".join(out))
""",
    solution=r"""
def wordSearchIi(board: List[List[str]], words: List[str]) -> List[str]:
    # Trie of all words; "$" stores the complete word at its last letter.
    root = {}
    for word in words:
        node = root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = word

    rows = len(board)
    found = []

    def dfs(r: int, c: int, node: dict) -> None:
        ch = board[r][c]
        nxt = node.get(ch)
        if nxt is None:
            return  # no word continues with this letter
        word = nxt.pop("$", None)
        if word is not None:
            found.append(word)  # popped, so each word is reported once
        board[r][c] = "#"  # mark the cell as used on the current path
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < len(board[nr]) and board[nr][nc] != "#":
                dfs(nr, nc, nxt)
        board[r][c] = ch
        if not nxt:
            del node[ch]  # prune branches that have no words left

    for r in range(rows):
        for c in range(len(board[r])):
            dfs(r, c, root)
    return found
""",
    approaches={0: r"""
def wordSearchIi(board: List[List[str]], words: List[str]) -> List[str]:
    rows = len(board)

    # Can word[i:] be traced starting at (r, c) without reusing a cell?
    def trace(word: str, i: int, r: int, c: int, used: set) -> bool:
        if board[r][c] != word[i]:
            return False
        if i == len(word) - 1:
            return True
        used.add((r, c))
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < len(board[nr]) and (nr, nc) not in used:
                if trace(word, i + 1, nr, nc, used):
                    used.discard((r, c))
                    return True
        used.discard((r, c))
        return False

    # Search every word separately, starting from every cell.
    found = []
    for word in words:
        if word and word not in found and any(
            trace(word, 0, r, c, set()) for r in range(rows) for c in range(len(board[r]))
        ):
            found.append(word)
    return found
"""},
)
