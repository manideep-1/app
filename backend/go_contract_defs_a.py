"""Go contracts, part A (3Sum ... K Closest Points to Origin). Code is written with 4-space
indentation and converted to tabs on registration."""
from go_contracts import C, GRAPH_NODE_DOC, TREE_NODE_DOC

C(
    "3Sum",
    sig="func threeSum(nums []int) [][]int",
    ret="[][]int{}",
    main=r"""
fmt.Println(drvCanonicalRows(threeSum(drvInts(data)), true))
""",
    solution=r"""
import "sort"

// Sort, then fix the smallest value and close in on the other two with two pointers.
// Time O(n^2), space O(1) besides the output.
func threeSum(nums []int) [][]int {
    sort.Ints(nums)
    res := [][]int{}
    n := len(nums)
    for i := 0; i < n-2; i++ {
        if i > 0 && nums[i] == nums[i-1] {
            continue // same first value: would repeat triplets
        }
        if nums[i] > 0 {
            break // three positive numbers cannot sum to zero
        }
        lo, hi := i+1, n-1
        for lo < hi {
            sum := nums[i] + nums[lo] + nums[hi]
            switch {
            case sum < 0:
                lo++
            case sum > 0:
                hi--
            default:
                res = append(res, []int{nums[i], nums[lo], nums[hi]})
                lo++
                hi--
                for lo < hi && nums[lo] == nums[lo-1] {
                    lo++
                }
                for lo < hi && nums[hi] == nums[hi+1] {
                    hi--
                }
            }
        }
    }
    return res
}
""",
)

C(
    "Add and Search Word",
    starter=r"""
type WordDictionary struct {
    // Add your fields here
}

func Constructor() WordDictionary {
    return WordDictionary{}
}

func (d *WordDictionary) AddWord(word string) {
    // Write your code here
}

func (d *WordDictionary) Search(word string) bool {
    // Write your code here ('.' matches any single letter)
    return false
}
""",
    main=r"""
t := drvToks(data)
dict := Constructor()
out := []string{}
for i := 0; i+1 < len(t); i += 2 {
    switch t[i] {
    case "addWord":
        dict.AddWord(t[i+1])
    case "search":
        out = append(out, drvB(dict.Search(t[i+1])))
    }
}
if len(out) == 0 {
    fmt.Println("None")
} else {
    fmt.Println(strings.Join(out, " "))
}
""",
    solution=r"""
// Trie of lowercase letters; '.' in a search tries every child.
// AddWord O(L); Search O(L) without dots, up to O(26^d * L) with d dots.
type trieNode struct {
    children [26]*trieNode
    isWord   bool
}

type WordDictionary struct {
    root *trieNode
}

func Constructor() WordDictionary {
    return WordDictionary{root: &trieNode{}}
}

func (d *WordDictionary) AddWord(word string) {
    node := d.root
    for i := 0; i < len(word); i++ {
        c := word[i] - 'a'
        if node.children[c] == nil {
            node.children[c] = &trieNode{}
        }
        node = node.children[c]
    }
    node.isWord = true
}

func (d *WordDictionary) Search(word string) bool {
    return matches(d.root, word)
}

// matches reports whether word can be read starting from node.
func matches(node *trieNode, word string) bool {
    for i := 0; i < len(word); i++ {
        if word[i] == '.' {
            for _, child := range node.children {
                if child != nil && matches(child, word[i+1:]) {
                    return true
                }
            }
            return false
        }
        node = node.children[word[i]-'a']
        if node == nil {
            return false
        }
    }
    return node.isWord
}
""",
)

