"""Go contracts, part B (Kth Largest Element in an Array ... Pacific Atlantic Water Flow)."""
from go_contracts import C, LIST_NODE_DOC, TREE_NODE_DOC

C(
    "Kth Largest Element in an Array",
    sig="func kthLargestElementInAnArray(nums []int, k int) int",
    ret="0",
    main=r"""
nums, k := drvSplitLast(drvInts(data))
fmt.Println(kthLargestElementInAnArray(nums, k))
""",
    solution=r"""
import "container/heap"

// Min-heap holding the k largest values seen so far; its root is the k-th largest.
// Time O(n log k), space O(k).
type minHeap []int

func (h minHeap) Len() int           { return len(h) }
func (h minHeap) Less(i, j int) bool { return h[i] < h[j] }
func (h minHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x any)        { *h = append(*h, x.(int)) }
func (h *minHeap) Pop() any {
    old := *h
    last := old[len(old)-1]
    *h = old[:len(old)-1]
    return last
}

func kthLargestElementInAnArray(nums []int, k int) int {
    h := &minHeap{}
    for _, v := range nums {
        if h.Len() < k {
            heap.Push(h, v)
        } else if v > (*h)[0] {
            (*h)[0] = v // replace the smallest of the k kept values
            heap.Fix(h, 0)
        }
    }
    return (*h)[0]
}
""",
)

C(
    "LRU Cache",
    starter=r"""
type LRUCache struct {
    // Add your fields here
}

func Constructor(capacity int) LRUCache {
    return LRUCache{}
}

func (c *LRUCache) Get(key int) int {
    // Write your code here (return -1 when the key is missing)
    return -1
}

func (c *LRUCache) Put(key int, value int) {
    // Write your code here
}
""",
    main=r"""
t := drvToks(data)
if len(t) == 0 {
    fmt.Println("0")
    return
}
cache := Constructor(drvInt(t[0]))
out := []string{}
for i := 1; i < len(t); {
    switch {
    case t[i] == "put" && i+2 < len(t):
        cache.Put(drvInt(t[i+1]), drvInt(t[i+2]))
        i += 3
    case t[i] == "get" && i+1 < len(t):
        out = append(out, strconv.Itoa(cache.Get(drvInt(t[i+1]))))
        i += 2
    default:
        i++
    }
}
fmt.Println(strings.Join(out, " "))
""",
    solution=r"""
// Hash map for O(1) lookup plus a doubly linked list ordered by recency
// (most recent right after head, least recent right before tail). Get and Put are O(1).
type entry struct {
    key, value int
    prev, next *entry
}

type LRUCache struct {
    capacity   int
    items      map[int]*entry
    head, tail *entry // sentinels: no nil checks when linking
}

func Constructor(capacity int) LRUCache {
    head, tail := &entry{}, &entry{}
    head.next, tail.prev = tail, head
    return LRUCache{capacity: capacity, items: map[int]*entry{}, head: head, tail: tail}
}

func (c *LRUCache) Get(key int) int {
    e, ok := c.items[key]
    if !ok {
        return -1
    }
    c.unlink(e)
    c.pushFront(e)
    return e.value
}

func (c *LRUCache) Put(key int, value int) {
    if e, ok := c.items[key]; ok {
        e.value = value
        c.unlink(e)
        c.pushFront(e)
        return
    }
    if c.capacity <= 0 {
        return
    }
    if len(c.items) == c.capacity {
        oldest := c.tail.prev
        c.unlink(oldest)
        delete(c.items, oldest.key)
    }
    e := &entry{key: key, value: value}
    c.items[key] = e
    c.pushFront(e)
}

func (c *LRUCache) unlink(e *entry) {
    e.prev.next, e.next.prev = e.next, e.prev
}

func (c *LRUCache) pushFront(e *entry) {
    e.prev, e.next = c.head, c.head.next
    c.head.next.prev = e
    c.head.next = e
}
""",
)

