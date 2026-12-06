"""C++ contracts, part A (see cpp_contracts.py)."""
from cpp_contracts import C, TREE_NODE_DOC, GRAPH_NODE_DOC, BAD_VERSION_DOC

C(
    "3Sum",
    sig="vector<vector<int>> threeSum(vector<int>& nums)",
    ret="{}",
    main=r"""
vector<int> nums = ints(data);
vector<vector<int>> res = Solution().threeSum(nums);
cout << canonicalRows(res, true) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        vector<vector<int>> res;
        int n = nums.size();
        for (int i = 0; i + 2 < n; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;  // skip duplicate first elements
            int left = i + 1, right = n - 1;
            while (left < right) {
                int sum = nums[i] + nums[left] + nums[right];
                if (sum == 0) {
                    res.push_back({nums[i], nums[left], nums[right]});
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
};
""",
)

C(
    "Add and Search Word",
    starter=r"""
class WordDictionary {
public:
    WordDictionary() {
        // Initialize your data structure here
    }

    void addWord(string word) {
        // Write your code here
    }

    bool search(string word) {
        // Write your code here ('.' matches any single letter)
        return false;
    }
};
""",
    main=r"""
vector<string> t = toks(data);
WordDictionary dict;
vector<string> out;
for (size_t i = 0; i + 1 < t.size(); i += 2) {
    if (t[i] == "addWord") dict.addWord(t[i + 1]);
    else if (t[i] == "search") out.push_back(b(dict.search(t[i + 1])));
}
cout << (out.empty() ? "None" : join(out)) << "\n";
""",
    solution=r"""
class WordDictionary {
    struct TrieNode {
        unordered_map<char, TrieNode*> children;
        bool isWord = false;
    };

    TrieNode* root = new TrieNode();

    bool dfs(const string& word, size_t index, TrieNode* node) {
        if (index == word.size()) return node->isWord;
        char c = word[index];
        if (c == '.') {
            // Wildcard: try every child.
            for (auto& entry : node->children) {
                if (dfs(word, index + 1, entry.second)) return true;
            }
            return false;
        }
        auto it = node->children.find(c);
        return it != node->children.end() && dfs(word, index + 1, it->second);
    }

public:
    WordDictionary() {
    }

    void addWord(string word) {
        TrieNode* node = root;
        for (char c : word) {
            if (!node->children.count(c)) node->children[c] = new TrieNode();
            node = node->children[c];
        }
        node->isWord = true;
    }

    bool search(string word) {
        return dfs(word, 0, root);
    }
};
""",
)

C(
    "Binary Tree Level Order Traversal",
    sig="vector<vector<int>> binaryTreeLevelOrderTraversal(TreeNode* root)",
    ret="{}",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
TreeNode* root = tree(data);
vector<vector<int>> res = Solution().binaryTreeLevelOrderTraversal(root);
cout << rows(res) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<vector<int>> binaryTreeLevelOrderTraversal(TreeNode* root) {
        vector<vector<int>> result;
        if (!root) return result;
        queue<TreeNode*> q;
        q.push(root);
        while (!q.empty()) {
            int size = q.size();
            vector<int> level;
            for (int i = 0; i < size; i++) {
                TreeNode* node = q.front();
                q.pop();
                level.push_back(node->val);
                if (node->left) q.push(node->left);
                if (node->right) q.push(node->right);
            }
            result.push_back(level);
        }
        return result;
    }
};
""",
)

C(
    "Binary Tree Maximum Path Sum",
    sig="int binaryTreeMaximumPathSum(TreeNode* root)",
    ret="0",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
TreeNode* root = tree(data);
cout << Solution().binaryTreeMaximumPathSum(root) << "\n";
""",
    solution=r"""
class Solution {
    int best = INT_MIN;

    // Best downward path starting at node; updates the best path that bends at node.
    int gain(TreeNode* node) {
        if (!node) return 0;
        int left = max(gain(node->left), 0);
        int right = max(gain(node->right), 0);
        best = max(best, node->val + left + right);
        return node->val + max(left, right);
    }

public:
    int binaryTreeMaximumPathSum(TreeNode* root) {
        best = INT_MIN;
        gain(root);
        return best;
    }
};
""",
)

