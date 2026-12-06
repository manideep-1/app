"""Python contracts, part C (see python_contracts.py)."""
from python_contracts import C

C(
    "Min Stack",
    starter=r"""
class MinStack:
    def __init__(self):
        # Initialize your data structure here
        pass

    def push(self, val: int) -> None:
        # Write your code here
        pass

    def pop(self) -> None:
        # Write your code here
        pass

    def top(self) -> int:
        # Write your code here
        return 0

    def getMin(self) -> int:
        # Write your code here
        return 0
""",
    main=r"""
t = _drv_toks(data)
st = MinStack()
out = []
size = 0
i = 0
while i < len(t):
    if t[i] == "push":
        if i + 1 < len(t):
            i += 1
            st.push(_drv_int(t[i]))
            size += 1
    elif t[i] == "pop":
        if size > 0:
            st.pop()
            size -= 1
    elif t[i] == "top":
        if size > 0:
            out.append(str(st.top()))
    elif t[i] == "getMin":
        if size > 0:
            out.append(str(st.getMin()))
    i += 1
print(" ".join(out))
""",
    solution=r"""
class MinStack:
    def __init__(self):
        self.stack = []
        self.mins = []  # mins[i] = minimum of stack[0..i]

    def push(self, val: int) -> None:
        self.stack.append(val)
        # The minimum after this push is either val or the minimum below it.
        self.mins.append(val if not self.mins else min(val, self.mins[-1]))

    def pop(self) -> None:
        self.stack.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mins[-1]
""",
    approaches={0: r"""
class MinStack:
    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        # Scan the whole stack every time the minimum is asked for.
        return min(self.stack)
"""},
)

C(
    "Minimum Path Sum",
    starter=r"""
def minPathSum(grid: List[List[int]]) -> int:
    # Write your code here
    return 0
""",
    main=r"""
# Line 1: rows. Line 2: columns. Then the grid, one row per line.
m = _drv_int(_drv_line(L, 0))
print(minPathSum(_drv_matrix(L, 2, 2 + m)))
""",
    solution=r"""
def minPathSum(grid: List[List[int]]) -> int:
    if not grid or not grid[0]:
        return 0
    cols = len(grid[0])
    # best[c] = cheapest path to column c of the current row (rolling one-row table).
    best = [inf] * cols
    best[0] = 0
    for row in grid:
        best[0] += row[0]
        for c in range(1, cols):
            # Arrive from above (old best[c]) or from the left (new best[c - 1]).
            best[c] = min(best[c], best[c - 1]) + row[c]
    return best[-1]
""",
    approaches={0: r"""
def minPathSum(grid: List[List[int]]) -> int:
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])

    # Cheapest way to reach the bottom-right corner from (r, c), trying both moves.
    # The cache stops the same cell from being explored again and again.
    @lru_cache(maxsize=None)
    def walk(r: int, c: int) -> int:
        if r == rows - 1 and c == cols - 1:
            return grid[r][c]
        best = inf
        if r + 1 < rows:
            best = min(best, walk(r + 1, c))
        if c + 1 < cols:
            best = min(best, walk(r, c + 1))
        return grid[r][c] + best

    return walk(0, 0)
"""},
)

C(
    "Minimum Window Substring",
    starter=r"""
def minimumWindowSubstring(s: str, t: str) -> str:
    # Write your code here
    return ""
""",
    main=r"""
tk = _drv_toks(data) + ["", ""]
print(minimumWindowSubstring(tk[0], tk[1]))
""",
    solution=r"""
def minimumWindowSubstring(s: str, t: str) -> str:
    if not s or not t:
        return ""
    need = Counter(t)       # how many of each character the window still lacks (negative = surplus)
    missing = len(t)        # total number of characters still lacking
    best_start, best_len = 0, inf
    left = 0
    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        # The window covers t: shrink it from the left as far as possible.
        while missing == 0:
            if right - left + 1 < best_len:
                best_start, best_len = left, right - left + 1
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return "" if best_len == inf else s[best_start:best_start + best_len]
""",
    approaches={0: r"""
def minimumWindowSubstring(s: str, t: str) -> str:
    if not s or not t:
        return ""
    need = Counter(t)
    best = ""
    for i in range(len(s)):
        have = Counter()
        # Extend the substring that starts at i until it contains every character of t.
        for j in range(i, len(s)):
            have[s[j]] += 1
            if all(have[ch] >= count for ch, count in need.items()):
                if not best or j - i + 1 < len(best):
                    best = s[i:j + 1]
                break
    return best
"""},
)