C(
    "Linked List Cycle",
    sig="func linkedListCycle(head *ListNode) bool",
    ret="false",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Line 1: node values. Line 2: index (0-based) the tail links back to, or -1 for no cycle.
vals := drvInts(drvLine(L, 0))
pos := -1
if len(L) > 1 && strings.TrimSpace(L[1]) != "" {
    pos = drvInt(L[1])
}
head := drvList(vals)
if pos >= 0 && pos < len(vals) {
    target, tail := head, head
    for i := 0; i < pos; i++ {
        target = target.Next
    }
    for tail.Next != nil {
        tail = tail.Next
    }
    tail.Next = target
}
fmt.Println(drvB(linkedListCycle(head)))
""",
    solution=r"""
// Floyd's tortoise and hare: a pointer moving two steps catches one moving a single step
// exactly when the list loops. Time O(n), space O(1).
func linkedListCycle(head *ListNode) bool {
    slow, fast := head, head
    for fast != nil && fast.Next != nil {
        slow = slow.Next
        fast = fast.Next.Next
        if slow == fast {
            return true
        }
    }
    return false
}
""",
)

C(
    "Longest Common Subsequence",
    sig="func longestCommonSubsequence(text1 string, text2 string) int",
    ret="0",
    main=r"""
t := append(drvToks(data), "", "")
fmt.Println(longestCommonSubsequence(t[0], t[1]))
""",
    solution=r"""
// DP over prefixes, one row at a time: dp[j] = LCS of the processed part of text1 and text2[:j].
// Time O(m * n), space O(n).
func longestCommonSubsequence(text1 string, text2 string) int {
    dp := make([]int, len(text2)+1)
    for i := 1; i <= len(text1); i++ {
        diag := 0 // dp[i-1][j-1]
        for j := 1; j <= len(text2); j++ {
            above := dp[j]
            if text1[i-1] == text2[j-1] {
                dp[j] = diag + 1
            } else {
                dp[j] = max(above, dp[j-1])
            }
            diag = above
        }
    }
    return dp[len(text2)]
}
""",
)

C(
    "Longest Consecutive Sequence",
    sig="func longestConsecutive(nums []int) int",
    ret="0",
    main=r"""
fmt.Println(longestConsecutive(drvInts(data)))
""",
    solution=r"""
// Put the numbers in a set and count upwards only from values that start a run
// (x-1 is absent), so each number is visited a constant number of times. Time O(n), space O(n).
func longestConsecutive(nums []int) int {
    present := make(map[int]bool, len(nums))
    for _, v := range nums {
        present[v] = true
    }
    best := 0
    for v := range present {
        if present[v-1] {
            continue // not the start of a run
        }
        length := 1
        for present[v+length] {
            length++
        }
        best = max(best, length)
    }
    return best
}
""",
)

C(
    "Longest Repeating Character Replacement",
    sig="func longestRepeatingCharacterReplacement(s string, k int) int",
    ret="0",
    main=r"""
s := drvLine(L, 0)
k := drvInt(drvLine(L, 1))
fmt.Println(longestRepeatingCharacterReplacement(s, k))
""",
    solution=r"""
// Sliding window: a window is valid when (length - count of its most frequent letter) <= k.
// The window never shrinks below the best size found, so maxCount only needs to grow.
// Time O(n), space O(1).
func longestRepeatingCharacterReplacement(s string, k int) int {
    var count [128]int
    best, maxCount, left := 0, 0, 0
    for right := 0; right < len(s); right++ {
        count[s[right]]++
        maxCount = max(maxCount, count[s[right]])
        if right-left+1-maxCount > k {
            count[s[left]]--
            left++
        }
        best = max(best, right-left+1)
    }
    return best
}
""",
)

C(
    "Lowest Common Ancestor of a BST",
    sig="func lowestCommonAncestorOfABst(root *TreeNode, p *TreeNode, q *TreeNode) *TreeNode",
    ret="root",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
// Line 1: BST in level order. Line 2: value of p. Line 3: value of q.
root := drvTree(drvLine(L, 0))
pv, qv := drvInt(drvLine(L, 1)), drvInt(drvLine(L, 2))
p, q := drvFindNode(root, pv), drvFindNode(root, qv)
if p == nil {
    p = &TreeNode{Val: pv}
}
if q == nil {
    q = &TreeNode{Val: qv}
}
if res := lowestCommonAncestorOfABst(root, p, q); res == nil {
    fmt.Println("None")
} else {
    fmt.Println(res.Val)
}
""",
    solution=r"""
// Walk down from the root: while both values lie on the same side, go to that side.
// The first node that separates them (or equals one of them) is the answer.
// Time O(height), space O(1).
func lowestCommonAncestorOfABst(root *TreeNode, p *TreeNode, q *TreeNode) *TreeNode {
    node := root
    for node != nil {
        switch {
        case p.Val < node.Val && q.Val < node.Val:
            node = node.Left
        case p.Val > node.Val && q.Val > node.Val:
            node = node.Right
        default:
            return node
        }
    }
    return nil
}
""",
)

