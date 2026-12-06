"""C# contracts, part A (see csharp_contracts.py)."""
from csharp_contracts import C, TREE_NODE_DOC, LIST_NODE_DOC, GRAPH_NODE_DOC

C(
    "3Sum",
    sig="public List<List<int>> threeSum(int[] nums)",
    ret="new List<List<int>>()",
    main=r"""
Console.WriteLine(CanonicalRows(new Solution().threeSum(Ints(data)), true));
""",
    solution=r"""
public class Solution {
    public List<List<int>> threeSum(int[] nums) {
        Array.Sort(nums);
        var res = new List<List<int>>();
        for (int i = 0; i < nums.Length - 2; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;
            int left = i + 1, right = nums.Length - 1;
            while (left < right) {
                int sum = nums[i] + nums[left] + nums[right];
                if (sum == 0) {
                    res.Add(new List<int> { nums[i], nums[left], nums[right] });
                    left++;
                    right--;
                    while (left < right && nums[left] == nums[left - 1]) left++;
                    while (left < right && nums[right] == nums[right + 1]) right--;
                } else if (sum < 0) {
                    left++;
                } else {
                    right--;
                }
            }
        }
        return res;
    }
}
""",
)

C(
    "Add and Search Word",
    starter=r"""
public class WordDictionary {
    public WordDictionary() {
        // Initialize your data structure here
    }

    public void AddWord(string word) {
        // Write your code here
    }

    public bool Search(string word) {
        // Write your code here ('.' matches any single letter)
        return false;
    }
}
""",
    main=r"""
string[] t = Toks(data);
WordDictionary dict = new WordDictionary();
List<string> o = new List<string>();
for (int i = 0; i + 1 < t.Length; i += 2) {
    if (t[i] == "addWord") dict.AddWord(t[i + 1]);
    else if (t[i] == "search") o.Add(B(dict.Search(t[i + 1])));
}
Console.WriteLine(o.Count == 0 ? "None" : string.Join(" ", o));
""",
    solution=r"""
public class WordDictionary {
    private class TrieNode {
        public Dictionary<char, TrieNode> Children = new Dictionary<char, TrieNode>();
        public bool IsWord;
    }

    private readonly TrieNode root = new TrieNode();

    public WordDictionary() {
    }

    public void AddWord(string word) {
        TrieNode node = root;
        foreach (char c in word) {
            if (!node.Children.TryGetValue(c, out TrieNode next)) {
                next = new TrieNode();
                node.Children[c] = next;
            }
            node = next;
        }
        node.IsWord = true;
    }

    public bool Search(string word) {
        return Dfs(word, 0, root);
    }

    private bool Dfs(string word, int index, TrieNode node) {
        if (index == word.Length) return node.IsWord;
        char c = word[index];
        if (c == '.') {
            foreach (TrieNode child in node.Children.Values) {
                if (Dfs(word, index + 1, child)) return true;
            }
            return false;
        }
        return node.Children.TryGetValue(c, out TrieNode next) && Dfs(word, index + 1, next);
    }
}
""",
)

C(
    "Binary Tree Level Order Traversal",
    sig="public List<List<int>> binaryTreeLevelOrderTraversal(TreeNode root)",
    ret="new List<List<int>>()",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
Console.WriteLine(Rows(new Solution().binaryTreeLevelOrderTraversal(Tree(data))));
""",
    solution=r"""
public class Solution {
    public List<List<int>> binaryTreeLevelOrderTraversal(TreeNode root) {
        var result = new List<List<int>>();
        if (root == null) return result;
        var queue = new Queue<TreeNode>();
        queue.Enqueue(root);
        while (queue.Count > 0) {
            int size = queue.Count;
            var level = new List<int>();
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.Dequeue();
                level.Add(node.val);
                if (node.left != null) queue.Enqueue(node.left);
                if (node.right != null) queue.Enqueue(node.right);
            }
            result.Add(level);
        }
        return result;
    }
}
""",
)

C(
    "Binary Tree Maximum Path Sum",
    sig="public int binaryTreeMaximumPathSum(TreeNode root)",
    ret="0",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
Console.WriteLine(new Solution().binaryTreeMaximumPathSum(Tree(data)));
""",
    solution=r"""
public class Solution {
    private int best;

    public int binaryTreeMaximumPathSum(TreeNode root) {
        best = int.MinValue;
        Gain(root);
        return best;
    }

    private int Gain(TreeNode node) {
        if (node == null) return 0;
        int left = Math.Max(Gain(node.left), 0);
        int right = Math.Max(Gain(node.right), 0);
        best = Math.Max(best, node.val + left + right);
        return node.val + Math.Max(left, right);
    }
}
""",
)