C(
    "Binary Tree Level Order Traversal",
    sig="func binaryTreeLevelOrderTraversal(root *TreeNode) [][]int",
    ret="[][]int{}",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
fmt.Println(drvRows(binaryTreeLevelOrderTraversal(drvTree(data))))
""",
    solution=r"""
// Breadth-first search, one level per round. Time O(n), space O(width).
func binaryTreeLevelOrderTraversal(root *TreeNode) [][]int {
    res := [][]int{}
    if root == nil {
        return res
    }
    level := []*TreeNode{root}
    for len(level) > 0 {
        vals := make([]int, 0, len(level))
        next := []*TreeNode{}
        for _, node := range level {
            vals = append(vals, node.Val)
            if node.Left != nil {
                next = append(next, node.Left)
            }
            if node.Right != nil {
                next = append(next, node.Right)
            }
        }
        res = append(res, vals)
        level = next
    }
    return res
}
""",
)

C(
    "Binary Tree Maximum Path Sum",
    sig="func binaryTreeMaximumPathSum(root *TreeNode) int",
    ret="0",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
fmt.Println(binaryTreeMaximumPathSum(drvTree(data)))
""",
    solution=r"""
// Post-order DFS: every node reports the best downward path starting at it, and is also
// tried as the highest point ("bend") of a path. Time O(n), space O(height).
func binaryTreeMaximumPathSum(root *TreeNode) int {
    if root == nil {
        return 0
    }
    best := root.Val
    var gain func(node *TreeNode) int
    gain = func(node *TreeNode) int {
        if node == nil {
            return 0
        }
        left := max(gain(node.Left), 0) // a negative branch is simply not taken
        right := max(gain(node.Right), 0)
        best = max(best, node.Val+left+right)
        return node.Val + max(left, right)
    }
    gain(root)
    return best
}
""",
)

C(
    "Clone Graph",
    sig="func cloneGraph(node *Node) *Node",
    ret="nil",
    doc=GRAPH_NODE_DOC,
    needs=("Node",),
    main=r"""
// Input: undirected edges as "u v" pairs (a single value is a one-node graph).
// The driver clones from the first node, checks the copy is deep, and prints the graph back.
t := drvInts(data)
if len(t) == 0 {
    fmt.Println("")
    return
}
nodes := map[int]*Node{}
for _, v := range t {
    if nodes[v] == nil {
        nodes[v] = &Node{Val: v}
    }
}
link := func(a, b *Node) {
    for _, x := range a.Neighbors {
        if x == b {
            return
        }
    }
    a.Neighbors = append(a.Neighbors, b)
}
for i := 0; i+1 < len(t); i += 2 {
    link(nodes[t[i]], nodes[t[i+1]])
    link(nodes[t[i+1]], nodes[t[i]])
}
start := nodes[t[0]]
clone := cloneGraph(start)
if clone == nil {
    fmt.Println("null")
    return
}
// Walk the original and the copy together: same values and neighbor order, but no shared objects.
originals := map[*Node]bool{}
for _, n := range nodes {
    originals[n] = true
}
match := map[*Node]*Node{start: clone}
queue := []*Node{start}
for len(queue) > 0 {
    o := queue[0]
    queue = queue[1:]
    c := match[o]
    if c == nil || originals[c] || c.Val != o.Val || len(c.Neighbors) != len(o.Neighbors) {
        fmt.Println("not a deep copy")
        return
    }
    for i, on := range o.Neighbors {
        cn := c.Neighbors[i]
        if known, ok := match[on]; !ok {
            match[on] = cn
            queue = append(queue, on)
        } else if known != cn {
            fmt.Println("not a deep copy")
            return
        }
    }
}
fmt.Println(strings.TrimSpace(data))
""",
    solution=r"""
// Depth-first copy with a map from each original node to its clone, so every node is
// created exactly once and cycles end. Time O(V + E), space O(V).
func cloneGraph(node *Node) *Node {
    clones := map[*Node]*Node{}
    var clone func(n *Node) *Node
    clone = func(n *Node) *Node {
        if n == nil {
            return nil
        }
        if c, ok := clones[n]; ok {
            return c
        }
        c := &Node{Val: n.Val, Neighbors: make([]*Node, 0, len(n.Neighbors))}
        clones[n] = c // register before recursing: neighbors may point back here
        for _, nb := range n.Neighbors {
            c.Neighbors = append(c.Neighbors, clone(nb))
        }
        return c
    }
    return clone(node)
}
""",
)

C(
    "Coin Change",
    sig="func coinChange(coins []int, amount int) int",
    ret="-1",
    main=r"""
coins := drvInts(drvLine(L, 0))
amount := drvInt(drvLine(L, 1))
fmt.Println(coinChange(coins, amount))
""",
    solution=r"""
// Bottom-up DP: dp[a] = fewest coins that make amount a. Time O(amount * coins), space O(amount).
func coinChange(coins []int, amount int) int {
    unreachable := amount + 1 // more coins than any real answer
    dp := make([]int, amount+1)
    for a := 1; a <= amount; a++ {
        dp[a] = unreachable
        for _, coin := range coins {
            if coin <= a && dp[a-coin]+1 < dp[a] {
                dp[a] = dp[a-coin] + 1
            }
        }
    }
    if dp[amount] == unreachable {
        return -1
    }
    return dp[amount]
}
""",
)

