"""C# contracts, part B (see csharp_contracts.py)."""
from csharp_contracts import C, TREE_NODE_DOC, LIST_NODE_DOC

C(
    "Kth Largest Element in an Array",
    sig="public int kthLargestElementInAnArray(int[] nums, int k)",
    ret="0",
    main=r"""
int[] all = Ints(data);
int k = all[all.Length - 1];
int[] nums = all.Take(all.Length - 1).ToArray();
Console.WriteLine(new Solution().kthLargestElementInAnArray(nums, k));
""",
    solution=r"""
public class Solution {
    public int kthLargestElementInAnArray(int[] nums, int k) {
        // Min-heap of size k: its root is the k-th largest.
        var heap = new PriorityQueue<int, int>();
        foreach (int num in nums) {
            heap.Enqueue(num, num);
            if (heap.Count > k) heap.Dequeue();
        }
        return heap.Peek();
    }
}
""",
)

C(
    "LRU Cache",
    starter=r"""
public class LRUCache {
    public LRUCache(int capacity) {
        // Initialize your data structure here
    }

    public int Get(int key) {
        // Write your code here (return -1 when the key is missing)
        return -1;
    }

    public void Put(int key, int value) {
        // Write your code here
    }
}
""",
    main=r"""
string[] t = Toks(data);
if (t.Length == 0) { Console.WriteLine("0"); return; }
LRUCache cache = new LRUCache(int.Parse(t[0]));
List<string> o = new List<string>();
int i = 1;
while (i < t.Length) {
    if (t[i] == "put" && i + 2 < t.Length) { cache.Put(int.Parse(t[i + 1]), int.Parse(t[i + 2])); i += 3; }
    else if (t[i] == "get" && i + 1 < t.Length) { o.Add(cache.Get(int.Parse(t[i + 1])).ToString()); i += 2; }
    else i++;
}
Console.WriteLine(string.Join(" ", o));
""",
    solution=r"""
public class LRUCache {
    private readonly int capacity;
    // Most recently used at the front; each dictionary entry points at its list node.
    private readonly LinkedList<(int Key, int Value)> order = new LinkedList<(int Key, int Value)>();
    private readonly Dictionary<int, LinkedListNode<(int Key, int Value)>> map =
        new Dictionary<int, LinkedListNode<(int Key, int Value)>>();

    public LRUCache(int capacity) {
        this.capacity = capacity;
    }

    public int Get(int key) {
        if (!map.TryGetValue(key, out var node)) return -1;
        order.Remove(node);
        order.AddFirst(node);
        return node.Value.Value;
    }

    public void Put(int key, int value) {
        if (map.TryGetValue(key, out var node)) {
            order.Remove(node);
        } else if (map.Count >= capacity) {
            var lru = order.Last;
            order.RemoveLast();
            map.Remove(lru.Value.Key);
        }
        map[key] = order.AddFirst((key, value));
    }
}
""",
)

C(
    "Linked List Cycle",
    sig="public bool linkedListCycle(ListNode head)",
    ret="false",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Line 1: node values. Line 2: index (0-based) the tail links back to, or -1 for no cycle.
int[] vals = Ints(Line(L, 0));
int pos = L.Length > 1 && Line(L, 1).Trim().Length > 0 ? int.Parse(Line(L, 1).Trim()) : -1;
ListNode head = ToList(vals);
if (pos >= 0 && pos < vals.Length) {
    ListNode target = head, tail = head;
    for (int i = 0; i < pos; i++) target = target.next;
    while (tail.next != null) tail = tail.next;
    tail.next = target;
}
Console.WriteLine(B(new Solution().linkedListCycle(head)));
""",
    solution=r"""
public class Solution {
    public bool linkedListCycle(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) return true;
        }
        return false;
    }
}
""",
)

C(
    "Longest Common Subsequence",
    sig="public int longestCommonSubsequence(string text1, string text2)",
    ret="0",
    main=r"""
string[] t = Toks(data);
string text1 = t.Length > 0 ? t[0] : "";
string text2 = t.Length > 1 ? t[1] : "";
Console.WriteLine(new Solution().longestCommonSubsequence(text1, text2));
""",
    solution=r"""
