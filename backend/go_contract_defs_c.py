"""Go contracts, part C (Partition to K Equal Sum Subsets ... Top K Frequent Elements)."""
from go_contracts import C, LIST_NODE_DOC, TREE_NODE_DOC

C(
    "Partition to K Equal Sum Subsets",
    sig="func partitionToKEqualSumSubsets(nums []int, k int) bool",
    ret="false",
    main=r"""
nums, k := drvSplitLast(drvInts(data))
fmt.Println(drvB(partitionToKEqualSumSubsets(nums, k)))
""",
    solution=r"""
import "sort"

// Backtracking: place the numbers, largest first, into k buckets that must each reach
// total/k. Buckets with the same current sum are interchangeable, so only one is tried.
func partitionToKEqualSumSubsets(nums []int, k int) bool {
    total := 0
    for _, v := range nums {
        total += v
    }
    if k <= 0 || total%k != 0 {
        return false
    }
    target := total / k
    sort.Sort(sort.Reverse(sort.IntSlice(nums))) // big numbers first fail fast
    if len(nums) > 0 && nums[0] > target {
        return false
    }
    buckets := make([]int, k)
    var place func(i int) bool
    place = func(i int) bool {
        if i == len(nums) {
            return true // every number placed and no bucket overflowed
        }
        for b := 0; b < k; b++ {
            if buckets[b]+nums[i] > target {
                continue
            }
            // Skip buckets equal to an earlier one: the outcome would be the same.
            duplicate := false
            for prev := 0; prev < b; prev++ {
                if buckets[prev] == buckets[b] {
                    duplicate = true
                    break
                }
            }
            if duplicate {
                continue
            }
            buckets[b] += nums[i]
            if place(i + 1) {
                return true
            }
            buckets[b] -= nums[i]
        }
        return false
    }
    return place(0)
}
""",
)

C(
    "Pascal's Triangle",
    sig="func generate(numRows int) [][]int",
    ret="[][]int{}",
    main=r"""
fmt.Println(drvRows(generate(drvInt(data))))
""",
    solution=r"""
// Each row starts and ends with 1; every inner value is the sum of the two values above it.
// Time O(numRows^2), space O(1) besides the output.
func generate(numRows int) [][]int {
    triangle := make([][]int, 0, numRows)
    for r := 0; r < numRows; r++ {
        row := make([]int, r+1)
        row[0], row[r] = 1, 1
        for c := 1; c < r; c++ {
            row[c] = triangle[r-1][c-1] + triangle[r-1][c]
        }
        triangle = append(triangle, row)
    }
    return triangle
}
""",
)

C(
    "Permutations",
    sig="func permutations(nums []int) [][]int",
    ret="[][]int{}",
    main=r"""
fmt.Println(drvCanonicalRows(permutations(drvInts(data)), false))
""",
    solution=r"""
// Backtracking: choose each unused number for the next position, recurse, then undo.
// Time O(n * n!), space O(n) besides the output.
func permutations(nums []int) [][]int {
    res := [][]int{}
    used := make([]bool, len(nums))
    path := make([]int, 0, len(nums))
    var build func()
    build = func() {
        if len(path) == len(nums) {
            res = append(res, append([]int{}, path...))
            return
        }
        for i, v := range nums {
            if used[i] {
                continue
            }
            used[i] = true
            path = append(path, v)
            build()
            path = path[:len(path)-1]
            used[i] = false
        }
    }
    build()
    return res
}
""",
)

C(
    "Pow(x, n)",
    sig="func powxN(x float64, n int) float64",
    ret="0.0",
    main=r"""
t := drvToks(data)
x, _ := strconv.ParseFloat(t[0], 64)
fmt.Println(drvD(powxN(x, drvInt(t[1]))))
""",
    solution=r"""
// Fast exponentiation: square the base and halve the exponent, multiplying the result in
// whenever the current exponent bit is set. Time O(log |n|), space O(1).
func powxN(x float64, n int) float64 {
    if n < 0 {
        x = 1 / x
        n = -n
    }
    result := 1.0
    for n > 0 {
        if n&1 == 1 {
            result *= x
        }
        x *= x
        n >>= 1
    }
    return result
}
""",
)

