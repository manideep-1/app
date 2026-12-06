"""C++ contracts, part C (see cpp_contracts.py)."""
from cpp_contracts import C, TREE_NODE_DOC

C(
    "Rotate Image",
    sig="void rotateImage(vector<vector<int>>& matrix)",
    main=r"""
// Line 1: n. Then n rows. Rotate in place; the driver prints the matrix afterwards.
int n = toInt(line(L, 0));
vector<vector<int>> grid = matrix(L, 1, 1 + n);
Solution().rotateImage(grid);
cout << rows(grid) << "\n";
""",
    solution=r"""
class Solution {
public:
    void rotateImage(vector<vector<int>>& matrix) {
        int n = matrix.size();
        // Transpose, then reverse every row: together a 90-degree clockwise rotation.
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                swap(matrix[i][j], matrix[j][i]);
            }
        }
        for (auto& row : matrix) {
            reverse(row.begin(), row.end());
        }
    }
};
""",
)

C(
    "Same Tree",
    sig="bool sameTree(TreeNode* p, TreeNode* q)",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
TreeNode* p = tree(line(L, 0));
TreeNode* q = tree(line(L, 1));
cout << b(Solution().sameTree(p, q)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool sameTree(TreeNode* p, TreeNode* q) {
        if (!p && !q) return true;
        if (!p || !q || p->val != q->val) return false;
        return sameTree(p->left, q->left) && sameTree(p->right, q->right);
    }
};
""",
)

C(
    "Search a 2D Matrix",
    sig="bool searchA2dMatrix(vector<vector<int>>& matrix, int target)",
    ret="false",
    main=r"""
// One matrix row per line; the last line is the target.
vector<vector<int>> grid = matrix(L, 0, (int)L.size() - 1);
int target = toInt(line(L, (int)L.size() - 1));
cout << b(Solution().searchA2dMatrix(grid, target)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool searchA2dMatrix(vector<vector<int>>& matrix, int target) {
        if (matrix.empty() || matrix[0].empty()) return false;
        int m = matrix.size(), n = matrix[0].size();
        // Rows are sorted and chained, so binary search the matrix as one sorted array.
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
};
""",
)

C(
    "Search a 2D Matrix II",
    sig="bool searchA2dMatrixIi(vector<vector<int>>& matrix, int target)",
    ret="false",
    main=r"""
// One matrix row per line; the last line is the target.
vector<vector<int>> grid = matrix(L, 0, (int)L.size() - 1);
int target = toInt(line(L, (int)L.size() - 1));
cout << b(Solution().searchA2dMatrixIi(grid, target)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool searchA2dMatrixIi(vector<vector<int>>& matrix, int target) {
        if (matrix.empty() || matrix[0].empty()) return false;
        // Start at the top-right corner: moving left decreases the value, moving down increases it.
        int row = 0, col = (int)matrix[0].size() - 1;
        while (row < (int)matrix.size() && col >= 0) {
            if (matrix[row][col] == target) return true;
            if (matrix[row][col] > target) col--;
            else row++;
        }
        return false;
    }
};
""",
)

C(
    "Serialize and Deserialize Binary Tree",
    starter=TREE_NODE_DOC + r"""class Codec {
public:
    // Encodes a tree to a single string.
    string serialize(TreeNode* root) {
        // Write your code here
        return "";
    }

    // Decodes your encoded data to a tree.
    TreeNode* deserialize(string data) {
        // Write your code here
        return nullptr;
    }
};
""",
    needs=("TreeNode",),
    main=r"""
// The driver runs deserialize(serialize(tree)) and prints the resulting tree in level order.
TreeNode* root = tree(data);
Codec encoder, decoder;
string encoded = encoder.serialize(root);
TreeNode* copy = decoder.deserialize(encoded);
string out = treeStr(copy);
cout << (out.empty() ? "[]" : out) << "\n";
""",
    solution=TREE_NODE_DOC + r"""class Codec {
    // Preorder with "#" for null children, values separated by commas.
    void write(TreeNode* node, string& out) {
        if (!node) {
            out += "#,";
            return;
        }
        out += to_string(node->val) + ",";
        write(node->left, out);
        write(node->right, out);
    }

    TreeNode* read(const string& data, size_t& pos) {
        size_t comma = data.find(',', pos);
        string token = data.substr(pos, comma - pos);
        pos = comma + 1;
        if (token == "#") return nullptr;
        TreeNode* node = new TreeNode(stoi(token));
        node->left = read(data, pos);
        node->right = read(data, pos);
        return node;
    }

public:
    // Encodes a tree to a single string.
    string serialize(TreeNode* root) {
        string out;
        write(root, out);
        return out;
    }

    // Decodes your encoded data to a tree.
    TreeNode* deserialize(string data) {
        size_t pos = 0;
        return read(data, pos);
    }
};
""",
)

C(
    "Sliding Window Maximum",
    sig="vector<int> slidingWindowMaximum(vector<int>& nums, int k)",
    ret="{}",
    main=r"""
vector<int> nums = ints(line(L, 0));
int k = toInt(line(L, 1));
vector<int> res = Solution().slidingWindowMaximum(nums, k);
cout << join(res) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<int> slidingWindowMaximum(vector<int>& nums, int k) {
        vector<int> result;
        if (nums.empty() || k <= 0) return result;
        deque<int> window;  // indexes whose values are decreasing; the front is the window maximum
        for (int i = 0; i < (int)nums.size(); i++) {
            if (!window.empty() && window.front() <= i - k) window.pop_front();   // slid out
            while (!window.empty() && nums[window.back()] <= nums[i]) window.pop_back();  // dominated
            window.push_back(i);
            if (i >= k - 1) result.push_back(nums[window.front()]);
        }
        return result;
    }
};
""",
)

C(
    "Subarray Sum Equals K",
    sig="int subarraySumEqualsK(vector<int>& nums, int k)",
    ret="0",
    main=r"""
vector<int> nums = ints(line(L, 0));
int k = toInt(line(L, 1));
cout << Solution().subarraySumEqualsK(nums, k) << "\n";
""",
    solution=r"""
class Solution {
public:
    int subarraySumEqualsK(vector<int>& nums, int k) {
        // A subarray (i, j] sums to k exactly when prefix[j] - prefix[i] == k.
        unordered_map<long long, int> seen;  // prefix sum -> how many times it occurred
        seen[0] = 1;
        long long prefix = 0;
        int count = 0;
        for (int num : nums) {
            prefix += num;
            auto it = seen.find(prefix - k);
            if (it != seen.end()) count += it->second;
            seen[prefix]++;
        }
        return count;
    }
};
""",
)

C(
    "Subsets",
    sig="vector<vector<int>> subsets(vector<int>& nums)",
    ret="{}",
    main=r"""
// Any order is accepted. Each subset is printed in the order its values appear in the input.
vector<int> nums = ints(data);
unordered_map<int, int> position;
for (int i = 0; i < (int)nums.size(); i++) position.emplace(nums[i], i);
auto pos = [&](int v) { auto it = position.find(v); return it == position.end() ? 0 : it->second; };
vector<vector<int>> res = Solution().subsets(nums);
// Canonical order: by the bitmask of chosen positions (empty set first).
vector<pair<unsigned long long, vector<int>>> keyed;
for (auto& s : res) {
    stable_sort(s.begin(), s.end(), [&](int x, int y) { return pos(x) < pos(y); });
    unsigned long long mask = 0;
    for (int v : s) mask |= 1ULL << pos(v);
    keyed.push_back({mask, s});
}
stable_sort(keyed.begin(), keyed.end(),
            [](const pair<unsigned long long, vector<int>>& x, const pair<unsigned long long, vector<int>>& y) { return x.first < y.first; });
vector<vector<int>> out;
for (const auto& entry : keyed) out.push_back(entry.second);
cout << rows(out) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<vector<int>> subsets(vector<int>& nums) {
        // Start with the empty set; each number doubles the list by joining every existing subset.
        vector<vector<int>> result = {{}};
        for (int num : nums) {
            int size = result.size();
            for (int i = 0; i < size; i++) {
                vector<int> withNum = result[i];
                withNum.push_back(num);
                result.push_back(withNum);
            }
        }
        return result;
    }
};
""",
)

C(
    "Symmetric Tree",
    sig="bool symmetricTree(TreeNode* root)",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
TreeNode* root = tree(data);
cout << b(Solution().symmetricTree(root)) << "\n";
""",
    solution=r"""
class Solution {
    // Two subtrees mirror each other when their roots match and their children mirror crosswise.
    bool isMirror(TreeNode* a, TreeNode* b) {
        if (!a && !b) return true;
        if (!a || !b || a->val != b->val) return false;
        return isMirror(a->left, b->right) && isMirror(a->right, b->left);
    }

public:
    bool symmetricTree(TreeNode* root) {
        return !root || isMirror(root->left, root->right);
    }
};
""",
)