C(
    "N-Queens",
    starter=r"""
def nQueens(n: int) -> List[List[str]]:
    # Write your code here
    return []
""",
    main=r"""
# Each board is a list of n strings made of 'Q' and '.'. Boards are printed separated by a blank line.
res = nQueens(_drv_int(data))
if res is None:
    print("None")
    return
boards = sorted("\n".join(" ".join(row) for row in board) for board in res)
print("\n\n".join(boards))
""",
    solution=r"""
def nQueens(n: int) -> List[List[str]]:
    result = []
    queens = []            # queens[r] = column of the queen in row r
    cols = set()
    diag_down = set()      # r - c is constant on a "\" diagonal
    diag_up = set()        # r + c is constant on a "/" diagonal

    def place(r: int) -> None:
        if r == n:
            result.append(["." * c + "Q" + "." * (n - c - 1) for c in queens])
            return
        for c in range(n):
            if c in cols or (r - c) in diag_down or (r + c) in diag_up:
                continue  # attacked by a queen placed earlier
            queens.append(c)
            cols.add(c)
            diag_down.add(r - c)
            diag_up.add(r + c)
            place(r + 1)
            queens.pop()
            cols.remove(c)
            diag_down.remove(r - c)
            diag_up.remove(r + c)

    place(0)
    return result
""",
    approaches={0: r"""
def nQueens(n: int) -> List[List[str]]:
    result = []
    # One queen per row and per column = a permutation of the columns.
    # Generate them all and keep those without two queens on a diagonal.
    for queens in permutations(range(n)):
        ok = True
        for r1 in range(n):
            for r2 in range(r1 + 1, n):
                if abs(queens[r1] - queens[r2]) == r2 - r1:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            result.append(["." * c + "Q" + "." * (n - c - 1) for c in queens])
    return result
"""},
)

C(
    "N-Queens II",
    starter=r"""
def nQueensIi(n: int) -> int:
    # Write your code here
    return 0
""",
    main=r"""
if not data.strip():
    print("0")
    return
print(nQueensIi(_drv_int(data)))
""",
    solution=r"""
def nQueensIi(n: int) -> int:
    full = (1 << n) - 1  # one bit per column

    # cols / down / up are bitmasks of the columns attacked in the current row by the queens
    # placed so far (same column, "\" diagonal, "/" diagonal).
    def place(cols: int, down: int, up: int) -> int:
        if cols == full:
            return 1  # a queen in every column: all n rows are filled
        total = 0
        free = full & ~(cols | down | up)
        while free:
            bit = free & -free  # lowest free column
            free ^= bit
            # One row further, the diagonals shift by one column each way.
            total += place(cols | bit, ((down | bit) << 1) & full, (up | bit) >> 1)
        return total

    return place(0, 0, 0)
""",
    approaches={0: r"""
def nQueensIi(n: int) -> int:
    cols = set()
    diag_down = set()      # r - c is constant on a "\" diagonal
    diag_up = set()        # r + c is constant on a "/" diagonal

    # Place one queen per row, trying every column that no earlier queen attacks.
    # Returns the number of ways to fill rows r..n-1.
    def place(r: int) -> int:
        if r == n:
            return 1
        total = 0
        for c in range(n):
            if c in cols or (r - c) in diag_down or (r + c) in diag_up:
                continue  # attacked by a queen placed earlier
            cols.add(c)
            diag_down.add(r - c)
            diag_up.add(r + c)
            total += place(r + 1)
            cols.remove(c)
            diag_down.remove(r - c)
            diag_up.remove(r + c)
        return total

    return place(0)
"""},
)