public class Solution {
    public int longestCommonSubsequence(string text1, string text2) {
        int m = text1.Length, n = text2.Length;
        int[,] dp = new int[m + 1, n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (text1[i - 1] == text2[j - 1]) {
                    dp[i, j] = dp[i - 1, j - 1] + 1;
                } else {
                    dp[i, j] = Math.Max(dp[i - 1, j], dp[i, j - 1]);
                }
            }
        }
        return dp[m, n];
    }
}
""",
)

C(
    "Longest Consecutive Sequence",
    sig="public int longestConsecutive(int[] nums)",
    ret="0",
    main=r"""
Console.WriteLine(new Solution().longestConsecutive(Ints(data)));
""",
    solution=r"""
public class Solution {
    public int longestConsecutive(int[] nums) {
        var set = new HashSet<int>(nums);
        int longest = 0;
        foreach (int num in set) {
            if (set.Contains(num - 1)) continue; // not the start of a run
            int length = 1;
            while (set.Contains(num + length)) length++;
            longest = Math.Max(longest, length);
        }
        return longest;
    }
}
""",
)

C(
    "Longest Repeating Character Replacement",
    sig="public int longestRepeatingCharacterReplacement(string s, int k)",
    ret="0",
    main=r"""
string s = Line(L, 0);
int k = int.Parse(Line(L, 1).Trim());
Console.WriteLine(new Solution().longestRepeatingCharacterReplacement(s, k));
""",
    solution=r"""
public class Solution {
    public int longestRepeatingCharacterReplacement(string s, int k) {
        var count = new Dictionary<char, int>();
        int left = 0, best = 0;
        for (int right = 0; right < s.Length; right++) {
            count[s[right]] = count.GetValueOrDefault(s[right]) + 1;
            while ((right - left + 1) - count.Values.Max() > k) {
                count[s[left]]--;
                left++;
            }
            best = Math.Max(best, right - left + 1);
        }
        return best;
    }
}
""",
)

C(
    "Lowest Common Ancestor of a BST",
    sig="public TreeNode lowestCommonAncestorOfABst(TreeNode root, TreeNode p, TreeNode q)",
    ret="root",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
// Line 1: BST in level order. Line 2: value of p. Line 3: value of q.
TreeNode root = Tree(Line(L, 0));
int pv = int.Parse(Line(L, 1).Trim()), qv = int.Parse(Line(L, 2).Trim());
TreeNode p = FindNode(root, pv) ?? new TreeNode(pv);
TreeNode q = FindNode(root, qv) ?? new TreeNode(qv);
TreeNode res = new Solution().lowestCommonAncestorOfABst(root, p, q);
Console.WriteLine(res == null ? "None" : res.val.ToString());
""",
    solution=r"""
public class Solution {
    public TreeNode lowestCommonAncestorOfABst(TreeNode root, TreeNode p, TreeNode q) {
        TreeNode node = root;
        while (node != null) {
            if (p.val < node.val && q.val < node.val) {
                node = node.left;
            } else if (p.val > node.val && q.val > node.val) {
                node = node.right;
            } else {
                return node; // p and q split here (or one of them is this node)
            }
        }
        return null;
    }
}
""",
)

C(
    "Maximum Depth of Binary Tree",
    sig="public int maximumDepthOfBinaryTree(TreeNode root)",
    ret="0",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
Console.WriteLine(new Solution().maximumDepthOfBinaryTree(Tree(data)));
""",
    solution=r"""
public class Solution {
    public int maximumDepthOfBinaryTree(TreeNode root) {
        if (root == null) return 0;
        return 1 + Math.Max(maximumDepthOfBinaryTree(root.left), maximumDepthOfBinaryTree(root.right));
    }
}
""",
)

C(
    "Maximum Product of Word Lengths",
    sig="public int maximumProductOfWordLengths(string[] words)",
    ret="0",
    main=r"""
Console.WriteLine(new Solution().maximumProductOfWordLengths(Toks(data)));
""",
    solution=r"""
public class Solution {
    public int maximumProductOfWordLengths(string[] words) {
        int n = words.Length;
        // One set of distinct characters per word; two words are compatible when the sets are disjoint.
        var letters = new HashSet<char>[n];
        for (int i = 0; i < n; i++) letters[i] = new HashSet<char>(words[i]);
        int best = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if (!letters[i].Overlaps(letters[j])) {
                    best = Math.Max(best, words[i].Length * words[j].Length);
                }
            }
        }
        return best;
    }
}
""",
)

C(
    "Merge Intervals",
    sig="public int[][] merge(int[][] intervals)",
    ret="new int[0][]",
    main=r"""
