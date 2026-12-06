"""C# contracts, part C (see csharp_contracts.py)."""
from csharp_contracts import C, TREE_NODE_DOC, LIST_NODE_DOC

C(
    "Remove Nth Node From End of List",
    sig="public ListNode removeNthNodeFromEndOfList(ListNode head, int n)",
    ret="head",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Line 1: list values. Line 2: n.
int[] all = Ints(data);
int n = all[all.Length - 1];
ListNode head = ToList(all.Take(all.Length - 1).ToArray());
Console.WriteLine(ListStr(new Solution().removeNthNodeFromEndOfList(head, n)));
""",
    solution=r"""
public class Solution {
    public ListNode removeNthNodeFromEndOfList(ListNode head, int n) {
        ListNode dummy = new ListNode(0, head);
        ListNode fast = dummy, slow = dummy;
        for (int i = 0; i < n; i++) fast = fast.next;
        while (fast.next != null) {
            fast = fast.next;
            slow = slow.next;
        }
        slow.next = slow.next.next;
        return dummy.next;
    }
}
""",
)

C(
    "Reorder List",
    sig="public void reorderList(ListNode head)",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Reorder in place; the driver prints the list afterwards.
ListNode head = ToList(Ints(data));
new Solution().reorderList(head);
Console.WriteLine(ListStr(head));
""",
    solution=r"""
public class Solution {
    public void reorderList(ListNode head) {
        if (head == null || head.next == null) return;
        // 1. Find the middle.
        ListNode slow = head, fast = head;
        while (fast.next != null && fast.next.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        // 2. Reverse the second half.
        ListNode prev = null, cur = slow.next;
        slow.next = null;
        while (cur != null) {
            ListNode next = cur.next;
            cur.next = prev;
            prev = cur;
            cur = next;
        }
        // 3. Weave the two halves together.
        ListNode first = head, second = prev;
        while (second != null) {
            ListNode n1 = first.next, n2 = second.next;
            first.next = second;
            second.next = n1;
            first = n1;
            second = n2;
        }
    }
}
""",
)

C(
    "Reverse Bits",
    sig="public uint reverseBits(uint n)",
    ret="0",
    main=r"""
Console.WriteLine(new Solution().reverseBits((uint)long.Parse(data.Trim())));
""",
    solution=r"""
public class Solution {
    public uint reverseBits(uint n) {
        uint result = 0;
        for (int i = 0; i < 32; i++) {
            result = (result << 1) | (n & 1);
            n >>= 1;
        }
        return result;
    }
}
""",
)

C(
    "Reverse Linked List",
    sig="public ListNode reverseLinkedList(ListNode head)",
    ret="head",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
Console.WriteLine(ListStr(new Solution().reverseLinkedList(ToList(Ints(data)))));
""",
    solution=r"""
public class Solution {
    public ListNode reverseLinkedList(ListNode head) {
        ListNode prev = null, cur = head;
        while (cur != null) {
            ListNode next = cur.next;
            cur.next = prev;
            prev = cur;
            cur = next;
        }
        return prev;
    }
}
""",
)

C(
    "Reverse String",
    sig="public void reverseString(char[] s)",
    main=r"""
// Characters are separated by spaces. Reverse in place; the driver prints the array afterwards.
char[] s = Toks(data).Select(x => x[0]).ToArray();
new Solution().reverseString(s);
Console.WriteLine(Join(s));
""",
    solution=r"""
public class Solution {
    public void reverseString(char[] s) {
        int left = 0, right = s.Length - 1;
        while (left < right) {
            (s[left], s[right]) = (s[right], s[left]);
            left++;
            right--;
        }
    }
}
""",
)

C(
    "Rotate Image",
    sig="public void rotateImage(int[][] matrix)",
    main=r"""
// Line 1: n. Then n rows. Rotate in place; the driver prints the matrix afterwards.
int n = int.Parse(Line(L, 0).Trim());
int[][] matrix = Matrix(L, 1, 1 + n);
new Solution().rotateImage(matrix);
Console.WriteLine(Rows(matrix));
""",
    solution=r"""
public class Solution {
    public void rotateImage(int[][] matrix) {
        int n = matrix.Length;
        // Transpose, then reverse each row.
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                (matrix[i][j], matrix[j][i]) = (matrix[j][i], matrix[i][j]);
            }
        }
        foreach (int[] row in matrix) Array.Reverse(row);
    }
}
""",
)

C(
    "Same Tree",
    sig="public bool sameTree(TreeNode p, TreeNode q)",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
Console.WriteLine(B(new Solution().sameTree(Tree(Line(L, 0)), Tree(Line(L, 1)))));
""",
    solution=r"""
public class Solution {
    public bool sameTree(TreeNode p, TreeNode q) {
        if (p == null && q == null) return true;
        if (p == null || q == null || p.val != q.val) return false;
        return sameTree(p.left, q.left) && sameTree(p.right, q.right);
    }
}
""",
)

