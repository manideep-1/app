"""C++ contracts, part B (see cpp_contracts.py)."""
from cpp_contracts import C, TREE_NODE_DOC, LIST_NODE_DOC

C(
    "Kth Largest Element in an Array",
    sig="int kthLargestElementInAnArray(vector<int>& nums, int k)",
    ret="0",
    main=r"""
vector<int> nums = ints(data);
int k = nums.back();
nums.pop_back();
cout << Solution().kthLargestElementInAnArray(nums, k) << "\n";
""",
    solution=r"""
class Solution {
public:
    int kthLargestElementInAnArray(vector<int>& nums, int k) {
        // Min-heap holding the k largest values seen so far; its top is the answer. O(n log k).
        priority_queue<int, vector<int>, greater<int>> heap;
        for (int num : nums) {
            heap.push(num);
            if ((int)heap.size() > k) heap.pop();
        }
        return heap.top();
    }
};
""",
)

C(
    "LRU Cache",
    starter=r"""
class LRUCache {
public:
    LRUCache(int capacity) {
        // Initialize your data structure here
    }

    int get(int key) {
        // Write your code here (return -1 when the key is missing)
        return -1;
    }

    void put(int key, int value) {
        // Write your code here
    }
};
""",
    main=r"""
vector<string> t = toks(data);
if (t.empty()) { cout << "0\n"; return; }
LRUCache cache(toInt(t[0]));
vector<string> out;
size_t i = 1;
while (i < t.size()) {
    if (t[i] == "put" && i + 2 < t.size()) { cache.put(toInt(t[i + 1]), toInt(t[i + 2])); i += 3; }
    else if (t[i] == "get" && i + 1 < t.size()) { out.push_back(to_string(cache.get(toInt(t[i + 1])))); i += 2; }
    else i++;
}
cout << join(out) << "\n";
""",
    solution=r"""
class LRUCache {
    int capacity;
    list<pair<int, int>> items;                                 // (key, value), most recently used first
    unordered_map<int, list<pair<int, int>>::iterator> lookup;  // key -> position in items

public:
    LRUCache(int capacity) : capacity(capacity) {
    }

    int get(int key) {
        auto it = lookup.find(key);
        if (it == lookup.end()) return -1;
        items.splice(items.begin(), items, it->second);  // move to the front in O(1)
        return it->second->second;
    }

    void put(int key, int value) {
        auto it = lookup.find(key);
        if (it != lookup.end()) {
            it->second->second = value;
            items.splice(items.begin(), items, it->second);
            return;
        }
        if (capacity <= 0) return;
        if ((int)items.size() == capacity) {
            lookup.erase(items.back().first);  // evict the least recently used entry
            items.pop_back();
        }
        items.emplace_front(key, value);
        lookup[key] = items.begin();
    }
};
""",
)

C(
    "Linked List Cycle",
    sig="bool linkedListCycle(ListNode* head)",
    ret="false",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Line 1: node values. Line 2: index (0-based) the tail links back to, or -1 for no cycle.
vector<int> vals = ints(line(L, 0));
int pos = L.size() > 1 && !trim(line(L, 1)).empty() ? toInt(line(L, 1)) : -1;
ListNode* head = toList(vals);
if (pos >= 0 && pos < (int)vals.size()) {
    ListNode* target = head;
    ListNode* tail = head;
    for (int i = 0; i < pos; i++) target = target->next;
    while (tail->next) tail = tail->next;
    tail->next = target;
}
cout << b(Solution().linkedListCycle(head)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool linkedListCycle(ListNode* head) {
        // Floyd's tortoise and hare: the fast pointer catches the slow one only inside a cycle.
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) return true;
        }
        return false;
    }
};
""",
)

C(
    "Longest Common Subsequence",
    sig="int longestCommonSubsequence(string text1, string text2)",
    ret="0",
    main=r"""
vector<string> t = toks(data);
string text1 = t.size() > 0 ? t[0] : "";
string text2 = t.size() > 1 ? t[1] : "";
cout << Solution().longestCommonSubsequence(text1, text2) << "\n";
""",
    solution=r"""