C(
    "Target Sum",
    sig="int targetSum(vector<int>& nums, int target)",
    ret="0",
    main=r"""
vector<int> nums = ints(data);
int target = nums.back();
nums.pop_back();
cout << Solution().targetSum(nums, target) << "\n";
""",
    solution=r"""
class Solution {
public:
    int targetSum(vector<int>& nums, int target) {
        // Choosing signs is choosing a subset P to add: sum(P) = (total + target) / 2.
        // Every number gets both signs anyway, so only its magnitude matters.
        int total = 0;
        for (int num : nums) total += abs(num);
        if (abs(target) > total || (total + target) % 2 != 0) return 0;
        int goal = (total + target) / 2;
        // dp[s] = number of subsets with sum s (0/1 knapsack, iterate sums downward).
        vector<int> dp(goal + 1, 0);
        dp[0] = 1;
        for (int num : nums) {
            int value = abs(num);
            for (int s = goal; s >= value; s--) {
                dp[s] += dp[s - value];
            }
        }
        return dp[goal];
    }
};
""",
)

C(
    "Valid Parentheses",
    sig="bool isValid(string s)",
    ret="false",
    main=r"""
string s = data;
cout << b(Solution().isValid(s)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool isValid(string s) {
        stack<char> open;
        for (char c : s) {
            if (c == '(' || c == '[' || c == '{') {
                open.push(c);
            } else {
                if (open.empty()) return false;
                char top = open.top();
                open.pop();
                if ((c == ')' && top != '(') || (c == ']' && top != '[') || (c == '}' && top != '{')) {
                    return false;
                }
            }
        }
        return open.empty();
    }
};
""",
)