C(
    "Clone Graph",
    sig="Node* cloneGraph(Node* node)",
    ret="nullptr",
    doc=GRAPH_NODE_DOC,
    needs=("Node",),
    main=r"""
// Input: undirected edges as "u v" pairs (a single value is a one-node graph).
// The driver clones from the first node, checks the copy is deep, and prints it back in the same form.
vector<string> t = toks(data);
if (t.empty()) { cout << "\n"; return; }
unordered_map<int, Node*> nodes;
for (const string& x : t) { int v = toInt(x); if (!nodes.count(v)) nodes[v] = new Node(v); }
auto link = [](Node* a, Node* c) {
    if (find(a->neighbors.begin(), a->neighbors.end(), c) == a->neighbors.end()) a->neighbors.push_back(c);
};
for (size_t i = 0; i + 1 < t.size(); i += 2) {
    Node* a = nodes[toInt(t[i])];
    Node* c = nodes[toInt(t[i + 1])];
    link(a, c);
    link(c, a);
}
Node* start = nodes[toInt(t[0])];
Node* copy = Solution().cloneGraph(start);
if (!copy) { cout << "null\n"; return; }
// Walk the original and the copy together: same values and neighbor order, but no shared objects.
unordered_set<Node*> originals;
for (auto& e : nodes) originals.insert(e.second);
unordered_map<Node*, Node*> match;
queue<Node*> q;
match[start] = copy;
q.push(start);
while (!q.empty()) {
    Node* o = q.front(); q.pop();
    Node* c = match[o];
    if (!c || originals.count(c) || c->val != o->val || c->neighbors.size() != o->neighbors.size()) {
        cout << "not a deep copy\n";
        return;
    }
    for (size_t i = 0; i < o->neighbors.size(); i++) {
        Node* on = o->neighbors[i];
        Node* cn = c->neighbors[i];
        auto known = match.find(on);
        if (known == match.end()) { match[on] = cn; q.push(on); }
        else if (known->second != cn) { cout << "not a deep copy\n"; return; }
    }
}
cout << trim(data) << "\n";
""",
    solution=r"""
class Solution {
    unordered_map<Node*, Node*> copies;  // original -> clone

public:
    Node* cloneGraph(Node* node) {
        if (!node) return nullptr;
        auto it = copies.find(node);
        if (it != copies.end()) return it->second;
        Node* copy = new Node(node->val);
        copies[node] = copy;  // register before recursing so cycles terminate
        for (Node* neighbor : node->neighbors) {
            copy->neighbors.push_back(cloneGraph(neighbor));
        }
        return copy;
    }
};
""",
)

C(
    "Coin Change",
    sig="int coinChange(vector<int>& coins, int amount)",
    ret="-1",
    main=r"""
vector<int> coins = ints(line(L, 0));
int amount = toInt(line(L, 1));
cout << Solution().coinChange(coins, amount) << "\n";
""",
    solution=r"""
class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        // dp[i] = fewest coins that make amount i (amount + 1 means "unreachable").
        vector<int> dp(amount + 1, amount + 1);
        dp[0] = 0;
        for (int i = 1; i <= amount; i++) {
            for (int coin : coins) {
                if (coin > 0 && coin <= i) {
                    dp[i] = min(dp[i], dp[i - coin] + 1);
                }
            }
        }
        return dp[amount] > amount ? -1 : dp[amount];
    }
};
""",
)

C(
    "Combination Sum",
    sig="vector<vector<int>> combinationSum(vector<int>& candidates, int target)",
    ret="{}",
    main=r"""
vector<int> candidates = ints(line(L, 0));
int target = toInt(line(L, 1));
vector<vector<int>> res = Solution().combinationSum(candidates, target);
cout << canonicalRows(res, true) << "\n";
""",
    solution=r"""
class Solution {
    void backtrack(const vector<int>& candidates, int remain, int start,
                   vector<int>& path, vector<vector<int>>& result) {
        if (remain == 0) {
            result.push_back(path);
            return;
        }
        for (int i = start; i < (int)candidates.size(); i++) {
            if (candidates[i] > remain) break;  // sorted: nothing further can fit
            path.push_back(candidates[i]);
            backtrack(candidates, remain - candidates[i], i, path, result);  // i: reuse allowed
            path.pop_back();
        }
    }

public:
    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        vector<vector<int>> result;
        vector<int> path;
        sort(candidates.begin(), candidates.end());
        backtrack(candidates, target, 0, path, result);
        return result;
    }
};
""",
)