C(
    "Next Permutation",
    starter=r"""
def nextPermutation(nums: List[int]) -> None:
    # Modify nums in place; do not return anything
    pass
""",
    main=r"""
# Modify nums in place; the driver prints the array afterwards.
nums = _drv_ints(data)
nextPermutation(nums)
print(_drv_join(nums))
""",
    solution=r"""
def nextPermutation(nums: List[int]) -> None:
    n = len(nums)
    # 1. Find the rightmost position whose value is smaller than its right neighbour.
    i = n - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
    if i >= 0:
        # 2. Swap it with the rightmost value that is larger than it.
        j = n - 1
        while nums[j] <= nums[i]:
            j -= 1
        nums[i], nums[j] = nums[j], nums[i]
    # 3. The tail is in descending order: reverse it to get the smallest arrangement.
    left, right = i + 1, n - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
""",
    approaches={0: r"""
def nextPermutation(nums: List[int]) -> None:
    current = tuple(nums)
    # Walk through the permutations in sorted order and stop at the first one that is larger.
    answer = sorted(nums)  # used when nums is already the largest arrangement
    for candidate in permutations(sorted(nums)):
        if candidate > current:
            answer = list(candidate)
            break
    nums[:] = answer
"""},
)

C(
    "Number of Islands",
    starter=r"""
def numberOfIslands(grid: List[List[str]]) -> int:
    # Write your code here
    return 0
""",
    main=r"""
# Line 1: "rows cols". Then the grid, one row per line, cells separated by spaces ('1' = land).
m = _drv_ints(_drv_line(L, 0))[0]
grid = [["1" if c == "1" else "0" for c in _drv_toks(_drv_line(L, i + 1))] for i in range(m)]
print(numberOfIslands(grid))
""",
    solution=r"""
def numberOfIslands(grid: List[List[str]]) -> int:
    rows = len(grid)
    parent = {}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    # Union-Find: every land cell starts as its own island; joining two neighbours removes one.
    islands = 0
    for r in range(rows):
        for c in range(len(grid[r])):
            if grid[r][c] != "1":
                continue
            parent[(r, c)] = (r, c)
            islands += 1
            # Only the cells above and to the left were already processed.
            for neighbour in ((r - 1, c), (r, c - 1)):
                if neighbour in parent:
                    a, b = find((r, c)), find(neighbour)
                    if a != b:
                        parent[a] = b
                        islands -= 1
    return islands
""",
    approaches={0: r"""
def numberOfIslands(grid: List[List[str]]) -> int:
    rows = len(grid)
    seen = set()
    islands = 0
    for r in range(rows):
        for c in range(len(grid[r])):
            if grid[r][c] != "1" or (r, c) in seen:
                continue
            # A new island: flood-fill everything connected to this cell.
            islands += 1
            seen.add((r, c))
            stack = [(r, c)]
            while stack:
                cr, cc = stack.pop()
                for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                    if 0 <= nr < rows and 0 <= nc < len(grid[nr]) and grid[nr][nc] == "1" and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        stack.append((nr, nc))
    return islands
"""},
)

C(
    "Pacific Atlantic Water Flow",
    starter=r"""
def pacificAtlanticWaterFlow(heights: List[List[int]]) -> List[List[int]]:
    # Write your code here
    return []
""",
    main=r"""
# One row of heights per line. The answer is printed as "row col" pairs in row-major order.
res = pacificAtlanticWaterFlow(_drv_matrix(L, 0, len(L)))
if res is None:
    print("None")
    return
cells = sorted(list(c) for c in res)
print(_drv_join([v for c in cells for v in c]))
""",
    solution=r"""
def pacificAtlanticWaterFlow(heights: List[List[int]]) -> List[List[int]]:
    if not heights or not heights[0]:
        return []
    rows, cols = len(heights), len(heights[0])

    # Walk uphill from an ocean's border: every cell reached can drain into that ocean.
    def reachable(starts: List[tuple]) -> set:
        seen = set(starts)
        stack = list(starts)
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen
                        and heights[nr][nc] >= heights[r][c]):
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return seen

    pacific = reachable([(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)])
    atlantic = reachable([(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)])
    return [[r, c] for r, c in sorted(pacific & atlantic)]
""",
    approaches={0: r"""
def pacificAtlanticWaterFlow(heights: List[List[int]]) -> List[List[int]]:
    if not heights or not heights[0]:
        return []
    rows, cols = len(heights), len(heights[0])

    # Let water flow downhill from (r, c) and report which oceans it reaches.
    def oceans_from(r: int, c: int) -> tuple:
        pacific = atlantic = False
        seen = {(r, c)}
        stack = [(r, c)]
        while stack:
            cr, cc = stack.pop()
            if cr == 0 or cc == 0:
                pacific = True
            if cr == rows - 1 or cc == cols - 1:
                atlantic = True
            for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                if (0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen
                        and heights[nr][nc] <= heights[cr][cc]):
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return pacific, atlantic

    result = []
    for r in range(rows):
        for c in range(cols):
            if all(oceans_from(r, c)):
                result.append([r, c])
    return result
"""},
)