Console.WriteLine(Rows(new Solution().merge(Pairs(Ints(data)))));
""",
    solution=r"""
public class Solution {
    public int[][] merge(int[][] intervals) {
        var sorted = intervals.OrderBy(x => x[0]).ToArray(); // stable sort by start
        var merged = new List<int[]>();
        foreach (int[] interval in sorted) {
            if (merged.Count == 0 || merged[merged.Count - 1][1] < interval[0]) {
                merged.Add(new int[] { interval[0], interval[1] });
            } else {
                int[] last = merged[merged.Count - 1];
                last[1] = Math.Max(last[1], interval[1]);
            }
        }
        return merged.ToArray();
    }
}
""",
)

C(
    "Merge k Sorted Lists",
    sig="public ListNode mergeKSortedLists(ListNode[] lists)",
    ret="null",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Line 1: k. Next k lines: one sorted list per line.
int k = int.Parse(Line(L, 0).Trim());
ListNode[] lists = new ListNode[k];
for (int i = 0; i < k; i++) lists[i] = ToList(Ints(Line(L, i + 1)));
Console.WriteLine(ListStr(new Solution().mergeKSortedLists(lists)));
""",
    solution=r"""
public class Solution {
    public ListNode mergeKSortedLists(ListNode[] lists) {
        var heap = new PriorityQueue<ListNode, int>();
        foreach (ListNode node in lists) {
            if (node != null) heap.Enqueue(node, node.val);
        }
        ListNode dummy = new ListNode(0), tail = dummy;
        while (heap.Count > 0) {
            ListNode node = heap.Dequeue();
            tail.next = node;
            tail = node;
            if (node.next != null) heap.Enqueue(node.next, node.next.val);
        }
        return dummy.next;
    }
}
""",
)

C(
    "Min Stack",
    starter=r"""
public class MinStack {
    public MinStack() {
        // Initialize your data structure here
    }

    public void Push(int val) {
        // Write your code here
    }

    public void Pop() {
        // Write your code here
    }

    public int Top() {
        // Write your code here
        return 0;
    }

    public int GetMin() {
        // Write your code here
        return 0;
    }
}
""",
    main=r"""
string[] t = Toks(data);
MinStack st = new MinStack();
List<string> o = new List<string>();
int size = 0;
for (int i = 0; i < t.Length; i++) {
    if (t[i] == "push") {
        if (i + 1 < t.Length) { st.Push(int.Parse(t[++i])); size++; }
    } else if (t[i] == "pop") {
        if (size > 0) { st.Pop(); size--; }
    } else if (t[i] == "top") {
        if (size > 0) o.Add(st.Top().ToString());
    } else if (t[i] == "getMin") {
        if (size > 0) o.Add(st.GetMin().ToString());
    }
}
Console.WriteLine(string.Join(" ", o));
""",
    solution=r"""
public class MinStack {
    private readonly Stack<int> stack = new Stack<int>();
    private readonly Stack<int> mins = new Stack<int>(); // mins.Peek() is the minimum of the stack

    public MinStack() {
    }

    public void Push(int val) {
        stack.Push(val);
        if (mins.Count == 0 || val <= mins.Peek()) mins.Push(val);
    }

    public void Pop() {
        int val = stack.Pop();
        if (val == mins.Peek()) mins.Pop();
    }

    public int Top() {
        return stack.Peek();
    }

    public int GetMin() {
        return mins.Peek();
    }
}
""",
)

C(
    "Minimum Path Sum",
    sig="public int minPathSum(int[][] grid)",
    ret="0",
    main=r"""
// Line 1: rows. Line 2: columns. Then the grid, one row per line.
int m = int.Parse(Line(L, 0).Trim());
Console.WriteLine(new Solution().minPathSum(Matrix(L, 2, 2 + m)));
""",
    solution=r"""
public class Solution {
    public int minPathSum(int[][] grid) {
        int m = grid.Length, n = grid[0].Length;
        int[] dp = new int[n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (i == 0 && j == 0) dp[j] = grid[0][0];
                else if (i == 0) dp[j] = dp[j - 1] + grid[i][j];
                else if (j == 0) dp[j] = dp[j] + grid[i][j];
                else dp[j] = Math.Min(dp[j], dp[j - 1]) + grid[i][j];
            }
        }
        return dp[n - 1];
    }
}
""",
)