C(
    "Clone Graph",
    sig="public Node cloneGraph(Node node)",
    ret="null",
    doc=GRAPH_NODE_DOC,
    needs=("Node",),
    main=r"""
// Input: undirected edges as "u v" pairs (a single value is a one-node graph).
// The driver clones from the first node, checks the copy is deep, and prints the graph back.
string[] t = Toks(data);
if (t.Length == 0) { Console.WriteLine(""); return; }
var nodes = new Dictionary<int, Node>();
foreach (string x in t) { int v = int.Parse(x); if (!nodes.ContainsKey(v)) nodes[v] = new Node(v); }
for (int i = 0; i + 1 < t.Length; i += 2) {
    Node a = nodes[int.Parse(t[i])], b = nodes[int.Parse(t[i + 1])];
    if (!a.neighbors.Contains(b)) a.neighbors.Add(b);
    if (!b.neighbors.Contains(a)) b.neighbors.Add(a);
}
Node start = nodes[int.Parse(t[0])];
Node copy = new Solution().cloneGraph(start);
if (copy == null) { Console.WriteLine("null"); return; }
// Walk the original and the copy together: same values and neighbor order, but no shared objects.
var originals = new HashSet<Node>(nodes.Values);
var match = new Dictionary<Node, Node>();
var q = new Queue<Node>();
match[start] = copy;
q.Enqueue(start);
while (q.Count > 0) {
    Node o = q.Dequeue(), c = match[o];
    if (c == null || originals.Contains(c) || c.val != o.val || c.neighbors == null || c.neighbors.Count != o.neighbors.Count) {
        Console.WriteLine("not a deep copy");
        return;
    }
    for (int i = 0; i < o.neighbors.Count; i++) {
        Node on = o.neighbors[i], cn = c.neighbors[i];
        if (!match.TryGetValue(on, out Node known)) { match[on] = cn; q.Enqueue(on); }
        else if (!ReferenceEquals(known, cn)) { Console.WriteLine("not a deep copy"); return; }
    }
}
Console.WriteLine(data.Trim());
""",
    solution=r"""
public class Solution {
    private readonly Dictionary<Node, Node> copies = new Dictionary<Node, Node>();

    public Node cloneGraph(Node node) {
        if (node == null) return null;
        if (copies.TryGetValue(node, out Node existing)) return existing;
        Node copy = new Node(node.val);
        copies[node] = copy;
        foreach (Node neighbor in node.neighbors) {
            copy.neighbors.Add(cloneGraph(neighbor));
        }
        return copy;
    }
}
""",
)

C(
    "Coin Change",
    sig="public int coinChange(int[] coins, int amount)",
    ret="-1",
    main=r"""
int[] coins = Ints(Line(L, 0));
int amount = int.Parse(Line(L, 1).Trim());
Console.WriteLine(new Solution().coinChange(coins, amount));
""",
    solution=r"""
public class Solution {
    public int coinChange(int[] coins, int amount) {
        int[] dp = new int[amount + 1];
        Array.Fill(dp, amount + 1);
        dp[0] = 0;
        for (int i = 1; i <= amount; i++) {
            foreach (int coin in coins) {
                if (coin > 0 && coin <= i) {
                    dp[i] = Math.Min(dp[i], dp[i - coin] + 1);
                }
            }
        }
        return dp[amount] > amount ? -1 : dp[amount];
    }
}
""",
)

C(
    "Combination Sum",
    sig="public List<List<int>> combinationSum(int[] candidates, int target)",
    ret="new List<List<int>>()",
    main=r"""
int[] candidates = Ints(Line(L, 0));
int target = int.Parse(Line(L, 1).Trim());
Console.WriteLine(CanonicalRows(new Solution().combinationSum(candidates, target), true));
""",
    solution=r"""
public class Solution {
    public List<List<int>> combinationSum(int[] candidates, int target) {
        var result = new List<List<int>>();
        Array.Sort(candidates);
        Backtrack(candidates, target, 0, new List<int>(), result);
        return result;
    }

    private void Backtrack(int[] candidates, int remain, int start, List<int> path, List<List<int>> result) {
        if (remain == 0) {
            result.Add(new List<int>(path));
            return;
        }
        for (int i = start; i < candidates.Length; i++) {
            if (candidates[i] > remain) break;
            path.Add(candidates[i]);
            Backtrack(candidates, remain - candidates[i], i, path, result);
            path.RemoveAt(path.Count - 1);
        }
    }
}
""",
)

