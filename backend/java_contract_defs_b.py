"""Java contracts, part B (see java_contracts.py)."""
from java_contracts import C, TREE_NODE_DOC, LIST_NODE_DOC

C(
    "Kth Largest Element in an Array",
    sig="public int kthLargestElementInAnArray(int[] nums, int k)",
    ret="0",
    main=r"""
int[] all = ints(data);
int k = all[all.length - 1];
int[] nums = Arrays.copyOf(all, all.length - 1);
System.out.println(new Solution().kthLargestElementInAnArray(nums, k));
""",
    solution=r"""
class Solution {
    public int kthLargestElementInAnArray(int[] nums, int k) {
        // Min-heap of size k: its root is the k-th largest.
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        for (int num : nums) {
            heap.add(num);
            if (heap.size() > k) heap.poll();
        }
        return heap.peek();
    }
}
""",
)

C(
    "LRU Cache",
    starter=r"""
class LRUCache {
    public LRUCache(int capacity) {
        // Initialize your data structure here
    }

    public int get(int key) {
        // Write your code here (return -1 when the key is missing)
        return -1;
    }

    public void put(int key, int value) {
        // Write your code here
    }
}
""",
    main=r"""
String[] t = toks(data);
if (t.length == 0) { System.out.println("0"); return; }
LRUCache cache = new LRUCache(Integer.parseInt(t[0]));
List<String> out = new ArrayList<>();
int i = 1;
while (i < t.length) {
    if (t[i].equals("put") && i + 2 < t.length) { cache.put(Integer.parseInt(t[i + 1]), Integer.parseInt(t[i + 2])); i += 3; }
    else if (t[i].equals("get") && i + 1 < t.length) { out.add(String.valueOf(cache.get(Integer.parseInt(t[i + 1])))); i += 2; }
    else i++;
}
System.out.println(String.join(" ", out));
""",
    solution=r"""
class LRUCache {
    private static class Entry {
        int key, value;
        Entry prev, next;
        Entry(int key, int value) { this.key = key; this.value = value; }
    }

    private final int capacity;
    private final Map<Integer, Entry> map = new HashMap<>();
    private final Entry head = new Entry(0, 0); // most recently used side
    private final Entry tail = new Entry(0, 0); // least recently used side

    public LRUCache(int capacity) {
        this.capacity = capacity;
        head.next = tail;
        tail.prev = head;
    }

    public int get(int key) {
        Entry e = map.get(key);
        if (e == null) return -1;
        unlink(e);
        addFirst(e);
        return e.value;
    }

    public void put(int key, int value) {
        Entry e = map.get(key);
        if (e != null) {
            e.value = value;
            unlink(e);
            addFirst(e);
            return;
        }
        if (map.size() >= capacity) {
            Entry lru = tail.prev;
            unlink(lru);
            map.remove(lru.key);
        }
        e = new Entry(key, value);
        map.put(key, e);
        addFirst(e);
    }

    private void unlink(Entry e) {
        e.prev.next = e.next;
        e.next.prev = e.prev;
    }

    private void addFirst(Entry e) {
        e.next = head.next;
        e.prev = head;
        head.next.prev = e;
        head.next = e;
    }
}
""",
)