C(
    "Remove Invalid Parentheses",
    sig="func removeInvalidParentheses(s string) []string",
    ret="[]string{}",
    main=r"""
// Any order is accepted: the results are printed sorted, one per line.
out := []string{}
for _, r := range drvSortedSet(removeInvalidParentheses(strings.TrimSpace(data))) {
    if r != "" {
        out = append(out, r)
    }
}
if len(out) == 0 {
    fmt.Println("['']")
} else {
    fmt.Println(strings.Join(out, "\n"))
}
""",
    solution=r"""
// First count how many '(' and ')' must be removed, then backtrack removing exactly that
// many while keeping every prefix balanced. A set removes duplicate results.
func removeInvalidParentheses(s string) []string {
    // Minimum removals: unmatched '(' and unmatched ')'.
    removeOpen, removeClose := 0, 0
    for i := 0; i < len(s); i++ {
        switch s[i] {
        case '(':
            removeOpen++
        case ')':
            if removeOpen > 0 {
                removeOpen--
            } else {
                removeClose++
            }
        }
    }

    found := map[string]bool{}
    buf := make([]byte, 0, len(s))
    var build func(i, open, remOpen, remClose int)
    build = func(i, open, remOpen, remClose int) {
        if i == len(s) {
            if open == 0 && remOpen == 0 && remClose == 0 {
                found[string(buf)] = true
            }
            return
        }
        c := s[i]
        // Option 1: drop this parenthesis.
        if c == '(' && remOpen > 0 {
            build(i+1, open, remOpen-1, remClose)
        }
        if c == ')' && remClose > 0 {
            build(i+1, open, remOpen, remClose-1)
        }
        // Option 2: keep the character (a ')' needs an open '(' to close).
        buf = append(buf, c)
        switch {
        case c == '(':
            build(i+1, open+1, remOpen, remClose)
        case c == ')':
            if open > 0 {
                build(i+1, open-1, remOpen, remClose)
            }
        default:
            build(i+1, open, remOpen, remClose)
        }
        buf = buf[:len(buf)-1]
    }
    build(0, 0, removeOpen, removeClose)

    res := make([]string, 0, len(found))
    for candidate := range found {
        res = append(res, candidate)
    }
    return res
}
""",
)

C(
    "Remove Nth Node From End of List",
    sig="func removeNthNodeFromEndOfList(head *ListNode, n int) *ListNode",
    ret="head",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Line 1: list values. Line 2: n.
vals, n := drvSplitLast(drvInts(data))
fmt.Println(drvListStr(removeNthNodeFromEndOfList(drvList(vals), n)))
""",
    solution=r"""
// Two pointers n nodes apart: when the leading one reaches the end, the trailing one is
// right before the node to remove. A dummy head covers removing the first node.
// Time O(length), one pass; space O(1).
func removeNthNodeFromEndOfList(head *ListNode, n int) *ListNode {
    dummy := &ListNode{Next: head}
    lead, trail := dummy, dummy
    for i := 0; i < n && lead != nil; i++ {
        lead = lead.Next
    }
    if lead == nil {
        return head // n is larger than the list: nothing to remove
    }
    for lead.Next != nil {
        lead = lead.Next
        trail = trail.Next
    }
    trail.Next = trail.Next.Next
    return dummy.Next
}
""",
)

C(
    "Reorder List",
    sig="func reorderList(head *ListNode)",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Reorder in place; the driver prints the list afterwards.
head := drvList(drvInts(data))
reorderList(head)
fmt.Println(drvListStr(head))
""",
    solution=r"""
// 1. Find the middle with slow/fast pointers. 2. Reverse the second half.
// 3. Interleave the two halves. Time O(n), space O(1).
func reorderList(head *ListNode) {
    if head == nil || head.Next == nil {
        return
    }
    slow, fast := head, head
    for fast.Next != nil && fast.Next.Next != nil {
        slow = slow.Next
        fast = fast.Next.Next
    }

    // Detach and reverse the second half.
    var second *ListNode
    cur := slow.Next
    slow.Next = nil
    for cur != nil {
        next := cur.Next
        cur.Next = second
        second, cur = cur, next
    }

    // Weave: first, second, first, second, ...
    first := head
    for second != nil {
        firstNext, secondNext := first.Next, second.Next
        first.Next = second
        second.Next = firstNext
        first, second = firstNext, secondNext
    }
}
""",
)