C(
    "Validate Binary Search Tree",
    sig="bool validateBinarySearchTree(TreeNode* root)",
    ret="false",
    doc=TREE_NODE_DOC,
    needs=("TreeNode",),
    main=r"""
TreeNode* root = tree(data);
cout << b(Solution().validateBinarySearchTree(root)) << "\n";
""",
    solution=r"""
class Solution {
    // Every node must lie strictly inside the (low, high) range inherited from its ancestors.
    bool inRange(TreeNode* node, long long low, long long high) {
        if (!node) return true;
        if (node->val <= low || node->val >= high) return false;
        return inRange(node->left, low, node->val) && inRange(node->right, node->val, high);
    }

public:
    bool validateBinarySearchTree(TreeNode* root) {
        return inRange(root, LLONG_MIN, LLONG_MAX);
    }
};
""",
)

C(
    "Word Break",
    sig="bool wordBreak(string s, vector<string>& wordDict)",
    ret="false",
    main=r"""
// Line 1: s. Line 2: dictionary words separated by spaces.
string s = line(L, 0);
vector<string> wordDict = toks(line(L, 1));
cout << b(Solution().wordBreak(s, wordDict)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool wordBreak(string s, vector<string>& wordDict) {
        unordered_set<string> words(wordDict.begin(), wordDict.end());
        size_t maxLen = 0;
        for (const string& w : wordDict) maxLen = max(maxLen, w.size());
        int n = s.size();
        // dp[i] = the first i characters can be segmented into dictionary words.
        vector<bool> dp(n + 1, false);
        dp[0] = true;
        for (int i = 1; i <= n; i++) {
            for (int j = i - 1; j >= 0 && (size_t)(i - j) <= maxLen; j--) {
                if (dp[j] && words.count(s.substr(j, i - j))) {
                    dp[i] = true;
                    break;
                }
            }
        }
        return dp[n];
    }
};
""",
)