class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
        int m = text1.size(), n = text2.size();
        // dp[i][j] = LCS length of the first i chars of text1 and the first j chars of text2.
        vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0));
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (text1[i - 1] == text2[j - 1]) {
                    dp[i][j] = dp[i - 1][j - 1] + 1;
                } else {
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
                }
            }
        }
        return dp[m][n];
    }
};
""",
)

C(
    "Longest Consecutive Sequence",
    sig="int longestConsecutive(vector<int>& nums)",
    ret="0",
    main=r"""
vector<int> nums = ints(data);
cout << Solution().longestConsecutive(nums) << "\n";
""",
    solution=r"""
class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        unordered_set<int> seen(nums.begin(), nums.end());
        int best = 0;
        for (int num : seen) {
            // Only count upward from the start of a run, so every value is visited O(1) times.
            if (seen.count(num - 1)) continue;
            int length = 1;
            while (seen.count(num + length)) length++;
            best = max(best, length);
        }
        return best;
    }
};
""",
)

C(
    "Longest Repeating Character Replacement",
    sig="int longestRepeatingCharacterReplacement(string s, int k)",
    ret="0",
    main=r"""
string s = line(L, 0);
int k = toInt(line(L, 1));
cout << Solution().longestRepeatingCharacterReplacement(s, k) << "\n";
""",
    solution=r"""
class Solution {
public:
    int longestRepeatingCharacterReplacement(string s, int k) {
        // Sliding window: a window is valid while (length - most frequent char count) <= k.
        unordered_map<char, int> count;
        int left = 0, maxCount = 0, best = 0;
        for (int right = 0; right < (int)s.size(); right++) {
            maxCount = max(maxCount, ++count[s[right]]);
            while (right - left + 1 - maxCount > k) {
                count[s[left]]--;
                left++;
            }
            best = max(best, right - left + 1);
        }
        return best;
    }
};
""",
)

C(
    "Lowest Common Ancestor of a BST",
    sig="TreeNode* lowestCommonAncestorOfABst(TreeNode* root, TreeNode* p, TreeNode* q)",
    ret="nullptr",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
// Line 1: BST in level order. Line 2: value of p. Line 3: value of q.
TreeNode* root = tree(line(L, 0));
int pv = toInt(line(L, 1)), qv = toInt(line(L, 2));
TreeNode* p = findNode(root, pv);
TreeNode* q = findNode(root, qv);
if (!p) p = new TreeNode(pv);
if (!q) q = new TreeNode(qv);
TreeNode* res = Solution().lowestCommonAncestorOfABst(root, p, q);
cout << (res ? to_string(res->val) : "None") << "\n";
""",
    solution=r"""
class Solution {
public:
    TreeNode* lowestCommonAncestorOfABst(TreeNode* root, TreeNode* p, TreeNode* q) {
        TreeNode* node = root;
        while (node) {
            if (p->val < node->val && q->val < node->val) {
                node = node->left;   // both targets are in the left subtree
            } else if (p->val > node->val && q->val > node->val) {
                node = node->right;  // both targets are in the right subtree
            } else {
                return node;         // the paths split here (or node is p or q)
            }
        }
        return nullptr;
    }
};
""",
)

C(
    "Maximum Depth of Binary Tree",
    sig="int maximumDepthOfBinaryTree(TreeNode* root)",
    ret="0",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
TreeNode* root = tree(data);
cout << Solution().maximumDepthOfBinaryTree(root) << "\n";
""",
    solution=r"""
class Solution {
public:
    int maximumDepthOfBinaryTree(TreeNode* root) {
        if (!root) return 0;
        return 1 + max(maximumDepthOfBinaryTree(root->left), maximumDepthOfBinaryTree(root->right));
    }
};
""",
)

C(
    "Maximum Product of Word Lengths",
    sig="int maximumProductOfWordLengths(vector<string>& words)",
    ret="0",
    main=r"""
vector<string> words = toks(data);
cout << Solution().maximumProductOfWordLengths(words) << "\n";
""",
    solution=r"""
class Solution {
public:
    int maximumProductOfWordLengths(vector<string>& words) {
        int n = words.size();
        // One 26-bit mask per word: two words share no letter iff their masks do not overlap.
        vector<int> masks(n, 0);
        for (int i = 0; i < n; i++) {
            for (char c : words[i]) masks[i] |= 1 << (c - 'a');
        }
        int best = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if ((masks[i] & masks[j]) == 0) {
                    best = max(best, (int)(words[i].size() * words[j].size()));
                }
            }
        }
        return best;
    }
};
""",
)

C(
    "Merge Intervals",
    sig="vector<vector<int>> merge(vector<vector<int>>& intervals)",
    ret="{}",
    main=r"""
