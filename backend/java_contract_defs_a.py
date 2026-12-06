"""Java contracts, part A (see java_contracts.py)."""
from java_contracts import C, TREE_NODE_DOC, LIST_NODE_DOC, GRAPH_NODE_DOC

C(
    "3Sum",
    sig="public List<List<Integer>> threeSum(int[] nums)",
    ret="new ArrayList<>()",
    main=r"""
List<List<Integer>> res = new Solution().threeSum(ints(data));
System.out.println(canonicalRows(res, true));
""",
    solution=r"""
class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        Arrays.sort(nums);
        List<List<Integer>> res = new ArrayList<>();
        for (int i = 0; i < nums.length - 2; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;
            int left = i + 1, right = nums.length - 1;
            while (left < right) {
                int sum = nums[i] + nums[left] + nums[right];
                if (sum == 0) {
                    res.add(Arrays.asList(nums[i], nums[left], nums[right]));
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
class WordDictionary {
    public WordDictionary() {
        // Initialize your data structure here
    }

    public void addWord(String word) {
        // Write your code here
    }

    public boolean search(String word) {
        // Write your code here ('.' matches any single letter)
        return false;
    }
}
""",
    main=r"""
String[] t = toks(data);
WordDictionary dict = new WordDictionary();
List<String> out = new ArrayList<>();
for (int i = 0; i + 1 < t.length; i += 2) {
    if (t[i].equals("addWord")) dict.addWord(t[i + 1]);
    else if (t[i].equals("search")) out.add(String.valueOf(dict.search(t[i + 1])));
}
System.out.println(out.isEmpty() ? "None" : String.join(" ", out));
""",
    solution=r"""
class WordDictionary {
    private static class TrieNode {
        Map<Character, TrieNode> children = new HashMap<>();
        boolean isWord;
    }

    private final TrieNode root = new TrieNode();

    public WordDictionary() {
    }

    public void addWord(String word) {
        TrieNode node = root;
        for (char c : word.toCharArray()) {
            node = node.children.computeIfAbsent(c, k -> new TrieNode());
        }
        node.isWord = true;
    }

    public boolean search(String word) {
        return dfs(word, 0, root);
    }

    private boolean dfs(String word, int index, TrieNode node) {
        if (index == word.length()) return node.isWord;
        char c = word.charAt(index);
        if (c == '.') {
            for (TrieNode child : node.children.values()) {
                if (dfs(word, index + 1, child)) return true;
            }
            return false;
        }
        TrieNode next = node.children.get(c);
        return next != null && dfs(word, index + 1, next);
    }
}
""",
)