C(
    "Palindromic Substrings",
    starter=r"""
def palindromicSubstrings(s: str) -> int:
    # Write your code here
    return 0
""",
    main=r"""
print(palindromicSubstrings(_drv_line(L, 0).strip()))
""",
    solution=r"""
def palindromicSubstrings(s: str) -> int:
    n = len(s)
    count = 0
    # Every palindrome has a center: a character (odd length) or a gap between two (even length).
    for center in range(2 * n - 1):
        left = center // 2
        right = left + center % 2
        while left >= 0 and right < n and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
    return count
""",
    approaches={0: r"""
def palindromicSubstrings(s: str) -> int:
    count = 0
    # Check every substring by comparing it with its reverse.
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            piece = s[i:j]
            if piece == piece[::-1]:
                count += 1
    return count
"""},
)

C(
    "Partition Equal Subset Sum",
    starter=r"""
def partitionEqualSubsetSum(nums: List[int]) -> bool:
    # Write your code here
    return False
""",
    main=r"""
print(_drv_b(partitionEqualSubsetSum(_drv_ints(_drv_line(L, 0)))))
""",
    solution=r"""
def partitionEqualSubsetSum(nums: List[int]) -> bool:
    total = sum(nums)
    if total % 2:
        return False  # an odd total cannot be split into two equal halves
    target = total // 2
    # reachable[s] is True when some subset of the numbers seen so far sums to s.
    reachable = [True] + [False] * target
    for num in nums:
        # Go downwards so every number is used at most once.
        for s in range(target, num - 1, -1):
            if reachable[s - num]:
                reachable[s] = True
    return reachable[target]
""",
    approaches={0: r"""
def partitionEqualSubsetSum(nums: List[int]) -> bool:
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    # Collect the sum of every possible subset, one number at a time.
    sums = {0}
    for num in nums:
        sums |= {s + num for s in sums}
    return target in sums
"""},
)

C(
    "Partition to K Equal Sum Subsets",
    starter=r"""
def partitionToKEqualSumSubsets(nums: List[int], k: int) -> bool:
    # Write your code here
    return False
""",
    main=r"""
nums, k = _drv_split_last(_drv_ints(data))
print(_drv_b(partitionToKEqualSumSubsets(nums, k)))
""",
    solution=r"""
def partitionToKEqualSumSubsets(nums: List[int], k: int) -> bool:
    total = sum(nums)
    if k <= 0 or total % k:
        return False
    target = total // k
    if target == 0:
        return all(num == 0 for num in nums)
    nums = sorted(nums, reverse=True)  # big numbers first: dead ends show up early
    if nums and nums[0] > target:
        return False
    n = len(nums)

    # `used` is a bitmask of the numbers already placed. The buckets are filled one after
    # another, so the fill level of the current bucket is (sum of used numbers) % target.
    @lru_cache(maxsize=None)
    def fill(used: int, level: int) -> bool:
        if used == (1 << n) - 1:
            return True
        for i in range(n):
            if used & (1 << i) or level + nums[i] > target:
                continue
            if fill(used | (1 << i), (level + nums[i]) % target):
                return True
        return False

    return fill(0, 0)
""",
    approaches={0: r"""
def partitionToKEqualSumSubsets(nums: List[int], k: int) -> bool:
    total = sum(nums)
    if k <= 0 or total % k:
        return False
    target = total // k
    nums = sorted(nums, reverse=True)
    buckets = [0] * k

    # Try to put number i into every bucket in turn.
    def place(i: int) -> bool:
        if i == len(nums):
            return all(b == target for b in buckets)
        tried = set()
        for b in range(k):
            # Buckets with the same fill level are interchangeable: try only one of them.
            if buckets[b] + nums[i] > target or buckets[b] in tried:
                continue
            tried.add(buckets[b])
            buckets[b] += nums[i]
            if place(i + 1):
                return True
            buckets[b] -= nums[i]
        return False

    return place(0)
"""},
)