C(
    "Combination Sum",
    sig="func combinationSum(candidates []int, target int) [][]int",
    ret="[][]int{}",
    main=r"""
candidates := drvInts(drvLine(L, 0))
target := drvInt(drvLine(L, 1))
fmt.Println(drvCanonicalRows(combinationSum(candidates, target), true))
""",
    solution=r"""
import "sort"

// Backtracking over sorted candidates. Each call may reuse the current candidate or move on to
// a later one, so every combination is produced once (in non-decreasing order).
func combinationSum(candidates []int, target int) [][]int {
    sort.Ints(candidates)
    res := [][]int{}
    path := []int{}
    var search func(start, remaining int)
    search = func(start, remaining int) {
        if remaining == 0 {
            res = append(res, append([]int{}, path...))
            return
        }
        for i := start; i < len(candidates); i++ {
            if candidates[i] > remaining {
                break // sorted: everything after is too large as well
            }
            path = append(path, candidates[i])
            search(i, remaining-candidates[i])
            path = path[:len(path)-1]
        }
    }
    search(0, target)
    return res
}
""",
)

C(
    "Course Schedule",
    sig="func courseSchedule(numCourses int, prerequisites [][]int) bool",
    ret="false",
    main=r"""
numCourses := drvInt(drvLine(L, 0))
prerequisites := drvPairs(drvInts(drvLine(L, 1)))
fmt.Println(drvB(courseSchedule(numCourses, prerequisites)))
""",
    solution=r"""
// Kahn's topological sort: all courses can be taken iff the prerequisite graph has no cycle.
// Time O(V + E), space O(V + E).
func courseSchedule(numCourses int, prerequisites [][]int) bool {
    next := make([][]int, numCourses)
    indegree := make([]int, numCourses)
    for _, p := range prerequisites {
        course, pre := p[0], p[1]
        next[pre] = append(next[pre], course)
        indegree[course]++
    }
    queue := []int{}
    for c := 0; c < numCourses; c++ {
        if indegree[c] == 0 {
            queue = append(queue, c)
        }
    }
    taken := 0
    for len(queue) > 0 {
        c := queue[0]
        queue = queue[1:]
        taken++
        for _, n := range next[c] {
            indegree[n]--
            if indegree[n] == 0 {
                queue = append(queue, n)
            }
        }
    }
    return taken == numCourses
}
""",
)

C(
    "Edit Distance",
    sig="func editDistance(word1 string, word2 string) int",
    ret="0",
    main=r"""
t := append(drvToks(data), "", "")
fmt.Println(editDistance(t[0], t[1]))
""",
    solution=r"""
// Levenshtein DP kept in a single row: dp[j] = edits to turn the processed prefix of word1
// into word2[:j]. Time O(m * n), space O(n).
func editDistance(word1 string, word2 string) int {
    m, n := len(word1), len(word2)
    dp := make([]int, n+1)
    for j := range dp {
        dp[j] = j
    }
    for i := 1; i <= m; i++ {
        diag := dp[0] // dp[i-1][j-1]
        dp[0] = i
        for j := 1; j <= n; j++ {
            above := dp[j]
            if word1[i-1] == word2[j-1] {
                dp[j] = diag
            } else {
                dp[j] = 1 + min(diag, above, dp[j-1]) // replace, delete, insert
            }
            diag = above
        }
    }
    return dp[n]
}
""",
)

C(
    "Evaluate Reverse Polish Notation",
    sig="func evaluateReversePolishNotation(tokens []string) int",
    ret="0",
    main=r"""
fmt.Println(evaluateReversePolishNotation(drvToks(data)))
""",
    solution=r"""
import "strconv"

// Stack of operands: an operator pops two values and pushes the result.
// Division truncates toward zero, which is what Go's / does. Time O(n), space O(n).
func evaluateReversePolishNotation(tokens []string) int {
    stack := []int{}
    for _, tok := range tokens {
        switch tok {
        case "+", "-", "*", "/":
            a, b := stack[len(stack)-2], stack[len(stack)-1]
            stack = stack[:len(stack)-2]
            switch tok {
            case "+":
                stack = append(stack, a+b)
            case "-":
                stack = append(stack, a-b)
            case "*":
                stack = append(stack, a*b)
            default:
                stack = append(stack, a/b)
            }
        default:
            v, _ := strconv.Atoi(tok)
            stack = append(stack, v)
        }
    }
    return stack[len(stack)-1]
}
""",
)