C(
    "Reverse Bits",
    sig="func reverseBits(n uint32) uint32",
    ret="0",
    main=r"""
v, _ := strconv.ParseInt(strings.TrimSpace(data), 10, 64)
fmt.Println(reverseBits(uint32(v)))
""",
    solution=r"""
// Take the bits of n from the low end and push them into the result from the low end,
// so the first bit read ends up highest. Time O(32), space O(1).
func reverseBits(n uint32) uint32 {
    var res uint32
    for i := 0; i < 32; i++ {
        res = res<<1 | n&1
        n >>= 1
    }
    return res
}
""",
)

C(
    "Reverse Linked List",
    sig="func reverseLinkedList(head *ListNode) *ListNode",
    ret="head",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
fmt.Println(drvListStr(reverseLinkedList(drvList(drvInts(data)))))
""",
    solution=r"""
// Walk the list once, pointing every node back at the previous one. Time O(n), space O(1).
func reverseLinkedList(head *ListNode) *ListNode {
    var prev *ListNode
    for cur := head; cur != nil; {
        next := cur.Next
        cur.Next = prev
        prev, cur = cur, next
    }
    return prev
}
""",
)

C(
    "Reverse String",
    sig="func reverseString(s []byte)",
    main=r"""
// Characters are separated by spaces. Reverse in place; the driver prints the array afterwards.
t := drvToks(data)
s := make([]byte, len(t))
for i, x := range t {
    s[i] = x[0]
}
reverseString(s)
out := make([]string, len(s))
for i, c := range s {
    out[i] = string(rune(c))
}
fmt.Println(strings.Join(out, " "))
""",
    solution=r"""
// Two pointers swapping towards the middle. Time O(n), space O(1).
func reverseString(s []byte) {
    for i, j := 0, len(s)-1; i < j; i, j = i+1, j-1 {
        s[i], s[j] = s[j], s[i]
    }
}
""",
)

C(
    "Rotate Image",
    sig="func rotateImage(matrix [][]int)",
    main=r"""
// Line 1: n. Then n rows. Rotate in place; the driver prints the matrix afterwards.
n := drvInt(drvLine(L, 0))
matrix := drvMatrix(L, 1, 1+n)
rotateImage(matrix)
fmt.Println(drvRows(matrix))
""",
    solution=r"""
// A 90-degree clockwise rotation is a transpose followed by reversing every row.
// Time O(n^2), space O(1).
func rotateImage(matrix [][]int) {
    n := len(matrix)
    for r := 0; r < n; r++ {
        for c := r + 1; c < n; c++ {
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
        }
    }
    for _, row := range matrix {
        for i, j := 0, n-1; i < j; i, j = i+1, j-1 {
            row[i], row[j] = row[j], row[i]
        }
    }
}
""",
)

C(
    "Same Tree",
    sig="func sameTree(p *TreeNode, q *TreeNode) bool",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
fmt.Println(drvB(sameTree(drvTree(drvLine(L, 0)), drvTree(drvLine(L, 1)))))
""",
    solution=r"""
// Two trees are the same when their roots match and their left and right subtrees are the same.
// Time O(n), space O(height).
func sameTree(p *TreeNode, q *TreeNode) bool {
    if p == nil || q == nil {
        return p == q
    }
    return p.Val == q.Val && sameTree(p.Left, q.Left) && sameTree(p.Right, q.Right)
}
""",
)

C(
    "Search a 2D Matrix",
    sig="func searchA2dMatrix(matrix [][]int, target int) bool",
    ret="false",
    main=r"""
// One matrix row per line; the last line is the target.
matrix := drvMatrix(L, 0, len(L)-1)
target := drvInt(drvLine(L, len(L)-1))
fmt.Println(drvB(searchA2dMatrix(matrix, target)))
""",
    solution=r"""
// The rows laid end to end form one sorted array, so binary search over indexes
// 0..m*n-1 and map each index back to (row, col). Time O(log(m * n)), space O(1).
func searchA2dMatrix(matrix [][]int, target int) bool {
    if len(matrix) == 0 || len(matrix[0]) == 0 {
        return false
    }
    cols := len(matrix[0])
    lo, hi := 0, len(matrix)*cols-1
    for lo <= hi {
        mid := lo + (hi-lo)/2
        v := matrix[mid/cols][mid%cols]
        switch {
        case v == target:
            return true
        case v < target:
            lo = mid + 1
        default:
            hi = mid - 1
        }
    }
    return false
}
""",
)