C(
    "Permutations",
    starter=r"""
def permutations(nums: List[int]) -> List[List[int]]:
    # Write your code here
    return []
""",
    main=r"""
print(_drv_canonical_rows(permutations(_drv_ints(data)), False))
""",
    solution=r"""
def permutations(nums: List[int]) -> List[List[int]]:
    result = []
    path = []
    used = [False] * len(nums)

    def backtrack() -> None:
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return result
""",
    approaches={0: r"""
def permutations(nums: List[int]) -> List[List[int]]:
    result = []
    items = list(nums)

    # Fix position `first` by swapping every remaining element into it.
    def arrange(first: int) -> None:
        if first >= len(items) - 1:
            result.append(items[:])
            return
        for i in range(first, len(items)):
            items[first], items[i] = items[i], items[first]
            arrange(first + 1)
            items[first], items[i] = items[i], items[first]

    arrange(0)
    return result
"""},
)

C(
    "Pow(x, n)",
    starter=r"""
def powxN(x: float, n: int) -> float:
    # Write your code here
    return 0.0
""",
    main=r"""
t = _drv_toks(data)
print(_drv_d(powxN(float(t[0]), _drv_int(t[1]))))
""",
    solution=r"""
def powxN(x: float, n: int) -> float:
    if n < 0:
        if x == 0:
            return inf
        x, n = 1 / x, -n
    result = 1.0
    # Exponentiation by squaring: x^n = (x^2)^(n // 2), times x when n is odd.
    while n:
        if n & 1:
            result *= x
        x *= x
        n >>= 1
    return result
""",
    approaches={0: r"""
def powxN(x: float, n: int) -> float:
    if n < 0:
        if x == 0:
            return inf
        x, n = 1 / x, -n
    result = 1.0
    # Multiply x into the result n times.
    for _ in range(n):
        result *= x
        if result == 0 or result == inf or result == -inf:
            break  # nothing changes anymore
    return result
"""},
)

C(
    "Remove Invalid Parentheses",
    starter=r"""
def removeInvalidParentheses(s: str) -> List[str]:
    # Write your code here
    return []
""",
    main=r"""
# Any order is accepted: the results are printed sorted, one per line.
out = [r for r in _drv_sorted_set(removeInvalidParentheses(data.strip())) if r != ""]
print("\n".join(out) if out else "['']")
""",
    solution=r"""
def removeInvalidParentheses(s: str) -> List[str]:
    def is_valid(text: str) -> bool:
        balance = 0
        for ch in text:
            if ch == "(":
                balance += 1
            elif ch == ")":
                balance -= 1
                if balance < 0:
                    return False
        return balance == 0

    # BFS over "remove one more parenthesis": the first level that contains valid
    # strings uses the minimum number of removals.
    level = {s}
    while level:
        valid = [text for text in level if is_valid(text)]
        if valid:
            return sorted(valid)
        level = {
            text[:i] + text[i + 1:]
            for text in level
            for i, ch in enumerate(text)
            if ch in "()"
        }
    return [""]
""",
    approaches={0: r"""
def removeInvalidParentheses(s: str) -> List[str]:
    def is_valid(text: str) -> bool:
        balance = 0
        for ch in text:
            if ch == "(":
                balance += 1
            elif ch == ")":
                balance -= 1
                if balance < 0:
                    return False
        return balance == 0

    # Try removing 0, 1, 2, ... parentheses in every possible way.
    positions = [i for i, ch in enumerate(s) if ch in "()"]
    for removals in range(len(positions) + 1):
        found = set()
        for removed in combinations(positions, removals):
            dropped = set(removed)
            candidate = "".join(ch for i, ch in enumerate(s) if i not in dropped)
            if is_valid(candidate):
                found.add(candidate)
        if found:
            return sorted(found)
    return [""]
"""},
)