C(
    "Minimum Window Substring",
    sig="public string minimumWindowSubstring(string s, string t)",
    ret='""',
    main=r"""
string[] tk = Toks(data);
string s = tk.Length > 0 ? tk[0] : "";
string t = tk.Length > 1 ? tk[1] : "";
Console.WriteLine(new Solution().minimumWindowSubstring(s, t));
""",
    solution=r"""
public class Solution {
    public string minimumWindowSubstring(string s, string t) {
        var need = new Dictionary<char, int>();
        foreach (char c in t) need[c] = need.GetValueOrDefault(c) + 1;
        int missing = t.Length;
        int bestStart = 0, bestLen = int.MaxValue;
        int left = 0;
        for (int right = 0; right < s.Length; right++) {
            char c = s[right];
            if (need.ContainsKey(c)) {
                if (need[c] > 0) missing--;
                need[c]--;
            }
            while (missing == 0) {
                if (right - left + 1 < bestLen) {
                    bestLen = right - left + 1;
                    bestStart = left;
                }
                char gone = s[left++];
                if (need.ContainsKey(gone)) {
                    need[gone]++;
                    if (need[gone] > 0) missing++;
                }
            }
        }
        return bestLen == int.MaxValue ? "" : s.Substring(bestStart, bestLen);
    }
}
""",
)

C(
    "N-Queens",
    sig="public List<List<string>> nQueens(int n)",
    ret="new List<List<string>>()",
    main=r"""
// Each board is a list of n strings made of 'Q' and '.'. Boards are printed separated by a blank line.
List<List<string>> res = new Solution().nQueens(int.Parse(data.Trim()));
List<string> boards = new List<string>();
if (res != null) foreach (List<string> board in res) {
    boards.Add(string.Join("\n", board.Select(row => string.Join(" ", row.ToCharArray()))));
}
boards.Sort(string.CompareOrdinal);
Console.WriteLine(string.Join("\n\n", boards));
""",
    solution=r"""
public class Solution {
    public List<List<string>> nQueens(int n) {
        var result = new List<List<string>>();
        char[][] board = new char[n][];
        for (int i = 0; i < n; i++) board[i] = new string('.', n).ToCharArray();
        Place(0, n, board, new bool[n], new bool[2 * n], new bool[2 * n], result);
        return result;
    }

    private void Place(int row, int n, char[][] board, bool[] cols, bool[] diag, bool[] anti, List<List<string>> result) {
        if (row == n) {
            var snapshot = new List<string>();
            foreach (char[] r in board) snapshot.Add(new string(r));
            result.Add(snapshot);
            return;
        }
        for (int col = 0; col < n; col++) {
            int d = row - col + n, a = row + col;
            if (cols[col] || diag[d] || anti[a]) continue;
            cols[col] = diag[d] = anti[a] = true;
            board[row][col] = 'Q';
            Place(row + 1, n, board, cols, diag, anti, result);
            board[row][col] = '.';
            cols[col] = diag[d] = anti[a] = false;
        }
    }
}
""",
)

C(
    "Next Permutation",
    sig="public void nextPermutation(int[] nums)",
    main=r"""
// Modify nums in place; the driver prints the array afterwards.
int[] nums = Ints(data);
new Solution().nextPermutation(nums);
Console.WriteLine(Join(nums));
""",
    solution=r"""
public class Solution {
    public void nextPermutation(int[] nums) {
        int i = nums.Length - 2;
        while (i >= 0 && nums[i] >= nums[i + 1]) i--;
        if (i >= 0) {
            int j = nums.Length - 1;
            while (nums[j] <= nums[i]) j--;
            (nums[i], nums[j]) = (nums[j], nums[i]);
        }
        Array.Reverse(nums, i + 1, nums.Length - i - 1);
    }
}
""",
)