C(
    "Course Schedule",
    sig="bool courseSchedule(int numCourses, vector<vector<int>>& prerequisites)",
    ret="false",
    main=r"""
int numCourses = toInt(line(L, 0));
vector<vector<int>> prerequisites = pairs(ints(line(L, 1)));
cout << b(Solution().courseSchedule(numCourses, prerequisites)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool courseSchedule(int numCourses, vector<vector<int>>& prerequisites) {
        // Kahn's algorithm: all courses can be taken iff a full topological order exists.
        vector<vector<int>> graph(numCourses);
        vector<int> inDegree(numCourses, 0);
        for (const auto& pre : prerequisites) {
            graph[pre[1]].push_back(pre[0]);
            inDegree[pre[0]]++;
        }
        queue<int> ready;
        for (int i = 0; i < numCourses; i++) {
            if (inDegree[i] == 0) ready.push(i);
        }
        int taken = 0;
        while (!ready.empty()) {
            int course = ready.front();
            ready.pop();
            taken++;
            for (int next : graph[course]) {
                if (--inDegree[next] == 0) ready.push(next);
            }
        }
        return taken == numCourses;
    }
};
""",
)

C(
    "Edit Distance",
    sig="int editDistance(string word1, string word2)",
    ret="0",
    main=r"""
vector<string> t = toks(data);
string word1 = t.size() > 0 ? t[0] : "";
string word2 = t.size() > 1 ? t[1] : "";
cout << Solution().editDistance(word1, word2) << "\n";
""",
    solution=r"""
class Solution {
public:
    int editDistance(string word1, string word2) {
        int m = word1.size(), n = word2.size();
        // dp[i][j] = edits to turn the first i chars of word1 into the first j chars of word2.
        vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0));
        for (int i = 0; i <= m; i++) dp[i][0] = i;
        for (int j = 0; j <= n; j++) dp[0][j] = j;
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (word1[i - 1] == word2[j - 1]) {
                    dp[i][j] = dp[i - 1][j - 1];
                } else {
                    dp[i][j] = 1 + min({dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1]});
                }
            }
        }
        return dp[m][n];
    }
};
""",
)

C(
    "Evaluate Reverse Polish Notation",
    sig="int evaluateReversePolishNotation(vector<string>& tokens)",
    ret="0",
    main=r"""
vector<string> tokens = toks(data);
cout << Solution().evaluateReversePolishNotation(tokens) << "\n";
""",
    solution=r"""
class Solution {
public:
    int evaluateReversePolishNotation(vector<string>& tokens) {
        stack<long long> st;
        for (const string& token : tokens) {
            if (token == "+" || token == "-" || token == "*" || token == "/") {
                long long b = st.top(); st.pop();
                long long a = st.top(); st.pop();
                if (token == "+") st.push(a + b);
                else if (token == "-") st.push(a - b);
                else if (token == "*") st.push(a * b);
                else st.push(a / b);  // truncates toward zero
            } else {
                st.push(stoll(token));
            }
        }
        return (int)st.top();
    }
};
""",
)

C(
    "Find First and Last Position of Element in Sorted Array",
    sig="vector<int> findFirstAndLastPositionOfElementInSortedArray(vector<int>& nums, int target)",
    ret="{-1, -1}",
    main=r"""
vector<int> nums = ints(line(L, 0));
int target = toInt(line(L, 1));
vector<int> res = Solution().findFirstAndLastPositionOfElementInSortedArray(nums, target);
cout << join(res) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<int> findFirstAndLastPositionOfElementInSortedArray(vector<int>& nums, int target) {
        // Two binary searches: first index >= target and first index > target.
        auto first = lower_bound(nums.begin(), nums.end(), target);
        if (first == nums.end() || *first != target) return {-1, -1};
        auto last = upper_bound(first, nums.end(), target) - 1;
        return {(int)(first - nums.begin()), (int)(last - nums.begin())};
    }
};
""",
)