C(
    "Course Schedule",
    sig="public bool courseSchedule(int numCourses, int[][] prerequisites)",
    ret="false",
    main=r"""
int numCourses = int.Parse(Line(L, 0).Trim());
int[][] prerequisites = Pairs(Ints(Line(L, 1)));
Console.WriteLine(B(new Solution().courseSchedule(numCourses, prerequisites)));
""",
    solution=r"""
public class Solution {
    public bool courseSchedule(int numCourses, int[][] prerequisites) {
        var graph = new List<int>[numCourses];
        int[] inDegree = new int[numCourses];
        for (int i = 0; i < numCourses; i++) graph[i] = new List<int>();
        foreach (int[] pre in prerequisites) {
            graph[pre[1]].Add(pre[0]);
            inDegree[pre[0]]++;
        }
        var queue = new Queue<int>();
        for (int i = 0; i < numCourses; i++) {
            if (inDegree[i] == 0) queue.Enqueue(i);
        }
        int taken = 0;
        while (queue.Count > 0) {
            int course = queue.Dequeue();
            taken++;
            foreach (int next in graph[course]) {
                if (--inDegree[next] == 0) queue.Enqueue(next);
            }
        }
        return taken == numCourses;
    }
}
""",
)

C(
    "Edit Distance",
    sig="public int editDistance(string word1, string word2)",
    ret="0",
    main=r"""
string[] t = Toks(data);
string word1 = t.Length > 0 ? t[0] : "";
string word2 = t.Length > 1 ? t[1] : "";
Console.WriteLine(new Solution().editDistance(word1, word2));
""",
    solution=r"""
public class Solution {
    public int editDistance(string word1, string word2) {
        int m = word1.Length, n = word2.Length;
        int[,] dp = new int[m + 1, n + 1];
        for (int i = 0; i <= m; i++) dp[i, 0] = i;
        for (int j = 0; j <= n; j++) dp[0, j] = j;
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (word1[i - 1] == word2[j - 1]) {
                    dp[i, j] = dp[i - 1, j - 1];
                } else {
                    dp[i, j] = 1 + Math.Min(dp[i - 1, j - 1], Math.Min(dp[i - 1, j], dp[i, j - 1]));
                }
            }
        }
        return dp[m, n];
    }
}
""",
)

C(
    "Evaluate Reverse Polish Notation",
    sig="public int evaluateReversePolishNotation(string[] tokens)",
    ret="0",
    main=r"""
Console.WriteLine(new Solution().evaluateReversePolishNotation(Toks(data)));
""",
    solution=r"""
public class Solution {
    public int evaluateReversePolishNotation(string[] tokens) {
        var stack = new Stack<int>();
        foreach (string token in tokens) {
            if (token == "+" || token == "-" || token == "*" || token == "/") {
                int b = stack.Pop(), a = stack.Pop();
                switch (token) {
                    case "+": stack.Push(a + b); break;
                    case "-": stack.Push(a - b); break;
                    case "*": stack.Push(a * b); break;
                    default: stack.Push(a / b); break;
                }
            } else {
                stack.Push(int.Parse(token));
            }
        }
        return stack.Pop();
    }
}
""",
)

C(
    "Find First and Last Position of Element in Sorted Array",
    sig="public int[] findFirstAndLastPositionOfElementInSortedArray(int[] nums, int target)",
    ret="new int[] { -1, -1 }",
    main=r"""
int[] nums = Ints(Line(L, 0));
int target = int.Parse(Line(L, 1).Trim());
Console.WriteLine(Join(new Solution().findFirstAndLastPositionOfElementInSortedArray(nums, target)));
""",
    solution=r"""
public class Solution {
    public int[] findFirstAndLastPositionOfElementInSortedArray(int[] nums, int target) {
        int first = LowerBound(nums, target);
        if (first == nums.Length || nums[first] != target) return new int[] { -1, -1 };
        int last = LowerBound(nums, target + 1) - 1;
        return new int[] { first, last };
    }

    // First index whose value is >= target.
    private int LowerBound(int[] nums, int target) {
        int lo = 0, hi = nums.Length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] < target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
""",
)