C(
    "Find First and Last Position of Element in Sorted Array",
    sig="func findFirstAndLastPositionOfElementInSortedArray(nums []int, target int) []int",
    ret="[]int{-1, -1}",
    main=r"""
nums := drvInts(drvLine(L, 0))
target := drvInt(drvLine(L, 1))
fmt.Println(drvJoin(findFirstAndLastPositionOfElementInSortedArray(nums, target)))
""",
    solution=r"""
// Two binary searches: the first index >= target and the first index > target.
// Time O(log n), space O(1).
func findFirstAndLastPositionOfElementInSortedArray(nums []int, target int) []int {
    // lowerBound returns the first index whose value is >= x.
    lowerBound := func(x int) int {
        lo, hi := 0, len(nums)
        for lo < hi {
            mid := lo + (hi-lo)/2
            if nums[mid] < x {
                lo = mid + 1
            } else {
                hi = mid
            }
        }
        return lo
    }
    first := lowerBound(target)
    if first == len(nums) || nums[first] != target {
        return []int{-1, -1}
    }
    return []int{first, lowerBound(target+1) - 1}
}
""",
)

C(
    "Find Median from Data Stream",
    starter=r"""
type MedianFinder struct {
    // Add your fields here
}

func Constructor() MedianFinder {
    return MedianFinder{}
}

func (m *MedianFinder) AddNum(num int) {
    // Write your code here
}

func (m *MedianFinder) FindMedian() float64 {
    // Write your code here
    return 0.0
}
""",
    main=r"""
t := drvToks(data)
mf := Constructor()
out := []string{}
count := 0
for i := 0; i < len(t); i++ {
    if t[i] == "addNum" && i+1 < len(t) {
        i++
        mf.AddNum(drvInt(t[i]))
        count++
    } else if t[i] == "findMedian" && count > 0 {
        out = append(out, drvD(mf.FindMedian()))
    }
}
fmt.Println(strings.Join(out, " "))
""",
    solution=r"""
import "container/heap"

// Two heaps: a max-heap with the smaller half and a min-heap with the larger half.
// The halves differ in size by at most one, so the median sits at the tops.
// AddNum O(log n), FindMedian O(1).
type intHeap struct {
    vals []int
    less func(a, b int) bool
}

func (h *intHeap) Len() int           { return len(h.vals) }
func (h *intHeap) Less(i, j int) bool { return h.less(h.vals[i], h.vals[j]) }
func (h *intHeap) Swap(i, j int)      { h.vals[i], h.vals[j] = h.vals[j], h.vals[i] }
func (h *intHeap) Push(x any)         { h.vals = append(h.vals, x.(int)) }
func (h *intHeap) Pop() any {
    last := h.vals[len(h.vals)-1]
    h.vals = h.vals[:len(h.vals)-1]
    return last
}

type MedianFinder struct {
    low  *intHeap // max-heap: smaller half
    high *intHeap // min-heap: larger half
}

func Constructor() MedianFinder {
    return MedianFinder{
        low:  &intHeap{less: func(a, b int) bool { return a > b }},
        high: &intHeap{less: func(a, b int) bool { return a < b }},
    }
}

func (m *MedianFinder) AddNum(num int) {
    // Route the number through low so that everything in low <= everything in high.
    heap.Push(m.low, num)
    heap.Push(m.high, heap.Pop(m.low))
    if m.high.Len() > m.low.Len() {
        heap.Push(m.low, heap.Pop(m.high))
    }
}

func (m *MedianFinder) FindMedian() float64 {
    if m.low.Len() > m.high.Len() {
        return float64(m.low.vals[0])
    }
    return float64(m.low.vals[0]+m.high.vals[0]) / 2
}
""",
)

C(
    "Find the Duplicate Number",
    sig="func findTheDuplicateNumber(nums []int) int",
    ret="0",
    main=r"""
fmt.Println(findTheDuplicateNumber(drvInts(data)))
""",
    solution=r"""
// Floyd's cycle detection: treat i -> nums[i] as a linked list; the duplicate value is the
// entrance of the cycle. Time O(n), space O(1), and the array is not modified.
func findTheDuplicateNumber(nums []int) int {
    slow, fast := nums[0], nums[nums[0]]
    for slow != fast {
        slow = nums[slow]
        fast = nums[nums[fast]]
    }
    // Restart one pointer: both now meet at the cycle entrance.
    slow = 0
    for slow != fast {
        slow = nums[slow]
        fast = nums[fast]
    }
    return slow
}
""",
)