C(
    "Search a 2D Matrix II",
    sig="func searchA2dMatrixIi(matrix [][]int, target int) bool",
    ret="false",
    main=r"""
// One matrix row per line; the last line is the target.
matrix := drvMatrix(L, 0, len(L)-1)
target := drvInt(drvLine(L, len(L)-1))
fmt.Println(drvB(searchA2dMatrixIi(matrix, target)))
""",
    solution=r"""
// Staircase search from the top-right corner: values to the left are smaller and values
// below are larger, so each comparison discards a whole column or row. Time O(m + n), space O(1).
func searchA2dMatrixIi(matrix [][]int, target int) bool {
    if len(matrix) == 0 {
        return false
    }
    r, c := 0, len(matrix[0])-1
    for r < len(matrix) && c >= 0 {
        switch v := matrix[r][c]; {
        case v == target:
            return true
        case v > target:
            c--
        default:
            r++
        }
    }
    return false
}
""",
)

C(
    "Serialize and Deserialize Binary Tree",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    starter=r"""
type Codec struct {
    // Add your fields here
}

func Constructor() Codec {
    return Codec{}
}

// Encodes a tree to a single string.
func (c *Codec) serialize(root *TreeNode) string {
    // Write your code here
    return ""
}

// Decodes your encoded data to a tree.
func (c *Codec) deserialize(data string) *TreeNode {
    // Write your code here
    return nil
}
""",
    main=r"""
// The driver runs deserialize(serialize(tree)) and prints the resulting tree in level order.
root := drvTree(data)
ser, deser := Constructor(), Constructor()
out := drvTreeStr(deser.deserialize(ser.serialize(root)))
if out == "" {
    fmt.Println("[]")
} else {
    fmt.Println(out)
}
""",
    solution=r"""
import (
    "strconv"
    "strings"
)

// Pre-order traversal with "#" for missing children: "1,2,#,#,3,#,#".
// The markers make the encoding unambiguous, so decoding is a single pre-order pass.
// Both directions are O(n).
type Codec struct{}

func Constructor() Codec {
    return Codec{}
}

// Encodes a tree to a single string.
func (c *Codec) serialize(root *TreeNode) string {
    parts := []string{}
    var visit func(node *TreeNode)
    visit = func(node *TreeNode) {
        if node == nil {
            parts = append(parts, "#")
            return
        }
        parts = append(parts, strconv.Itoa(node.Val))
        visit(node.Left)
        visit(node.Right)
    }
    visit(root)
    return strings.Join(parts, ",")
}

// Decodes your encoded data to a tree.
func (c *Codec) deserialize(data string) *TreeNode {
    parts := strings.Split(data, ",")
    pos := 0
    var build func() *TreeNode
    build = func() *TreeNode {
        if pos >= len(parts) {
            return nil
        }
        tok := parts[pos]
        pos++
        if tok == "#" {
            return nil
        }
        val, _ := strconv.Atoi(tok)
        node := &TreeNode{Val: val}
        node.Left = build()
        node.Right = build()
        return node
    }
    return build()
}
""",
)

C(
    "Sliding Window Maximum",
    sig="func slidingWindowMaximum(nums []int, k int) []int",
    ret="[]int{}",
    main=r"""
nums := drvInts(drvLine(L, 0))
k := drvInt(drvLine(L, 1))
fmt.Println(drvJoin(slidingWindowMaximum(nums, k)))
""",
    solution=r"""
// Monotonic deque of indexes whose values decrease from front to back: the front is always
// the maximum of the current window. Each index enters and leaves once. Time O(n), space O(k).
func slidingWindowMaximum(nums []int, k int) []int {
    res := []int{}
    if k <= 0 || len(nums) == 0 {
        return res
    }
    deque := []int{}
    for i, v := range nums {
        // Values smaller than v can never be a maximum again.
        for len(deque) > 0 && nums[deque[len(deque)-1]] <= v {
            deque = deque[:len(deque)-1]
        }
        deque = append(deque, i)
        if deque[0] <= i-k {
            deque = deque[1:] // the front slid out of the window
        }
        if i >= k-1 {
            res = append(res, nums[deque[0]])
        }
    }
    return res
}
""",
)