C(
    "Maximum Depth of Binary Tree",
    sig="func maximumDepthOfBinaryTree(root *TreeNode) int",
    ret="0",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
fmt.Println(maximumDepthOfBinaryTree(drvTree(data)))
""",
    solution=r"""
// The depth of a tree is one more than the depth of its deeper subtree.
// Time O(n), space O(height).
func maximumDepthOfBinaryTree(root *TreeNode) int {
    if root == nil {
        return 0
    }
    return 1 + max(maximumDepthOfBinaryTree(root.Left), maximumDepthOfBinaryTree(root.Right))
}
""",
)

C(
    "Maximum Product of Word Lengths",
    sig="func maximumProductOfWordLengths(words []string) int",
    ret="0",
    main=r"""
fmt.Println(maximumProductOfWordLengths(drvToks(data)))
""",
    solution=r"""
// Encode each word as a bit mask of its characters; two words share no character exactly when
// their masks AND to zero. Time O(n^2 + total length), space O(n).
func maximumProductOfWordLengths(words []string) int {
    // One 256-bit mask per word (four uint64 values) so any byte value is supported.
    masks := make([][4]uint64, len(words))
    for i, w := range words {
        for j := 0; j < len(w); j++ {
            masks[i][w[j]>>6] |= 1 << (w[j] & 63)
        }
    }
    best := 0
    for i := range words {
        for j := i + 1; j < len(words); j++ {
            a, b := masks[i], masks[j]
            if a[0]&b[0] == 0 && a[1]&b[1] == 0 && a[2]&b[2] == 0 && a[3]&b[3] == 0 {
                best = max(best, len(words[i])*len(words[j]))
            }
        }
    }
    return best
}
""",
)

C(
    "Merge Intervals",
    sig="func merge(intervals [][]int) [][]int",
    ret="[][]int{}",
    main=r"""
fmt.Println(drvRows(merge(drvPairs(drvInts(data)))))
""",
    solution=r"""
import "sort"

// Sort by start; an interval either extends the last merged one or starts a new one.
// Time O(n log n), space O(n).
func merge(intervals [][]int) [][]int {
    sort.Slice(intervals, func(i, j int) bool { return intervals[i][0] < intervals[j][0] })
    res := [][]int{}
    for _, cur := range intervals {
        if n := len(res); n > 0 && cur[0] <= res[n-1][1] {
            res[n-1][1] = max(res[n-1][1], cur[1])
        } else {
            res = append(res, []int{cur[0], cur[1]})
        }
    }
    return res
}
""",
)

C(
    "Merge k Sorted Lists",
    sig="func mergeKSortedLists(lists []*ListNode) *ListNode",
    ret="nil",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Line 1: k. Next k lines: one sorted list per line.
k := drvInt(drvLine(L, 0))
lists := make([]*ListNode, k)
for i := range lists {
    lists[i] = drvList(drvInts(drvLine(L, i+1)))
}
fmt.Println(drvListStr(mergeKSortedLists(lists)))
""",
    solution=r"""
import "container/heap"

// Min-heap with the current head of every list: pop the smallest node, append it to the
// result and push its successor. Time O(N log k) for N nodes in total, space O(k).
type nodeHeap []*ListNode

func (h nodeHeap) Len() int           { return len(h) }
func (h nodeHeap) Less(i, j int) bool { return h[i].Val < h[j].Val }
func (h nodeHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *nodeHeap) Push(x any)        { *h = append(*h, x.(*ListNode)) }
func (h *nodeHeap) Pop() any {
    old := *h
    last := old[len(old)-1]
    *h = old[:len(old)-1]
    return last
}

func mergeKSortedLists(lists []*ListNode) *ListNode {
    h := &nodeHeap{}
    for _, head := range lists {
        if head != nil {
            heap.Push(h, head)
        }
    }
    dummy := &ListNode{}
    tail := dummy
    for h.Len() > 0 {
        node := heap.Pop(h).(*ListNode)
        tail.Next = node
        tail = node
        if node.Next != nil {
            heap.Push(h, node.Next)
        }
    }
    return dummy.Next
}
""",
)