vector<vector<int>> intervals = pairs(ints(data));
vector<vector<int>> res = Solution().merge(intervals);
cout << rows(res) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        sort(intervals.begin(), intervals.end());
        vector<vector<int>> merged;
        for (const auto& interval : intervals) {
            if (!merged.empty() && interval[0] <= merged.back()[1]) {
                merged.back()[1] = max(merged.back()[1], interval[1]);  // overlaps: extend
            } else {
                merged.push_back(interval);
            }
        }
        return merged;
    }
};
""",
)

C(
    "Merge k Sorted Lists",
    sig="ListNode* mergeKSortedLists(vector<ListNode*>& lists)",
    ret="nullptr",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Line 1: k. Next k lines: one sorted list per line.
int k = toInt(line(L, 0));
vector<ListNode*> lists;
for (int i = 0; i < k; i++) lists.push_back(toList(ints(line(L, i + 1))));
cout << listStr(Solution().mergeKSortedLists(lists)) << "\n";
""",
    solution=r"""
class Solution {
public:
    ListNode* mergeKSortedLists(vector<ListNode*>& lists) {
        // Min-heap of the current head of every list: O(N log k).
        auto greaterVal = [](ListNode* a, ListNode* b) { return a->val > b->val; };
        priority_queue<ListNode*, vector<ListNode*>, decltype(greaterVal)> heap(greaterVal);
        for (ListNode* head : lists) {
            if (head) heap.push(head);
        }
        ListNode dummy(0);
        ListNode* tail = &dummy;
        while (!heap.empty()) {
            ListNode* node = heap.top();
            heap.pop();
            tail->next = node;
            tail = node;
            if (node->next) heap.push(node->next);
        }
        return dummy.next;
    }
};
""",
)

C(
    "Min Stack",
    starter=r"""
class MinStack {
public:
    MinStack() {
        // Initialize your data structure here
    }

    void push(int val) {
        // Write your code here
    }

    void pop() {
        // Write your code here
    }

    int top() {
        // Write your code here
        return 0;
    }

    int getMin() {
        // Write your code here
        return 0;
    }
};
""",
    main=r"""
vector<string> t = toks(data);
MinStack st;
vector<string> out;
int size = 0;
for (size_t i = 0; i < t.size(); i++) {
    if (t[i] == "push") {
        if (i + 1 < t.size()) { st.push(toInt(t[++i])); size++; }
    } else if (t[i] == "pop") {
        if (size > 0) { st.pop(); size--; }
    } else if (t[i] == "top") {
        if (size > 0) out.push_back(to_string(st.top()));
    } else if (t[i] == "getMin") {
        if (size > 0) out.push_back(to_string(st.getMin()));
    }
}
cout << join(out) << "\n";
""",
    solution=r"""
class MinStack {
    // Each entry stores the value and the minimum of the stack up to (and including) it.
    stack<pair<int, int>> st;

public:
    MinStack() {
    }

    void push(int val) {
        int currentMin = st.empty() ? val : min(val, st.top().second);
        st.push({val, currentMin});
    }

    void pop() {
        st.pop();
    }

    int top() {
        return st.top().first;
    }

    int getMin() {
        return st.top().second;
    }
};
""",
)

C(
    "Minimum Path Sum",
    sig="int minPathSum(vector<vector<int>>& grid)",
    ret="0",
    main=r"""
// Line 1: rows. Line 2: columns. Then the grid, one row per line.
int m = toInt(line(L, 0));
vector<vector<int>> grid = matrix(L, 2, 2 + m);
cout << Solution().minPathSum(grid) << "\n";
""",
    solution=r"""
class Solution {
public:
    int minPathSum(vector<vector<int>>& grid) {
        if (grid.empty() || grid[0].empty()) return 0;
        int m = grid.size(), n = grid[0].size();
        // dp[j] = cheapest path to column j of the current row (rolling one-row table).
        vector<int> dp(n, 0);
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (i == 0 && j == 0) dp[j] = grid[0][0];
                else if (i == 0) dp[j] = dp[j - 1] + grid[i][j];
                else if (j == 0) dp[j] = dp[j] + grid[i][j];
                else dp[j] = min(dp[j], dp[j - 1]) + grid[i][j];
            }
        }
        return dp[n - 1];
    }
};
""",
)