C(
    "Find Median from Data Stream",
    starter=r"""
public class MedianFinder {
    public MedianFinder() {
        // Initialize your data structure here
    }

    public void AddNum(int num) {
        // Write your code here
    }

    public double FindMedian() {
        // Write your code here
        return 0.0;
    }
}
""",
    main=r"""
string[] t = Toks(data);
MedianFinder mf = new MedianFinder();
List<string> o = new List<string>();
int count = 0;
for (int i = 0; i < t.Length; i++) {
    if (t[i] == "addNum" && i + 1 < t.Length) { mf.AddNum(int.Parse(t[++i])); count++; }
    else if (t[i] == "findMedian" && count > 0) o.Add(D(mf.FindMedian()));
}
Console.WriteLine(string.Join(" ", o));
""",
    solution=r"""
public class MedianFinder {
    private readonly PriorityQueue<int, int> low = new PriorityQueue<int, int>();  // max-heap (negated priority): smaller half
    private readonly PriorityQueue<int, int> high = new PriorityQueue<int, int>(); // min-heap: larger half

    public MedianFinder() {
    }

    public void AddNum(int num) {
        low.Enqueue(num, -num);
        int moved = low.Dequeue();
        high.Enqueue(moved, moved);
        if (high.Count > low.Count) {
            int back = high.Dequeue();
            low.Enqueue(back, -back);
        }
    }

    public double FindMedian() {
        if (low.Count > high.Count) return low.Peek();
        return (low.Peek() + high.Peek()) / 2.0;
    }
}
""",
)

C(
    "Find the Duplicate Number",
    sig="public int findTheDuplicateNumber(int[] nums)",
    ret="0",
    main=r"""
Console.WriteLine(new Solution().findTheDuplicateNumber(Ints(data)));
""",
    solution=r"""
public class Solution {
    // Floyd's cycle detection: values are in [1, n] for an array of n + 1 numbers.
    public int findTheDuplicateNumber(int[] nums) {
        int slow = nums[0], fast = nums[0];
        do {
            slow = nums[slow];
            fast = nums[nums[fast]];
        } while (slow != fast);
        slow = nums[0];
        while (slow != fast) {
            slow = nums[slow];
            fast = nums[fast];
        }
        return slow;
    }
}
""",
)

C(
    "First Bad Version",
    sig="public int firstBadVersion(int n)",
    ret="0",
    doc="/* The IsBadVersion API is provided by the judge: bool IsBadVersion(int version); */\n",
    class_decl="public class Solution : VersionControl",
    needs=("VersionControl",),
    main=r"""
int n = int.Parse(Line(L, 0).Trim());
VersionControl.FirstBad = int.Parse(Line(L, 1).Trim());
Console.WriteLine(new Solution().firstBadVersion(n));
""",
    solution=r"""
/* The IsBadVersion API is provided by the judge: bool IsBadVersion(int version); */
public class Solution : VersionControl {
    public int firstBadVersion(int n) {
        int lo = 1, hi = n;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (IsBadVersion(mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
""",
)

C(
    "Generate Parentheses",
    sig="public List<string> generateParentheses(int n)",
    ret="new List<string>()",
    main=r"""
List<string> res = new Solution().generateParentheses(int.Parse(data.Trim()));
Console.WriteLine(res == null ? "" : string.Join("\n", res));
""",
    solution=r"""
public class Solution {
    public List<string> generateParentheses(int n) {
        var result = new List<string>();
        Backtrack(result, new StringBuilder(), 0, 0, n);
        return result;
    }

    private void Backtrack(List<string> result, StringBuilder current, int open, int close, int n) {
        if (current.Length == 2 * n) {
            result.Add(current.ToString());
            return;
        }
        if (open < n) {
            current.Append('(');
            Backtrack(result, current, open + 1, close, n);
            current.Length--;
        }
        if (close < open) {
            current.Append(')');
            Backtrack(result, current, open, close + 1, n);
            current.Length--;
        }
    }
}
""",
)

C(
    "Group Anagrams",
    sig="public List<List<string>> groupAnagrams(string[] strs)",
    ret="new List<List<string>>()",
    main=r"""
List<List<string>> res = new Solution().groupAnagrams(Toks(data));
List<string> o = new List<string>();
if (res != null) foreach (List<string> g in res) o.Add(string.Join(",", g));
Console.WriteLine(string.Join("\n", o));
""",
    solution=r"""
public class Solution {
    public List<List<string>> groupAnagrams(string[] strs) {
        var groups = new Dictionary<string, List<string>>();
        var order = new List<string>(); // keeps groups in first-seen order
        foreach (string s in strs) {
            char[] chars = s.ToCharArray();
            Array.Sort(chars);
            string key = new string(chars);
            if (!groups.TryGetValue(key, out List<string> group)) {
                group = new List<string>();
                groups[key] = group;
                order.Add(key);
            }
            group.Add(s);
        }
        var result = new List<List<string>>();
        foreach (string key in order) result.Add(groups[key]);
        return result;
    }
}
""",
)