C(
    "Find Median from Data Stream",
    starter=r"""
class MedianFinder {
public:
    MedianFinder() {
        // Initialize your data structure here
    }

    void addNum(int num) {
        // Write your code here
    }

    double findMedian() {
        // Write your code here
        return 0.0;
    }
};
""",
    main=r"""
vector<string> t = toks(data);
MedianFinder mf;
vector<string> out;
int count = 0;
for (size_t i = 0; i < t.size(); i++) {
    if (t[i] == "addNum" && i + 1 < t.size()) { mf.addNum(toInt(t[++i])); count++; }
    else if (t[i] == "findMedian" && count > 0) out.push_back(d(mf.findMedian()));
}
cout << join(out) << "\n";
""",
    solution=r"""
class MedianFinder {
    priority_queue<int> low;                              // max-heap: smaller half
    priority_queue<int, vector<int>, greater<int>> high;  // min-heap: larger half

public:
    MedianFinder() {
    }

    void addNum(int num) {
        // Route through both heaps so every value in low is <= every value in high.
        low.push(num);
        high.push(low.top());
        low.pop();
        if (high.size() > low.size()) {
            low.push(high.top());
            high.pop();
        }
    }

    double findMedian() {
        if (low.size() > high.size()) return low.top();
        return (low.top() + high.top()) / 2.0;
    }
};
""",
)

C(
    "Find the Duplicate Number",
    sig="int findTheDuplicateNumber(vector<int>& nums)",
    ret="0",
    main=r"""
vector<int> nums = ints(data);
cout << Solution().findTheDuplicateNumber(nums) << "\n";
""",
    solution=r"""
class Solution {
public:
    // Floyd's cycle detection: values are in [1, n] for an array of n + 1 numbers,
    // so following i -> nums[i] always enters a cycle whose entry is the duplicate.
    int findTheDuplicateNumber(vector<int>& nums) {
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
};
""",
)

C(
    "First Bad Version",
    sig="int firstBadVersion(int n)",
    ret="0",
    doc=BAD_VERSION_DOC,
    needs=("VersionControl",),
    main=r"""
int n = toInt(line(L, 0));
VersionControl::firstBad() = toInt(line(L, 1));
cout << Solution().firstBadVersion(n) << "\n";
""",
    solution=r"""
// The isBadVersion API is provided by the judge: bool isBadVersion(int version);
class Solution {
public:
    int firstBadVersion(int n) {
        int lo = 1, hi = n;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;  // avoids overflow of lo + hi
            if (isBadVersion(mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
""",
)

C(
    "Generate Parentheses",
    sig="vector<string> generateParentheses(int n)",
    ret="{}",
    main=r"""
vector<string> res = Solution().generateParentheses(toInt(data));
cout << join(res, "\n") << "\n";
""",
    solution=r"""
class Solution {
    void backtrack(vector<string>& result, string& current, int open, int close, int n) {
        if ((int)current.size() == 2 * n) {
            result.push_back(current);
            return;
        }
        if (open < n) {
            current.push_back('(');
            backtrack(result, current, open + 1, close, n);
            current.pop_back();
        }
        if (close < open) {
            current.push_back(')');
            backtrack(result, current, open, close + 1, n);
            current.pop_back();
        }
    }

public:
    vector<string> generateParentheses(int n) {
        vector<string> result;
        string current;
        backtrack(result, current, 0, 0, n);
        return result;
    }
};
""",
)

C(
    "Group Anagrams",
    sig="vector<vector<string>> groupAnagrams(vector<string>& strs)",
    ret="{}",
    main=r"""
vector<string> strs = toks(data);
vector<vector<string>> res = Solution().groupAnagrams(strs);
vector<string> out;
for (const auto& g : res) out.push_back(join(g, ","));
cout << join(out, "\n") << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        // Anagrams share the same sorted-letters key; groups keep first-appearance order.
        unordered_map<string, int> groupIndex;
        vector<vector<string>> groups;
        for (const string& s : strs) {
            string key = s;
            sort(key.begin(), key.end());
            auto it = groupIndex.find(key);
            if (it == groupIndex.end()) {
                groupIndex[key] = groups.size();
                groups.push_back({s});
            } else {
                groups[it->second].push_back(s);
            }
        }
        return groups;
    }
};
""",
)