C(
    "First Bad Version",
    sig="func firstBadVersion(n int) int",
    ret="0",
    doc="/* The isBadVersion API is provided by the judge: func isBadVersion(version int) bool */\n",
    needs=("isBadVersion",),
    main=r"""
n := drvInt(drvLine(L, 0))
drvFirstBad = drvInt(drvLine(L, 1))
fmt.Println(firstBadVersion(n))
""",
    solution=r"""
// Binary search for the first version where isBadVersion flips to true.
// Time O(log n) API calls, space O(1).
func firstBadVersion(n int) int {
    lo, hi := 1, n
    for lo < hi {
        mid := lo + (hi-lo)/2
        if isBadVersion(mid) {
            hi = mid // mid may be the first bad one
        } else {
            lo = mid + 1
        }
    }
    return lo
}
""",
)

C(
    "Generate Parentheses",
    sig="func generateParentheses(n int) []string",
    ret="[]string{}",
    main=r"""
fmt.Println(strings.Join(generateParentheses(drvInt(data)), "\n"))
""",
    solution=r"""
// Backtracking: add '(' while some remain, add ')' only when it closes an open one.
// Every prefix stays valid, so only well-formed strings are built.
func generateParentheses(n int) []string {
    res := []string{}
    buf := make([]byte, 0, 2*n)
    var build func(open, closed int)
    build = func(open, closed int) {
        if len(buf) == 2*n {
            res = append(res, string(buf))
            return
        }
        if open < n {
            buf = append(buf, '(')
            build(open+1, closed)
            buf = buf[:len(buf)-1]
        }
        if closed < open {
            buf = append(buf, ')')
            build(open, closed+1)
            buf = buf[:len(buf)-1]
        }
    }
    build(0, 0)
    return res
}
""",
)

C(
    "Group Anagrams",
    sig="func groupAnagrams(strs []string) [][]string",
    ret="[][]string{}",
    main=r"""
res := groupAnagrams(drvToks(data))
out := make([]string, len(res))
for i, g := range res {
    out[i] = strings.Join(g, ",")
}
fmt.Println(strings.Join(out, "\n"))
""",
    solution=r"""
// Anagrams share the same character counts, so the counts are the grouping key.
// Groups keep the order in which they first appear. Time O(n * L), space O(n * L).
func groupAnagrams(strs []string) [][]string {
    index := map[[256]int]int{} // character counts -> position of the group in res
    res := [][]string{}
    for _, s := range strs {
        var key [256]int
        for i := 0; i < len(s); i++ {
            key[s[i]]++
        }
        g, ok := index[key]
        if !ok {
            g = len(res)
            index[key] = g
            res = append(res, nil)
        }
        res[g] = append(res[g], s)
    }
    return res
}
""",
)

C(
    "Implement Queue using Stacks",
    starter=r"""
type MyQueue struct {
    // Add your fields here
}

func Constructor() MyQueue {
    return MyQueue{}
}

func (q *MyQueue) Push(x int) {
    // Write your code here
}

func (q *MyQueue) Pop() int {
    // Write your code here
    return 0
}

func (q *MyQueue) Peek() int {
    // Write your code here
    return 0
}

func (q *MyQueue) Empty() bool {
    // Write your code here
    return true
}
""",
    main=r"""
t := drvToks(data)
q := Constructor()
out := []string{}
size := 0
for i := 0; i < len(t); i++ {
    switch t[i] {
    case "push":
        if i+1 < len(t) {
            i++
            q.Push(drvInt(t[i]))
            size++
        }
    case "peek":
        if size > 0 {
            out = append(out, strconv.Itoa(q.Peek()))
        } else {
            out = append(out, "None")
        }
    case "pop":
        if size > 0 {
            out = append(out, strconv.Itoa(q.Pop()))
            size--
        } else {
            out = append(out, "None")
        }
    }
}
if len(out) == 0 {
    fmt.Println("None")
} else {
    fmt.Println(strings.Join(out, " "))
}
""",
    solution=r"""
// Two stacks: pushes go to `in`; pops and peeks come from `out`, which is refilled from `in`
// (reversing the order) only when it runs empty. Every element moves once: amortized O(1).
type MyQueue struct {
    in  []int
    out []int
}

func Constructor() MyQueue {
    return MyQueue{}
}

func (q *MyQueue) Push(x int) {
    q.in = append(q.in, x)
}

func (q *MyQueue) Pop() int {
    front := q.Peek()
    q.out = q.out[:len(q.out)-1]
    return front
}

func (q *MyQueue) Peek() int {
    if len(q.out) == 0 {
        for len(q.in) > 0 {
            q.out = append(q.out, q.in[len(q.in)-1])
            q.in = q.in[:len(q.in)-1]
        }
    }
    return q.out[len(q.out)-1]
}

func (q *MyQueue) Empty() bool {
    return len(q.in) == 0 && len(q.out) == 0
}
""",
)