C(
    "Minimum Window Substring",
    sig="string minimumWindowSubstring(string s, string t)",
    ret='""',
    main=r"""
vector<string> tk = toks(data);
string s = tk.size() > 0 ? tk[0] : "";
string t = tk.size() > 1 ? tk[1] : "";
cout << Solution().minimumWindowSubstring(s, t) << "\n";
""",
    solution=r"""
class Solution {
public:
    string minimumWindowSubstring(string s, string t) {
        if (t.empty() || s.size() < t.size()) return "";
        vector<int> need(128, 0);
        for (char c : t) need[(unsigned char)c]++;
        int missing = t.size();  // characters of t still missing from the window
        int bestStart = 0, bestLen = INT_MAX, left = 0;
        for (int right = 0; right < (int)s.size(); right++) {
            if (need[(unsigned char)s[right]]-- > 0) missing--;
            // Window covers t: shrink it from the left as far as possible.
            while (missing == 0) {
                if (right - left + 1 < bestLen) {
                    bestLen = right - left + 1;
                    bestStart = left;
                }
                if (++need[(unsigned char)s[left]] > 0) missing++;
                left++;
            }
        }
        return bestLen == INT_MAX ? "" : s.substr(bestStart, bestLen);
    }
};
""",
)

C(
    "N-Queens",
    sig="vector<vector<string>> nQueens(int n)",
    ret="{}",
    main=r"""
// Each board is a list of n strings made of 'Q' and '.'. Boards are printed separated by a blank line.
vector<vector<string>> res = Solution().nQueens(toInt(data));
vector<string> boards;
for (const auto& board : res) {
    vector<string> rowsOut;
    for (const string& row : board) rowsOut.push_back(join(vector<char>(row.begin(), row.end())));
    boards.push_back(join(rowsOut, "\n"));
}
sort(boards.begin(), boards.end());
cout << join(boards, "\n\n") << "\n";
""",
    solution=r"""
class Solution {
    void place(int row, int n, vector<string>& board, vector<bool>& cols,
               vector<bool>& diag, vector<bool>& antiDiag, vector<vector<string>>& result) {
        if (row == n) {
            result.push_back(board);
            return;
        }
        for (int col = 0; col < n; col++) {
            int d1 = row - col + n - 1, d2 = row + col;
            if (cols[col] || diag[d1] || antiDiag[d2]) continue;  // square is attacked
            cols[col] = diag[d1] = antiDiag[d2] = true;
            board[row][col] = 'Q';
            place(row + 1, n, board, cols, diag, antiDiag, result);
            board[row][col] = '.';
            cols[col] = diag[d1] = antiDiag[d2] = false;
        }
    }

public:
    vector<vector<string>> nQueens(int n) {
        vector<vector<string>> result;
        if (n <= 0) return result;
        vector<string> board(n, string(n, '.'));
        vector<bool> cols(n, false), diag(2 * n - 1, false), antiDiag(2 * n - 1, false);
        place(0, n, board, cols, diag, antiDiag, result);
        return result;
    }
};
""",
)

C(
    "Next Permutation",
    sig="void nextPermutation(vector<int>& nums)",
    main=r"""
// Modify nums in place; the driver prints the array afterwards.
vector<int> nums = ints(data);
Solution().nextPermutation(nums);
cout << join(nums) << "\n";
""",
    solution=r"""
class Solution {
public:
    void nextPermutation(vector<int>& nums) {
        int n = nums.size();
        // 1. Rightmost position whose value is smaller than its successor.
        int i = n - 2;
        while (i >= 0 && nums[i] >= nums[i + 1]) i--;
        if (i >= 0) {
            // 2. Swap it with the rightmost value that is larger.
            int j = n - 1;
            while (nums[j] <= nums[i]) j--;
            swap(nums[i], nums[j]);
        }
        // 3. The suffix is descending: reverse it to get the smallest arrangement.
        reverse(nums.begin() + i + 1, nums.end());
    }
};
""",
)