C(
    "Word Break II",
    sig="vector<string> wordBreakIi(string s, vector<string>& wordDict)",
    ret="{}",
    main=r"""
// Line 1: s. Line 2: dictionary words. Any order is accepted: sentences are printed sorted, one per line.
string s = trim(line(L, 0));
vector<string> wordDict = toks(line(L, 1));
vector<string> res = Solution().wordBreakIi(s, wordDict);
set<string> sorted(res.begin(), res.end());
cout << join(vector<string>(sorted.begin(), sorted.end()), "\n") << "\n";
""",
    solution=r"""
class Solution {
    unordered_set<string> words;
    unordered_map<int, vector<string>> memo;  // start index -> every sentence for s[start:]

    const vector<string>& sentences(const string& s, int start) {
        auto it = memo.find(start);
        if (it != memo.end()) return it->second;
        vector<string> result;
        if (start == (int)s.size()) {
            result.push_back("");
        } else {
            for (int end = start + 1; end <= (int)s.size(); end++) {
                string word = s.substr(start, end - start);
                if (!words.count(word)) continue;
                for (const string& rest : sentences(s, end)) {
                    result.push_back(rest.empty() ? word : word + " " + rest);
                }
            }
        }
        return memo[start] = result;
    }

public:
    vector<string> wordBreakIi(string s, vector<string>& wordDict) {
        words = unordered_set<string>(wordDict.begin(), wordDict.end());
        memo.clear();
        return sentences(s, 0);
    }
};
""",
)

C(
    "Word Search II",
    sig="vector<string> wordSearchIi(vector<vector<char>>& board, vector<string>& words)",
    ret="{}",
    main=r"""
// One board row per line (letters separated by spaces); the last line is the word list.
// Any order is accepted: found words are printed in word-list order.
vector<vector<char>> board = charGrid(L, 0, (int)L.size() - 1);
vector<string> words = toks(line(L, (int)L.size() - 1));
vector<string> wanted = words;
vector<string> res = Solution().wordSearchIi(board, words);
unordered_set<string> found(res.begin(), res.end());
vector<string> out;
for (const string& w : wanted) if (found.erase(w)) out.push_back(w);
cout << join(out) << "\n";
""",
    solution=r"""
class Solution {
    struct TrieNode {
        TrieNode* children[26] = {};
        const string* word = nullptr;  // set on the node that ends a word
    };

    void dfs(vector<vector<char>>& board, int r, int c, TrieNode* node, vector<string>& found) {
        if (r < 0 || r >= (int)board.size() || c < 0 || c >= (int)board[r].size()) return;
        char letter = board[r][c];
        if (letter < 'a' || letter > 'z') return;  // visited ('#') or not a lowercase letter
        TrieNode* next = node->children[letter - 'a'];
        if (!next) return;                          // no word continues with this letter
        if (next->word) {
            found.push_back(*next->word);
            next->word = nullptr;                   // report every word once
        }
        board[r][c] = '#';
        dfs(board, r + 1, c, next, found);
        dfs(board, r - 1, c, next, found);
        dfs(board, r, c + 1, next, found);
        dfs(board, r, c - 1, next, found);
        board[r][c] = letter;
    }

public:
    vector<string> wordSearchIi(vector<vector<char>>& board, vector<string>& words) {
        // Put all words in one trie so a single DFS per cell searches for every word at once.
        TrieNode* root = new TrieNode();
        for (const string& word : words) {
            TrieNode* node = root;
            bool valid = true;
            for (char ch : word) {
                if (ch < 'a' || ch > 'z') { valid = false; break; }
                if (!node->children[ch - 'a']) node->children[ch - 'a'] = new TrieNode();
                node = node->children[ch - 'a'];
            }
            if (valid && node != root) node->word = &word;
        }
        vector<string> found;
        for (int r = 0; r < (int)board.size(); r++) {
            for (int c = 0; c < (int)board[r].size(); c++) {
                dfs(board, r, c, root, found);
            }
        }
        return found;
    }
};
""",
)

