"""Pilot batch: one problem per supported type, also the model for later batches."""
from extra_problems import P


def _rand_majority(rng):
    n = rng.randint(1, 60) * 2 + 1
    major = rng.randint(-10**6, 10**6)
    k = n // 2 + 1 + rng.randint(0, n // 4)
    vals = [major] * k + [rng.randint(-10**6, 10**6) for _ in range(n - k)]
    rng.shuffle(vals)
    return (vals,)


P(
    "Majority Element",
    difficulty="easy",
    tags=["Array", "Hash Table", "Counting"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given an integer array nums of length n. One value occurs more than n / 2 times; return that value.

The input always contains such a value.

Constraints:
- 1 <= n <= 5 * 10^4
- -10^9 <= nums[i] <= 10^9

Follow-up: can you do it in O(n) time and O(1) extra space?""",
    fn="majorityElement",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([4, 1, 4],), ([7, 7, 2, 2, 7, 9, 7],)],
    cases=[([5],), ([-3, -3, 8],), ([0, 0, 0, 0],), ([1, 2, 1, 2, 2],)],
    gen=_rand_majority,
    hints=[
        "Sorting works: the middle element of the sorted array must be the majority value. Can you avoid the sort?",
        "Pair up each occurrence of the majority value with a different value and cancel both. What is left over?",
        "Keep a candidate and a counter: add one when you see the candidate, subtract one otherwise, and switch the candidate when the counter is 0.",
    ],
    approach={
        "title": "Boyer-Moore Voting",
        "pattern": "Counting / cancellation: a value that fills more than half the array survives pairwise cancellation.",
        "intuition": "Cancel each occurrence of the majority value against one different value. Because the majority value appears more than n / 2 times, some of its occurrences are never cancelled.",
        "algorithm": "Walk the array with a candidate and a count. When the count is 0, take the current value as the candidate. Add 1 when the value equals the candidate, otherwise subtract 1. The candidate at the end is the answer.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element; every element equal; the majority value only just over half.",
    pitfalls="Returning the most frequent value seen so far instead of the final candidate; using a hash map is correct but uses O(n) space.",
    solutions={
        "python": '''
def majorityElement(nums: List[int]) -> int:
    candidate, count = 0, 0
    for x in nums:
        if count == 0:
            candidate = x
        count += 1 if x == candidate else -1
    return candidate
''',
        "javascript": '''
function majorityElement(nums) {
    let candidate = 0, count = 0;
    for (const x of nums) {
        if (count === 0) candidate = x;
        count += x === candidate ? 1 : -1;
    }
    return candidate;
}
''',
        "java": '''
class Solution {
    public int majorityElement(int[] nums) {
        int candidate = 0, count = 0;
        for (int x : nums) {
            if (count == 0) candidate = x;
            count += x == candidate ? 1 : -1;
        }
        return candidate;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int majorityElement(vector<int>& nums) {
        int candidate = 0, count = 0;
        for (int x : nums) {
            if (count == 0) candidate = x;
            count += x == candidate ? 1 : -1;
        }
        return candidate;
    }
};
''',
        "c": '''
int majorityElement(int* nums, int numsSize) {
    int candidate = 0, count = 0;
    for (int i = 0; i < numsSize; i++) {
        if (count == 0) candidate = nums[i];
        count += nums[i] == candidate ? 1 : -1;
    }
    return candidate;
}
''',
        "go": '''
func majorityElement(nums []int) int {
    candidate, count := 0, 0
    for _, x := range nums {
        if count == 0 {
            candidate = x
        }
        if x == candidate {
            count++
        } else {
            count--
        }
    }
    return candidate
}
''',
        "csharp": '''
public class Solution {
    public int majorityElement(int[] nums) {
        int candidate = 0, count = 0;
        foreach (int x in nums) {
            if (count == 0) candidate = x;
            count += x == candidate ? 1 : -1;
        }
        return candidate;
    }
}
''',
    },
)


def _rand_lcp(rng):
    prefix = "".join(rng.choice("abc") for _ in range(rng.randint(0, 6)))
    words = [prefix + "".join(rng.choice("abc") for _ in range(rng.randint(0, 5))) for _ in range(rng.randint(1, 8))]
    words = [w if w else "a" for w in words]
    return (words,)


P(
    "Longest Common Prefix",
    difficulty="easy",
    tags=["String", "Trie"],
    companies=["Amazon", "Google", "Apple"],
    description="""Given an array of lowercase words strs, return the longest string that every word starts with.

If the words share no common prefix, return the string "-" (a single dash).

Constraints:
- 1 <= strs.length <= 200
- 1 <= strs[i].length <= 200
- strs[i] contains only lowercase English letters.""",
    fn="longestCommonPrefix",
    params=[("strs", "str[]")],
    returns="str",
    examples=[(["planet", "plane", "plan"],), (["kite", "lamp"],), (["solo"],)],
    cases=[(["a", "a"],), (["ab", "a"],), (["abc", "abd", "abe"],), (["z", "zz", "zzz"],), (["x", "y"],)],
    gen=_rand_lcp,
    hints=[
        "The answer can be no longer than the shortest word.",
        "Compare the words column by column: stop at the first position where some word differs or ends.",
    ],
    approach={
        "title": "Vertical Scan",
        "pattern": "String scanning: compare all words one character position at a time.",
        "intuition": "A prefix is common only if every word has the same character at every position of it, so check positions left to right and stop at the first mismatch.",
        "algorithm": "For i = 0, 1, ...: take strs[0][i]; if any word is too short or has a different character at i, return strs[0][:i] (or \"-\" when i is 0). If the first word runs out, return it whole.",
        "complexity": "Time O(S) where S is the total number of characters, space O(1) besides the answer.",
        "time": "O(S)",
        "space": "O(1)",
    },
    edge_cases="One word (the whole word is the prefix); a word that is a prefix of the others; no common first letter.",
    pitfalls="Reading past the end of a shorter word; forgetting to return \"-\" when nothing is shared.",
    solutions={
        "python": '''
def longestCommonPrefix(strs: List[str]) -> str:
    first = strs[0]
    for i, ch in enumerate(first):
        for w in strs[1:]:
            if i >= len(w) or w[i] != ch:
                return first[:i] if i > 0 else "-"
    return first
''',
        "javascript": '''
function longestCommonPrefix(strs) {
    const first = strs[0];
    for (let i = 0; i < first.length; i++) {
        for (let j = 1; j < strs.length; j++) {
            if (i >= strs[j].length || strs[j][i] !== first[i]) {
                return i > 0 ? first.slice(0, i) : "-";
            }
        }
    }
    return first;
}
''',
        "java": '''
class Solution {
    public String longestCommonPrefix(String[] strs) {
        String first = strs[0];
        for (int i = 0; i < first.length(); i++) {
            for (int j = 1; j < strs.length; j++) {
                if (i >= strs[j].length() || strs[j].charAt(i) != first.charAt(i)) {
                    return i > 0 ? first.substring(0, i) : "-";
                }
            }
        }
        return first;
    }
}
''',
        "cpp": '''
class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        const string& first = strs[0];
        for (size_t i = 0; i < first.size(); i++) {
            for (size_t j = 1; j < strs.size(); j++) {
                if (i >= strs[j].size() || strs[j][i] != first[i]) {
                    return i > 0 ? first.substr(0, i) : "-";
                }
            }
        }
        return first;
    }
};
''',
        "c": '''
char* longestCommonPrefix(char** strs, int strsSize) {
    const char* first = strs[0];
    int len = (int) strlen(first);
    int i = 0;
    for (; i < len; i++) {
        int ok = 1;
        for (int j = 1; j < strsSize; j++) {
            if (strs[j][i] != first[i]) { ok = 0; break; }  /* also stops at a shorter word's '\\0' */
        }
        if (!ok) break;
    }
    if (i == 0) {
        char* dash = malloc(2);
        strcpy(dash, "-");
        return dash;
    }
    char* out = malloc(i + 1);
    memcpy(out, first, i);
    out[i] = '\\0';
    return out;
}
''',
        "go": '''
func longestCommonPrefix(strs []string) string {
    first := strs[0]
    for i := 0; i < len(first); i++ {
        for _, w := range strs[1:] {
            if i >= len(w) || w[i] != first[i] {
                if i == 0 {
                    return "-"
                }
                return first[:i]
            }
        }
    }
    return first
}
''',
        "csharp": '''
public class Solution {
    public string longestCommonPrefix(string[] strs) {
        string first = strs[0];
        for (int i = 0; i < first.Length; i++) {
            for (int j = 1; j < strs.Length; j++) {
                if (i >= strs[j].Length || strs[j][i] != first[i]) {
                    return i > 0 ? first.Substring(0, i) : "-";
                }
            }
        }
        return first;
    }
}
''',
    },
)


def _rand_tree(rng, size, lo=-100, hi=100):
    """Random binary tree as a level-order list with None for missing children."""
    if size == 0:
        return []
    out = [rng.randint(lo, hi)]
    made = 1
    while made < size:
        if rng.random() < 0.75:
            out.append(rng.randint(lo, hi))
            made += 1
        else:
            out.append(None)
    return out


P(
    "Binary Tree Inorder Traversal",
    difficulty="easy",
    tags=["Tree", "Stack", "Depth-First Search"],
    companies=["Microsoft", "Amazon"],
    description="""Given the root of a binary tree, return the values of its nodes in inorder: the left subtree first, then the node itself, then the right subtree.

Constraints:
- The tree has between 0 and 100 nodes.
- -100 <= Node.val <= 100

Follow-up: the recursive version is short. Can you write it with an explicit stack instead?""",
    fn="inorderTraversal",
    params=[("root", "TreeNode")],
    returns="int[]",
    examples=[([1, None, 2, 3],), ([5, 3, 8, 1, 4],), ([],)],
    cases=[([7],), ([2, 1],), ([2, None, 3],), ([1, 2, 3, 4, 5, 6, 7],), ([0, -1, None, -2, None, -3],)],
    gen=lambda rng: (_rand_tree(rng, rng.randint(1, 40)),),
    hints=[
        "Recursion: traverse(left), record the node, traverse(right).",
        "Iteratively: push nodes while walking left; when you cannot go further, pop, record, then move to the right child.",
    ],
    approach={
        "title": "Iterative Stack",
        "pattern": "Tree traversal with an explicit stack.",
        "intuition": "Inorder visits a node after its whole left subtree. Walk left pushing every node; the top of the stack is then the next node to visit, after which its right subtree is handled the same way.",
        "algorithm": "cur = root. While cur or the stack is not empty: push and go left while cur exists; pop a node, append its value, set cur to its right child.",
        "complexity": "Time O(n), space O(h) for the stack, h = tree height.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Empty tree (empty output); a tree that is a single left or right chain.",
    pitfalls="Recording the node before its left subtree (that is preorder).",
    solutions={
        "python": '''
def inorderTraversal(root: Optional[TreeNode]) -> List[int]:
    out, stack, cur = [], [], root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        out.append(cur.val)
        cur = cur.right
    return out
''',
        "javascript": '''
function inorderTraversal(root) {
    const out = [], stack = [];
    let cur = root;
    while (cur || stack.length) {
        while (cur) {
            stack.push(cur);
            cur = cur.left;
        }
        cur = stack.pop();
        out.push(cur.val);
        cur = cur.right;
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] inorderTraversal(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        Deque<TreeNode> stack = new ArrayDeque<>();
        TreeNode cur = root;
        while (cur != null || !stack.isEmpty()) {
            while (cur != null) {
                stack.push(cur);
                cur = cur.left;
            }
            cur = stack.pop();
            out.add(cur.val);
            cur = cur.right;
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> inorderTraversal(TreeNode* root) {
        vector<int> out;
        vector<TreeNode*> stack;
        TreeNode* cur = root;
        while (cur || !stack.empty()) {
            while (cur) {
                stack.push_back(cur);
                cur = cur->left;
            }
            cur = stack.back();
            stack.pop_back();
            out.push_back(cur->val);
            cur = cur->right;
        }
        return out;
    }
};
''',
        "c": '''
int* inorderTraversal(struct TreeNode* root, int* returnSize) {
    int* out = malloc(sizeof(int) * 128);
    struct TreeNode* stack[128];
    int top = 0, n = 0;
    struct TreeNode* cur = root;
    while (cur || top > 0) {
        while (cur) {
            stack[top++] = cur;
            cur = cur->left;
        }
        cur = stack[--top];
        out[n++] = cur->val;
        cur = cur->right;
    }
    *returnSize = n;
    return out;
}
''',
        "go": '''
func inorderTraversal(root *TreeNode) []int {
    out := []int{}
    stack := []*TreeNode{}
    cur := root
    for cur != nil || len(stack) > 0 {
        for cur != nil {
            stack = append(stack, cur)
            cur = cur.Left
        }
        cur = stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        out = append(out, cur.Val)
        cur = cur.Right
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] inorderTraversal(TreeNode root) {
        var out_ = new List<int>();
        var stack = new Stack<TreeNode>();
        TreeNode cur = root;
        while (cur != null || stack.Count > 0) {
            while (cur != null) {
                stack.Push(cur);
                cur = cur.left;
            }
            cur = stack.Pop();
            out_.Add(cur.val);
            cur = cur.right;
        }
        return out_.ToArray();
    }
}
''',
    },
)


P(
    "Middle of the Linked List",
    difficulty="easy",
    tags=["Linked List", "Two Pointers"],
    companies=["Amazon", "Apple"],
    description="""Given the head of a singly linked list, return the middle node; the list from that node to the end is printed.

When the list has two middle nodes (even length), return the second one.

Constraints:
- The list has between 1 and 100 nodes.
- 1 <= Node.val <= 100""",
    fn="middleNode",
    params=[("head", "ListNode")],
    returns="ListNode",
    examples=[([3, 6, 9, 12, 15],), ([2, 4, 6, 8],)],
    cases=[([1],), ([5, 7],), ([9, 8, 7],), ([1, 1, 2, 2, 3, 3],)],
    gen=lambda rng: ([rng.randint(1, 100) for _ in range(rng.randint(1, 100))],),
    hints=[
        "Counting the nodes first and walking n / 2 steps works in two passes.",
        "Move one pointer one step and another two steps at a time. Where is the slow one when the fast one finishes?",
    ],
    approach={
        "title": "Slow and Fast Pointers",
        "pattern": "Two pointers moving at different speeds.",
        "intuition": "A pointer moving twice as fast reaches the end when the slow one has covered half the list.",
        "algorithm": "slow = fast = head. While fast and fast.next exist: slow = slow.next, fast = fast.next.next. Return slow.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single node; two nodes (the second is the middle).",
    pitfalls="Stopping when fast.next.next is null, which returns the first middle node for even lengths.",
    solutions={
        "python": '''
def middleNode(head: Optional[ListNode]) -> Optional[ListNode]:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
''',
        "javascript": '''
function middleNode(head) {
    let slow = head, fast = head;
    while (fast && fast.next) {
        slow = slow.next;
        fast = fast.next.next;
    }
    return slow;
}
''',
        "java": '''
class Solution {
    public ListNode middleNode(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        return slow;
    }
}
''',
        "cpp": '''
class Solution {
public:
    ListNode* middleNode(ListNode* head) {
        ListNode *slow = head, *fast = head;
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
        }
        return slow;
    }
};
''',
        "c": '''
struct ListNode* middleNode(struct ListNode* head) {
    struct ListNode *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    return slow;
}
''',
        "go": '''
func middleNode(head *ListNode) *ListNode {
    slow, fast := head, head
    for fast != nil && fast.Next != nil {
        slow = slow.Next
        fast = fast.Next.Next
    }
    return slow
}
''',
        "csharp": '''
public class Solution {
    public ListNode middleNode(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        return slow;
    }
}
''',
    },
)


P(
    "Subsets II",
    difficulty="medium",
    tags=["Array", "Backtracking", "Bit Manipulation"],
    companies=["Facebook", "Amazon"],
    description="""Given an integer array nums that may contain duplicates, return every distinct subset (the power set without repeated subsets).

Two subsets are the same when they contain the same values the same number of times. The empty subset is printed as an empty line.

Constraints:
- 1 <= nums.length <= 10
- -10 <= nums[i] <= 10""",
    fn="subsetsWithDup",
    params=[("nums", "int[]")],
    returns="int[][]",
    canon="rows",
    sort_inner=True,
    examples=[([1, 2, 2],), ([0],)],
    cases=[([3, 3, 3],), ([-1, 0, 1],), ([4, 4, 1, 4],), ([2, 1, 2, 1],), ([10, -10],)],
    gen=lambda rng: ([rng.randint(-3, 3) for _ in range(rng.randint(1, 8))],),
    hints=[
        "Sort the array so equal values sit next to each other.",
        "When backtracking, at each depth skip a value equal to the previous one tried at the same depth.",
    ],
    approach={
        "title": "Sorted Backtracking",
        "pattern": "Backtracking over a sorted array, skipping equal choices at the same depth.",
        "intuition": "After sorting, a duplicate subset can only arise by choosing a different copy of the same value at the same position of the subset. Skipping those copies removes every duplicate.",
        "algorithm": "Sort nums. build(start, path): record path; for i from start: if i > start and nums[i] == nums[i-1], skip; otherwise add nums[i], recurse with i + 1, remove it.",
        "complexity": "Time O(n * 2^n), space O(n) for the recursion besides the output.",
        "time": "O(n * 2^n)",
        "space": "O(n)",
    },
    edge_cases="All values equal (n + 1 subsets); a single value.",
    pitfalls="Skipping duplicates across depths (i > 0 instead of i > start), which loses subsets like [2, 2].",
    solutions={
        "python": '''
def subsetsWithDup(nums: List[int]) -> List[List[int]]:
    nums.sort()
    out, path = [], []

    def build(start):
        out.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            build(i + 1)
            path.pop()

    build(0)
    return out
''',
        "javascript": '''
function subsetsWithDup(nums) {
    nums.sort((a, b) => a - b);
    const out = [], path = [];
    const build = (start) => {
        out.push([...path]);
        for (let i = start; i < nums.length; i++) {
            if (i > start && nums[i] === nums[i - 1]) continue;
            path.push(nums[i]);
            build(i + 1);
            path.pop();
        }
    };
    build(0);
    return out;
}
''',
        "java": '''
class Solution {
    private List<int[]> out = new ArrayList<>();
    private Deque<Integer> path = new ArrayDeque<>();

    public int[][] subsetsWithDup(int[] nums) {
        Arrays.sort(nums);
        build(nums, 0);
        return out.toArray(new int[0][]);
    }

    private void build(int[] nums, int start) {
        out.add(path.stream().mapToInt(Integer::intValue).toArray());
        for (int i = start; i < nums.length; i++) {
            if (i > start && nums[i] == nums[i - 1]) continue;
            path.addLast(nums[i]);
            build(nums, i + 1);
            path.removeLast();
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<vector<int>> out;
    vector<int> path;

    void build(const vector<int>& nums, int start) {
        out.push_back(path);
        for (int i = start; i < (int) nums.size(); i++) {
            if (i > start && nums[i] == nums[i - 1]) continue;
            path.push_back(nums[i]);
            build(nums, i + 1);
            path.pop_back();
        }
    }

public:
    vector<vector<int>> subsetsWithDup(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        build(nums, 0);
        return out;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

static int** g_out;
static int* g_cols;
static int g_count;
static int g_path[16];

static void build(const int* nums, int n, int start, int depth) {
    g_out[g_count] = malloc(sizeof(int) * (depth > 0 ? depth : 1));
    memcpy(g_out[g_count], g_path, sizeof(int) * depth);
    g_cols[g_count++] = depth;
    for (int i = start; i < n; i++) {
        if (i > start && nums[i] == nums[i - 1]) continue;
        g_path[depth] = nums[i];
        build(nums, n, i + 1, depth + 1);
    }
}

int** subsetsWithDup(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    qsort(nums, numsSize, sizeof(int), cmpInt);
    int cap = 1 << numsSize;
    g_out = malloc(sizeof(int*) * cap);
    g_cols = malloc(sizeof(int) * cap);
    g_count = 0;
    build(nums, numsSize, 0, 0);
    *returnSize = g_count;
    *returnColumnSizes = g_cols;
    return g_out;
}
''',
        "go": '''
import "sort"

func subsetsWithDup(nums []int) [][]int {
    sort.Ints(nums)
    out := [][]int{}
    path := []int{}
    var build func(start int)
    build = func(start int) {
        out = append(out, append([]int(nil), path...))
        for i := start; i < len(nums); i++ {
            if i > start && nums[i] == nums[i-1] {
                continue
            }
            path = append(path, nums[i])
            build(i + 1)
            path = path[:len(path)-1]
        }
    }
    build(0)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<int[]> result = new List<int[]>();
    private List<int> path = new List<int>();

    public int[][] subsetsWithDup(int[] nums) {
        Array.Sort(nums);
        Build(nums, 0);
        return result.ToArray();
    }

    private void Build(int[] nums, int start) {
        result.Add(path.ToArray());
        for (int i = start; i < nums.Length; i++) {
            if (i > start && nums[i] == nums[i - 1]) continue;
            path.Add(nums[i]);
            Build(nums, i + 1);
            path.RemoveAt(path.Count - 1);
        }
    }
}
''',
    },
)


def _rand_two_sorted(rng):
    a = sorted(rng.randint(-1000, 1000) for _ in range(rng.randint(0, 30)))
    b = sorted(rng.randint(-1000, 1000) for _ in range(rng.randint(0 if a else 1, 30)))
    return (a, b)


P(
    "Median of Two Sorted Arrays",
    difficulty="hard",
    tags=["Array", "Binary Search", "Divide and Conquer"],
    companies=["Google", "Amazon", "Apple", "Microsoft"],
    description="""You are given two arrays nums1 and nums2, each sorted in non-decreasing order. Return the median of all their values combined.

The median of an odd number of values is the middle one; of an even number, the average of the two middle ones.

Constraints:
- 0 <= nums1.length, nums2.length <= 1000, and the two arrays are not both empty.
- -10^6 <= nums1[i], nums2[i] <= 10^6

Follow-up: aim for O(log(m + n)) time.""",
    fn="findMedianSortedArrays",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="double",
    examples=[([1, 4], [2]), ([1, 3], [5, 8]), ([], [6])],
    cases=[([2], []), ([1, 1], [1, 1]), ([-5, -2, 0], [3, 9]), ([1, 2, 3, 4, 5], [6, 7, 8, 9, 10]), ([7], [1])],
    gen=_rand_two_sorted,
    hints=[
        "Merging the arrays and taking the middle works in O(m + n).",
        "Binary search a cut in the shorter array; the cut in the other array follows from the total size.",
        "A cut is right when every value left of both cuts is <= every value right of them.",
    ],
    approach={
        "title": "Binary Search on the Partition",
        "pattern": "Binary search over a split point instead of over values.",
        "intuition": "The median splits the merged values into two halves. Choosing how many values of the shorter array go to the left half fixes how many of the longer one go there too, and that choice can be binary searched.",
        "algorithm": "Let A be the shorter array. Search i in [0, len(A)]; j = (m + n + 1) / 2 - i. If A[i-1] > B[j], move left; if B[j-1] > A[i], move right; otherwise the median comes from max(A[i-1], B[j-1]) and min(A[i], B[j]).",
        "complexity": "Time O(log(min(m, n))), space O(1).",
        "time": "O(log(min(m, n)))",
        "space": "O(1)",
    },
    edge_cases="One empty array; all values of one array smaller than the other's; duplicates across arrays.",
    pitfalls="Integer division when averaging two middle values; not using sentinels for cuts at the array ends.",
    solutions={
        "python": '''
def findMedianSortedArrays(nums1: List[int], nums2: List[int]) -> float:
    a, b = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)
    m, n = len(a), len(b)
    half = (m + n + 1) // 2
    lo, hi = 0, m
    while True:
        i = (lo + hi) // 2
        j = half - i
        a_left = a[i - 1] if i > 0 else -inf
        a_right = a[i] if i < m else inf
        b_left = b[j - 1] if j > 0 else -inf
        b_right = b[j] if j < n else inf
        if a_left > b_right:
            hi = i - 1
        elif b_left > a_right:
            lo = i + 1
        else:
            left = max(a_left, b_left)
            if (m + n) % 2:
                return float(left)
            return (left + min(a_right, b_right)) / 2.0
''',
        "javascript": '''
function findMedianSortedArrays(nums1, nums2) {
    let a = nums1, b = nums2;
    if (a.length > b.length) [a, b] = [b, a];
    const m = a.length, n = b.length, half = Math.floor((m + n + 1) / 2);
    let lo = 0, hi = m;
    while (true) {
        const i = Math.floor((lo + hi) / 2), j = half - i;
        const aL = i > 0 ? a[i - 1] : -Infinity, aR = i < m ? a[i] : Infinity;
        const bL = j > 0 ? b[j - 1] : -Infinity, bR = j < n ? b[j] : Infinity;
        if (aL > bR) hi = i - 1;
        else if (bL > aR) lo = i + 1;
        else {
            const left = Math.max(aL, bL);
            if ((m + n) % 2) return left;
            return (left + Math.min(aR, bR)) / 2;
        }
    }
}
''',
        "java": '''
class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {
        int[] a = nums1, b = nums2;
        if (a.length > b.length) { int[] t = a; a = b; b = t; }
        int m = a.length, n = b.length, half = (m + n + 1) / 2;
        int lo = 0, hi = m;
        while (true) {
            int i = (lo + hi) / 2, j = half - i;
            long aL = i > 0 ? a[i - 1] : Long.MIN_VALUE, aR = i < m ? a[i] : Long.MAX_VALUE;
            long bL = j > 0 ? b[j - 1] : Long.MIN_VALUE, bR = j < n ? b[j] : Long.MAX_VALUE;
            if (aL > bR) hi = i - 1;
            else if (bL > aR) lo = i + 1;
            else {
                long left = Math.max(aL, bL);
                if ((m + n) % 2 == 1) return left;
                return (left + Math.min(aR, bR)) / 2.0;
            }
        }
    }
}
''',
        "cpp": '''
class Solution {
public:
    double findMedianSortedArrays(vector<int>& nums1, vector<int>& nums2) {
        vector<int>& a = nums1.size() <= nums2.size() ? nums1 : nums2;
        vector<int>& b = nums1.size() <= nums2.size() ? nums2 : nums1;
        int m = a.size(), n = b.size(), half = (m + n + 1) / 2;
        int lo = 0, hi = m;
        while (true) {
            int i = (lo + hi) / 2, j = half - i;
            long long aL = i > 0 ? a[i - 1] : LLONG_MIN, aR = i < m ? a[i] : LLONG_MAX;
            long long bL = j > 0 ? b[j - 1] : LLONG_MIN, bR = j < n ? b[j] : LLONG_MAX;
            if (aL > bR) hi = i - 1;
            else if (bL > aR) lo = i + 1;
            else {
                long long left = max(aL, bL);
                if ((m + n) % 2) return (double) left;
                return (left + min(aR, bR)) / 2.0;
            }
        }
    }
};
''',
        "c": '''
double findMedianSortedArrays(int* nums1, int nums1Size, int* nums2, int nums2Size) {
    int *a = nums1, *b = nums2, m = nums1Size, n = nums2Size;
    if (m > n) { a = nums2; b = nums1; m = nums2Size; n = nums1Size; }
    int half = (m + n + 1) / 2, lo = 0, hi = m;
    while (1) {
        int i = (lo + hi) / 2, j = half - i;
        long long aL = i > 0 ? a[i - 1] : LLONG_MIN, aR = i < m ? a[i] : LLONG_MAX;
        long long bL = j > 0 ? b[j - 1] : LLONG_MIN, bR = j < n ? b[j] : LLONG_MAX;
        if (aL > bR) hi = i - 1;
        else if (bL > aR) lo = i + 1;
        else {
            long long left = aL > bL ? aL : bL;
            if ((m + n) % 2) return (double) left;
            long long right = aR < bR ? aR : bR;
            return (left + right) / 2.0;
        }
    }
}
''',
        "go": '''
import "math"

func findMedianSortedArrays(nums1 []int, nums2 []int) float64 {
    a, b := nums1, nums2
    if len(a) > len(b) {
        a, b = b, a
    }
    m, n := len(a), len(b)
    half := (m + n + 1) / 2
    lo, hi := 0, m
    for {
        i := (lo + hi) / 2
        j := half - i
        aL, aR := math.MinInt64, math.MaxInt64
        bL, bR := math.MinInt64, math.MaxInt64
        if i > 0 {
            aL = a[i-1]
        }
        if i < m {
            aR = a[i]
        }
        if j > 0 {
            bL = b[j-1]
        }
        if j < n {
            bR = b[j]
        }
        if aL > bR {
            hi = i - 1
        } else if bL > aR {
            lo = i + 1
        } else {
            left := aL
            if bL > left {
                left = bL
            }
            if (m+n)%2 == 1 {
                return float64(left)
            }
            right := aR
            if bR < right {
                right = bR
            }
            return float64(left+right) / 2.0
        }
    }
}
''',
        "csharp": '''
public class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {
        int[] a = nums1, b = nums2;
        if (a.Length > b.Length) { var t = a; a = b; b = t; }
        int m = a.Length, n = b.Length, half = (m + n + 1) / 2;
        int lo = 0, hi = m;
        while (true) {
            int i = (lo + hi) / 2, j = half - i;
            long aL = i > 0 ? a[i - 1] : long.MinValue, aR = i < m ? a[i] : long.MaxValue;
            long bL = j > 0 ? b[j - 1] : long.MinValue, bR = j < n ? b[j] : long.MaxValue;
            if (aL > bR) hi = i - 1;
            else if (bL > aR) lo = i + 1;
            else {
                long left = Math.Max(aL, bL);
                if ((m + n) % 2 == 1) return left;
                return (left + Math.Min(aR, bR)) / 2.0;
            }
        }
    }
}
''',
    },
)


def _rand_grid(rng):
    r, c = rng.randint(1, 12), rng.randint(1, 12)
    p = rng.choice([0.3, 0.5, 0.7])
    return ([[1 if rng.random() < p else 0 for _ in range(c)] for _ in range(r)],)


P(
    "Max Area of Island",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Matrix"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""You are given an m x n grid of 0s (water) and 1s (land). An island is a group of land cells connected up, down, left or right. Its area is the number of cells in it.

Return the largest island area, or 0 when there is no land.

Constraints:
- 1 <= m, n <= 50
- grid[i][j] is 0 or 1.""",
    fn="maxAreaOfIsland",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[1, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 1]],), ([[0, 0, 0]],)],
    cases=[([[1]],), ([[0]],), ([[1, 0, 1], [0, 1, 0], [1, 0, 1]],), ([[1, 1, 1], [1, 1, 1]],)],
    gen=_rand_grid,
    hints=[
        "Start a search from every land cell you have not visited yet; it covers exactly one island.",
        "Count the cells the search visits and mark them so no island is counted twice.",
    ],
    approach={
        "title": "Flood Fill",
        "pattern": "Connected components in a grid (DFS/BFS).",
        "intuition": "Each unvisited land cell starts a new island; exploring from it reaches all of that island's cells.",
        "algorithm": "For every cell with value 1, run an iterative DFS that sets visited cells to 0 and counts them. Keep the largest count.",
        "complexity": "Time O(m * n), space O(m * n) for the stack in the worst case.",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="No land; the whole grid is land; islands touching only at corners (they are separate).",
    pitfalls="Counting diagonal neighbours; deep recursion on large islands.",
    solutions={
        "python": '''
def maxAreaOfIsland(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1:
                continue
            grid[r][c] = 0
            stack, area = [(r, c)], 0
            while stack:
                y, x = stack.pop()
                area += 1
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == 1:
                        grid[ny][nx] = 0
                        stack.append((ny, nx))
            best = max(best, area)
    return best
''',
        "javascript": '''
function maxAreaOfIsland(grid) {
    const rows = grid.length, cols = grid[0].length;
    let best = 0;
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] !== 1) continue;
            grid[r][c] = 0;
            const stack = [[r, c]];
            let area = 0;
            while (stack.length) {
                const [y, x] = stack.pop();
                area++;
                for (const [ny, nx] of [[y + 1, x], [y - 1, x], [y, x + 1], [y, x - 1]]) {
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] === 1) {
                        grid[ny][nx] = 0;
                        stack.push([ny, nx]);
                    }
                }
            }
            best = Math.max(best, area);
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxAreaOfIsland(int[][] grid) {
        int rows = grid.length, cols = grid[0].length, best = 0;
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                Deque<int[]> stack = new ArrayDeque<>();
                stack.push(new int[]{r, c});
                int area = 0;
                while (!stack.isEmpty()) {
                    int[] cell = stack.pop();
                    area++;
                    for (int[] d : dirs) {
                        int ny = cell[0] + d[0], nx = cell[1] + d[1];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                            grid[ny][nx] = 0;
                            stack.push(new int[]{ny, nx});
                        }
                    }
                }
                best = Math.max(best, area);
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxAreaOfIsland(vector<vector<int>>& grid) {
        int rows = grid.size(), cols = grid[0].size(), best = 0;
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                vector<pair<int, int>> stack = {{r, c}};
                int area = 0;
                while (!stack.empty()) {
                    auto [y, x] = stack.back();
                    stack.pop_back();
                    area++;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                            grid[ny][nx] = 0;
                            stack.push_back({ny, nx});
                        }
                    }
                }
                best = max(best, area);
            }
        }
        return best;
    }
};
''',
        "c": '''
int maxAreaOfIsland(int** grid, int gridSize, int* gridColSize) {
    int rows = gridSize, cols = gridColSize[0], best = 0;
    int* stack = malloc(sizeof(int) * rows * cols);
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] != 1) continue;
            grid[r][c] = 0;
            int top = 0, area = 0;
            stack[top++] = r * cols + c;
            while (top > 0) {
                int cell = stack[--top], y = cell / cols, x = cell % cols;
                area++;
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                        grid[ny][nx] = 0;
                        stack[top++] = ny * cols + nx;
                    }
                }
            }
            if (area > best) best = area;
        }
    }
    free(stack);
    return best;
}
''',
        "go": '''
func maxAreaOfIsland(grid [][]int) int {
    rows, cols, best := len(grid), len(grid[0]), 0
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid[r][c] != 1 {
                continue
            }
            grid[r][c] = 0
            stack := [][2]int{{r, c}}
            area := 0
            for len(stack) > 0 {
                cell := stack[len(stack)-1]
                stack = stack[:len(stack)-1]
                area++
                for _, d := range dirs {
                    ny, nx := cell[0]+d[0], cell[1]+d[1]
                    if ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1 {
                        grid[ny][nx] = 0
                        stack = append(stack, [2]int{ny, nx})
                    }
                }
            }
            if area > best {
                best = area
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maxAreaOfIsland(int[][] grid) {
        int rows = grid.Length, cols = grid[0].Length, best = 0;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                var stack = new Stack<(int, int)>();
                stack.Push((r, c));
                int area = 0;
                while (stack.Count > 0) {
                    var (y, x) = stack.Pop();
                    area++;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                            grid[ny][nx] = 0;
                            stack.Push((ny, nx));
                        }
                    }
                }
                best = Math.Max(best, area);
            }
        }
        return best;
    }
}
''',
    },
)