C(
    "Subarray Sum Equals K",
    sig="func subarraySumEqualsK(nums []int, k int) int",
    ret="0",
    main=r"""
nums := drvInts(drvLine(L, 0))
k := drvInt(drvLine(L, 1))
fmt.Println(subarraySumEqualsK(nums, k))
""",
    solution=r"""
// Prefix sums: a subarray ending here sums to k for every earlier prefix equal to
// (current prefix - k). A map counts how often each prefix sum has occurred.
// Time O(n), space O(n).
func subarraySumEqualsK(nums []int, k int) int {
    seen := map[int]int{0: 1} // the empty prefix
    count, prefix := 0, 0
    for _, v := range nums {
        prefix += v
        count += seen[prefix-k]
        seen[prefix]++
    }
    return count
}
""",
)

C(
    "Subsets",
    sig="func subsets(nums []int) [][]int",
    ret="[][]int{}",
    main=r"""
// Any order is accepted. Each subset is printed in the order its values appear in the input.
nums := drvInts(data)
position := map[int]int{}
for i, v := range nums {
    if _, ok := position[v]; !ok {
        position[v] = i
    }
}
res := subsets(nums)
// Canonical order: by the bitmask of chosen positions (empty set first).
type keyed struct {
    mask uint64
    row  []int
}
items := make([]keyed, len(res))
for i, s := range res {
    row := append([]int{}, s...)
    sort.SliceStable(row, func(a, b int) bool { return position[row[a]] < position[row[b]] })
    var mask uint64
    for _, v := range row {
        mask |= 1 << uint(position[v])
    }
    items[i] = keyed{mask, row}
}
sort.SliceStable(items, func(a, b int) bool { return items[a].mask < items[b].mask })
rows := make([][]int, len(items))
for i, it := range items {
    rows[i] = it.row
}
fmt.Println(drvRows(rows))
""",
    solution=r"""
// Backtracking: for every position decide to skip it or take it; each path through the
// decisions is one subset. Time O(n * 2^n), space O(n) besides the output.
func subsets(nums []int) [][]int {
    res := [][]int{}
    path := []int{}
    var build func(start int)
    build = func(start int) {
        res = append(res, append([]int{}, path...))
        for i := start; i < len(nums); i++ {
            path = append(path, nums[i])
            build(i + 1)
            path = path[:len(path)-1]
        }
    }
    build(0)
    return res
}
""",
)