C(
    "Top K Frequent Elements",
    sig="vector<int> topKFrequentElements(vector<int>& nums, int k)",
    ret="{}",
    main=r"""
// Line 1: nums. Line 2: k. Any order is accepted: printed most frequent first (ties by first appearance).
vector<int> nums = ints(line(L, 0));
int k = toInt(line(L, 1));
unordered_map<int, int> freq, first;
for (int i = 0; i < (int)nums.size(); i++) { freq[nums[i]]++; first.emplace(nums[i], i); }
vector<int> res = Solution().topKFrequentElements(nums, k);
auto get = [](const unordered_map<int, int>& m, int key, int fallback) {
    auto it = m.find(key);
    return it == m.end() ? fallback : it->second;
};
stable_sort(res.begin(), res.end(), [&](int x, int y) {
    int fx = get(freq, x, 0), fy = get(freq, y, 0);
    if (fx != fy) return fx > fy;
    return get(first, x, INT_MAX) < get(first, y, INT_MAX);
});
cout << join(res) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<int> topKFrequentElements(vector<int>& nums, int k) {
        unordered_map<int, int> freq;
        vector<int> distinct;  // values in first-appearance order, so ties resolve deterministically
        for (int num : nums) {
            if (freq[num]++ == 0) distinct.push_back(num);
        }
        // Bucket sort by frequency: buckets[f] holds the values that occur exactly f times. O(n).
        vector<vector<int>> buckets(nums.size() + 1);
        for (int value : distinct) buckets[freq[value]].push_back(value);
        vector<int> result;
        for (int f = (int)nums.size(); f >= 1 && (int)result.size() < k; f--) {
            for (int value : buckets[f]) {
                if ((int)result.size() == k) break;
                result.push_back(value);
            }
        }
        return result;
    }
};
""",
)

C(
    "Decode Ways",
    sig="int decodeWays(string s)",
    ret="0",
    main=r"""
string s = trim(line(L, 0));
cout << Solution().decodeWays(s) << "\n";
""",
    solution=r"""
class Solution {
public:
    int decodeWays(string s) {
        if (s.empty() || s[0] == '0') return 0;
        // prev2 / prev1: number of decodings of the prefixes ending two / one characters back.
        int prev2 = 1, prev1 = 1;
        for (size_t i = 1; i < s.size(); i++) {
            int cur = 0;
            if (s[i] != '0') cur += prev1;                 // s[i] decoded on its own
            int two = (s[i - 1] - '0') * 10 + (s[i] - '0');
            if (two >= 10 && two <= 26) cur += prev2;      // s[i-1..i] decoded as one letter
            prev2 = prev1;
            prev1 = cur;
        }
        return prev1;
    }
};
""",
)

C(
    "Letter Combinations of a Phone Number",
    sig="vector<string> letterCombinationsOfAPhoneNumber(string digits)",
    ret="{}",
    main=r"""
string digits = trim(line(L, 0));
vector<string> res = Solution().letterCombinationsOfAPhoneNumber(digits);
cout << join(res, "\n") << "\n";
""",
    solution=r"""
class Solution {
    const vector<string> keys = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};

    void backtrack(const string& digits, size_t index, string& current, vector<string>& result) {
        if (index == digits.size()) {
            result.push_back(current);
            return;
        }
        char digit = digits[index];
        if (digit < '2' || digit > '9') return;  // 0 and 1 map to no letters
        for (char letter : keys[digit - '0']) {
            current.push_back(letter);
            backtrack(digits, index + 1, current, result);
            current.pop_back();
        }
    }

public:
    vector<string> letterCombinationsOfAPhoneNumber(string digits) {
        vector<string> result;
        if (digits.empty()) return result;
        string current;
        backtrack(digits, 0, current, result);
        return result;
    }
};
""",
)

C(
    "Longest Palindromic Substring",
    sig="string longestPalindrome(string s)",
    ret='""',
    main=r"""
string s = trim(line(L, 0));
cout << Solution().longestPalindrome(s) << "\n";
""",
    solution=r"""
class Solution {
public:
    string longestPalindrome(string s) {
        if (s.empty()) return "";
        int n = s.size();
        int bestStart = 0, bestLen = 1;
        for (int center = 0; center < n; center++) {
            // Expand around odd-length (center, center) and even-length (center, center + 1) centers.
            for (int even = 0; even <= 1; even++) {
                int left = center, right = center + even;
                while (left >= 0 && right < n && s[left] == s[right]) {
                    left--;
                    right++;
                }
                int len = right - left - 1;
                int start = left + 1;
                // On ties prefer the leftmost palindrome.
                if (len > bestLen || (len == bestLen && start < bestStart)) {
                    bestLen = len;
                    bestStart = start;
                }
            }
        }
        return s.substr(bestStart, bestLen);
    }
};
""",
)

C(
    "Longest Substring Without Repeating Characters",
    sig="int lengthOfLongestSubstring(string s)",
    ret="0",
    main=r"""
string s = trim(line(L, 0));
cout << Solution().lengthOfLongestSubstring(s) << "\n";
""",
    solution=r"""
class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        vector<int> lastSeen(256, -1);  // last index of every character
        int best = 0, left = 0;
        for (int right = 0; right < (int)s.size(); right++) {
            unsigned char c = s[right];
            // If c already occurs in the window, move the window start just past that occurrence.
            if (lastSeen[c] >= left) left = lastSeen[c] + 1;
            lastSeen[c] = right;
            best = max(best, right - left + 1);
        }
        return best;
    }
};
""",
)