C(
    "Implement Stack using Queues",
    starter=r"""
type MyStack struct {
    // Add your fields here
}

func Constructor() MyStack {
    return MyStack{}
}

func (s *MyStack) Push(x int) {
    // Write your code here
}

func (s *MyStack) Pop() int {
    // Write your code here
    return 0
}

func (s *MyStack) Top() int {
    // Write your code here
    return 0
}

func (s *MyStack) Empty() bool {
    // Write your code here
    return true
}
""",
    main=r"""
t := drvToks(data)
st := Constructor()
out := []string{}
size := 0
for i := 0; i < len(t); i++ {
    switch {
    case t[i] == "push":
        if i+1 < len(t) {
            i++
            st.Push(drvInt(t[i]))
            size++
        }
    case t[i] == "pop" && size > 0:
        out = append(out, strconv.Itoa(st.Pop()))
        size--
    case t[i] == "top" && size > 0:
        out = append(out, strconv.Itoa(st.Top()))
    }
}
fmt.Println(strings.Join(out, " "))
""",
    solution=r"""
// One queue: after enqueuing x, rotate the older elements behind it so the newest element
// is always at the front. Push O(n); Pop, Top and Empty O(1).
type MyStack struct {
    queue []int
}

func Constructor() MyStack {
    return MyStack{}
}

func (s *MyStack) Push(x int) {
    s.queue = append(s.queue, x)
    for i := 0; i < len(s.queue)-1; i++ {
        // dequeue from the front, enqueue at the back
        s.queue = append(s.queue[1:], s.queue[0])
    }
}

func (s *MyStack) Pop() int {
    top := s.queue[0]
    s.queue = s.queue[1:]
    return top
}

func (s *MyStack) Top() int {
    return s.queue[0]
}

func (s *MyStack) Empty() bool {
    return len(s.queue) == 0
}
""",
)

C(
    "Implement Trie",
    starter=r"""
type Trie struct {
    // Add your fields here
}

func Constructor() Trie {
    return Trie{}
}

func (t *Trie) Insert(word string) {
    // Write your code here
}

func (t *Trie) Search(word string) bool {
    // Write your code here
    return false
}

func (t *Trie) StartsWith(prefix string) bool {
    // Write your code here
    return false
}
""",
    main=r"""
t := drvToks(data)
trie := Constructor()
out := []string{}
for i := 0; i+1 < len(t); i += 2 {
    switch t[i] {
    case "insert":
        trie.Insert(t[i+1])
    case "search":
        out = append(out, drvB(trie.Search(t[i+1])))
    case "startsWith":
        out = append(out, drvB(trie.StartsWith(t[i+1])))
    default:
        i--
    }
}
if len(out) == 0 {
    fmt.Println("None")
} else {
    fmt.Println(strings.Join(out, " "))
}
""",
    solution=r"""
// Each node has one child per lowercase letter and a flag marking the end of a word.
// All operations are O(L) for a word of length L.
type Trie struct {
    children [26]*Trie
    isWord   bool
}

func Constructor() Trie {
    return Trie{}
}

func (t *Trie) Insert(word string) {
    node := t
    for i := 0; i < len(word); i++ {
        c := word[i] - 'a'
        if node.children[c] == nil {
            node.children[c] = &Trie{}
        }
        node = node.children[c]
    }
    node.isWord = true
}

func (t *Trie) Search(word string) bool {
    node := t.walk(word)
    return node != nil && node.isWord
}

func (t *Trie) StartsWith(prefix string) bool {
    return t.walk(prefix) != nil
}

// walk follows s from this node and returns the node it ends on, or nil.
func (t *Trie) walk(s string) *Trie {
    node := t
    for i := 0; i < len(s) && node != nil; i++ {
        node = node.children[s[i]-'a']
    }
    return node
}
""",
)