P(
    "Arranging Coins",
    difficulty="easy",
    tags=["Math", "Binary Search"],
    companies=["GoDaddy", "Amazon"],
    description="""You have n coins and build a staircase: row 1 gets 1 coin, row 2 gets 2 coins, row k gets k coins. The last row may be left incomplete.

Return the number of complete rows.

Constraints:
- 1 <= n <= 10^15""",
    fn="arrangeCoins",
    params=[("n", "long")],
    returns="long",
    examples=[(5,), (8,), (1,)],
    example_notes=["Rows of 1 and 2 coins are complete; the third row has only 2 of its 3 coins."],
    cases=[(2,), (3,), (6,), (10**15,), (999999999999999,), (2147483647,), (55,)],
    gen=lambda rng: (rng.choice([rng.randint(1, 100), rng.randint(1, 10**9), rng.randint(1, 10**15)]),),
    hints=[
        "k complete rows need k * (k + 1) / 2 coins.",
        "Binary search the largest k with k * (k + 1) / 2 <= n; watch out for overflow.",
    ],
    approach={
        "title": "Binary Search on the Row Count",
        "pattern": "Binary search on the answer with a monotone condition.",
        "intuition": "The number of coins needed grows with k, so the largest k that fits can be binary searched.",
        "algorithm": "Search k in [0, 2 * 10^8]: if k * (k + 1) / 2 <= n move up, else move down. Return the largest k that fits.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="n = 1; n exactly triangular (e.g. 6); n near 10^15 (needs 64-bit arithmetic).",
    pitfalls="32-bit overflow in k * (k + 1); floating-point square roots that are off by one for large n.",
    solutions={
        "python": '''
def arrangeCoins(n: int) -> int:
    lo, hi = 0, 2 * 10**8
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * (mid + 1) // 2 <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo
''',
        "javascript": '''
function arrangeCoins(n) {
    // n can reach 10^15: k * (k + 1) stays below 2^53 for k <= 2 * 10^8, so plain numbers are exact.
    let lo = 0, hi = 2e8;
    while (lo < hi) {
        const mid = Math.floor((lo + hi + 1) / 2);
        if (mid * (mid + 1) / 2 <= n) lo = mid;
        else hi = mid - 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public long arrangeCoins(long n) {
        long lo = 0, hi = 200_000_000L;
        while (lo < hi) {
            long mid = (lo + hi + 1) / 2;
            if (mid * (mid + 1) / 2 <= n) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long arrangeCoins(long long n) {
        long long lo = 0, hi = 200000000LL;
        while (lo < hi) {
            long long mid = (lo + hi + 1) / 2;
            if (mid * (mid + 1) / 2 <= n) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
};
''',
        "c": '''
long long arrangeCoins(long long n) {
    long long lo = 0, hi = 200000000LL;
    while (lo < hi) {
        long long mid = (lo + hi + 1) / 2;
        if (mid * (mid + 1) / 2 <= n) lo = mid;
        else hi = mid - 1;
    }
    return lo;
}
''',
        "go": '''
func arrangeCoins(n int) int {
    lo, hi := 0, 200000000
    for lo < hi {
        mid := (lo + hi + 1) / 2
        if mid*(mid+1)/2 <= n {
            lo = mid
        } else {
            hi = mid - 1
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    public long arrangeCoins(long n) {
        long lo = 0, hi = 200000000L;
        while (lo < hi) {
            long mid = (lo + hi + 1) / 2;
            if (mid * (mid + 1) / 2 <= n) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
}
''',
    },
)