C(
    "Number of Islands",
    sig="int numberOfIslands(vector<vector<char>>& grid)",
    ret="0",
    main=r"""
// Line 1: "rows cols". Then the grid, one row per line, cells separated by spaces ('1' = land).
vector<int> dims = ints(line(L, 0));
int m = dims.empty() ? 0 : dims[0];
vector<vector<char>> grid = charGrid(L, 1, 1 + m);
for (auto& row : grid) for (char& cell : row) cell = cell == '1' ? '1' : '0';
cout << Solution().numberOfIslands(grid) << "\n";
""",
    solution=r"""
class Solution {
    // Flood-fill one island, marking its cells as water so they are not counted again.
    void sink(vector<vector<char>>& grid, int r, int c) {
        if (r < 0 || r >= (int)grid.size() || c < 0 || c >= (int)grid[r].size() || grid[r][c] != '1') return;
        grid[r][c] = '0';
        sink(grid, r + 1, c);
        sink(grid, r - 1, c);
        sink(grid, r, c + 1);
        sink(grid, r, c - 1);
    }

public:
    int numberOfIslands(vector<vector<char>>& grid) {
        int islands = 0;
        for (int r = 0; r < (int)grid.size(); r++) {
            for (int c = 0; c < (int)grid[r].size(); c++) {
                if (grid[r][c] == '1') {
                    islands++;
                    sink(grid, r, c);
                }
            }
        }
        return islands;
    }
};
""",
)

C(
    "Pacific Atlantic Water Flow",
    sig="vector<vector<int>> pacificAtlanticWaterFlow(vector<vector<int>>& heights)",
    ret="{}",
    main=r"""
// One row of heights per line. The answer is printed as "row col" pairs in row-major order.
vector<vector<int>> heights = matrix(L, 0, (int)L.size());
vector<vector<int>> res = Solution().pacificAtlanticWaterFlow(heights);
sort(res.begin(), res.end());
vector<int> flat;
for (const auto& cell : res) flat.insert(flat.end(), cell.begin(), cell.end());
cout << join(flat) << "\n";
""",
    solution=r"""
class Solution {
    // Walk "uphill" from an ocean border: every cell reached can drain into that ocean.
    void dfs(const vector<vector<int>>& heights, vector<vector<bool>>& reach, int r, int c) {
        reach[r][c] = true;
        static const int dirs[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (const auto& dir : dirs) {
            int nr = r + dir[0], nc = c + dir[1];
            if (nr < 0 || nr >= (int)heights.size() || nc < 0 || nc >= (int)heights[0].size()) continue;
            if (reach[nr][nc] || heights[nr][nc] < heights[r][c]) continue;
            dfs(heights, reach, nr, nc);
        }
    }

public:
    vector<vector<int>> pacificAtlanticWaterFlow(vector<vector<int>>& heights) {
        vector<vector<int>> result;
        if (heights.empty() || heights[0].empty()) return result;
        int m = heights.size(), n = heights[0].size();
        vector<vector<bool>> pacific(m, vector<bool>(n, false)), atlantic(m, vector<bool>(n, false));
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
                if (pacific[r][c] && atlantic[r][c]) result.push_back({r, c});
            }
        }
        return result;
    }
};
""",
)

C(
    "Partition to K Equal Sum Subsets",
    sig="bool partitionToKEqualSumSubsets(vector<int>& nums, int k)",
    ret="false",
    main=r"""
vector<int> nums = ints(data);
int k = nums.back();
nums.pop_back();
cout << b(Solution().partitionToKEqualSumSubsets(nums, k)) << "\n";
""",
    solution=r"""
class Solution {
    // Try to place nums[index] (largest first) into one of the k buckets.
    bool place(const vector<int>& nums, int index, vector<int>& buckets, int target) {
        if (index == (int)nums.size()) return true;  // every bucket is exactly full
        for (int i = 0; i < (int)buckets.size(); i++) {
            if (buckets[i] + nums[index] > target) continue;
            if (i > 0 && buckets[i] == buckets[i - 1]) continue;  // same state as the previous bucket
            buckets[i] += nums[index];
            if (place(nums, index + 1, buckets, target)) return true;
            buckets[i] -= nums[index];
            if (buckets[i] == 0) break;  // an empty bucket failed: any other empty one fails too
        }
        return false;
    }

public:
    bool partitionToKEqualSumSubsets(vector<int>& nums, int k) {
        int total = accumulate(nums.begin(), nums.end(), 0);
        if (k <= 0 || total % k != 0) return false;
        int target = total / k;
        sort(nums.begin(), nums.end(), greater<int>());
        if (!nums.empty() && nums[0] > target) return false;
        vector<int> buckets(k, 0);
        return place(nums, 0, buckets, target);
    }
};
""",
)