C(
    "Min Stack",
    starter=r"""
type MinStack struct {
    // Add your fields here
}

func Constructor() MinStack {
    return MinStack{}
}

func (s *MinStack) Push(val int) {
    // Write your code here
}

func (s *MinStack) Pop() {
    // Write your code here
}

func (s *MinStack) Top() int {
    // Write your code here
    return 0
}

func (s *MinStack) GetMin() int {
    // Write your code here
    return 0
}
""",
    main=r"""
t := drvToks(data)
st := Constructor()
out := []string{}
size := 0
for i := 0; i < len(t); i++ {
    switch t[i] {
    case "push":
        if i+1 < len(t) {
            i++
            st.Push(drvInt(t[i]))
            size++
        }
    case "pop":
        if size > 0 {
            st.Pop()
            size--
        }
    case "top":
        if size > 0 {
            out = append(out, strconv.Itoa(st.Top()))
        }
    case "getMin":
        if size > 0 {
            out = append(out, strconv.Itoa(st.GetMin()))
        }
    }
}
fmt.Println(strings.Join(out, " "))
""",
    solution=r"""
// Every stack entry also stores the minimum of everything at or below it,
// so all four operations are O(1).
type frame struct {
    val, min int
}

type MinStack struct {
    frames []frame
}

func Constructor() MinStack {
    return MinStack{}
}

func (s *MinStack) Push(val int) {
    lowest := val
    if n := len(s.frames); n > 0 && s.frames[n-1].min < lowest {
        lowest = s.frames[n-1].min
    }
    s.frames = append(s.frames, frame{val: val, min: lowest})
}

func (s *MinStack) Pop() {
    s.frames = s.frames[:len(s.frames)-1]
}

func (s *MinStack) Top() int {
    return s.frames[len(s.frames)-1].val
}

func (s *MinStack) GetMin() int {
    return s.frames[len(s.frames)-1].min
}
""",
)

C(
    "Minimum Path Sum",
    sig="func minPathSum(grid [][]int) int",
    ret="0",
    main=r"""
// Line 1: rows. Line 2: columns. Then the grid, one row per line.
m := drvInt(drvLine(L, 0))
fmt.Println(minPathSum(drvMatrix(L, 2, 2+m)))
""",
    solution=r"""
// DP with one row: dp[c] = cheapest path to the current row's cell c, coming from above
// (old dp[c]) or from the left (dp[c-1]). Time O(m * n), space O(n).
func minPathSum(grid [][]int) int {
    if len(grid) == 0 || len(grid[0]) == 0 {
        return 0
    }
    cols := len(grid[0])
    dp := make([]int, cols)
    for r, row := range grid {
        for c := 0; c < cols && c < len(row); c++ {
            cost := row[c]
            switch {
            case r == 0 && c == 0:
                dp[c] = cost
            case r == 0:
                dp[c] = dp[c-1] + cost
            case c == 0:
                dp[c] += cost
            default:
                dp[c] = min(dp[c], dp[c-1]) + cost
            }
        }
    }
    return dp[cols-1]
}
""",
)