C(
    "Implement Queue using Stacks",
    starter=r"""
public class MyQueue {
    public MyQueue() {
        // Initialize your data structure here
    }

    public void Push(int x) {
        // Write your code here
    }

    public int Pop() {
        // Write your code here
        return 0;
    }

    public int Peek() {
        // Write your code here
        return 0;
    }

    public bool Empty() {
        // Write your code here
        return true;
    }
}
""",
    main=r"""
string[] t = Toks(data);
MyQueue q = new MyQueue();
List<string> o = new List<string>();
int size = 0;
for (int i = 0; i < t.Length; i++) {
    if (t[i] == "push") {
        if (i + 1 < t.Length) { q.Push(int.Parse(t[++i])); size++; }
    } else if (t[i] == "peek") {
        o.Add(size > 0 ? q.Peek().ToString() : "None");
    } else if (t[i] == "pop") {
        if (size > 0) { o.Add(q.Pop().ToString()); size--; } else o.Add("None");
    }
}
Console.WriteLine(o.Count == 0 ? "None" : string.Join(" ", o));
""",
    solution=r"""
public class MyQueue {
    private readonly Stack<int> input = new Stack<int>();
    private readonly Stack<int> output = new Stack<int>();

    public MyQueue() {
    }

    public void Push(int x) {
        input.Push(x);
    }

    public int Pop() {
        Peek();
        return output.Pop();
    }

    public int Peek() {
        if (output.Count == 0) {
            while (input.Count > 0) output.Push(input.Pop());
        }
        return output.Peek();
    }

    public bool Empty() {
        return input.Count == 0 && output.Count == 0;
    }
}
""",
)

C(
    "Implement Stack using Queues",
    starter=r"""
public class MyStack {
    public MyStack() {
        // Initialize your data structure here
    }

    public void Push(int x) {
        // Write your code here
    }

    public int Pop() {
        // Write your code here
        return 0;
    }

    public int Top() {
        // Write your code here
        return 0;
    }

    public bool Empty() {
        // Write your code here
        return true;
    }
}
""",
    main=r"""
string[] t = Toks(data);
MyStack st = new MyStack();
List<string> o = new List<string>();
int size = 0;
for (int i = 0; i < t.Length; i++) {
    if (t[i] == "push") {
        if (i + 1 < t.Length) { st.Push(int.Parse(t[++i])); size++; }
    } else if (t[i] == "pop" && size > 0) {
        o.Add(st.Pop().ToString());
        size--;
    } else if (t[i] == "top" && size > 0) {
        o.Add(st.Top().ToString());
    }
}
Console.WriteLine(string.Join(" ", o));
""",
    solution=r"""
public class MyStack {
    private readonly Queue<int> queue = new Queue<int>();

    public MyStack() {
    }

    // Rotate after every push so the newest element is always at the front.
    public void Push(int x) {
        queue.Enqueue(x);
        for (int i = 0; i < queue.Count - 1; i++) {
            queue.Enqueue(queue.Dequeue());
        }
    }

    public int Pop() {
        return queue.Dequeue();
    }

    public int Top() {
        return queue.Peek();
    }

    public bool Empty() {
        return queue.Count == 0;
    }
}
""",
)

C(
    "Implement Trie",
    starter=r"""
public class Trie {
    public Trie() {
        // Initialize your data structure here
    }

    public void Insert(string word) {
        // Write your code here
    }

    public bool Search(string word) {
        // Write your code here
        return false;
    }

    public bool StartsWith(string prefix) {
        // Write your code here
        return false;
    }
}
""",
    main=r"""
string[] t = Toks(data);
Trie trie = new Trie();
List<string> o = new List<string>();
for (int i = 0; i + 1 < t.Length; i += 2) {
    if (t[i] == "insert") trie.Insert(t[i + 1]);
    else if (t[i] == "search") o.Add(B(trie.Search(t[i + 1])));
    else if (t[i] == "startsWith") o.Add(B(trie.StartsWith(t[i + 1])));
    else i--;
}
Console.WriteLine(o.Count == 0 ? "None" : string.Join(" ", o));
""",
    solution=r"""
public class Trie {
    private class TrieNode {
        public Dictionary<char, TrieNode> Children = new Dictionary<char, TrieNode>();
        public bool IsWord;
    }

    private readonly TrieNode root = new TrieNode();

    public Trie() {
    }

    public void Insert(string word) {
        TrieNode node = root;
        foreach (char c in word) {
            if (!node.Children.TryGetValue(c, out TrieNode next)) {
                next = new TrieNode();
                node.Children[c] = next;
            }
            node = next;
        }
        node.IsWord = true;
    }

    public bool Search(string word) {
        TrieNode node = Find(word);
        return node != null && node.IsWord;
    }

    public bool StartsWith(string prefix) {
        return Find(prefix) != null;
    }

    private TrieNode Find(string s) {
        TrieNode node = root;
        foreach (char c in s) {
            if (!node.Children.TryGetValue(c, out node)) return null;
        }
        return node;
    }
}
""",
)