_SEARCH_MATRIX_MAIN = r"""
// One matrix row per line; the last line is the target.
int[][] matrix = Matrix(L, 0, L.Length - 1);
int target = int.Parse(Line(L, L.Length - 1).Trim());
Console.WriteLine(B(new Solution().%s(matrix, target)));
"""

C(
    "Search a 2D Matrix",
    sig="public bool searchA2dMatrix(int[][] matrix, int target)",
    ret="false",
    main=_SEARCH_MATRIX_MAIN % "searchA2dMatrix",
    solution=r"""
public class Solution {
    public bool searchA2dMatrix(int[][] matrix, int target) {
        if (matrix.Length == 0 || matrix[0].Length == 0) return false;
        int m = matrix.Length, n = matrix[0].Length;
        // Treat the matrix as one sorted array of m * n values.
        int lo = 0, hi = m * n - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            int value = matrix[mid / n][mid % n];
            if (value == target) return true;
            if (value < target) lo = mid + 1;
            else hi = mid - 1;
        }
        return false;
    }
}
""",
)

C(
    "Search a 2D Matrix II",
    sig="public bool searchA2dMatrixIi(int[][] matrix, int target)",
    ret="false",
    main=_SEARCH_MATRIX_MAIN % "searchA2dMatrixIi",
    solution=r"""
public class Solution {
    public bool searchA2dMatrixIi(int[][] matrix, int target) {
        if (matrix.Length == 0 || matrix[0].Length == 0) return false;
        // Start at the top-right corner: left is smaller, down is larger.
        int row = 0, col = matrix[0].Length - 1;
        while (row < matrix.Length && col >= 0) {
            if (matrix[row][col] == target) return true;
            if (matrix[row][col] > target) col--;
            else row++;
        }
        return false;
    }
}
""",
)

C(
    "Serialize and Deserialize Binary Tree",
    starter=TREE_NODE_DOC + r"""
public class Codec {
    // Encodes a tree to a single string.
    public string serialize(TreeNode root) {
        // Write your code here
        return "";
    }

    // Decodes your encoded data to a tree.
    public TreeNode deserialize(string data) {
        // Write your code here
        return null;
    }
}
""",
    needs=("TreeNode",),
    main=r"""
// The driver runs deserialize(serialize(tree)) and prints the resulting tree in level order.
TreeNode root = Tree(data);
TreeNode copy = new Codec().deserialize(new Codec().serialize(root));
string o = TreeStr(copy);
Console.WriteLine(o.Length == 0 ? "[]" : o);
""",
    solution=TREE_NODE_DOC + r"""
public class Codec {
    // Preorder with "#" for null children.
    public string serialize(TreeNode root) {
        var sb = new StringBuilder();
        Write(root, sb);
        return sb.ToString();
    }

    private void Write(TreeNode node, StringBuilder sb) {
        if (node == null) {
            sb.Append("#,");
            return;
        }
        sb.Append(node.val).Append(',');
        Write(node.left, sb);
        Write(node.right, sb);
    }

    public TreeNode deserialize(string data) {
        var tokens = new Queue<string>(data.Split(','));
        return Read(tokens);
    }

    private TreeNode Read(Queue<string> tokens) {
        if (tokens.Count == 0) return null;
        string token = tokens.Dequeue();
        if (token == "#" || token.Length == 0) return null;
        TreeNode node = new TreeNode(int.Parse(token));
        node.left = Read(tokens);
        node.right = Read(tokens);
        return node;
    }
}
""",
)