C(
    "Pascal's Triangle",
    sig="vector<vector<int>> generate(int numRows)",
    ret="{}",
    main=r"""
vector<vector<int>> res = Solution().generate(toInt(data));
cout << rows(res) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<vector<int>> generate(int numRows) {
        vector<vector<int>> triangle;
        for (int i = 0; i < numRows; i++) {
            vector<int> row(i + 1, 1);
            // Inner values are the sum of the two values above.
            for (int j = 1; j < i; j++) {
                row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j];
            }
            triangle.push_back(row);
        }
        return triangle;
    }
};
""",
)

C(
    "Permutations",
    sig="vector<vector<int>> permutations(vector<int>& nums)",
    ret="{}",
    main=r"""
vector<int> nums = ints(data);
vector<vector<int>> res = Solution().permutations(nums);
cout << canonicalRows(res, false) << "\n";
""",
    solution=r"""
class Solution {
    // Fix position `start` by swapping each remaining value into it, then permute the rest.
    void permute(vector<int>& nums, int start, vector<vector<int>>& result) {
        if (start == (int)nums.size()) {
            result.push_back(nums);
            return;
        }
        for (int i = start; i < (int)nums.size(); i++) {
            swap(nums[start], nums[i]);
            permute(nums, start + 1, result);
            swap(nums[start], nums[i]);
        }
    }

public:
    vector<vector<int>> permutations(vector<int>& nums) {
        vector<vector<int>> result;
        permute(nums, 0, result);
        return result;
    }
};
""",
)

C(
    "Pow(x, n)",
    sig="double powxN(double x, int n)",
    ret="0.0",
    main=r"""
vector<string> t = toks(data);
double x = stod(t[0]);
int n = (int)stod(t[1]);
cout << d(Solution().powxN(x, n)) << "\n";
""",
    solution=r"""
class Solution {
public:
    double powxN(double x, int n) {
        long long exp = n;  // widen first: -n overflows for INT_MIN
        if (exp < 0) {
            x = 1 / x;
            exp = -exp;
        }
        // Binary exponentiation: square the base and halve the exponent, O(log n).
        double result = 1.0;
        while (exp > 0) {
            if (exp & 1) result *= x;
            x *= x;
            exp >>= 1;
        }
        return result;
    }
};
""",
)

C(
    "Remove Invalid Parentheses",
    sig="vector<string> removeInvalidParentheses(string s)",
    ret="{}",
    main=r"""
// Any order is accepted: the results are printed sorted, one per line.
string s = trim(data);
vector<string> res = Solution().removeInvalidParentheses(s);
set<string> sorted(res.begin(), res.end());
sorted.erase("");
if (sorted.empty()) cout << "['']\n";
else cout << join(vector<string>(sorted.begin(), sorted.end()), "\n") << "\n";
""",
    solution=r"""
class Solution {
    // Remove exactly `open` '(' and `close` ')' characters, keeping every prefix balanced.
    void dfs(const string& s, size_t index, int open, int close, int balance,
             string& current, unordered_set<string>& result) {
        if (index == s.size()) {
            if (open == 0 && close == 0 && balance == 0) result.insert(current);
            return;
        }
        char c = s[index];
        // Option 1: drop this parenthesis (only while removals of its kind remain).
        if (c == '(' && open > 0) dfs(s, index + 1, open - 1, close, balance, current, result);
        if (c == ')' && close > 0) dfs(s, index + 1, open, close - 1, balance, current, result);
        // Option 2: keep the character.
        if (c == ')' && balance == 0) return;  // would close an unopened parenthesis
        current.push_back(c);
        int next = balance + (c == '(' ? 1 : c == ')' ? -1 : 0);
        dfs(s, index + 1, open, close, next, current, result);
        current.pop_back();
    }

public:
    vector<string> removeInvalidParentheses(string s) {
        // Minimum removals: unmatched '(' and unmatched ')'.
        int open = 0, close = 0;
        for (char c : s) {
            if (c == '(') open++;
            else if (c == ')') {
                if (open > 0) open--;
                else close++;
            }
        }
        unordered_set<string> result;
        string current;
        dfs(s, 0, open, close, 0, current, result);
        return vector<string>(result.begin(), result.end());
    }
};
""",
)