C(
    "Linked List Cycle",
    sig="public boolean linkedListCycle(ListNode head)",
    ret="false",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Line 1: node values. Line 2: index (0-based) the tail links back to, or -1 for no cycle.
int[] vals = ints(line(L, 0));
int pos = L.length > 1 && !line(L, 1).trim().isEmpty() ? Integer.parseInt(line(L, 1).trim()) : -1;
ListNode head = list(vals);
if (pos >= 0 && pos < vals.length) {
    ListNode target = head, tail = head;
    for (int i = 0; i < pos; i++) target = target.next;
    while (tail.next != null) tail = tail.next;
    tail.next = target;
}
System.out.println(new Solution().linkedListCycle(head));
""",
    solution=r"""
class Solution {
    public boolean linkedListCycle(ListNode head) {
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
    sig="public int longestCommonSubsequence(String text1, String text2)",
    ret="0",
    main=r"""
String[] t = toks(data);
String text1 = t.length > 0 ? t[0] : "";
String text2 = t.length > 1 ? t[1] : "";
System.out.println(new Solution().longestCommonSubsequence(text1, text2));
""",
    solution=r"""
class Solution {
    public int longestCommonSubsequence(String text1, String text2) {
        int m = text1.length(), n = text2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (text1.charAt(i - 1) == text2.charAt(j - 1)) {
                    dp[i][j] = dp[i - 1][j - 1] + 1;
                } else {
                    dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1]);
                }
            }
        }
        return dp[m][n];
    }
}
""",
)

C(
    "Longest Consecutive Sequence",
    sig="public int longestConsecutive(int[] nums)",
    ret="0",
    main=r"""
System.out.println(new Solution().longestConsecutive(ints(data)));
""",
    solution=r"""
class Solution {
    public int longestConsecutive(int[] nums) {
        Set<Integer> set = new HashSet<>();
        for (int num : nums) set.add(num);
        int longest = 0;
        for (int num : set) {
            if (set.contains(num - 1)) continue; // not the start of a run
            int length = 1;
            while (set.contains(num + length)) length++;
            longest = Math.max(longest, length);
        }
        return longest;
    }
}
""",
)

C(
    "Longest Repeating Character Replacement",
    sig="public int longestRepeatingCharacterReplacement(String s, int k)",
    ret="0",
    main=r"""
String s = line(L, 0);
int k = Integer.parseInt(line(L, 1).trim());
System.out.println(new Solution().longestRepeatingCharacterReplacement(s, k));
""",
    solution=r"""
class Solution {
    public int longestRepeatingCharacterReplacement(String s, int k) {
        Map<Character, Integer> count = new HashMap<>();
        int left = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            count.merge(s.charAt(right), 1, Integer::sum);
            while ((right - left + 1) - Collections.max(count.values()) > k) {
                count.merge(s.charAt(left), -1, Integer::sum);
                left++;
            }
            best = Math.max(best, right - left + 1);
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
TreeNode root = tree(line(L, 0));
int pv = Integer.parseInt(line(L, 1).trim()), qv = Integer.parseInt(line(L, 2).trim());
TreeNode p = findNode(root, pv), q = findNode(root, qv);
if (p == null) p = new TreeNode(pv);
if (q == null) q = new TreeNode(qv);
TreeNode res = new Solution().lowestCommonAncestorOfABst(root, p, q);
System.out.println(res == null ? "None" : String.valueOf(res.val));
""",
    solution=r"""
class Solution {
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
System.out.println(new Solution().maximumDepthOfBinaryTree(tree(data)));
""",
    solution=r"""
class Solution {
    public int maximumDepthOfBinaryTree(TreeNode root) {
        if (root == null) return 0;
        return 1 + Math.max(maximumDepthOfBinaryTree(root.left), maximumDepthOfBinaryTree(root.right));
    }
}
""",
)

C(
    "Maximum Product of Word Lengths",
    sig="public int maximumProductOfWordLengths(String[] words)",
    ret="0",
    main=r"""
System.out.println(new Solution().maximumProductOfWordLengths(toks(data)));
""",
    solution=r"""
class Solution {
    public int maximumProductOfWordLengths(String[] words) {
        int n = words.length;
        // One set of distinct characters per word; two words are compatible when the sets are disjoint.
        List<Set<Character>> letters = new ArrayList<>();
        for (String word : words) {
            Set<Character> set = new HashSet<>();
            for (char c : word.toCharArray()) set.add(c);
            letters.add(set);
        }
        int best = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if (Collections.disjoint(letters.get(i), letters.get(j))) {
                    best = Math.max(best, words[i].length() * words[j].length());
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
System.out.println(rows(new Solution().merge(pairs(ints(data)))));
""",
    solution=r"""
class Solution {
    public int[][] merge(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        List<int[]> merged = new ArrayList<>();
        for (int[] interval : intervals) {
            if (merged.isEmpty() || merged.get(merged.size() - 1)[1] < interval[0]) {
                merged.add(new int[] {interval[0], interval[1]});
            } else {
                int[] last = merged.get(merged.size() - 1);
                last[1] = Math.max(last[1], interval[1]);
            }
        }
        return merged.toArray(new int[0][]);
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
int k = Integer.parseInt(line(L, 0).trim());
ListNode[] lists = new ListNode[k];
for (int i = 0; i < k; i++) lists[i] = list(ints(line(L, i + 1)));
System.out.println(listStr(new Solution().mergeKSortedLists(lists)));
""",
    solution=r"""
class Solution {
    public ListNode mergeKSortedLists(ListNode[] lists) {
        PriorityQueue<ListNode> heap = new PriorityQueue<>((a, b) -> Integer.compare(a.val, b.val));
        for (ListNode node : lists) {
            if (node != null) heap.add(node);
        }
        ListNode dummy = new ListNode(0), tail = dummy;
        while (!heap.isEmpty()) {
            ListNode node = heap.poll();
            tail.next = node;
            tail = node;
            if (node.next != null) heap.add(node.next);
        }
        return dummy.next;
    }
}
""",
)

C(
    "Min Stack",
    starter=r"""
class MinStack {
    public MinStack() {
        // Initialize your data structure here
    }

    public void push(int val) {
        // Write your code here
    }

    public void pop() {
        // Write your code here
    }

    public int top() {
        // Write your code here
        return 0;
    }

    public int getMin() {
        // Write your code here
        return 0;
    }
}
""",
    main=r"""
String[] t = toks(data);
MinStack st = new MinStack();
List<String> out = new ArrayList<>();
int size = 0;
for (int i = 0; i < t.length; i++) {
    if (t[i].equals("push")) {
        if (i + 1 < t.length) { st.push(Integer.parseInt(t[++i])); size++; }
    } else if (t[i].equals("pop")) {
        if (size > 0) { st.pop(); size--; }
    } else if (t[i].equals("top")) {
        if (size > 0) out.add(String.valueOf(st.top()));
    } else if (t[i].equals("getMin")) {
        if (size > 0) out.add(String.valueOf(st.getMin()));
    }
}
System.out.println(String.join(" ", out));
""",
    solution=r"""
class MinStack {
    private final Deque<Integer> stack = new ArrayDeque<>();
    private final Deque<Integer> mins = new ArrayDeque<>(); // mins.peek() is the minimum of the stack

    public MinStack() {
    }

    public void push(int val) {
        stack.push(val);
        if (mins.isEmpty() || val <= mins.peek()) mins.push(val);
    }

    public void pop() {
        int val = stack.pop();
        if (val == mins.peek()) mins.pop();
    }

    public int top() {
        return stack.peek();
    }

    public int getMin() {
        return mins.peek();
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
int m = Integer.parseInt(line(L, 0).trim());
System.out.println(new Solution().minPathSum(matrix(L, 2, 2 + m)));
""",
    solution=r"""
class Solution {
    public int minPathSum(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[] dp = new int[n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (i == 0 && j == 0) dp[j] = grid[0][0];
                else if (i == 0) dp[j] = dp[j - 1] + grid[i][j];
                else if (j == 0) dp[j] = dp[j] + grid[i][j];
                else dp[j] = Math.min(dp[j], dp[j - 1]) + grid[i][j];
            }
        }
        return dp[n - 1];
    }
}
""",
)

C(
    "Minimum Window Substring",
    sig="public String minimumWindowSubstring(String s, String t)",
    ret='""',
    main=r"""
String[] tk = toks(data);
String s = tk.length > 0 ? tk[0] : "";
String t = tk.length > 1 ? tk[1] : "";
System.out.println(new Solution().minimumWindowSubstring(s, t));
""",
    solution=r"""
class Solution {
    public String minimumWindowSubstring(String s, String t) {
        Map<Character, Integer> need = new HashMap<>();
        for (char c : t.toCharArray()) need.merge(c, 1, Integer::sum);
        int missing = t.length();
        int bestStart = 0, bestLen = Integer.MAX_VALUE;
        int left = 0;
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            if (need.containsKey(c)) {
                if (need.get(c) > 0) missing--;
                need.merge(c, -1, Integer::sum);
            }
            while (missing == 0) {
                if (right - left + 1 < bestLen) {
                    bestLen = right - left + 1;
                    bestStart = left;
                }
                char out = s.charAt(left++);
                if (need.containsKey(out)) {
                    need.merge(out, 1, Integer::sum);
                    if (need.get(out) > 0) missing++;
                }
            }
        }
        return bestLen == Integer.MAX_VALUE ? "" : s.substring(bestStart, bestStart + bestLen);
    }
}
""",
)

C(
    "N-Queens",
    sig="public List<List<String>> nQueens(int n)",
    ret="new ArrayList<>()",
    main=r"""
// Each board is a list of n strings made of 'Q' and '.'. Boards are printed separated by a blank line.
List<List<String>> res = new Solution().nQueens(Integer.parseInt(data.trim()));
List<String> boards = new ArrayList<>();
if (res != null) for (List<String> board : res) {
    List<String> rowsOut = new ArrayList<>();
    for (String row : board) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < row.length(); i++) { if (i > 0) sb.append(' '); sb.append(row.charAt(i)); }
        rowsOut.add(sb.toString());
    }
    boards.add(String.join("\n", rowsOut));
}
Collections.sort(boards);
System.out.println(String.join("\n\n", boards));
""",
    solution=r"""
class Solution {
    public List<List<String>> nQueens(int n) {
        List<List<String>> result = new ArrayList<>();
        char[][] board = new char[n][n];
        for (char[] row : board) Arrays.fill(row, '.');
        place(0, n, board, new boolean[n], new boolean[2 * n], new boolean[2 * n], result);
        return result;
    }

    private void place(int row, int n, char[][] board, boolean[] cols, boolean[] diag, boolean[] anti, List<List<String>> result) {
        if (row == n) {
            List<String> snapshot = new ArrayList<>();
            for (char[] r : board) snapshot.add(new String(r));
            result.add(snapshot);
            return;
        }
        for (int col = 0; col < n; col++) {
            int d = row - col + n, a = row + col;
            if (cols[col] || diag[d] || anti[a]) continue;
            cols[col] = diag[d] = anti[a] = true;
            board[row][col] = 'Q';
            place(row + 1, n, board, cols, diag, anti, result);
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
int[] nums = ints(data);
new Solution().nextPermutation(nums);
System.out.println(join(nums));
""",
    solution=r"""
class Solution {
    public void nextPermutation(int[] nums) {
        int i = nums.length - 2;
        while (i >= 0 && nums[i] >= nums[i + 1]) i--;
        if (i >= 0) {
            int j = nums.length - 1;
            while (nums[j] <= nums[i]) j--;
            swap(nums, i, j);
        }
        for (int lo = i + 1, hi = nums.length - 1; lo < hi; lo++, hi--) {
            swap(nums, lo, hi);
        }
    }

    private void swap(int[] nums, int a, int b) {
        int tmp = nums[a];
        nums[a] = nums[b];
        nums[b] = tmp;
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
int[] dims = ints(line(L, 0));
int m = dims[0];
char[][] grid = new char[m][];
for (int i = 0; i < m; i++) {
    String[] cells = toks(line(L, i + 1));
    grid[i] = new char[cells.length];
    for (int j = 0; j < cells.length; j++) grid[i][j] = cells[j].equals("1") ? '1' : '0';
}
System.out.println(new Solution().numberOfIslands(grid));
""",
    solution=r"""
class Solution {
    public int numberOfIslands(char[][] grid) {
        int count = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[r].length; c++) {
                if (grid[r][c] == '1') {
                    count++;
                    sink(grid, r, c);
                }
            }
        }
        return count;
    }

    private void sink(char[][] grid, int r, int c) {
        if (r < 0 || r >= grid.length || c < 0 || c >= grid[r].length || grid[r][c] != '1') return;
        grid[r][c] = '0';
        sink(grid, r + 1, c);
        sink(grid, r - 1, c);
        sink(grid, r, c + 1);
        sink(grid, r, c - 1);
    }
}
""",
)

C(
    "Pacific Atlantic Water Flow",
    sig="public List<List<Integer>> pacificAtlanticWaterFlow(int[][] heights)",
    ret="new ArrayList<>()",
    main=r"""
// One row of heights per line. The answer is printed as "row col" pairs in row-major order.
List<List<Integer>> res = new Solution().pacificAtlanticWaterFlow(matrix(L, 0, L.length));
List<List<Integer>> copy = new ArrayList<>();
if (res != null) for (List<Integer> cell : res) copy.add(new ArrayList<>(cell));
copy.sort(Main::cmpRows);
List<Integer> flat = new ArrayList<>();
for (List<Integer> cell : copy) flat.addAll(cell);
System.out.println(join(flat));
""",
    solution=r"""
class Solution {
    private static final int[][] DIRS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public List<List<Integer>> pacificAtlanticWaterFlow(int[][] heights) {
        List<List<Integer>> result = new ArrayList<>();
        if (heights.length == 0 || heights[0].length == 0) return result;
        int m = heights.length, n = heights[0].length;
        boolean[][] pacific = new boolean[m][n];
        boolean[][] atlantic = new boolean[m][n];
        // Walk uphill from each ocean's border.
        for (int r = 0; r < m; r++) {
            dfs(heights, pacific, r, 0);
            dfs(heights, atlantic, r, n - 1);
        }
        for (int c = 0; c < n; c++) {
            dfs(heights, pacific, 0, c);
            dfs(heights, atlantic, m - 1, c);
        }
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (pacific[r][c] && atlantic[r][c]) result.add(Arrays.asList(r, c));
            }
        }
        return result;
    }

    private void dfs(int[][] heights, boolean[][] seen, int r, int c) {
        if (seen[r][c]) return;
        seen[r][c] = true;
        for (int[] d : DIRS) {
            int nr = r + d[0], nc = c + d[1];
            if (nr < 0 || nr >= heights.length || nc < 0 || nc >= heights[0].length) continue;
            if (heights[nr][nc] >= heights[r][c]) dfs(heights, seen, nr, nc);
        }
    }
}
""",
)

C(
    "Partition to K Equal Sum Subsets",
    sig="public boolean partitionToKEqualSumSubsets(int[] nums, int k)",
    ret="false",
    main=r"""
int[] all = ints(data);
int k = all[all.length - 1];
int[] nums = Arrays.copyOf(all, all.length - 1);
System.out.println(new Solution().partitionToKEqualSumSubsets(nums, k));
""",
    solution=r"""
class Solution {
    public boolean partitionToKEqualSumSubsets(int[] nums, int k) {
        int total = 0;
        for (int num : nums) total += num;
        if (k <= 0 || total % k != 0) return false;
        int target = total / k;
        Arrays.sort(nums);
        // Place the largest numbers first to prune early.
        for (int lo = 0, hi = nums.length - 1; lo < hi; lo++, hi--) {
            int tmp = nums[lo];
            nums[lo] = nums[hi];
            nums[hi] = tmp;
        }
        return place(nums, 0, new int[k], target);
    }

    private boolean place(int[] nums, int index, int[] buckets, int target) {
        if (index == nums.length) {
            for (int b : buckets) if (b != target) return false;
            return true;
        }
        for (int i = 0; i < buckets.length; i++) {
            if (buckets[i] + nums[index] <= target) {
                buckets[i] += nums[index];
                if (place(nums, index + 1, buckets, target)) return true;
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
    sig="public List<List<Integer>> generate(int numRows)",
    ret="new ArrayList<>()",
    main=r"""
List<List<Integer>> res = new Solution().generate(Integer.parseInt(data.trim()));
System.out.println(res == null ? "" : rows(res));
""",
    solution=r"""
class Solution {
    public List<List<Integer>> generate(int numRows) {
        List<List<Integer>> triangle = new ArrayList<>();
        for (int i = 0; i < numRows; i++) {
            List<Integer> row = new ArrayList<>();
            for (int j = 0; j <= i; j++) {
                if (j == 0 || j == i) row.add(1);
                else row.add(triangle.get(i - 1).get(j - 1) + triangle.get(i - 1).get(j));
            }
            triangle.add(row);
        }
        return triangle;
    }
}
""",
)

C(
    "Permutations",
    sig="public List<List<Integer>> permutations(int[] nums)",
    ret="new ArrayList<>()",
    main=r"""
System.out.println(canonicalRows(new Solution().permutations(ints(data)), false));
""",
    solution=r"""
class Solution {
    public List<List<Integer>> permutations(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        backtrack(nums, new boolean[nums.length], new ArrayList<>(), result);
        return result;
    }

    private void backtrack(int[] nums, boolean[] used, List<Integer> current, List<List<Integer>> result) {
        if (current.size() == nums.length) {
            result.add(new ArrayList<>(current));
            return;
        }
        for (int i = 0; i < nums.length; i++) {
            if (used[i]) continue;
            used[i] = true;
            current.add(nums[i]);
            backtrack(nums, used, current, result);
            current.remove(current.size() - 1);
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
String[] t = toks(data);
double x = Double.parseDouble(t[0]);
int n = (int) Double.parseDouble(t[1]);
System.out.println(new Solution().powxN(x, n));
""",
    solution=r"""
class Solution {
    public double powxN(double x, int n) {
        long exp = n; // long so that -Integer.MIN_VALUE does not overflow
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
    sig="public List<String> removeInvalidParentheses(String s)",
    ret="new ArrayList<>()",
    main=r"""
// Any order is accepted: the results are printed sorted, one per line.
List<String> res = new Solution().removeInvalidParentheses(data.trim());
TreeSet<String> sorted = new TreeSet<>();
if (res != null) sorted.addAll(res);
sorted.remove("");
System.out.println(sorted.isEmpty() ? "['']" : String.join("\n", sorted));
""",
    solution=r"""
class Solution {
    public List<String> removeInvalidParentheses(String s) {
        // BFS over "remove one parenthesis": the first level with valid strings uses the fewest removals.
        List<String> result = new ArrayList<>();
        Set<String> seen = new HashSet<>();
        Queue<String> queue = new LinkedList<>();
        queue.add(s);
        seen.add(s);
        boolean found = false;
        while (!queue.isEmpty() && !found) {
            int size = queue.size();
            for (int k = 0; k < size; k++) {
                String cur = queue.poll();
                if (isValid(cur)) {
                    result.add(cur);
                    found = true;
                }
                if (found) continue;
                for (int i = 0; i < cur.length(); i++) {
                    char c = cur.charAt(i);
                    if (c != '(' && c != ')') continue;
                    String next = cur.substring(0, i) + cur.substring(i + 1);
                    if (seen.add(next)) queue.add(next);
                }
            }
        }
        return result;
    }

    private boolean isValid(String s) {
        int balance = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') balance++;
            else if (c == ')' && --balance < 0) return false;
        }
        return balance == 0;
    }
}
""",
)