C(
    "Minimum Window Substring",
    sig="func minimumWindowSubstring(s string, t string) string",
    ret='""',
    main=r"""
tk := append(drvToks(data), "", "")
fmt.Println(minimumWindowSubstring(tk[0], tk[1]))
""",
    solution=r"""
// Sliding window: grow the right edge until every character of t is covered, then shrink
// the left edge as far as the window stays valid, remembering the shortest one.
// Time O(len(s) + len(t)), space O(1).
func minimumWindowSubstring(s string, t string) string {
    if len(t) == 0 || len(s) < len(t) {
        return ""
    }
    var need [128]int // how many of each character the window still lacks (negative = surplus)
    for i := 0; i < len(t); i++ {
        need[t[i]]++
    }
    missing := len(t)
    bestStart, bestLen := 0, len(s)+1
    left := 0
    for right := 0; right < len(s); right++ {
        if need[s[right]] > 0 {
            missing--
        }
        need[s[right]]--
        for missing == 0 {
            if right-left+1 < bestLen {
                bestStart, bestLen = left, right-left+1
            }
            need[s[left]]++
            if need[s[left]] > 0 {
                missing++ // the window just lost a required character
            }
            left++
        }
    }
    if bestLen > len(s) {
        return ""
    }
    return s[bestStart : bestStart+bestLen]
}
""",
)

C(
    "N-Queens",
    sig="func nQueens(n int) [][]string",
    ret="[][]string{}",
    main=r"""
// Each board is a list of n strings made of 'Q' and '.'. Boards are printed separated by a blank line.
res := nQueens(drvInt(data))
boards := make([]string, 0, len(res))
for _, board := range res {
    rows := make([]string, len(board))
    for i, row := range board {
        rows[i] = strings.Join(strings.Split(row, ""), " ")
    }
    boards = append(boards, strings.Join(rows, "\n"))
}
sort.Strings(boards)
fmt.Println(strings.Join(boards, "\n\n"))
""",
    solution=r"""
import "strings"

// Backtracking row by row. A queen attacks its column and both diagonals, identified by
// col, row+col and row-col, so each placement check is O(1).
func nQueens(n int) [][]string {
    res := [][]string{}
    queenCol := make([]int, n) // queenCol[r] = column of the queen in row r
    cols := make([]bool, n)
    diag := make([]bool, 2*n)     // row + col
    antiDiag := make([]bool, 2*n) // row - col + n
    var place func(row int)
    place = func(row int) {
        if row == n {
            board := make([]string, n)
            for r, c := range queenCol {
                board[r] = strings.Repeat(".", c) + "Q" + strings.Repeat(".", n-c-1)
            }
            res = append(res, board)
            return
        }
        for c := 0; c < n; c++ {
            if cols[c] || diag[row+c] || antiDiag[row-c+n] {
                continue
            }
            queenCol[row] = c
            cols[c], diag[row+c], antiDiag[row-c+n] = true, true, true
            place(row + 1)
            cols[c], diag[row+c], antiDiag[row-c+n] = false, false, false
        }
    }
    place(0)
    return res
}
""",
)

C(
    "Next Permutation",
    sig="func nextPermutation(nums []int)",
    main=r"""
// Modify nums in place; the driver prints the array afterwards.
nums := drvInts(data)
nextPermutation(nums)
fmt.Println(drvJoin(nums))
""",
    solution=r"""
// 1. Find the rightmost position i whose value is smaller than its successor.
// 2. Swap it with the rightmost value larger than it.
// 3. Reverse the (descending) suffix after i to make it the smallest possible.
// Time O(n), space O(1).
func nextPermutation(nums []int) {
    n := len(nums)
    i := n - 2
    for i >= 0 && nums[i] >= nums[i+1] {
        i--
    }
    if i >= 0 {
        j := n - 1
        for nums[j] <= nums[i] {
            j--
        }
        nums[i], nums[j] = nums[j], nums[i]
    }
    // When i is -1 the whole array is descending and this turns it into the first permutation.
    for lo, hi := i+1, n-1; lo < hi; lo, hi = lo+1, hi-1 {
        nums[lo], nums[hi] = nums[hi], nums[lo]
    }
}
""",
)