C(
    "Sliding Window Maximum",
    sig="public int[] slidingWindowMaximum(int[] nums, int k)",
    ret="new int[0]",
    main=r"""
int[] nums = Ints(Line(L, 0));
int k = int.Parse(Line(L, 1).Trim());
Console.WriteLine(Join(new Solution().slidingWindowMaximum(nums, k)));
""",
    solution=r"""
public class Solution {
    public int[] slidingWindowMaximum(int[] nums, int k) {
        int n = nums.Length;
        if (n == 0 || k <= 0 || k > n) return new int[0];
        int[] result = new int[n - k + 1];
        var deque = new LinkedList<int>(); // indices, values decreasing
        for (int i = 0; i < n; i++) {
            if (deque.Count > 0 && deque.First.Value <= i - k) deque.RemoveFirst();
            while (deque.Count > 0 && nums[deque.Last.Value] <= nums[i]) deque.RemoveLast();
            deque.AddLast(i);
            if (i >= k - 1) result[i - k + 1] = nums[deque.First.Value];
        }
        return result;
    }
}
""",
)

C(
    "Subarray Sum Equals K",
    sig="public int subarraySumEqualsK(int[] nums, int k)",
    ret="0",
    main=r"""
int[] nums = Ints(Line(L, 0));
int k = int.Parse(Line(L, 1).Trim());
Console.WriteLine(new Solution().subarraySumEqualsK(nums, k));
""",
    solution=r"""
public class Solution {
    public int subarraySumEqualsK(int[] nums, int k) {
        var seen = new Dictionary<int, int> { [0] = 1 }; // prefix sum -> how many times it occurred
        int sum = 0, count = 0;
        foreach (int num in nums) {
            sum += num;
            count += seen.GetValueOrDefault(sum - k);
            seen[sum] = seen.GetValueOrDefault(sum) + 1;
        }
        return count;
    }
}
""",
)

C(
    "Subsets",
    sig="public List<List<int>> subsets(int[] nums)",
    ret="new List<List<int>>()",
    main=r"""
// Any order is accepted. Each subset is printed in the order its values appear in the input.
int[] nums = Ints(data);
var position = new Dictionary<int, int>();
for (int i = 0; i < nums.Length; i++) if (!position.ContainsKey(nums[i])) position[nums[i]] = i;
List<List<int>> res = new Solution().subsets(nums);
// Canonical order: by the bitmask of chosen positions (empty set first).
var copy = (res ?? new List<List<int>>())
    .Select(s => s.OrderBy(v => position.GetValueOrDefault(v)).ToList())
    .OrderBy(s => s.Aggregate(0L, (m, v) => m | (1L << position.GetValueOrDefault(v))))
    .ToList();
Console.WriteLine(Rows(copy));
""",
    solution=r"""
public class Solution {
    public List<List<int>> subsets(int[] nums) {
        var result = new List<List<int>>();
        Backtrack(nums, 0, new List<int>(), result);
        return result;
    }

    private void Backtrack(int[] nums, int start, List<int> current, List<List<int>> result) {
        result.Add(new List<int>(current));
        for (int i = start; i < nums.Length; i++) {
            current.Add(nums[i]);
            Backtrack(nums, i + 1, current, result);
            current.RemoveAt(current.Count - 1);
        }
    }
}
""",
)