C(
    "Implement Queue using Stacks",
    starter=r"""
class MyQueue {
public:
    MyQueue() {
        // Initialize your data structure here
    }

    void push(int x) {
        // Write your code here
    }

    int pop() {
        // Write your code here
        return 0;
    }

    int peek() {
        // Write your code here
        return 0;
    }

    bool empty() {
        // Write your code here
        return true;
    }
};
""",
    main=r"""
vector<string> t = toks(data);
MyQueue q;
vector<string> out;
int size = 0;
for (size_t i = 0; i < t.size(); i++) {
    if (t[i] == "push") {
        if (i + 1 < t.size()) { q.push(toInt(t[++i])); size++; }
    } else if (t[i] == "peek") {
        out.push_back(size > 0 ? to_string(q.peek()) : "None");
    } else if (t[i] == "pop") {
        if (size > 0) { out.push_back(to_string(q.pop())); size--; } else out.push_back("None");
    }
}
cout << (out.empty() ? "None" : join(out)) << "\n";
""",
    solution=r"""
class MyQueue {
    stack<int> in;   // receives pushes
    stack<int> out;  // serves pops/peeks in FIFO order

public:
    MyQueue() {
    }

    void push(int x) {
        in.push(x);
    }

    int pop() {
        int front = peek();
        out.pop();
        return front;
    }

    int peek() {
        // Refill only when empty: each element moves at most once, so operations are amortized O(1).
        if (out.empty()) {
            while (!in.empty()) {
                out.push(in.top());
                in.pop();
            }
        }
        return out.top();
    }

    bool empty() {
        return in.empty() && out.empty();
    }
};
""",
)

C(
    "Implement Stack using Queues",
    starter=r"""
class MyStack {
public:
    MyStack() {
        // Initialize your data structure here
    }

    void push(int x) {
        // Write your code here
    }

    int pop() {
        // Write your code here
        return 0;
    }

    int top() {
        // Write your code here
        return 0;
    }

    bool empty() {
        // Write your code here
        return true;
    }
};
""",
    main=r"""
vector<string> t = toks(data);
MyStack st;
vector<string> out;
int size = 0;
for (size_t i = 0; i < t.size(); i++) {
    if (t[i] == "push") {
        if (i + 1 < t.size()) { st.push(toInt(t[++i])); size++; }
    } else if (t[i] == "pop" && size > 0) {
        out.push_back(to_string(st.pop()));
        size--;
    } else if (t[i] == "top" && size > 0) {
        out.push_back(to_string(st.top()));
    }
}
cout << join(out) << "\n";
""",
    solution=r"""
class MyStack {
    queue<int> q;

public:
    MyStack() {
    }

    // Rotate after every push so the newest element is always at the front.
    void push(int x) {
        q.push(x);
        for (size_t i = 0; i + 1 < q.size(); i++) {
            q.push(q.front());
            q.pop();
        }
    }

    int pop() {
        int top = q.front();
        q.pop();
        return top;
    }

    int top() {
        return q.front();
    }

    bool empty() {
        return q.empty();
    }
};
""",
)

C(
    "Implement Trie",
    starter=r"""
class Trie {
public:
    Trie() {
        // Initialize your data structure here
    }

    void insert(string word) {
        // Write your code here
    }

    bool search(string word) {
        // Write your code here
        return false;
    }

    bool startsWith(string prefix) {
        // Write your code here
        return false;
    }
};
""",
    main=r"""
vector<string> t = toks(data);
Trie trie;
vector<string> out;
for (size_t i = 0; i + 1 < t.size(); i += 2) {
    if (t[i] == "insert") trie.insert(t[i + 1]);
    else if (t[i] == "search") out.push_back(b(trie.search(t[i + 1])));
    else if (t[i] == "startsWith") out.push_back(b(trie.startsWith(t[i + 1])));
    else i--;
}
cout << (out.empty() ? "None" : join(out)) << "\n";
""",
    solution=r"""
class Trie {
    struct TrieNode {
        unordered_map<char, TrieNode*> children;
        bool isWord = false;
    };

    TrieNode* root = new TrieNode();

    // Node reached by following s from the root, or nullptr when the path does not exist.
    TrieNode* find(const string& s) {
        TrieNode* node = root;
        for (char c : s) {
            auto it = node->children.find(c);
            if (it == node->children.end()) return nullptr;
            node = it->second;
        }
        return node;
    }

public:
    Trie() {
    }

    void insert(string word) {
        TrieNode* node = root;
        for (char c : word) {
            if (!node->children.count(c)) node->children[c] = new TrieNode();
            node = node->children[c];
        }
        node->isWord = true;
    }

    bool search(string word) {
        TrieNode* node = find(word);
        return node && node->isWord;
    }

    bool startsWith(string prefix) {
        return find(prefix) != nullptr;
    }
};
""",
)