C(
    "Merge Two Sorted Lists",
    sig="vector<int> mergeTwoLists(vector<int>& l1, vector<int>& l2)",
    ret="{}",
    main=r"""
// Line 1: first sorted list. Line 2: second sorted list.
vector<int> l1 = ints(line(L, 0));
vector<int> l2 = ints(line(L, 1));
vector<int> res = Solution().mergeTwoLists(l1, l2);
cout << join(res) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<int> mergeTwoLists(vector<int>& l1, vector<int>& l2) {
        vector<int> merged;
        merged.reserve(l1.size() + l2.size());
        size_t i = 0, j = 0;
        // Repeatedly take the smaller head; "<=" keeps equal values in their original order.
        while (i < l1.size() && j < l2.size()) {
            merged.push_back(l1[i] <= l2[j] ? l1[i++] : l2[j++]);
        }
        while (i < l1.size()) merged.push_back(l1[i++]);
        while (j < l2.size()) merged.push_back(l2[j++]);
        return merged;
    }
};
""",
)

C(
    "Move Zeroes",
    sig="void moveZeroes(vector<int>& nums)",
    main=r"""
// Modify nums in place; the driver prints the array afterwards.
vector<int> nums = ints(line(L, 0));
Solution().moveZeroes(nums);
cout << join(nums) << "\n";
""",
    solution=r"""
class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        // `write` is where the next non-zero value belongs; swapping keeps relative order.
        size_t write = 0;
        for (size_t read = 0; read < nums.size(); read++) {
            if (nums[read] != 0) {
                swap(nums[write++], nums[read]);
            }
        }
    }
};
""",
)

C(
    "Palindromic Substrings",
    sig="int palindromicSubstrings(string s)",
    ret="0",
    main=r"""
string s = trim(line(L, 0));
cout << Solution().palindromicSubstrings(s) << "\n";
""",
    solution=r"""
class Solution {
public:
    int palindromicSubstrings(string s) {
        int n = s.size(), count = 0;
        // Every palindrome has a center: n single characters and n - 1 gaps between characters.
        for (int center = 0; center < 2 * n - 1; center++) {
            int left = center / 2, right = left + center % 2;
            while (left >= 0 && right < n && s[left] == s[right]) {
                count++;
                left--;
                right++;
            }
        }
        return count;
    }
};
""",
)

C(
    "Reverse Words in a String",
    sig="string reverseWords(string s)",
    ret='""',
    main=r"""
string s = trim(line(L, 0));
cout << Solution().reverseWords(s) << "\n";
""",
    solution=r"""
class Solution {
public:
    string reverseWords(string s) {
        // Split on whitespace (extra spaces are skipped), then join the words in reverse order.
        istringstream in(s);
        vector<string> words;
        string word;
        while (in >> word) words.push_back(word);
        string result;
        for (int i = (int)words.size() - 1; i >= 0; i--) {
            if (!result.empty()) result += ' ';
            result += words[i];
        }
        return result;
    }
};
""",
)

C(
    "Rotate Array",
    sig="void rotate(vector<int>& nums, int k)",
    main=r"""
// Line 1: nums. Line 2: k. Rotate in place; the driver prints the array afterwards.
vector<int> nums = ints(line(L, 0));
int k = trim(line(L, 1)).empty() ? 0 : toInt(line(L, 1));
Solution().rotate(nums, k);
cout << join(nums) << "\n";
""",
    solution=r"""
class Solution {
public:
    void rotate(vector<int>& nums, int k) {
        int n = nums.size();
        if (n == 0) return;
        k %= n;
        // Reverse everything, then reverse the two parts: O(n) time, O(1) extra space.
        reverse(nums.begin(), nums.end());
        reverse(nums.begin(), nums.begin() + k);
        reverse(nums.begin() + k, nums.end());
    }
};
""",
)