C(
    "Remove Nth Node From End of List",
    sig="ListNode* removeNthNodeFromEndOfList(ListNode* head, int n)",
    ret="head",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Line 1: list values. Line 2: n.
vector<int> vals = ints(data);
int n = vals.back();
vals.pop_back();
ListNode* head = toList(vals);
cout << listStr(Solution().removeNthNodeFromEndOfList(head, n)) << "\n";
""",
    solution=r"""
class Solution {
public:
    ListNode* removeNthNodeFromEndOfList(ListNode* head, int n) {
        ListNode dummy(0, head);
        ListNode* fast = &dummy;
        ListNode* slow = &dummy;
        // Move fast n nodes ahead, then advance both: slow stops just before the node to remove.
        for (int i = 0; i < n && fast->next; i++) fast = fast->next;
        while (fast->next) {
            fast = fast->next;
            slow = slow->next;
        }
        if (slow->next) slow->next = slow->next->next;
        return dummy.next;
    }
};
""",
)

C(
    "Reorder List",
    sig="void reorderList(ListNode* head)",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
// Reorder in place; the driver prints the list afterwards.
ListNode* head = toList(ints(data));
Solution().reorderList(head);
cout << listStr(head) << "\n";
""",
    solution=r"""
class Solution {
public:
    void reorderList(ListNode* head) {
        if (!head || !head->next) return;
        // 1. Find the middle.
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast->next && fast->next->next) {
            slow = slow->next;
            fast = fast->next->next;
        }
        // 2. Reverse the second half.
        ListNode* prev = nullptr;
        ListNode* cur = slow->next;
        slow->next = nullptr;
        while (cur) {
            ListNode* next = cur->next;
            cur->next = prev;
            prev = cur;
            cur = next;
        }
        // 3. Interleave the two halves.
        ListNode* first = head;
        ListNode* second = prev;
        while (second) {
            ListNode* firstNext = first->next;
            ListNode* secondNext = second->next;
            first->next = second;
            second->next = firstNext;
            first = firstNext;
            second = secondNext;
        }
    }
};
""",
)

C(
    "Reverse Bits",
    sig="uint32_t reverseBits(uint32_t n)",
    ret="0",
    main=r"""
uint32_t n = (uint32_t)stoll(trim(data));
cout << Solution().reverseBits(n) << "\n";
""",
    solution=r"""
class Solution {
public:
    uint32_t reverseBits(uint32_t n) {
        uint32_t result = 0;
        // Shift the lowest bit of n into result, 32 times.
        for (int i = 0; i < 32; i++) {
            result = (result << 1) | (n & 1);
            n >>= 1;
        }
        return result;
    }
};
""",
)

C(
    "Reverse Linked List",
    sig="ListNode* reverseLinkedList(ListNode* head)",
    ret="head",
    doc=LIST_NODE_DOC,
    needs=("ListNode",),
    main=r"""
ListNode* head = toList(ints(data));
cout << listStr(Solution().reverseLinkedList(head)) << "\n";
""",
    solution=r"""
class Solution {
public:
    ListNode* reverseLinkedList(ListNode* head) {
        ListNode* prev = nullptr;
        while (head) {
            ListNode* next = head->next;
            head->next = prev;  // point the node back at the reversed part
            prev = head;
            head = next;
        }
        return prev;
    }
};
""",
)

C(
    "Reverse String",
    sig="void reverseString(vector<char>& s)",
    main=r"""
// Characters are separated by spaces. Reverse in place; the driver prints the array afterwards.
vector<char> s;
for (const string& t : toks(data)) s.push_back(t[0]);
Solution().reverseString(s);
cout << join(s) << "\n";
""",
    solution=r"""
class Solution {
public:
    void reverseString(vector<char>& s) {
        int left = 0, right = (int)s.size() - 1;
        while (left < right) {
            swap(s[left++], s[right--]);
        }
    }
};
""",
)