C(
    "Number of Islands",
    sig="func numberOfIslands(grid [][]byte) int",
    ret="0",
    main=r"""
// Line 1: "rows cols". Then the grid, one row per line, cells separated by spaces ('1' = land).
m := drvInts(drvLine(L, 0))[0]
grid := make([][]byte, m)
for i := range grid {
    cells := drvToks(drvLine(L, i+1))
    grid[i] = make([]byte, len(cells))
    for j, c := range cells {
        if c == "1" {
            grid[i][j] = '1'
        } else {
            grid[i][j] = '0'
        }
    }
}
fmt.Println(numberOfIslands(grid))
""",
    solution=r"""
// Scan the grid; every unvisited land cell starts a new island, which is then sunk
// (flooded with '0') by an iterative DFS. Time O(m * n), space O(m * n) worst case.
func numberOfIslands(grid [][]byte) int {
    islands := 0
    for r := range grid {
        for c := range grid[r] {
            if grid[r][c] != '1' {
                continue
            }
            islands++
            grid[r][c] = '0'
            stack := [][2]int{{r, c}}
            for len(stack) > 0 {
                cell := stack[len(stack)-1]
                stack = stack[:len(stack)-1]
                for _, d := range [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}} {
                    nr, nc := cell[0]+d[0], cell[1]+d[1]
                    if nr >= 0 && nr < len(grid) && nc >= 0 && nc < len(grid[nr]) && grid[nr][nc] == '1' {
                        grid[nr][nc] = '0'
                        stack = append(stack, [2]int{nr, nc})
                    }
                }
            }
        }
    }
    return islands
}
""",
)

C(
    "Pacific Atlantic Water Flow",
    sig="func pacificAtlanticWaterFlow(heights [][]int) [][]int",
    ret="[][]int{}",
    main=r"""
// One row of heights per line. The answer is printed as "row col" pairs in row-major order.
res := pacificAtlanticWaterFlow(drvMatrix(L, 0, len(L)))
cells := make([][]int, len(res))
for i, c := range res {
    cells[i] = append([]int{}, c...)
}
sort.SliceStable(cells, func(i, j int) bool { return drvCmpRows(cells[i], cells[j]) < 0 })
flat := []int{}
for _, c := range cells {
    flat = append(flat, c...)
}
fmt.Println(drvJoin(flat))
""",
    solution=r"""
// Work backwards: start from each ocean's border and climb to equal or higher neighbours.
// Cells reached from both oceans can drain into both. Time O(m * n), space O(m * n).
func pacificAtlanticWaterFlow(heights [][]int) [][]int {
    res := [][]int{}
    if len(heights) == 0 || len(heights[0]) == 0 {
        return res
    }
    rows, cols := len(heights), len(heights[0])
    newGrid := func() [][]bool {
        g := make([][]bool, rows)
        for r := range g {
            g[r] = make([]bool, cols)
        }
        return g
    }
    pacific, atlantic := newGrid(), newGrid()

    var climb func(r, c int, seen [][]bool)
    climb = func(r, c int, seen [][]bool) {
        seen[r][c] = true
        for _, d := range [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}} {
            nr, nc := r+d[0], c+d[1]
            if nr >= 0 && nr < rows && nc >= 0 && nc < cols &&
                !seen[nr][nc] && heights[nr][nc] >= heights[r][c] {
                climb(nr, nc, seen)
            }
        }
    }
    for r := 0; r < rows; r++ {
        climb(r, 0, pacific)
        climb(r, cols-1, atlantic)
    }
    for c := 0; c < cols; c++ {
        climb(0, c, pacific)
        climb(rows-1, c, atlantic)
    }
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if pacific[r][c] && atlantic[r][c] {
                res = append(res, []int{r, c})
            }
        }
    }
    return res
}
""",
)