C(
    "Remove Nth Node From End of List",
    needs=("ListNode",),
    starter=r"""
def removeNthNodeFromEndOfList(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    # Write your code here
    return head
""",
    main=r"""
# Line 1: list values. Line 2: n.
vals, n = _drv_split_last(_drv_ints(data))
print(_drv_list_str(removeNthNodeFromEndOfList(_drv_list(vals), n)))
""",
    solution=r"""
def removeNthNodeFromEndOfList(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    # Move `fast` n nodes ahead of `slow`...
    fast = dummy
    for _ in range(n):
        if fast.next is None:
            return head  # n is larger than the list: nothing to remove
        fast = fast.next
    # ...then advance both until `fast` is the last node: `slow` is right before the target.
    slow = dummy
    while fast.next:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next
""",
    approaches={0: r"""
def removeNthNodeFromEndOfList(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    # First pass: count the nodes.
    length = 0
    node = head
    while node:
        length += 1
        node = node.next
    if n <= 0 or n > length:
        return head
    # Second pass: stop right before the node at position length - n.
    dummy = ListNode(0, head)
    node = dummy
    for _ in range(length - n):
        node = node.next
    node.next = node.next.next
    return dummy.next
"""},
)

C(
    "Reorder List",
    needs=("ListNode",),
    starter=r"""
def reorderList(head: Optional[ListNode]) -> None:
    # Modify the list in place; do not return anything
    pass
""",
    main=r"""
# Reorder in place; the driver prints the list afterwards.
head = _drv_list(_drv_ints(data))
reorderList(head)
print(_drv_list_str(head))
""",
    solution=r"""
def reorderList(head: Optional[ListNode]) -> None:
    if not head or not head.next:
        return
    # 1. Find the middle (slow ends on the last node of the first half).
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    # 2. Cut the list there and reverse the second half.
    second, slow.next = slow.next, None
    prev = None
    while second:
        second.next, prev, second = prev, second, second.next
    # 3. Weave the two halves: first, last, second, second to last, ...
    first, second = head, prev
    while second:
        first_next, second_next = first.next, second.next
        first.next = second
        second.next = first_next
        first, second = first_next, second_next
""",
    approaches={0: r"""
def reorderList(head: Optional[ListNode]) -> None:
    # Store the nodes in an array so they can be reached from both ends.
    nodes = []
    node = head
    while node:
        nodes.append(node)
        node = node.next
    left, right = 0, len(nodes) - 1
    while left < right:
        nodes[left].next = nodes[right]
        left += 1
        if left == right:
            break
        nodes[right].next = nodes[left]
        right -= 1
    if nodes:
        nodes[left].next = None
"""},
)

C(
    "Reverse Linked List",
    needs=("ListNode",),
    starter=r"""
def reverseLinkedList(head: Optional[ListNode]) -> Optional[ListNode]:
    # Write your code here
    return head
""",
    main=r"""
print(_drv_list_str(reverseLinkedList(_drv_list(_drv_ints(data)))))
""",
    solution=r"""
def reverseLinkedList(head: Optional[ListNode]) -> Optional[ListNode]:
    prev = None
    node = head
    while node:
        # Point the node backwards, then step forward.
        nxt = node.next
        node.next = prev
        prev = node
        node = nxt
    return prev
""",
    approaches={0: r"""
def reverseLinkedList(head: Optional[ListNode]) -> Optional[ListNode]:
    # Build a second list, putting every value in front of the ones copied before.
    reversed_head = None
    node = head
    while node:
        reversed_head = ListNode(node.val, reversed_head)
        node = node.next
    return reversed_head
"""},
)

C(
    "Reverse String",
    starter=r"""
def reverseString(s: List[str]) -> None:
    # Modify s in place; do not return anything
    pass
""",
    main=r"""
# Characters are separated by spaces. Reverse in place; the driver prints the array afterwards.
s = [x[0] for x in _drv_toks(data)]
reverseString(s)
print(" ".join(s))
""",
    solution=r"""
def reverseString(s: List[str]) -> None:
    # Two pointers walking towards the middle, swapping as they go.
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
""",
    approaches={0: r"""
def reverseString(s: List[str]) -> None:
    # Copy the characters in reverse order, then write them back.
    reversed_chars = []
    for i in range(len(s) - 1, -1, -1):
        reversed_chars.append(s[i])
    for i, ch in enumerate(reversed_chars):
        s[i] = ch
"""},
)