C(
    "Set Matrix Zeroes",
    sig="void setMatrixZeroes(vector<vector<int>>& matrix)",
    main=r"""
// Line 1: "rows cols". Then the matrix. Modify in place; the driver prints the matrix afterwards.
vector<int> dims = ints(line(L, 0));
int m = dims.empty() ? 0 : dims[0];
vector<vector<int>> grid = matrix(L, 1, 1 + m);
Solution().setMatrixZeroes(grid);
cout << rows(grid) << "\n";
""",
    solution=r"""
class Solution {
public:
    void setMatrixZeroes(vector<vector<int>>& matrix) {
        if (matrix.empty() || matrix[0].empty()) return;
        int m = matrix.size(), n = matrix[0].size();
        // Use the first row and column as markers; remember separately whether they hold a zero.
        bool firstRowZero = false, firstColZero = false;
        for (int c = 0; c < n; c++) if (matrix[0][c] == 0) firstRowZero = true;
        for (int r = 0; r < m; r++) if (matrix[r][0] == 0) firstColZero = true;
        for (int r = 1; r < m; r++) {
            for (int c = 1; c < n; c++) {
                if (matrix[r][c] == 0) {
                    matrix[r][0] = 0;
                    matrix[0][c] = 0;
                }
            }
        }
        for (int r = 1; r < m; r++) {
            for (int c = 1; c < n; c++) {
                if (matrix[r][0] == 0 || matrix[0][c] == 0) matrix[r][c] = 0;
            }
        }
        if (firstRowZero) for (int c = 0; c < n; c++) matrix[0][c] = 0;
        if (firstColZero) for (int r = 0; r < m; r++) matrix[r][0] = 0;
    }
};
""",
)

C(
    "Sort Colors",
    sig="void sortColors(vector<int>& nums)",
    main=r"""
// Sort in place; the driver prints the array afterwards.
vector<int> nums = ints(line(L, 0));
Solution().sortColors(nums);
cout << join(nums) << "\n";
""",
    solution=r"""
class Solution {
public:
    void sortColors(vector<int>& nums) {
        // Dutch national flag: [0, low) are 0s, [low, mid) are 1s, (high, n) are 2s.
        int low = 0, mid = 0, high = (int)nums.size() - 1;
        while (mid <= high) {
            if (nums[mid] == 0) {
                swap(nums[low++], nums[mid++]);
            } else if (nums[mid] == 1) {
                mid++;
            } else {
                swap(nums[mid], nums[high--]);
            }
        }
    }
};
""",
)

C(
    "Spiral Matrix",
    sig="vector<int> spiralMatrix(vector<vector<int>>& matrix)",
    ret="{}",
    main=r"""
// Line 1: "rows cols". Then the matrix, one row per line (only the first rows x cols values are used).
vector<int> dims = ints(line(L, 0));
int m = dims.empty() ? 0 : dims[0];
vector<vector<int>> grid = matrix(L, 1, 1 + m);
if (dims.size() > 1) for (auto& row : grid) if ((int)row.size() > dims[1]) row.resize(max(dims[1], 0));
vector<int> res = Solution().spiralMatrix(grid);
cout << join(res) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<int> spiralMatrix(vector<vector<int>>& matrix) {
        vector<int> result;
        if (matrix.empty() || matrix[0].empty()) return result;
        int top = 0, bottom = (int)matrix.size() - 1, left = 0, right = (int)matrix[0].size() - 1;
        // Peel the matrix one layer at a time: right, down, left, up.
        while (top <= bottom && left <= right) {
            for (int c = left; c <= right; c++) result.push_back(matrix[top][c]);
            top++;
            for (int r = top; r <= bottom; r++) result.push_back(matrix[r][right]);
            right--;
            if (top <= bottom) {
                for (int c = right; c >= left; c--) result.push_back(matrix[bottom][c]);
                bottom--;
            }
            if (left <= right) {
                for (int r = bottom; r >= top; r--) result.push_back(matrix[r][left]);
                left++;
            }
        }
        return result;
    }
};
""",
)

C(
    "Valid Anagram",
    sig="bool isAnagram(string s, string t)",
    ret="false",
    main=r"""
string s = trim(line(L, 0));
string t = trim(line(L, 1));
cout << b(Solution().isAnagram(s, t)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.size() != t.size()) return false;
        int counts[256] = {};
        for (unsigned char c : s) counts[c]++;
        for (unsigned char c : t) {
            if (--counts[c] < 0) return false;  // t has a character s does not have enough of
        }
        return true;
    }
};
""",
)