C(
    "Symmetric Tree",
    sig="public bool symmetricTree(TreeNode root)",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
Console.WriteLine(B(new Solution().symmetricTree(Tree(data))));
""",
    solution=r"""
public class Solution {
    public bool symmetricTree(TreeNode root) {
        return root == null || IsMirror(root.left, root.right);
    }

    private bool IsMirror(TreeNode a, TreeNode b) {
        if (a == null && b == null) return true;
        if (a == null || b == null || a.val != b.val) return false;
        return IsMirror(a.left, b.right) && IsMirror(a.right, b.left);
    }
}
""",
)

C(
    "Target Sum",
    sig="public int targetSum(int[] nums, int target)",
    ret="0",
    main=r"""
int[] all = Ints(data);
int target = all[all.Length - 1];
int[] nums = all.Take(all.Length - 1).ToArray();
Console.WriteLine(new Solution().targetSum(nums, target));
""",
    solution=r"""
public class Solution {
    public int targetSum(int[] nums, int target) {
        // Choosing signs is the same as picking a subset P with sum(P) = (total + target) / 2.
        int total = 0;
        foreach (int num in nums) total += Math.Abs(num);
        if (Math.Abs(target) > total || (total + target) % 2 != 0) return 0;
        int goal = (total + target) / 2;
        int[] dp = new int[goal + 1];
        dp[0] = 1;
        foreach (int num in nums) {
            int v = Math.Abs(num);
            for (int j = goal; j >= v; j--) {
                dp[j] += dp[j - v];
            }
        }
        return dp[goal];
    }
}
""",
)

C(
    "Valid Parentheses",
    sig="public bool isValid(string s)",
    ret="false",
    main=r"""
Console.WriteLine(B(new Solution().isValid(data)));
""",
    solution=r"""
public class Solution {
    public bool isValid(string s) {
        var stack = new Stack<char>();
        foreach (char c in s) {
            if (c == '(' || c == '[' || c == '{') {
                stack.Push(c);
            } else if (c == ')' || c == ']' || c == '}') {
                if (stack.Count == 0) return false;
                char open = stack.Pop();
                if ((c == ')' && open != '(') || (c == ']' && open != '[') || (c == '}' && open != '{')) return false;
            }
        }
        return stack.Count == 0;
    }
}
""",
)

C(
    "Validate Binary Search Tree",
    sig="public bool validateBinarySearchTree(TreeNode root)",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
Console.WriteLine(B(new Solution().validateBinarySearchTree(Tree(data))));
""",
    solution=r"""
public class Solution {
    public bool validateBinarySearchTree(TreeNode root) {
        return Validate(root, long.MinValue, long.MaxValue);
    }

    private bool Validate(TreeNode node, long low, long high) {
        if (node == null) return true;
        if (node.val <= low || node.val >= high) return false;
        return Validate(node.left, low, node.val) && Validate(node.right, node.val, high);
    }
}
""",
)

C(
    "Word Break",
    sig="public bool wordBreak(string s, List<string> wordDict)",
    ret="false",
    main=r"""
// Line 1: s. Line 2: dictionary words separated by spaces.
string s = Line(L, 0);
List<string> wordDict = Toks(Line(L, 1)).ToList();
Console.WriteLine(B(new Solution().wordBreak(s, wordDict)));
""",
    solution=r"""
public class Solution {
    public bool wordBreak(string s, List<string> wordDict) {
        var words = new HashSet<string>(wordDict);
        bool[] dp = new bool[s.Length + 1]; // dp[i]: s[0..i) can be segmented
        dp[0] = true;
        for (int i = 1; i <= s.Length; i++) {
            for (int j = 0; j < i; j++) {
                if (dp[j] && words.Contains(s.Substring(j, i - j))) {
                    dp[i] = true;
                    break;
                }
            }
        }
        return dp[s.Length];
    }
}
""",
)

C(
    "Word Break II",
    sig="public List<string> wordBreakIi(string s, List<string> wordDict)",
    ret="new List<string>()",
    main=r"""
// Line 1: s. Line 2: dictionary words. Any order is accepted: sentences are printed sorted, one per line.
string s = Line(L, 0).Trim();
List<string> wordDict = Toks(Line(L, 1)).ToList();
List<string> res = new Solution().wordBreakIi(s, wordDict);
var sorted = new SortedSet<string>(res ?? new List<string>(), StringComparer.Ordinal);
Console.WriteLine(string.Join("\n", sorted));
""",
    solution=r"""
public class Solution {
    private readonly Dictionary<int, List<string>> memo = new Dictionary<int, List<string>>();

    public List<string> wordBreakIi(string s, List<string> wordDict) {
        memo.Clear();
        return Sentences(s, 0, new HashSet<string>(wordDict));
    }

    // All ways to segment s[start..].
    private List<string> Sentences(string s, int start, HashSet<string> words) {
        if (memo.TryGetValue(start, out List<string> cached)) return cached;
        var result = new List<string>();
        if (start == s.Length) {
            result.Add("");
        } else {
            for (int end = start + 1; end <= s.Length; end++) {
                string word = s.Substring(start, end - start);
                if (!words.Contains(word)) continue;
                foreach (string tail in Sentences(s, end, words)) {
                    result.Add(tail.Length == 0 ? word : word + " " + tail);
                }
            }
        }
        memo[start] = result;
        return result;
    }
}
""",
)