C(
    "Symmetric Tree",
    sig="func symmetricTree(root *TreeNode) bool",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
fmt.Println(drvB(symmetricTree(drvTree(data))))
""",
    solution=r"""
// A tree is symmetric when its left and right subtrees mirror each other:
// equal roots, and each one's left subtree mirrors the other's right subtree.
// Time O(n), space O(height).
func symmetricTree(root *TreeNode) bool {
    var mirror func(a, b *TreeNode) bool
    mirror = func(a, b *TreeNode) bool {
        if a == nil || b == nil {
            return a == b
        }
        return a.Val == b.Val && mirror(a.Left, b.Right) && mirror(a.Right, b.Left)
    }
    return root == nil || mirror(root.Left, root.Right)
}
""",
)

C(
    "Target Sum",
    sig="func targetSum(nums []int, target int) int",
    ret="0",
    main=r"""
nums, target := drvSplitLast(drvInts(data))
fmt.Println(targetSum(nums, target))
""",
    solution=r"""
// If P is the sum of the numbers given '+', then P - (total - P) = target, so
// P = (total + target) / 2. Count the subsets with sum P (0/1 knapsack).
// Time O(n * P), space O(P).
func targetSum(nums []int, target int) int {
    // A number's sign does not matter (we choose + or - anyway), so work with magnitudes.
    total := 0
    for i, v := range nums {
        if v < 0 {
            nums[i] = -v
        }
        total += nums[i]
    }
    if target > total || target < -total || (total+target)%2 != 0 {
        return 0
    }
    goal := (total + target) / 2
    ways := make([]int, goal+1)
    ways[0] = 1
    for _, v := range nums {
        for s := goal; s >= v; s-- { // downwards: each number is used at most once
            ways[s] += ways[s-v]
        }
    }
    return ways[goal]
}
""",
)

C(
    "Valid Parentheses",
    sig="func isValid(s string) bool",
    ret="false",
    main=r"""
fmt.Println(drvB(isValid(data)))
""",
    solution=r"""
// Stack of open brackets: every closing bracket must match the most recent open one.
// Time O(n), space O(n).
func isValid(s string) bool {
    closes := map[byte]byte{')': '(', ']': '[', '}': '{'}
    stack := []byte{}
    for i := 0; i < len(s); i++ {
        c := s[i]
        switch c {
        case '(', '[', '{':
            stack = append(stack, c)
        case ')', ']', '}':
            if len(stack) == 0 || stack[len(stack)-1] != closes[c] {
                return false
            }
            stack = stack[:len(stack)-1]
        }
    }
    return len(stack) == 0
}
""",
)

C(
    "Validate Binary Search Tree",
    sig="func validateBinarySearchTree(root *TreeNode) bool",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
fmt.Println(drvB(validateBinarySearchTree(drvTree(data))))
""",
    solution=r"""
// Every node must lie strictly between the bounds inherited from its ancestors.
// Pointers serve as optional bounds (nil = unbounded). Time O(n), space O(height).
func validateBinarySearchTree(root *TreeNode) bool {
    var valid func(node *TreeNode, low, high *int) bool
    valid = func(node *TreeNode, low, high *int) bool {
        if node == nil {
            return true
        }
        if (low != nil && node.Val <= *low) || (high != nil && node.Val >= *high) {
            return false
        }
        return valid(node.Left, low, &node.Val) && valid(node.Right, &node.Val, high)
    }
    return valid(root, nil, nil)
}
""",
)

C(
    "Word Break",
    sig="func wordBreak(s string, wordDict []string) bool",
    ret="false",
    main=r"""
// Line 1: s. Line 2: dictionary words separated by spaces.
s := drvLine(L, 0)
wordDict := drvToks(drvLine(L, 1))
fmt.Println(drvB(wordBreak(s, wordDict)))
""",
    solution=r"""
// DP over prefixes: canBreak[i] is true when s[:i] splits into dictionary words, i.e. some
// earlier breakable prefix s[:j] is followed by a word s[j:i].
// Time O(n * maxWordLen) substring checks, space O(n + dictionary).
func wordBreak(s string, wordDict []string) bool {
    words := make(map[string]bool, len(wordDict))
    maxLen := 0
    for _, w := range wordDict {
        words[w] = true
        maxLen = max(maxLen, len(w))
    }
    canBreak := make([]bool, len(s)+1)
    canBreak[0] = true
    for i := 1; i <= len(s); i++ {
        for j := i - 1; j >= 0 && i-j <= maxLen; j-- {
            if canBreak[j] && words[s[j:i]] {
                canBreak[i] = true
                break
            }
        }
    }
    return canBreak[len(s)]
}
""",
)

C(
    "Word Break II",
    sig="func wordBreakIi(s string, wordDict []string) []string",
    ret="[]string{}",
    main=r"""
// Line 1: s. Line 2: dictionary words. Any order is accepted: sentences are printed sorted, one per line.
s := strings.TrimSpace(drvLine(L, 0))
wordDict := drvToks(drvLine(L, 1))
fmt.Println(strings.Join(drvSortedSet(wordBreakIi(s, wordDict)), "\n"))
""",
    solution=r"""
// DFS with memoization: sentences(start) lists every way to split s[start:], built from a
// dictionary word at the front plus every split of what follows.
func wordBreakIi(s string, wordDict []string) []string {
    words := make(map[string]bool, len(wordDict))
    for _, w := range wordDict {
        words[w] = true
    }
    memo := map[int][]string{}
    var sentences func(start int) []string
    sentences = func(start int) []string {
        if cached, ok := memo[start]; ok {
            return cached
        }
        res := []string{}
        for end := start + 1; end <= len(s); end++ {
            word := s[start:end]
            if !words[word] {
                continue
            }
            if end == len(s) {
                res = append(res, word)
                continue
            }
            for _, rest := range sentences(end) {
                res = append(res, word+" "+rest)
            }
        }
        memo[start] = res
        return res
    }
    return sentences(0)
}
""",
)