C(
    "Binary Tree Level Order Traversal",
    sig="public List<List<Integer>> binaryTreeLevelOrderTraversal(TreeNode root)",
    ret="new ArrayList<>()",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
List<List<Integer>> res = new Solution().binaryTreeLevelOrderTraversal(tree(data));
System.out.println(res == null ? "" : rows(res));
""",
    solution=r"""
class Solution {
    public List<List<Integer>> binaryTreeLevelOrderTraversal(TreeNode root) {
        List<List<Integer>> result = new ArrayList<>();
        if (root == null) return result;
        Queue<TreeNode> queue = new LinkedList<>();
        queue.add(root);
        while (!queue.isEmpty()) {
            int size = queue.size();
            List<Integer> level = new ArrayList<>();
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                level.add(node.val);
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            result.add(level);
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
System.out.println(new Solution().binaryTreeMaximumPathSum(tree(data)));
""",
    solution=r"""
class Solution {
    private int best;

    public int binaryTreeMaximumPathSum(TreeNode root) {
        best = Integer.MIN_VALUE;
        gain(root);
        return best;
    }

    private int gain(TreeNode node) {
        if (node == null) return 0;
        int left = Math.max(gain(node.left), 0);
        int right = Math.max(gain(node.right), 0);
        best = Math.max(best, node.val + left + right);
        return node.val + Math.max(left, right);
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
// The driver clones from the first node, checks the copy is deep, and prints it back in the same form.
String[] t = toks(data);
if (t.length == 0) { System.out.println(""); return; }
Map<Integer, Node> nodes = new LinkedHashMap<>();
for (String x : t) { int v = Integer.parseInt(x); if (!nodes.containsKey(v)) nodes.put(v, new Node(v)); }
if (t.length >= 2) {
    for (int i = 0; i + 1 < t.length; i += 2) {
        Node a = nodes.get(Integer.parseInt(t[i])), b = nodes.get(Integer.parseInt(t[i + 1]));
        if (!a.neighbors.contains(b)) a.neighbors.add(b);
        if (!b.neighbors.contains(a)) b.neighbors.add(a);
    }
}
Node start = nodes.get(Integer.parseInt(t[0]));
Node copy = new Solution().cloneGraph(start);
if (copy == null) { System.out.println("null"); return; }
// Walk the original and the copy together: same values and neighbor order, but no shared objects.
Set<Node> originals = Collections.newSetFromMap(new IdentityHashMap<>());
originals.addAll(nodes.values());
Map<Node, Node> match = new IdentityHashMap<>();
ArrayDeque<Node> q = new ArrayDeque<>();
match.put(start, copy);
q.add(start);
while (!q.isEmpty()) {
    Node o = q.poll(), c = match.get(o);
    if (c == null || originals.contains(c) || c.val != o.val || c.neighbors == null || c.neighbors.size() != o.neighbors.size()) {
        System.out.println("not a deep copy");
        return;
    }
    for (int i = 0; i < o.neighbors.size(); i++) {
        Node on = o.neighbors.get(i), cn = c.neighbors.get(i);
        Node known = match.get(on);
        if (known == null) { match.put(on, cn); q.add(on); }
        else if (known != cn) { System.out.println("not a deep copy"); return; }
    }
}
System.out.println(data.trim());
""",
    solution=r"""
class Solution {
    private final Map<Node, Node> copies = new HashMap<>();

    public Node cloneGraph(Node node) {
        if (node == null) return null;
        Node existing = copies.get(node);
        if (existing != null) return existing;
        Node copy = new Node(node.val);
        copies.put(node, copy);
        for (Node neighbor : node.neighbors) {
            copy.neighbors.add(cloneGraph(neighbor));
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
int[] coins = ints(line(L, 0));
int amount = Integer.parseInt(line(L, 1).trim());
System.out.println(new Solution().coinChange(coins, amount));
""",
    solution=r"""
class Solution {
    public int coinChange(int[] coins, int amount) {
        int[] dp = new int[amount + 1];
        Arrays.fill(dp, amount + 1);
        dp[0] = 0;
        for (int i = 1; i <= amount; i++) {
            for (int coin : coins) {
                if (coin > 0 && coin <= i) {
                    dp[i] = Math.min(dp[i], dp[i - coin] + 1);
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
    sig="public List<List<Integer>> combinationSum(int[] candidates, int target)",
    ret="new ArrayList<>()",
    main=r"""
int[] candidates = ints(line(L, 0));
int target = Integer.parseInt(line(L, 1).trim());
System.out.println(canonicalRows(new Solution().combinationSum(candidates, target), true));
""",
    solution=r"""
class Solution {
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        List<List<Integer>> result = new ArrayList<>();
        Arrays.sort(candidates);
        backtrack(candidates, target, 0, new ArrayList<>(), result);
        return result;
    }

    private void backtrack(int[] candidates, int remain, int start, List<Integer> path, List<List<Integer>> result) {
        if (remain == 0) {
            result.add(new ArrayList<>(path));
            return;
        }
        for (int i = start; i < candidates.length; i++) {
            if (candidates[i] > remain) break;
            path.add(candidates[i]);
            backtrack(candidates, remain - candidates[i], i, path, result);
            path.remove(path.size() - 1);
        }
    }
}
""",
)

C(
    "Course Schedule",
    sig="public boolean courseSchedule(int numCourses, int[][] prerequisites)",
    ret="false",
    main=r"""
int numCourses = Integer.parseInt(line(L, 0).trim());
int[][] prerequisites = pairs(ints(line(L, 1)));
System.out.println(new Solution().courseSchedule(numCourses, prerequisites));
""",
    solution=r"""
class Solution {
    public boolean courseSchedule(int numCourses, int[][] prerequisites) {
        List<List<Integer>> graph = new ArrayList<>();
        int[] inDegree = new int[numCourses];
        for (int i = 0; i < numCourses; i++) graph.add(new ArrayList<>());
        for (int[] pre : prerequisites) {
            graph.get(pre[1]).add(pre[0]);
            inDegree[pre[0]]++;
        }
        Deque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < numCourses; i++) {
            if (inDegree[i] == 0) queue.add(i);
        }
        int taken = 0;
        while (!queue.isEmpty()) {
            int course = queue.poll();
            taken++;
            for (int next : graph.get(course)) {
                if (--inDegree[next] == 0) queue.add(next);
            }
        }
        return taken == numCourses;
    }
}
""",
)

C(
    "Edit Distance",
    sig="public int editDistance(String word1, String word2)",
    ret="0",
    main=r"""
String[] t = toks(data);
String word1 = t.length > 0 ? t[0] : "";
String word2 = t.length > 1 ? t[1] : "";
System.out.println(new Solution().editDistance(word1, word2));
""",
    solution=r"""
class Solution {
    public int editDistance(String word1, String word2) {
        int m = word1.length(), n = word2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 0; i <= m; i++) dp[i][0] = i;
        for (int j = 0; j <= n; j++) dp[0][j] = j;
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (word1.charAt(i - 1) == word2.charAt(j - 1)) {
                    dp[i][j] = dp[i - 1][j - 1];
                } else {
                    dp[i][j] = 1 + Math.min(dp[i - 1][j - 1], Math.min(dp[i - 1][j], dp[i][j - 1]));
                }
            }
        }
        return dp[m][n];
    }
}
""",
)

C(
    "Evaluate Reverse Polish Notation",
    sig="public int evaluateReversePolishNotation(String[] tokens)",
    ret="0",
    main=r"""
System.out.println(new Solution().evaluateReversePolishNotation(toks(data)));
""",
    solution=r"""
class Solution {
    public int evaluateReversePolishNotation(String[] tokens) {
        Deque<Integer> stack = new ArrayDeque<>();
        for (String token : tokens) {
            switch (token) {
                case "+": stack.push(stack.pop() + stack.pop()); break;
                case "*": stack.push(stack.pop() * stack.pop()); break;
                case "-": {
                    int b = stack.pop(), a = stack.pop();
                    stack.push(a - b);
                    break;
                }
                case "/": {
                    int b = stack.pop(), a = stack.pop();
                    stack.push(a / b);
                    break;
                }
                default: stack.push(Integer.parseInt(token));
            }
        }
        return stack.pop();
    }
}
""",
)

C(
    "Find First and Last Position of Element in Sorted Array",
    sig="public int[] findFirstAndLastPositionOfElementInSortedArray(int[] nums, int target)",
    ret="new int[] {-1, -1}",
    main=r"""
int[] nums = ints(line(L, 0));
int target = Integer.parseInt(line(L, 1).trim());
System.out.println(join(new Solution().findFirstAndLastPositionOfElementInSortedArray(nums, target)));
""",
    solution=r"""
class Solution {
    public int[] findFirstAndLastPositionOfElementInSortedArray(int[] nums, int target) {
        int first = lowerBound(nums, target);
        if (first == nums.length || nums[first] != target) return new int[] {-1, -1};
        int last = lowerBound(nums, target + 1) - 1;
        return new int[] {first, last};
    }

    // First index whose value is >= target.
    private int lowerBound(int[] nums, int target) {
        int lo = 0, hi = nums.length;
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
class MedianFinder {
    public MedianFinder() {
        // Initialize your data structure here
    }

    public void addNum(int num) {
        // Write your code here
    }

    public double findMedian() {
        // Write your code here
        return 0.0;
    }
}
""",
    main=r"""
String[] t = toks(data);
MedianFinder mf = new MedianFinder();
List<String> out = new ArrayList<>();
int count = 0;
for (int i = 0; i < t.length; i++) {
    if (t[i].equals("addNum") && i + 1 < t.length) { mf.addNum(Integer.parseInt(t[++i])); count++; }
    else if (t[i].equals("findMedian") && count > 0) out.add(String.valueOf(mf.findMedian()));
}
System.out.println(String.join(" ", out));
""",
    solution=r"""
class MedianFinder {
    private final PriorityQueue<Integer> low = new PriorityQueue<>(Collections.reverseOrder()); // smaller half
    private final PriorityQueue<Integer> high = new PriorityQueue<>();                           // larger half

    public MedianFinder() {
    }

    public void addNum(int num) {
        low.add(num);
        high.add(low.poll());
        if (high.size() > low.size()) low.add(high.poll());
    }

    public double findMedian() {
        if (low.size() > high.size()) return low.peek();
        return (low.peek() + high.peek()) / 2.0;
    }
}
""",
)

C(
    "Find the Duplicate Number",
    sig="public int findTheDuplicateNumber(int[] nums)",
    ret="0",
    main=r"""
System.out.println(new Solution().findTheDuplicateNumber(ints(data)));
""",
    solution=r"""
class Solution {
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
    doc="/* The isBadVersion API is provided by the judge: boolean isBadVersion(int version); */\n",
    class_decl="class Solution extends VersionControl",
    needs=("VersionControl",),
    main=r"""
int n = Integer.parseInt(line(L, 0).trim());
VersionControl.firstBad = Integer.parseInt(line(L, 1).trim());
System.out.println(new Solution().firstBadVersion(n));
""",
    solution=r"""
/* The isBadVersion API is provided by the judge: boolean isBadVersion(int version); */
class Solution extends VersionControl {
    public int firstBadVersion(int n) {
        int lo = 1, hi = n;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (isBadVersion(mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
""",
)

C(
    "Generate Parentheses",
    sig="public List<String> generateParentheses(int n)",
    ret="new ArrayList<>()",
    main=r"""
List<String> res = new Solution().generateParentheses(Integer.parseInt(data.trim()));
System.out.println(res == null ? "" : String.join("\n", res));
""",
    solution=r"""
class Solution {
    public List<String> generateParentheses(int n) {
        List<String> result = new ArrayList<>();
        backtrack(result, new StringBuilder(), 0, 0, n);
        return result;
    }

    private void backtrack(List<String> result, StringBuilder current, int open, int close, int n) {
        if (current.length() == 2 * n) {
            result.add(current.toString());
            return;
        }
        if (open < n) {
            current.append('(');
            backtrack(result, current, open + 1, close, n);
            current.deleteCharAt(current.length() - 1);
        }
        if (close < open) {
            current.append(')');
            backtrack(result, current, open, close + 1, n);
            current.deleteCharAt(current.length() - 1);
        }
    }
}
""",
)

C(
    "Group Anagrams",
    sig="public List<List<String>> groupAnagrams(String[] strs)",
    ret="new ArrayList<>()",
    main=r"""
List<List<String>> res = new Solution().groupAnagrams(toks(data));
List<String> out = new ArrayList<>();
if (res != null) for (List<String> g : res) out.add(String.join(",", g));
System.out.println(String.join("\n", out));
""",
    solution=r"""
class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String, List<String>> groups = new LinkedHashMap<>();
        for (String s : strs) {
            char[] chars = s.toCharArray();
            Arrays.sort(chars);
            groups.computeIfAbsent(new String(chars), k -> new ArrayList<>()).add(s);
        }
        return new ArrayList<>(groups.values());
    }
}
""",
)

C(
    "Implement Queue using Stacks",
    starter=r"""
class MyQueue {
    public MyQueue() {
        // Initialize your data structure here
    }

    public void push(int x) {
        // Write your code here
    }

    public int pop() {
        // Write your code here
        return 0;
    }

    public int peek() {
        // Write your code here
        return 0;
    }

    public boolean empty() {
        // Write your code here
        return true;
    }
}
""",
    main=r"""
String[] t = toks(data);
MyQueue q = new MyQueue();
List<String> out = new ArrayList<>();
int size = 0;
for (int i = 0; i < t.length; i++) {
    if (t[i].equals("push")) {
        if (i + 1 < t.length) { q.push(Integer.parseInt(t[++i])); size++; }
    } else if (t[i].equals("peek")) {
        out.add(size > 0 ? String.valueOf(q.peek()) : "None");
    } else if (t[i].equals("pop")) {
        if (size > 0) { out.add(String.valueOf(q.pop())); size--; } else out.add("None");
    }
}
System.out.println(out.isEmpty() ? "None" : String.join(" ", out));
""",
    solution=r"""
class MyQueue {
    private final Deque<Integer> in = new ArrayDeque<>();
    private final Deque<Integer> out = new ArrayDeque<>();

    public MyQueue() {
    }

    public void push(int x) {
        in.push(x);
    }

    public int pop() {
        peek();
        return out.pop();
    }

    public int peek() {
        if (out.isEmpty()) {
            while (!in.isEmpty()) out.push(in.pop());
        }
        return out.peek();
    }

    public boolean empty() {
        return in.isEmpty() && out.isEmpty();
    }
}
""",
)

C(
    "Implement Stack using Queues",
    starter=r"""
class MyStack {
    public MyStack() {
        // Initialize your data structure here
    }

    public void push(int x) {
        // Write your code here
    }

    public int pop() {
        // Write your code here
        return 0;
    }

    public int top() {
        // Write your code here
        return 0;
    }

    public boolean empty() {
        // Write your code here
        return true;
    }
}
""",
    main=r"""
String[] t = toks(data);
MyStack st = new MyStack();
List<String> out = new ArrayList<>();
int size = 0;
for (int i = 0; i < t.length; i++) {
    if (t[i].equals("push")) {
        if (i + 1 < t.length) { st.push(Integer.parseInt(t[++i])); size++; }
    } else if (t[i].equals("pop") && size > 0) {
        out.add(String.valueOf(st.pop()));
        size--;
    } else if (t[i].equals("top") && size > 0) {
        out.add(String.valueOf(st.top()));
    }
}
System.out.println(String.join(" ", out));
""",
    solution=r"""
class MyStack {
    private final Queue<Integer> queue = new LinkedList<>();

    public MyStack() {
    }

    // Rotate after every push so the newest element is always at the front.
    public void push(int x) {
        queue.add(x);
        for (int i = 0; i < queue.size() - 1; i++) {
            queue.add(queue.poll());
        }
    }

    public int pop() {
        return queue.poll();
    }

    public int top() {
        return queue.peek();
    }

    public boolean empty() {
        return queue.isEmpty();
    }
}
""",
)

C(
    "Implement Trie",
    starter=r"""
class Trie {
    public Trie() {
        // Initialize your data structure here
    }

    public void insert(String word) {
        // Write your code here
    }

    public boolean search(String word) {
        // Write your code here
        return false;
    }

    public boolean startsWith(String prefix) {
        // Write your code here
        return false;
    }
}
""",
    main=r"""
String[] t = toks(data);
Trie trie = new Trie();
List<String> out = new ArrayList<>();
for (int i = 0; i + 1 < t.length; i += 2) {
    if (t[i].equals("insert")) trie.insert(t[i + 1]);
    else if (t[i].equals("search")) out.add(String.valueOf(trie.search(t[i + 1])));
    else if (t[i].equals("startsWith")) out.add(String.valueOf(trie.startsWith(t[i + 1])));
    else i--;
}
System.out.println(out.isEmpty() ? "None" : String.join(" ", out));
""",
    solution=r"""
class Trie {
    private static class TrieNode {
        Map<Character, TrieNode> children = new HashMap<>();
        boolean isWord;
    }

    private final TrieNode root = new TrieNode();

    public Trie() {
    }

    public void insert(String word) {
        TrieNode node = root;
        for (char c : word.toCharArray()) {
            node = node.children.computeIfAbsent(c, k -> new TrieNode());
        }
        node.isWord = true;
    }

    public boolean search(String word) {
        TrieNode node = find(word);
        return node != null && node.isWord;
    }

    public boolean startsWith(String prefix) {
        return find(prefix) != null;
    }

    private TrieNode find(String s) {
        TrieNode node = root;
        for (char c : s.toCharArray()) {
            node = node.children.get(c);
            if (node == null) return null;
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
int[][] intervals = pairs(ints(line(L, 0)));
int[] nv = ints(line(L, 1));
int[] newInterval = nv.length >= 2 ? new int[] {nv[0], nv[1]} : new int[] {0, 0};
System.out.println(rows(new Solution().insert(intervals, newInterval)));
""",
    solution=r"""
class Solution {
    public int[][] insert(int[][] intervals, int[] newInterval) {
        List<int[]> result = new ArrayList<>();
        int i = 0, n = intervals.length;
        int start = newInterval[0], end = newInterval[1];
        while (i < n && intervals[i][1] < start) {
            result.add(intervals[i++]);
        }
        while (i < n && intervals[i][0] <= end) {
            start = Math.min(start, intervals[i][0]);
            end = Math.max(end, intervals[i][1]);
            i++;
        }
        result.add(new int[] {start, end});
        while (i < n) {
            result.add(intervals[i++]);
        }
        return result.toArray(new int[0][]);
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
TreeNode res = new Solution().invertBinaryTree(tree(data));
// Printed as the values in level order (missing children are skipped).
List<Integer> out = new ArrayList<>();
ArrayDeque<TreeNode> q = new ArrayDeque<>();
if (res != null) q.add(res);
while (!q.isEmpty() && out.size() < 200000) {
    TreeNode n = q.poll();
    out.add(n.val);
    if (n.left != null) q.add(n.left);
    if (n.right != null) q.add(n.right);
}
System.out.println(join(out));
""",
    solution=r"""
class Solution {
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
if (L.length >= 2) { points = pairs(ints(line(L, 0))); k = Integer.parseInt(line(L, 1).trim()); }
else { int[] all = ints(data); k = all[all.length - 1]; points = pairs(Arrays.copyOf(all, all.length - 1)); }
int[][] res = new Solution().kClosestPointsToOrigin(points, Math.min(k, points.length));
// Any order is accepted: printed closest first (ties by x, then y).
int[][] sorted = res == null ? new int[0][] : res.clone();
Arrays.sort(sorted, (a, b) -> {
    long da = (long) a[0] * a[0] + (long) a[1] * a[1], db = (long) b[0] * b[0] + (long) b[1] * b[1];
    if (da != db) return Long.compare(da, db);
    return a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]);
});
System.out.println(rows(sorted));
""",
    solution=r"""
class Solution {
    public int[][] kClosestPointsToOrigin(int[][] points, int k) {
        // Max-heap of size k keeps the k closest points seen so far.
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Long.compare(dist(b), dist(a)));
        for (int[] p : points) {
            heap.add(p);
            if (heap.size() > k) heap.poll();
        }
        int[][] result = new int[heap.size()][];
        for (int i = result.length - 1; i >= 0; i--) result[i] = heap.poll();
        return result;
    }

    private long dist(int[] p) {
        return (long) p[0] * p[0] + (long) p[1] * p[1];
    }
}
""",
)