C(
    "Insert Interval",
    sig="vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval)",
    ret="{}",
    main=r"""
vector<vector<int>> intervals = pairs(ints(line(L, 0)));
vector<int> nv = ints(line(L, 1));
vector<int> newInterval = nv.size() >= 2 ? vector<int>{nv[0], nv[1]} : vector<int>{0, 0};
vector<vector<int>> res = Solution().insert(intervals, newInterval);
cout << rows(res) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval) {
        vector<vector<int>> result;
        int i = 0, n = intervals.size();
        int start = newInterval[0], end = newInterval[1];
        // Intervals that end before the new one starts.
        while (i < n && intervals[i][1] < start) {
            result.push_back(intervals[i++]);
        }
        // Merge everything that overlaps the new interval.
        while (i < n && intervals[i][0] <= end) {
            start = min(start, intervals[i][0]);
            end = max(end, intervals[i][1]);
            i++;
        }
        result.push_back({start, end});
        // Intervals that start after the new one ends.
        while (i < n) {
            result.push_back(intervals[i++]);
        }
        return result;
    }
};
""",
)

C(
    "Invert Binary Tree",
    sig="TreeNode* invertBinaryTree(TreeNode* root)",
    ret="root",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
TreeNode* root = tree(data);
TreeNode* res = Solution().invertBinaryTree(root);
// Printed as the values in level order (missing children are skipped).
vector<int> out;
queue<TreeNode*> q;
if (res) q.push(res);
while (!q.empty() && out.size() < 200000) {
    TreeNode* n = q.front(); q.pop();
    out.push_back(n->val);
    if (n->left) q.push(n->left);
    if (n->right) q.push(n->right);
}
cout << join(out) << "\n";
""",
    solution=r"""
class Solution {
public:
    TreeNode* invertBinaryTree(TreeNode* root) {
        if (!root) return nullptr;
        TreeNode* left = invertBinaryTree(root->left);
        root->left = invertBinaryTree(root->right);
        root->right = left;
        return root;
    }
};
""",
)

C(
    "K Closest Points to Origin",
    sig="vector<vector<int>> kClosestPointsToOrigin(vector<vector<int>>& points, int k)",
    ret="{}",
    main=r"""
vector<vector<int>> points;
int k = 0;
if (L.size() >= 2) { points = pairs(ints(line(L, 0))); k = toInt(line(L, 1)); }
else {
    vector<int> all = ints(data);
    if (!all.empty()) { k = all.back(); all.pop_back(); }
    points = pairs(all);
}
vector<vector<int>> res = Solution().kClosestPointsToOrigin(points, min(k, (int)points.size()));
// Any order is accepted: printed closest first (ties by x, then y).
sort(res.begin(), res.end(), [](const vector<int>& p, const vector<int>& q) {
    long long dp = (long long)p[0] * p[0] + (long long)p[1] * p[1];
    long long dq = (long long)q[0] * q[0] + (long long)q[1] * q[1];
    if (dp != dq) return dp < dq;
    return p[0] != q[0] ? p[0] < q[0] : p[1] < q[1];
});
cout << rows(res) << "\n";
""",
    solution=r"""
class Solution {
    static long long dist(const vector<int>& p) {
        return (long long)p[0] * p[0] + (long long)p[1] * p[1];
    }

public:
    vector<vector<int>> kClosestPointsToOrigin(vector<vector<int>>& points, int k) {
        // Max-heap of size k keeps the k closest points seen so far: O(n log k).
        auto farther = [](const vector<int>& a, const vector<int>& b) { return dist(a) < dist(b); };
        priority_queue<vector<int>, vector<vector<int>>, decltype(farther)> heap(farther);
        for (const auto& p : points) {
            heap.push(p);
            if ((int)heap.size() > k) heap.pop();
        }
        vector<vector<int>> result;
        while (!heap.empty()) {
            result.push_back(heap.top());
            heap.pop();
        }
        reverse(result.begin(), result.end());  // closest first
        return result;
    }
};
""",
)