C(
    "Number of Islands",
    sig="public int numberOfIslands(char[][] grid)",
    ret="0",
    main=r"""
// Line 1: "rows cols". Then the grid, one row per line, cells separated by spaces ('1' = land).
int m = Ints(Line(L, 0))[0];
char[][] grid = new char[m][];
for (int i = 0; i < m; i++) grid[i] = Toks(Line(L, i + 1)).Select(c => c == "1" ? '1' : '0').ToArray();
Console.WriteLine(new Solution().numberOfIslands(grid));
""",
    solution=r"""
public class Solution {
    public int numberOfIslands(char[][] grid) {
        int count = 0;
        for (int r = 0; r < grid.Length; r++) {
            for (int c = 0; c < grid[r].Length; c++) {
                if (grid[r][c] == '1') {
                    count++;
                    Sink(grid, r, c);
                }
            }
        }
        return count;
    }

    private void Sink(char[][] grid, int r, int c) {
        if (r < 0 || r >= grid.Length || c < 0 || c >= grid[r].Length || grid[r][c] != '1') return;
        grid[r][c] = '0';
        Sink(grid, r + 1, c);
        Sink(grid, r - 1, c);
        Sink(grid, r, c + 1);
        Sink(grid, r, c - 1);
    }
}
""",
)

C(
    "Pacific Atlantic Water Flow",
    sig="public List<List<int>> pacificAtlanticWaterFlow(int[][] heights)",
    ret="new List<List<int>>()",
    main=r"""
// One row of heights per line. The answer is printed as "row col" pairs in row-major order.
List<List<int>> res = new Solution().pacificAtlanticWaterFlow(Matrix(L, 0, L.Length));
var cells = (res ?? new List<List<int>>()).Select(c => new List<int>(c)).ToList();
cells.Sort(CmpRows);
Console.WriteLine(Join(cells.SelectMany(c => c)));
""",
    solution=r"""
public class Solution {
    private static readonly int[][] Dirs = { new[] { 1, 0 }, new[] { -1, 0 }, new[] { 0, 1 }, new[] { 0, -1 } };

    public List<List<int>> pacificAtlanticWaterFlow(int[][] heights) {
        var result = new List<List<int>>();
        if (heights.Length == 0 || heights[0].Length == 0) return result;
        int m = heights.Length, n = heights[0].Length;
        bool[,] pacific = new bool[m, n];
        bool[,] atlantic = new bool[m, n];
        // Walk uphill from each ocean's border.
        for (int r = 0; r < m; r++) {
            Dfs(heights, pacific, r, 0);
            Dfs(heights, atlantic, r, n - 1);
        }
        for (int c = 0; c < n; c++) {
            Dfs(heights, pacific, 0, c);
            Dfs(heights, atlantic, m - 1, c);
        }
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (pacific[r, c] && atlantic[r, c]) result.Add(new List<int> { r, c });
            }
        }
        return result;
    }

    private void Dfs(int[][] heights, bool[,] seen, int r, int c) {
        if (seen[r, c]) return;
        seen[r, c] = true;
        foreach (int[] d in Dirs) {
            int nr = r + d[0], nc = c + d[1];
            if (nr < 0 || nr >= heights.Length || nc < 0 || nc >= heights[0].Length) continue;
            if (heights[nr][nc] >= heights[r][c]) Dfs(heights, seen, nr, nc);
        }
    }
}
""",
)

C(
    "Partition to K Equal Sum Subsets",
    sig="public bool partitionToKEqualSumSubsets(int[] nums, int k)",
    ret="false",
    main=r"""
int[] all = Ints(data);
int k = all[all.Length - 1];
int[] nums = all.Take(all.Length - 1).ToArray();
Console.WriteLine(B(new Solution().partitionToKEqualSumSubsets(nums, k)));
""",
    solution=r"""
public class Solution {
    public bool partitionToKEqualSumSubsets(int[] nums, int k) {
        int total = nums.Sum();
        if (k <= 0 || total % k != 0) return false;
        int target = total / k;
        // Place the largest numbers first to prune early.
        Array.Sort(nums);
        Array.Reverse(nums);
        return Place(nums, 0, new int[k], target);
    }

    private bool Place(int[] nums, int index, int[] buckets, int target) {
        if (index == nums.Length) {
            foreach (int b in buckets) if (b != target) return false;
            return true;
        }
        for (int i = 0; i < buckets.Length; i++) {
            if (buckets[i] + nums[index] <= target) {
                buckets[i] += nums[index];
                if (Place(nums, index + 1, buckets, target)) return true;
                buckets[i] -= nums[index];
            }
            if (buckets[i] == 0) break; // every empty bucket is equivalent
        }
        return false;
    }
}
""",
)

