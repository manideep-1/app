"""Java contracts, part C (see java_contracts.py)."""
from java_contracts import C, TREE_NODE_DOC, LIST_NODE_DOC

C(
    "Remove Nth Node From End of List",
    sig="public ListNode removeNthNodeFromEndOfList(ListNode head, int n)",
    ret="head",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Line 1: list values. Line 2: n.
int[] all = ints(data);
int n = all[all.length - 1];
ListNode head = list(Arrays.copyOf(all, all.length - 1));
System.out.println(listStr(new Solution().removeNthNodeFromEndOfList(head, n)));
""",
    solution=r"""
class Solution {
    public ListNode removeNthNodeFromEndOfList(ListNode head, int n) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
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
ListNode head = list(ints(data));
new Solution().reorderList(head);
System.out.println(listStr(head));
""",
    solution=r"""
class Solution {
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
    sig="public int reverseBits(int n)",
    ret="0",
    doc="// n is a 32-bit unsigned value stored in an int; the result is read as unsigned too.\n",
    main=r"""
int n = (int) Long.parseLong(data.trim());
System.out.println(Integer.toUnsignedString(new Solution().reverseBits(n)));
""",
    solution=r"""
class Solution {
    public int reverseBits(int n) {
        int result = 0;
        for (int i = 0; i < 32; i++) {
            result = (result << 1) | (n & 1);
            n >>>= 1;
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
System.out.println(listStr(new Solution().reverseLinkedList(list(ints(data)))));
""",
    solution=r"""
class Solution {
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
String[] t = toks(data);
char[] s = new char[t.length];
for (int i = 0; i < t.length; i++) s[i] = t[i].charAt(0);
new Solution().reverseString(s);
StringBuilder sb = new StringBuilder();
for (int i = 0; i < s.length; i++) { if (i > 0) sb.append(' '); sb.append(s[i]); }
System.out.println(sb);
""",
    solution=r"""
class Solution {
    public void reverseString(char[] s) {
        int left = 0, right = s.length - 1;
        while (left < right) {
            char tmp = s[left];
            s[left++] = s[right];
            s[right--] = tmp;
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
int n = Integer.parseInt(line(L, 0).trim());
int[][] matrix = matrix(L, 1, 1 + n);
new Solution().rotateImage(matrix);
System.out.println(rows(matrix));
""",
    solution=r"""
class Solution {
    public void rotateImage(int[][] matrix) {
        int n = matrix.length;
        // Transpose, then reverse each row.
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                int tmp = matrix[i][j];
                matrix[i][j] = matrix[j][i];
                matrix[j][i] = tmp;
            }
        }
        for (int[] row : matrix) {
            for (int lo = 0, hi = n - 1; lo < hi; lo++, hi--) {
                int tmp = row[lo];
                row[lo] = row[hi];
                row[hi] = tmp;
            }
        }
    }
}
""",
)

C(
    "Same Tree",
    sig="public boolean sameTree(TreeNode p, TreeNode q)",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
System.out.println(new Solution().sameTree(tree(line(L, 0)), tree(line(L, 1))));
""",
    solution=r"""
class Solution {
    public boolean sameTree(TreeNode p, TreeNode q) {
        if (p == null && q == null) return true;
        if (p == null || q == null || p.val != q.val) return false;
        return sameTree(p.left, q.left) && sameTree(p.right, q.right);
    }
}
""",
)

_SEARCH_MATRIX_MAIN = r"""
// One matrix row per line; the last line is the target.
int[][] matrix = matrix(L, 0, L.length - 1);
int target = Integer.parseInt(line(L, L.length - 1).trim());
System.out.println(new Solution().%s(matrix, target));
"""

C(
    "Search a 2D Matrix",
    sig="public boolean searchA2dMatrix(int[][] matrix, int target)",
    ret="false",
    main=_SEARCH_MATRIX_MAIN % "searchA2dMatrix",
    solution=r"""
class Solution {
    public boolean searchA2dMatrix(int[][] matrix, int target) {
        if (matrix.length == 0 || matrix[0].length == 0) return false;
        int m = matrix.length, n = matrix[0].length;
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
    sig="public boolean searchA2dMatrixIi(int[][] matrix, int target)",
    ret="false",
    main=_SEARCH_MATRIX_MAIN % "searchA2dMatrixIi",
    solution=r"""
class Solution {
    public boolean searchA2dMatrixIi(int[][] matrix, int target) {
        if (matrix.length == 0 || matrix[0].length == 0) return false;
        // Start at the top-right corner: left is smaller, down is larger.
        int row = 0, col = matrix[0].length - 1;
        while (row < matrix.length && col >= 0) {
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
class Codec {
    // Encodes a tree to a single string.
    public String serialize(TreeNode root) {
        // Write your code here
        return "";
    }

    // Decodes your encoded data to a tree.
    public TreeNode deserialize(String data) {
        // Write your code here
        return null;
    }
}
""",
    needs=("TreeNode",),
    main=r"""
// The driver runs deserialize(serialize(tree)) and prints the resulting tree in level order.
TreeNode root = tree(data);
Codec codec = new Codec();
TreeNode copy = new Codec().deserialize(codec.serialize(root));
String out = treeStr(copy);
System.out.println(out.isEmpty() ? "[]" : out);
""",
    solution=TREE_NODE_DOC + r"""
class Codec {
    // Preorder with "#" for null children.
    public String serialize(TreeNode root) {
        StringBuilder sb = new StringBuilder();
        write(root, sb);
        return sb.toString();
    }

    private void write(TreeNode node, StringBuilder sb) {
        if (node == null) {
            sb.append("#,");
            return;
        }
        sb.append(node.val).append(',');
        write(node.left, sb);
        write(node.right, sb);
    }

    public TreeNode deserialize(String data) {
        Deque<String> tokens = new ArrayDeque<>(Arrays.asList(data.split(",")));
        return read(tokens);
    }

    private TreeNode read(Deque<String> tokens) {
        String token = tokens.poll();
        if (token == null || token.equals("#")) return null;
        TreeNode node = new TreeNode(Integer.parseInt(token));
        node.left = read(tokens);
        node.right = read(tokens);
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
int[] nums = ints(line(L, 0));
int k = Integer.parseInt(line(L, 1).trim());
int[] res = new Solution().slidingWindowMaximum(nums, k);
System.out.println(res == null ? "" : join(res));
""",
    solution=r"""
class Solution {
    public int[] slidingWindowMaximum(int[] nums, int k) {
        int n = nums.length;
        if (n == 0 || k <= 0 || k > n) return new int[0];
        int[] result = new int[n - k + 1];
        Deque<Integer> deque = new ArrayDeque<>(); // indices, values decreasing
        for (int i = 0; i < n; i++) {
            if (!deque.isEmpty() && deque.peekFirst() <= i - k) deque.pollFirst();
            while (!deque.isEmpty() && nums[deque.peekLast()] <= nums[i]) deque.pollLast();
            deque.addLast(i);
            if (i >= k - 1) result[i - k + 1] = nums[deque.peekFirst()];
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
int[] nums = ints(line(L, 0));
int k = Integer.parseInt(line(L, 1).trim());
System.out.println(new Solution().subarraySumEqualsK(nums, k));
""",
    solution=r"""
class Solution {
    public int subarraySumEqualsK(int[] nums, int k) {
        Map<Integer, Integer> seen = new HashMap<>(); // prefix sum -> how many times it occurred
        seen.put(0, 1);
        int sum = 0, count = 0;
        for (int num : nums) {
            sum += num;
            count += seen.getOrDefault(sum - k, 0);
            seen.merge(sum, 1, Integer::sum);
        }
        return count;
    }
}
""",
)

C(
    "Subsets",
    sig="public List<List<Integer>> subsets(int[] nums)",
    ret="new ArrayList<>()",
    main=r"""
// Any order is accepted. Each subset is printed in the order its values appear in the input.
int[] nums = ints(data);
Map<Integer, Integer> position = new HashMap<>();
for (int i = 0; i < nums.length; i++) position.putIfAbsent(nums[i], i);
List<List<Integer>> res = new Solution().subsets(nums);
List<List<Integer>> copy = new ArrayList<>();
if (res != null) for (List<Integer> s : res) {
    List<Integer> c = new ArrayList<>(s);
    c.sort((a, b) -> Integer.compare(position.getOrDefault(a, 0), position.getOrDefault(b, 0)));
    copy.add(c);
}
// Canonical order: by the bitmask of chosen positions (empty set first).
Map<List<Integer>, Long> mask = new IdentityHashMap<>();
for (List<Integer> c : copy) {
    long m = 0;
    for (int v : c) m |= 1L << position.getOrDefault(v, 0);
    mask.put(c, m);
}
copy.sort((a, b) -> Long.compare(mask.get(a), mask.get(b)));
System.out.println(rows(copy));
""",
    solution=r"""
class Solution {
    public List<List<Integer>> subsets(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        backtrack(nums, 0, new ArrayList<>(), result);
        return result;
    }

    private void backtrack(int[] nums, int start, List<Integer> current, List<List<Integer>> result) {
        result.add(new ArrayList<>(current));
        for (int i = start; i < nums.length; i++) {
            current.add(nums[i]);
            backtrack(nums, i + 1, current, result);
            current.remove(current.size() - 1);
        }
    }
}
""",
)

C(
    "Symmetric Tree",
    sig="public boolean symmetricTree(TreeNode root)",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
System.out.println(new Solution().symmetricTree(tree(data)));
""",
    solution=r"""
class Solution {
    public boolean symmetricTree(TreeNode root) {
        return root == null || isMirror(root.left, root.right);
    }

    private boolean isMirror(TreeNode a, TreeNode b) {
        if (a == null && b == null) return true;
        if (a == null || b == null || a.val != b.val) return false;
        return isMirror(a.left, b.right) && isMirror(a.right, b.left);
    }
}
""",
)

C(
    "Target Sum",
    sig="public int targetSum(int[] nums, int target)",
    ret="0",
    main=r"""
int[] all = ints(data);
int target = all[all.length - 1];
int[] nums = Arrays.copyOf(all, all.length - 1);
System.out.println(new Solution().targetSum(nums, target));
""",
    solution=r"""
class Solution {
    public int targetSum(int[] nums, int target) {
        // Choosing signs is the same as picking a subset P with sum(P) = (total + target) / 2.
        int total = 0;
        for (int num : nums) total += Math.abs(num);
        if (Math.abs(target) > total || (total + target) % 2 != 0) return 0;
        int goal = (total + target) / 2;
        int[] dp = new int[goal + 1];
        dp[0] = 1;
        for (int num : nums) {
            int v = Math.abs(num);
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
    sig="public boolean isValid(String s)",
    ret="false",
    main=r"""
System.out.println(new Solution().isValid(data));
""",
    solution=r"""
class Solution {
    public boolean isValid(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{') {
                stack.push(c);
            } else if (c == ')' || c == ']' || c == '}') {
                if (stack.isEmpty()) return false;
                char open = stack.pop();
                if ((c == ')' && open != '(') || (c == ']' && open != '[') || (c == '}' && open != '{')) return false;
            }
        }
        return stack.isEmpty();
    }
}
""",
)

C(
    "Validate Binary Search Tree",
    sig="public boolean validateBinarySearchTree(TreeNode root)",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
System.out.println(new Solution().validateBinarySearchTree(tree(data)));
""",
    solution=r"""
class Solution {
    public boolean validateBinarySearchTree(TreeNode root) {
        return validate(root, Long.MIN_VALUE, Long.MAX_VALUE);
    }

    private boolean validate(TreeNode node, long low, long high) {
        if (node == null) return true;
        if (node.val <= low || node.val >= high) return false;
        return validate(node.left, low, node.val) && validate(node.right, node.val, high);
    }
}
""",
)

C(
    "Word Break",
    sig="public boolean wordBreak(String s, List<String> wordDict)",
    ret="false",
    main=r"""
// Line 1: s. Line 2: dictionary words separated by spaces.
String s = line(L, 0);
List<String> wordDict = new ArrayList<>(Arrays.asList(toks(line(L, 1))));
System.out.println(new Solution().wordBreak(s, wordDict));
""",
    solution=r"""
class Solution {
    public boolean wordBreak(String s, List<String> wordDict) {
        Set<String> words = new HashSet<>(wordDict);
        boolean[] dp = new boolean[s.length() + 1]; // dp[i]: s[0..i) can be segmented
        dp[0] = true;
        for (int i = 1; i <= s.length(); i++) {
            for (int j = 0; j < i; j++) {
                if (dp[j] && words.contains(s.substring(j, i))) {
                    dp[i] = true;
                    break;
                }
            }
        }
        return dp[s.length()];
    }
}
""",
)

C(
    "Word Break II",
    sig="public List<String> wordBreakIi(String s, List<String> wordDict)",
    ret="new ArrayList<>()",
    main=r"""
// Line 1: s. Line 2: dictionary words. Any order is accepted: sentences are printed sorted, one per line.
String s = line(L, 0).trim();
List<String> wordDict = new ArrayList<>(Arrays.asList(toks(line(L, 1))));
List<String> res = new Solution().wordBreakIi(s, wordDict);
TreeSet<String> sorted = new TreeSet<>();
if (res != null) sorted.addAll(res);
System.out.println(String.join("\n", sorted));
""",
    solution=r"""
class Solution {
    private final Map<Integer, List<String>> memo = new HashMap<>();

    public List<String> wordBreakIi(String s, List<String> wordDict) {
        memo.clear();
        return sentences(s, 0, new HashSet<>(wordDict));
    }

    // All ways to segment s[start..].
    private List<String> sentences(String s, int start, Set<String> words) {
        List<String> cached = memo.get(start);
        if (cached != null) return cached;
        List<String> result = new ArrayList<>();
        if (start == s.length()) {
            result.add("");
        } else {
            for (int end = start + 1; end <= s.length(); end++) {
                String word = s.substring(start, end);
                if (!words.contains(word)) continue;
                for (String tail : sentences(s, end, words)) {
                    result.add(tail.isEmpty() ? word : word + " " + tail);
                }
            }
        }
        memo.put(start, result);
        return result;
    }
}
""",
)

C(
    "Word Search II",
    sig="public List<String> wordSearchIi(char[][] board, String[] words)",
    ret="new ArrayList<>()",
    main=r"""
// One board row per line (letters separated by spaces); the last line is the word list.
// Any order is accepted: found words are printed in word-list order.
char[][] board = new char[L.length - 1][];
for (int i = 0; i < L.length - 1; i++) {
    String[] cells = toks(L[i]);
    board[i] = new char[cells.length];
    for (int j = 0; j < cells.length; j++) board[i][j] = cells[j].charAt(0);
}
String[] words = toks(line(L, L.length - 1));
List<String> res = new Solution().wordSearchIi(board, words);
Set<String> found = res == null ? new HashSet<>() : new HashSet<>(res);
List<String> out = new ArrayList<>();
for (String w : words) if (found.remove(w)) out.add(w);
System.out.println(String.join(" ", out));
""",
    solution=r"""
class Solution {
    private static class TrieNode {
        Map<Character, TrieNode> children = new HashMap<>();
        String word; // set on the node that ends a word
    }

    public List<String> wordSearchIi(char[][] board, String[] words) {
        TrieNode root = new TrieNode();
        for (String word : words) {
            TrieNode node = root;
            for (char c : word.toCharArray()) {
                node = node.children.computeIfAbsent(c, k -> new TrieNode());
            }
            node.word = word;
        }
        List<String> result = new ArrayList<>();
        for (int r = 0; r < board.length; r++) {
            for (int c = 0; c < board[r].length; c++) {
                dfs(board, r, c, root, result);
            }
        }
        return result;
    }

    private void dfs(char[][] board, int r, int c, TrieNode node, List<String> result) {
        if (r < 0 || r >= board.length || c < 0 || c >= board[r].length) return;
        char ch = board[r][c];
        TrieNode next = ch == '#' ? null : node.children.get(ch);
        if (next == null) return;
        if (next.word != null) {
            result.add(next.word);
            next.word = null; // report each word once
        }
        board[r][c] = '#';
        dfs(board, r + 1, c, next, result);
        dfs(board, r - 1, c, next, result);
        dfs(board, r, c + 1, next, result);
        dfs(board, r, c - 1, next, result);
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
int[] nums = ints(line(L, 0));
int k = Integer.parseInt(line(L, 1).trim());
int[] res = new Solution().topKFrequentElements(nums, k);
Map<Integer, Integer> freq = new HashMap<>(), first = new HashMap<>();
for (int i = 0; i < nums.length; i++) { freq.merge(nums[i], 1, Integer::sum); first.putIfAbsent(nums[i], i); }
List<Integer> out = new ArrayList<>();
if (res != null) for (int v : res) out.add(v);
out.sort((a, b) -> {
    int fa = freq.getOrDefault(a, 0), fb = freq.getOrDefault(b, 0);
    if (fa != fb) return Integer.compare(fb, fa);
    return Integer.compare(first.getOrDefault(a, Integer.MAX_VALUE), first.getOrDefault(b, Integer.MAX_VALUE));
});
System.out.println(join(out));
""",
    solution=r"""
class Solution {
    public int[] topKFrequentElements(int[] nums, int k) {
        Map<Integer, Integer> freq = new LinkedHashMap<>(); // keeps first-appearance order for ties
        for (int num : nums) freq.merge(num, 1, Integer::sum);
        // Bucket sort: buckets[f] holds the values that occur exactly f times.
        List<List<Integer>> buckets = new ArrayList<>();
        for (int i = 0; i <= nums.length; i++) buckets.add(new ArrayList<>());
        for (Map.Entry<Integer, Integer> e : freq.entrySet()) buckets.get(e.getValue()).add(e.getKey());
        int size = Math.min(k, freq.size());
        int[] result = new int[size];
        int idx = 0;
        for (int f = nums.length; f >= 1 && idx < size; f--) {
            for (int value : buckets.get(f)) {
                if (idx < size) result[idx++] = value;
            }
        }
        return result;
    }
}
""",
)