C(
    "Insert Interval",
    sig="func insert(intervals [][]int, newInterval []int) [][]int",
    ret="[][]int{}",
    main=r"""
intervals := drvPairs(drvInts(drvLine(L, 0)))
newInterval := []int{0, 0}
if nv := drvInts(drvLine(L, 1)); len(nv) >= 2 {
    newInterval = nv[:2]
}
fmt.Println(drvRows(insert(intervals, newInterval)))
""",
    solution=r"""
// One pass over the sorted intervals: copy those ending before the new one, merge every
// overlapping one into it, then copy the rest. Time O(n), space O(n).
func insert(intervals [][]int, newInterval []int) [][]int {
    res := [][]int{}
    start, end := newInterval[0], newInterval[1]
    i, n := 0, len(intervals)
    for i < n && intervals[i][1] < start {
        res = append(res, intervals[i])
        i++
    }
    for i < n && intervals[i][0] <= end {
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i++
    }
    res = append(res, []int{start, end})
    return append(res, intervals[i:]...)
}
""",
)

C(
    "Invert Binary Tree",
    sig="func invertBinaryTree(root *TreeNode) *TreeNode",
    ret="root",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
res := invertBinaryTree(drvTree(data))
// Printed as the values in level order (missing children are skipped).
out := []int{}
queue := []*TreeNode{}
if res != nil {
    queue = append(queue, res)
}
for len(queue) > 0 && len(out) < 200000 {
    n := queue[0]
    queue = queue[1:]
    out = append(out, n.Val)
    if n.Left != nil {
        queue = append(queue, n.Left)
    }
    if n.Right != nil {
        queue = append(queue, n.Right)
    }
}
fmt.Println(drvJoin(out))
""",
    solution=r"""
// Swap the children of every node, recursively. Time O(n), space O(height).
func invertBinaryTree(root *TreeNode) *TreeNode {
    if root == nil {
        return nil
    }
    root.Left, root.Right = invertBinaryTree(root.Right), invertBinaryTree(root.Left)
    return root
}
""",
)

C(
    "K Closest Points to Origin",
    sig="func kClosestPointsToOrigin(points [][]int, k int) [][]int",
    ret="[][]int{}",
    main=r"""
var points [][]int
var k int
if len(L) >= 2 {
    points = drvPairs(drvInts(drvLine(L, 0)))
    k = drvInt(drvLine(L, 1))
} else {
    flat, last := drvSplitLast(drvInts(data))
    points, k = drvPairs(flat), last
}
res := kClosestPointsToOrigin(points, min(k, len(points)))
// Any order is accepted: printed closest first (ties by x, then y).
sorted := append([][]int{}, res...)
dist := func(p []int) int { return p[0]*p[0] + p[1]*p[1] }
sort.SliceStable(sorted, func(i, j int) bool {
    a, b := sorted[i], sorted[j]
    if dist(a) != dist(b) {
        return dist(a) < dist(b)
    }
    if a[0] != b[0] {
        return a[0] < b[0]
    }
    return a[1] < b[1]
})
fmt.Println(drvRows(sorted))
""",
    solution=r"""
import "math/rand"

// Quickselect on the squared distance: partition until the k closest points occupy the
// front of the slice. Average time O(n), space O(1).
func kClosestPointsToOrigin(points [][]int, k int) [][]int {
    dist := func(p []int) int { return p[0]*p[0] + p[1]*p[1] }
    lo, hi := 0, len(points)-1
    for lo < hi {
        // Random pivot keeps the expected running time linear on any input.
        r := lo + rand.Intn(hi-lo+1)
        points[r], points[hi] = points[hi], points[r]
        pivot := dist(points[hi])
        store := lo
        for i := lo; i < hi; i++ {
            if dist(points[i]) < pivot {
                points[i], points[store] = points[store], points[i]
                store++
            }
        }
        points[store], points[hi] = points[hi], points[store]
        switch {
        case store == k:
            return points[:k]
        case store < k:
            lo = store + 1
        default:
            hi = store - 1
        }
    }
    return points[:k]
}
""",
)