C(
    "Pascal's Triangle",
    sig="public List<List<int>> generate(int numRows)",
    ret="new List<List<int>>()",
    main=r"""
Console.WriteLine(Rows(new Solution().generate(int.Parse(data.Trim()))));
""",
    solution=r"""
public class Solution {
    public List<List<int>> generate(int numRows) {
        var triangle = new List<List<int>>();
        for (int i = 0; i < numRows; i++) {
            var row = new List<int>();
            for (int j = 0; j <= i; j++) {
                if (j == 0 || j == i) row.Add(1);
                else row.Add(triangle[i - 1][j - 1] + triangle[i - 1][j]);
            }
            triangle.Add(row);
        }
        return triangle;
    }
}
""",
)

C(
    "Permutations",
    sig="public List<List<int>> permutations(int[] nums)",
    ret="new List<List<int>>()",
    main=r"""
Console.WriteLine(CanonicalRows(new Solution().permutations(Ints(data)), false));
""",
    solution=r"""
public class Solution {
    public List<List<int>> permutations(int[] nums) {
        var result = new List<List<int>>();
        Backtrack(nums, new bool[nums.Length], new List<int>(), result);
        return result;
    }

    private void Backtrack(int[] nums, bool[] used, List<int> current, List<List<int>> result) {
        if (current.Count == nums.Length) {
            result.Add(new List<int>(current));
            return;
        }
        for (int i = 0; i < nums.Length; i++) {
            if (used[i]) continue;
            used[i] = true;
            current.Add(nums[i]);
            Backtrack(nums, used, current, result);
            current.RemoveAt(current.Count - 1);
            used[i] = false;
        }
    }
}
""",
)

C(
    "Pow(x, n)",
    sig="public double powxN(double x, int n)",
    ret="0.0",
    main=r"""
string[] t = Toks(data);
var inv = System.Globalization.CultureInfo.InvariantCulture;
double x = double.Parse(t[0], inv);
int n = (int)double.Parse(t[1], inv);
Console.WriteLine(D(new Solution().powxN(x, n)));
""",
    solution=r"""
public class Solution {
    public double powxN(double x, int n) {
        long exp = n; // long so that -int.MinValue does not overflow
        if (exp < 0) {
            x = 1 / x;
            exp = -exp;
        }
        double result = 1.0;
        while (exp > 0) {
            if ((exp & 1) == 1) result *= x;
            x *= x;
            exp >>= 1;
        }
        return result;
    }
}
""",
)

C(
    "Remove Invalid Parentheses",
    sig="public List<string> removeInvalidParentheses(string s)",
    ret="new List<string>()",
    main=r"""
// Any order is accepted: the results are printed sorted, one per line.
List<string> res = new Solution().removeInvalidParentheses(data.Trim());
var sorted = new SortedSet<string>(res ?? new List<string>(), StringComparer.Ordinal);
sorted.Remove("");
Console.WriteLine(sorted.Count == 0 ? "['']" : string.Join("\n", sorted));
""",
    solution=r"""
public class Solution {
    public List<string> removeInvalidParentheses(string s) {
        // BFS over "remove one parenthesis": the first level with valid strings uses the fewest removals.
        var result = new List<string>();
        var seen = new HashSet<string> { s };
        var queue = new Queue<string>();
        queue.Enqueue(s);
        bool found = false;
        while (queue.Count > 0 && !found) {
            int size = queue.Count;
            for (int k = 0; k < size; k++) {
                string cur = queue.Dequeue();
                if (IsValid(cur)) {
                    result.Add(cur);
                    found = true;
                }
                if (found) continue;
                for (int i = 0; i < cur.Length; i++) {
                    if (cur[i] != '(' && cur[i] != ')') continue;
                    string next = cur.Substring(0, i) + cur.Substring(i + 1);
                    if (seen.Add(next)) queue.Enqueue(next);
                }
            }
        }
        return result;
    }

    private bool IsValid(string s) {
        int balance = 0;
        foreach (char c in s) {
            if (c == '(') balance++;
            else if (c == ')' && --balance < 0) return false;
        }
        return balance == 0;
    }
}
""",
)