C(
    "Word Search II",
    sig="public List<string> wordSearchIi(char[][] board, string[] words)",
    ret="new List<string>()",
    main=r"""
// One board row per line (letters separated by spaces); the last line is the word list.
// Any order is accepted: found words are printed in word-list order.
char[][] board = new char[L.Length - 1][];
for (int i = 0; i < L.Length - 1; i++) board[i] = Toks(L[i]).Select(c => c[0]).ToArray();
string[] words = Toks(Line(L, L.Length - 1));
List<string> res = new Solution().wordSearchIi(board, words);
var found = new HashSet<string>(res ?? new List<string>());
List<string> o = new List<string>();
foreach (string w in words) if (found.Remove(w)) o.Add(w);
Console.WriteLine(string.Join(" ", o));
""",
    solution=r"""
public class Solution {
    private class TrieNode {
        public Dictionary<char, TrieNode> Children = new Dictionary<char, TrieNode>();
        public string Word; // set on the node that ends a word
    }

    public List<string> wordSearchIi(char[][] board, string[] words) {
        TrieNode root = new TrieNode();
        foreach (string word in words) {
            TrieNode node = root;
            foreach (char c in word) {
                if (!node.Children.TryGetValue(c, out TrieNode next)) {
                    next = new TrieNode();
                    node.Children[c] = next;
                }
                node = next;
            }
            node.Word = word;
        }
        var result = new List<string>();
        for (int r = 0; r < board.Length; r++) {
            for (int c = 0; c < board[r].Length; c++) {
                Dfs(board, r, c, root, result);
            }
        }
        return result;
    }

    private void Dfs(char[][] board, int r, int c, TrieNode node, List<string> result) {
        if (r < 0 || r >= board.Length || c < 0 || c >= board[r].Length) return;
        char ch = board[r][c];
        if (ch == '#' || !node.Children.TryGetValue(ch, out TrieNode next)) return;
        if (next.Word != null) {
            result.Add(next.Word);
            next.Word = null; // report each word once
        }
        board[r][c] = '#';
        Dfs(board, r + 1, c, next, result);
        Dfs(board, r - 1, c, next, result);
        Dfs(board, r, c + 1, next, result);
        Dfs(board, r, c - 1, next, result);
        board[r][c] = ch;
    }
}
""",
)

C(
    "Top K Frequent Elements",
    sig="public int[] topKFrequentElements(int[] nums, int k)",
    ret="new int[0]",
    main=r"""
// Line 1: nums. Line 2: k. Any order is accepted: printed most frequent first (ties by first appearance).
int[] nums = Ints(Line(L, 0));
int k = int.Parse(Line(L, 1).Trim());
int[] res = new Solution().topKFrequentElements(nums, k) ?? new int[0];
var freq = new Dictionary<int, int>();
var first = new Dictionary<int, int>();
for (int i = 0; i < nums.Length; i++) {
    freq[nums[i]] = freq.GetValueOrDefault(nums[i]) + 1;
    if (!first.ContainsKey(nums[i])) first[nums[i]] = i;
}
Console.WriteLine(Join(res.OrderByDescending(v => freq.GetValueOrDefault(v)).ThenBy(v => first.GetValueOrDefault(v, int.MaxValue))));
""",
    solution=r"""
public class Solution {
    public int[] topKFrequentElements(int[] nums, int k) {
        var freq = new Dictionary<int, int>();
        var order = new List<int>(); // distinct values in first-appearance order (used for ties)
        foreach (int num in nums) {
            if (!freq.ContainsKey(num)) order.Add(num);
            freq[num] = freq.GetValueOrDefault(num) + 1;
        }
        // Bucket sort: buckets[f] holds the values that occur exactly f times.
        var buckets = new List<int>[nums.Length + 1];
        foreach (int value in order) {
            int f = freq[value];
            if (buckets[f] == null) buckets[f] = new List<int>();
            buckets[f].Add(value);
        }
        var result = new List<int>();
        for (int f = nums.Length; f >= 1 && result.Count < k; f--) {
            if (buckets[f] == null) continue;
            foreach (int value in buckets[f]) {
                if (result.Count < k) result.Add(value);
            }
        }
        return result.ToArray();
    }
}
""",
)