C(
    "Insert Interval",
    sig="public int[][] insert(int[][] intervals, int[] newInterval)",
    ret="new int[0][]",
    main=r"""
int[][] intervals = Pairs(Ints(Line(L, 0)));
int[] nv = Ints(Line(L, 1));
int[] newInterval = nv.Length >= 2 ? new int[] { nv[0], nv[1] } : new int[] { 0, 0 };
Console.WriteLine(Rows(new Solution().insert(intervals, newInterval)));
""",
    solution=r"""
public class Solution {
    public int[][] insert(int[][] intervals, int[] newInterval) {
        var result = new List<int[]>();
        int i = 0, n = intervals.Length;
        int start = newInterval[0], end = newInterval[1];
        while (i < n && intervals[i][1] < start) {
            result.Add(intervals[i++]);
        }
        while (i < n && intervals[i][0] <= end) {
            start = Math.Min(start, intervals[i][0]);
            end = Math.Max(end, intervals[i][1]);
            i++;
        }
        result.Add(new int[] { start, end });
        while (i < n) {
            result.Add(intervals[i++]);
        }
        return result.ToArray();
    }
}
""",
)

C(
    "Invert Binary Tree",
    sig="public TreeNode invertBinaryTree(TreeNode root)",
    ret="root",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
TreeNode res = new Solution().invertBinaryTree(Tree(data));
// Printed as the values in level order (missing children are skipped).
List<int> o = new List<int>();
Queue<TreeNode> q = new Queue<TreeNode>();
if (res != null) q.Enqueue(res);
while (q.Count > 0 && o.Count < 200000) {
    TreeNode n = q.Dequeue();
    o.Add(n.val);
    if (n.left != null) q.Enqueue(n.left);
    if (n.right != null) q.Enqueue(n.right);
}
Console.WriteLine(Join(o));
""",
    solution=r"""
public class Solution {
    public TreeNode invertBinaryTree(TreeNode root) {
        if (root == null) return null;
        TreeNode left = invertBinaryTree(root.left);
        root.left = invertBinaryTree(root.right);
        root.right = left;
        return root;
    }
}
""",
)

C(
    "K Closest Points to Origin",
    sig="public int[][] kClosestPointsToOrigin(int[][] points, int k)",
    ret="new int[0][]",
    main=r"""
int[][] points;
int k;
if (L.Length >= 2) { points = Pairs(Ints(Line(L, 0))); k = int.Parse(Line(L, 1).Trim()); }
else { int[] all = Ints(data); k = all[all.Length - 1]; points = Pairs(all.Take(all.Length - 1).ToArray()); }
int[][] res = new Solution().kClosestPointsToOrigin(points, Math.Min(k, points.Length));
// Any order is accepted: printed closest first (ties by x, then y).
var sorted = (res ?? new int[0][])
    .OrderBy(p => (long)p[0] * p[0] + (long)p[1] * p[1]).ThenBy(p => p[0]).ThenBy(p => p[1]).ToArray();
Console.WriteLine(Rows(sorted));
""",
    solution=r"""
public class Solution {
    public int[][] kClosestPointsToOrigin(int[][] points, int k) {
        // Max-heap of size k (negated distance as priority) keeps the k closest points seen so far.
        var heap = new PriorityQueue<int[], long>();
        foreach (int[] p in points) {
            heap.Enqueue(p, -Dist(p));
            if (heap.Count > k) heap.Dequeue();
        }
        int[][] result = new int[heap.Count][];
        for (int i = result.Length - 1; i >= 0; i--) result[i] = heap.Dequeue();
        return result;
    }

    private long Dist(int[] p) {
        return (long)p[0] * p[0] + (long)p[1] * p[1];
    }
}
""",
)