C(
    "Word Search II",
    sig="func wordSearchIi(board [][]byte, words []string) []string",
    ret="[]string{}",
    main=r"""
// One board row per line (letters separated by spaces); the last line is the word list.
// Any order is accepted: found words are printed in word-list order.
board := make([][]byte, len(L)-1)
for i := range board {
    cells := drvToks(L[i])
    board[i] = make([]byte, len(cells))
    for j, c := range cells {
        board[i][j] = c[0]
    }
}
words := drvToks(drvLine(L, len(L)-1))
found := map[string]bool{}
for _, w := range wordSearchIi(board, words) {
    found[w] = true
}
out := []string{}
for _, w := range words {
    if found[w] {
        delete(found, w)
        out = append(out, w)
    }
}
fmt.Println(strings.Join(out, " "))
""",
    solution=r"""
// Put all words in a trie, then DFS from every cell while walking the trie in step, so all
// words are searched at once. A found word is cleared from the trie to avoid duplicates.
// Time O(m * n * 4 * 3^(L-1)) for words of length up to L.
type trieNode struct {
    children map[byte]*trieNode
    word     string // set on the node that ends a word
}

func wordSearchIi(board [][]byte, words []string) []string {
    root := &trieNode{children: map[byte]*trieNode{}}
    for _, w := range words {
        node := root
        for i := 0; i < len(w); i++ {
            next, ok := node.children[w[i]]
            if !ok {
                next = &trieNode{children: map[byte]*trieNode{}}
                node.children[w[i]] = next
            }
            node = next
        }
        node.word = w
    }

    res := []string{}
    var search func(r, c int, node *trieNode)
    search = func(r, c int, node *trieNode) {
        if r < 0 || r >= len(board) || c < 0 || c >= len(board[r]) {
            return
        }
        letter := board[r][c]
        next, ok := node.children[letter]
        if !ok { // also covers visited cells, which are marked '#'
            return
        }
        if next.word != "" {
            res = append(res, next.word)
            next.word = ""
        }
        board[r][c] = '#'
        search(r+1, c, next)
        search(r-1, c, next)
        search(r, c+1, next)
        search(r, c-1, next)
        board[r][c] = letter
        if len(next.children) == 0 {
            delete(node.children, letter) // prune exhausted branches
        }
    }
    for r := range board {
        for c := range board[r] {
            search(r, c, root)
        }
    }
    return res
}
""",
)

C(
    "Top K Frequent Elements",
    sig="func topKFrequentElements(nums []int, k int) []int",
    ret="[]int{}",
    main=r"""
// Line 1: nums. Line 2: k. Any order is accepted: printed most frequent first (ties by first appearance).
nums := drvInts(drvLine(L, 0))
k := drvInt(drvLine(L, 1))
res := append([]int{}, topKFrequentElements(nums, k)...)
freq := map[int]int{}
first := map[int]int{}
for i, v := range nums {
    freq[v]++
    if _, ok := first[v]; !ok {
        first[v] = i
    }
}
firstOf := func(v int) int {
    if i, ok := first[v]; ok {
        return i
    }
    return len(nums) + 1
}
sort.SliceStable(res, func(a, b int) bool {
    if freq[res[a]] != freq[res[b]] {
        return freq[res[a]] > freq[res[b]]
    }
    return firstOf(res[a]) < firstOf(res[b])
})
fmt.Println(drvJoin(res))
""",
    solution=r"""
// Bucket sort by frequency: bucket f holds the values that occur exactly f times, and a
// frequency is at most len(nums). Reading the buckets from the top yields the k most
// frequent values. Time O(n), space O(n).
func topKFrequentElements(nums []int, k int) []int {
    freq := map[int]int{}
    order := []int{} // distinct values in order of first appearance
    for _, v := range nums {
        if freq[v] == 0 {
            order = append(order, v)
        }
        freq[v]++
    }
    buckets := make([][]int, len(nums)+1)
    for _, v := range order {
        buckets[freq[v]] = append(buckets[freq[v]], v)
    }
    res := make([]int, 0, k)
    for f := len(nums); f >= 1 && len(res) < k; f-- {
        for _, v := range buckets[f] {
            if len(res) == k {
                break
            }
            res = append(res, v)
        }
    }
    return res
}
""",
)
