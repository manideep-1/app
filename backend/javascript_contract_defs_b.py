"""JavaScript contracts, part B (Invert Binary Tree ... Minimum Window Substring)."""
from javascript_contracts import C

C(
    "Invert Binary Tree",
    fn="invertBinaryTree",
    params=[("root", "TreeNode")],
    returns="TreeNode",
    ret="root",
    needs=("TreeNode",),
    main=r"""
const res = invertBinaryTree(drvTree(data));
// Printed as the values in level order (missing children are skipped).
const out = [];
const queue = res ? [res] : [];
for (let head = 0; head < queue.length && out.length < 200000; head++) {
    const n = queue[head];
    out.push(n.val);
    if (n.left) queue.push(n.left);
    if (n.right) queue.push(n.right);
}
console.log(drvJoin(out));
""",
    solution=r"""
/**
 * Recursively swap the two children of every node. Time O(n), space O(height).
 * @param {TreeNode} root
 * @return {TreeNode}
 */
function invertBinaryTree(root) {
    if (root === null) return null;
    const left = invertBinaryTree(root.left);
    root.left = invertBinaryTree(root.right);
    root.right = left;
    return root;
}
""",
    approaches={0: r"""
/**
 * Iterative version: visit the nodes level by level with a queue and swap the children
 * of each one. Time O(n), space O(width) for the queue.
 * @param {TreeNode} root
 * @return {TreeNode}
 */
function invertBinaryTree(root) {
    const queue = root === null ? [] : [root];
    for (let head = 0; head < queue.length; head++) {
        const node = queue[head];
        [node.left, node.right] = [node.right, node.left];
        if (node.left !== null) queue.push(node.left);
        if (node.right !== null) queue.push(node.right);
    }
    return root;
}
"""},
)

C(
    "Jump Game II",
    fn="jump",
    params=[("nums", "number[]")],
    returns="number",
    ret="0",
    main=r"""
console.log(jump(drvInts(drvLine(L, 0))));
""",
    solution=r"""
/**
 * Greedy, like a breadth-first search over "number of jumps": `end` is the last index
 * reachable with the jumps used so far and `farthest` the best reach of one more jump.
 * Passing `end` forces another jump. Time O(n), space O(1).
 * @param {number[]} nums
 * @return {number}
 */
function jump(nums) {
    let jumps = 0;
    let end = 0;
    let farthest = 0;
    for (let i = 0; i < nums.length - 1; i++) {
        farthest = Math.max(farthest, i + nums[i]);
        if (i === end) {
            jumps++;
            end = farthest;
        }
    }
    return jumps;
}
""",
    approaches={0: r"""
/**
 * Dynamic programming: steps[i] is the fewest jumps needed to reach index i, found by
 * trying every earlier index that can reach i. Time O(n^2), space O(n).
 * @param {number[]} nums
 * @return {number}
 */
function jump(nums) {
    const n = nums.length;
    if (n <= 1) return 0;
    const steps = new Array(n).fill(Infinity);
    steps[0] = 0;
    for (let i = 1; i < n; i++) {
        for (let j = 0; j < i; j++) {
            if (j + nums[j] >= i && steps[j] + 1 < steps[i]) {
                steps[i] = steps[j] + 1;
            }
        }
    }
    return steps[n - 1];
}
"""},
)

C(
    "K Closest Points to Origin",
    fn="kClosestPointsToOrigin",
    params=[("points", "number[][]"), ("k", "number")],
    returns="number[][]",
    ret="[]",
    main=r"""
// Line 1: the points, flattened ("x y x y ..."). Line 2: k.
let points;
let k;
if (L.length >= 2) {
    points = drvPairs(drvInts(drvLine(L, 0)));
    k = drvInt(drvLine(L, 1));
} else {
    const all = drvInts(data);
    k = all[all.length - 1];
    points = drvPairs(all.slice(0, all.length - 1));
}
const res = kClosestPointsToOrigin(points, Math.min(k, points.length));
// Any order is accepted: printed closest first (ties by x, then y).
const sorted = Array.isArray(res) ? res.slice() : [];
sorted.sort((a, b) => {
    const da = a[0] * a[0] + a[1] * a[1];
    const db = b[0] * b[0] + b[1] * b[1];
    if (da !== db) return da - db;
    return a[0] !== b[0] ? a[0] - b[0] : a[1] - b[1];
});
console.log(drvRows(sorted));
""",
    solution=r"""
/**
 * Quickselect on the squared distances: partition around a random pivot until the k
 * closest points occupy the first k positions (in any order). Average time O(n), space O(1).
 * @param {number[][]} points
 * @param {number} k
 * @return {number[][]}
 */
function kClosestPointsToOrigin(points, k) {
    const pts = points.slice();
    const dist = (p) => p[0] * p[0] + p[1] * p[1];
    let lo = 0;
    let hi = pts.length - 1;
    while (lo < hi) {
        // Three-way partition of pts[lo..hi] around the pivot distance.
        const pivot = dist(pts[lo + Math.floor(Math.random() * (hi - lo + 1))]);
        let lt = lo; // pts[lo..lt-1] are closer than the pivot
        let gt = hi; // pts[gt+1..hi] are farther
        let i = lo;
        while (i <= gt) {
            const d = dist(pts[i]);
            if (d < pivot) {
                [pts[i], pts[lt]] = [pts[lt], pts[i]];
                i++;
                lt++;
            } else if (d > pivot) {
                [pts[i], pts[gt]] = [pts[gt], pts[i]];
                gt--;
            } else {
                i++;
            }
        }
        if (k <= lt) hi = lt - 1; // the boundary is among the closer points
        else if (k > gt + 1) lo = gt + 1; // ... or among the farther ones
        else break; // the boundary falls inside the block equal to the pivot
    }
    return pts.slice(0, k);
}
""",
    approaches={0: r"""
/**
 * Sort all points by their squared distance to the origin and take the first k.
 * Time O(n log n), space O(n).
 * @param {number[][]} points
 * @param {number} k
 * @return {number[][]}
 */
function kClosestPointsToOrigin(points, k) {
    const dist = (p) => p[0] * p[0] + p[1] * p[1];
    return points
        .slice()
        .sort((a, b) => dist(a) - dist(b))
        .slice(0, k);
}
"""},
)

C(
    "Kth Largest Element in an Array",
    fn="kthLargestElementInAnArray",
    params=[("nums", "number[]"), ("k", "number")],
    returns="number",
    ret="0",
    main=r"""
// Line 1: nums. Line 2: k.
const all = drvInts(data);
const k = all[all.length - 1];
const nums = all.slice(0, all.length - 1);
console.log(kthLargestElementInAnArray(nums, k));
""",
    solution=r"""
/**
 * Quickselect: partition around a random pivot and continue only in the part that holds
 * the answer. Average time O(n), space O(n) for the working copy.
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
function kthLargestElementInAnArray(nums, k) {
    const a = nums.slice();
    const target = a.length - k; // index of the answer in ascending order
    let lo = 0;
    let hi = a.length - 1;
    while (lo < hi) {
        // Three-way partition: [lo..lt-1] < pivot, [lt..gt] == pivot, [gt+1..hi] > pivot.
        const pivot = a[lo + Math.floor(Math.random() * (hi - lo + 1))];
        let lt = lo;
        let gt = hi;
        let i = lo;
        while (i <= gt) {
            if (a[i] < pivot) {
                [a[i], a[lt]] = [a[lt], a[i]];
                i++;
                lt++;
            } else if (a[i] > pivot) {
                [a[i], a[gt]] = [a[gt], a[i]];
                gt--;
            } else {
                i++;
            }
        }
        if (target < lt) hi = lt - 1;
        else if (target > gt) lo = gt + 1;
        else return pivot;
    }
    return a[target];
}
""",
    approaches={0: r"""
/**
 * Sort in descending order and read position k - 1. Time O(n log n).
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
function kthLargestElementInAnArray(nums, k) {
    const sorted = nums.slice().sort((a, b) => b - a);
    return sorted[k - 1];
}
"""},
)

C(
    "LRU Cache",
    starter=r"""
class LRUCache {
    /**
     * @param {number} capacity
     */
    constructor(capacity) {
        // Initialize your data structure here
    }

    /**
     * @param {number} key
     * @return {number} the value, or -1 when the key is missing
     */
    get(key) {
        // Write your code here
        return -1;
    }

    /**
     * @param {number} key
     * @param {number} value
     * @return {void}
     */
    put(key, value) {
        // Write your code here
    }
}
""",
    main=r"""
// Line 1: capacity. Line 2: the operations ("put key value" / "get key").
const t = drvToks(data);
if (t.length === 0) {
    console.log('0');
    return;
}
const cache = new LRUCache(drvInt(t[0]));
const out = [];
let i = 1;
while (i < t.length) {
    if (t[i] === 'put' && i + 2 < t.length) {
        cache.put(drvInt(t[i + 1]), drvInt(t[i + 2]));
        i += 3;
    } else if (t[i] === 'get' && i + 1 < t.length) {
        out.push(String(cache.get(drvInt(t[i + 1]))));
        i += 2;
    } else {
        i++;
    }
}
console.log(out.join(' '));
""",
    solution=r"""
// Hash map + doubly linked list. The map finds a node in O(1); the list keeps the nodes
// ordered from most recently used (after head) to least recently used (before tail), and
// unlinking / relinking a node is O(1) as well. get and put are O(1).
class LRUCache {
    /**
     * @param {number} capacity
     */
    constructor(capacity) {
        this.capacity = capacity;
        this.nodes = new Map(); // key -> list node
        // Sentinels, so that linking never has to deal with an empty list.
        this.head = { key: 0, value: 0, prev: null, next: null };
        this.tail = { key: 0, value: 0, prev: this.head, next: null };
        this.head.next = this.tail;
    }

    /**
     * @param {number} key
     * @return {number} the value, or -1 when the key is missing
     */
    get(key) {
        const node = this.nodes.get(key);
        if (node === undefined) return -1;
        this.unlink(node);
        this.linkFirst(node); // reading counts as a use
        return node.value;
    }

    /**
     * @param {number} key
     * @param {number} value
     * @return {void}
     */
    put(key, value) {
        let node = this.nodes.get(key);
        if (node !== undefined) {
            node.value = value;
            this.unlink(node);
        } else {
            node = { key, value, prev: null, next: null };
            this.nodes.set(key, node);
        }
        this.linkFirst(node);
        if (this.nodes.size > this.capacity) {
            const oldest = this.tail.prev; // least recently used
            this.unlink(oldest);
            this.nodes.delete(oldest.key);
        }
    }

    unlink(node) {
        node.prev.next = node.next;
        node.next.prev = node.prev;
    }

    linkFirst(node) {
        node.next = this.head.next;
        node.prev = this.head;
        this.head.next.prev = node;
        this.head.next = node;
    }
}
""",
    approaches={0: r"""
// Keep the entries in an array ordered from least to most recently used. Finding a key
// and moving it to the end are linear scans: get and put are O(capacity).
class LRUCache {
    /**
     * @param {number} capacity
     */
    constructor(capacity) {
        this.capacity = capacity;
        this.entries = []; // [key, value] pairs, oldest first
    }

    /**
     * @param {number} key
     * @return {number} the value, or -1 when the key is missing
     */
    get(key) {
        const at = this.entries.findIndex((entry) => entry[0] === key);
        if (at === -1) return -1;
        const [entry] = this.entries.splice(at, 1);
        this.entries.push(entry); // now the most recently used
        return entry[1];
    }

    /**
     * @param {number} key
     * @param {number} value
     * @return {void}
     */
    put(key, value) {
        const at = this.entries.findIndex((entry) => entry[0] === key);
        if (at !== -1) this.entries.splice(at, 1);
        this.entries.push([key, value]);
        if (this.entries.length > this.capacity) {
            this.entries.shift(); // drop the least recently used
        }
    }
}
"""},
)

C(
    "Largest Rectangle in Histogram",
    fn="largestRectangleInHistogram",
    params=[("heights", "number[]")],
    returns="number",
    ret="0",
    main=r"""
console.log(largestRectangleInHistogram(drvInts(drvLine(L, 0))));
""",
    solution=r"""
/**
 * Monotonic stack of bar indexes with increasing heights. When a lower bar arrives, every
 * taller bar on the stack has found its right border: its rectangle spans from the bar
 * below it on the stack to the current index. Time O(n), space O(n).
 * @param {number[]} heights
 * @return {number}
 */
function largestRectangleInHistogram(heights) {
    const stack = []; // indexes; heights are increasing from bottom to top
    let best = 0;
    for (let i = 0; i <= heights.length; i++) {
        // A virtual bar lower than everything at the end flushes the stack.
        const current = i === heights.length ? -Infinity : heights[i];
        while (stack.length > 0 && heights[stack[stack.length - 1]] >= current) {
            const height = heights[stack.pop()];
            const left = stack.length > 0 ? stack[stack.length - 1] : -1;
            best = Math.max(best, height * (i - left - 1));
        }
        stack.push(i);
    }
    return best;
}
""",
    approaches={0: r"""
/**
 * Try every pair of borders, keeping the lowest bar seen while the right border moves.
 * Time O(n^2), space O(1).
 * @param {number[]} heights
 * @return {number}
 */
function largestRectangleInHistogram(heights) {
    let best = 0;
    for (let left = 0; left < heights.length; left++) {
        let lowest = heights[left];
        for (let right = left; right < heights.length; right++) {
            lowest = Math.min(lowest, heights[right]);
            best = Math.max(best, lowest * (right - left + 1));
        }
    }
    return best;
}
"""},
)

C(
    "Letter Combinations of a Phone Number",
    fn="letterCombinationsOfAPhoneNumber",
    params=[("digits", "string")],
    returns="string[]",
    ret="[]",
    main=r"""
const res = letterCombinationsOfAPhoneNumber(drvLine(L, 0).trim());
console.log(Array.isArray(res) ? res.join('\n') : '');
""",
    solution=r"""
/**
 * Backtracking: choose a letter for the current digit, recurse on the next digit.
 * Time O(4^n * n) for n digits - the size of the output.
 * @param {string} digits
 * @return {string[]}
 */
function letterCombinationsOfAPhoneNumber(digits) {
    if (digits.length === 0) return [];
    const letters = {
        2: 'abc', 3: 'def', 4: 'ghi', 5: 'jkl',
        6: 'mno', 7: 'pqrs', 8: 'tuv', 9: 'wxyz',
    };
    const result = [];
    const build = (index, current) => {
        if (index === digits.length) {
            result.push(current);
            return;
        }
        for (const letter of letters[digits[index]] || '') {
            build(index + 1, current + letter);
        }
    };
    build(0, '');
    return result;
}
""",
    approaches={0: r"""
/**
 * Iterative: start with the empty combination and, digit by digit, extend every
 * combination built so far with each letter of that digit. Keeps all partial
 * combinations in memory. Time O(4^n * n).
 * @param {string} digits
 * @return {string[]}
 */
function letterCombinationsOfAPhoneNumber(digits) {
    if (digits.length === 0) return [];
    const letters = {
        2: 'abc', 3: 'def', 4: 'ghi', 5: 'jkl',
        6: 'mno', 7: 'pqrs', 8: 'tuv', 9: 'wxyz',
    };
    let combinations = [''];
    for (const digit of digits) {
        const extended = [];
        for (const prefix of combinations) {
            for (const letter of letters[digit] || '') {
                extended.push(prefix + letter);
            }
        }
        combinations = extended;
    }
    return combinations;
}
"""},
)

C(
    "Linked List Cycle",
    fn="linkedListCycle",
    params=[("head", "ListNode")],
    returns="boolean",
    ret="false",
    needs=("ListNode",),
    main=r"""
// Line 1: node values. Line 2: index (0-based) the tail links back to, or -1 for no cycle.
const vals = drvInts(drvLine(L, 0));
const pos = L.length > 1 && drvLine(L, 1).trim() !== '' ? drvInt(drvLine(L, 1)) : -1;
const head = drvList(vals);
if (pos >= 0 && pos < vals.length) {
    let target = head;
    let tail = head;
    for (let i = 0; i < pos; i++) target = target.next;
    while (tail.next !== null) tail = tail.next;
    tail.next = target;
}
console.log(drvB(linkedListCycle(head)));
""",
    solution=r"""
/**
 * Floyd's tortoise and hare: a pointer moving two steps at a time catches up with one
 * moving a single step exactly when the list loops. Time O(n), space O(1).
 * @param {ListNode} head
 * @return {boolean}
 */
function linkedListCycle(head) {
    let slow = head;
    let fast = head;
    while (fast !== null && fast.next !== null) {
        slow = slow.next;
        fast = fast.next.next;
        if (slow === fast) return true;
    }
    return false; // fast ran off the end: no cycle
}
""",
    approaches={0: r"""
/**
 * Remember every visited node in a set; seeing a node twice means there is a cycle.
 * Time O(n), space O(n).
 * @param {ListNode} head
 * @return {boolean}
 */
function linkedListCycle(head) {
    const seen = new Set();
    for (let node = head; node !== null; node = node.next) {
        if (seen.has(node)) return true;
        seen.add(node);
    }
    return false;
}
"""},
)

C(
    "Longest Common Subsequence",
    fn="longestCommonSubsequence",
    params=[("text1", "string"), ("text2", "string")],
    returns="number",
    ret="0",
    main=r"""
const t = drvToks(data);
const text1 = t.length > 0 ? t[0] : '';
const text2 = t.length > 1 ? t[1] : '';
console.log(longestCommonSubsequence(text1, text2));
""",
    solution=r"""
/**
 * Dynamic programming over prefixes: row[j] is the LCS length of the current prefix of
 * text1 and the first j characters of text2. One row is kept. Time O(m * n), space O(n).
 * @param {string} text1
 * @param {string} text2
 * @return {number}
 */
function longestCommonSubsequence(text1, text2) {
    const n = text2.length;
    const row = new Array(n + 1).fill(0);
    for (let i = 1; i <= text1.length; i++) {
        let diagonal = 0; // row[j - 1] of the previous row
        for (let j = 1; j <= n; j++) {
            const above = row[j];
            if (text1[i - 1] === text2[j - 1]) {
                row[j] = diagonal + 1; // extend the common subsequence by this letter
            } else {
                row[j] = Math.max(above, row[j - 1]); // drop a letter from one of the texts
            }
            diagonal = above;
        }
    }
    return row[n];
}
""",
    approaches={0: r"""
/**
 * Plain recursion from the ends of both texts: equal last letters are matched, otherwise
 * drop the last letter of one text or the other. Exponential time.
 * @param {string} text1
 * @param {string} text2
 * @return {number}
 */
function longestCommonSubsequence(text1, text2) {
    const lcs = (i, j) => {
        if (i < 0 || j < 0) return 0;
        if (text1[i] === text2[j]) return 1 + lcs(i - 1, j - 1);
        return Math.max(lcs(i - 1, j), lcs(i, j - 1));
    };
    return lcs(text1.length - 1, text2.length - 1);
}
"""},
)

C(
    "Longest Consecutive Sequence",
    fn="longestConsecutive",
    params=[("nums", "number[]")],
    returns="number",
    ret="0",
    main=r"""
console.log(longestConsecutive(drvInts(data)));
""",
    solution=r"""
/**
 * Put the numbers in a set and count upwards only from the numbers that start a run
 * (those whose predecessor is missing), so each number is visited a constant number of
 * times. Time O(n), space O(n).
 * @param {number[]} nums
 * @return {number}
 */
function longestConsecutive(nums) {
    const values = new Set(nums);
    let best = 0;
    for (const value of values) {
        if (values.has(value - 1)) continue; // not the start of a run
        let end = value;
        while (values.has(end + 1)) end++;
        best = Math.max(best, end - value + 1);
    }
    return best;
}
""",
    approaches={0: r"""
/**
 * Sort the numbers and scan for the longest run where each value is one more than the
 * previous distinct value. Time O(n log n) because of the sort.
 * @param {number[]} nums
 * @return {number}
 */
function longestConsecutive(nums) {
    if (nums.length === 0) return 0;
    const sorted = nums.slice().sort((a, b) => a - b);
    let best = 1;
    let run = 1;
    for (let i = 1; i < sorted.length; i++) {
        if (sorted[i] === sorted[i - 1]) continue; // duplicates neither extend nor break a run
        run = sorted[i] === sorted[i - 1] + 1 ? run + 1 : 1;
        best = Math.max(best, run);
    }
    return best;
}
"""},
)

C(
    "Longest Increasing Subsequence",
    fn="longestIncreasingSubsequence",
    params=[("nums", "number[]")],
    returns="number",
    ret="0",
    main=r"""
console.log(longestIncreasingSubsequence(drvInts(drvLine(L, 0))));
""",
    solution=r"""
/**
 * Patience sorting: tails[len - 1] is the smallest value that can end an increasing
 * subsequence of length len. Each number replaces the first tail that is >= it (binary
 * search) or extends the list. Time O(n log n), space O(n).
 * @param {number[]} nums
 * @return {number}
 */
function longestIncreasingSubsequence(nums) {
    const tails = [];
    for (const value of nums) {
        let lo = 0;
        let hi = tails.length;
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (tails[mid] < value) lo = mid + 1;
            else hi = mid;
        }
        tails[lo] = value; // lo === tails.length appends: a longer subsequence was found
    }
    return tails.length;
}
""",
    approaches={0: r"""
/**
 * Try every subsequence: each number is either skipped or, when it is larger than the
 * last number taken, appended. Time O(2^n).
 * @param {number[]} nums
 * @return {number}
 */
function longestIncreasingSubsequence(nums) {
    // Longest increasing subsequence of nums[index..] whose values are all above `previous`.
    const longest = (index, previous) => {
        if (index === nums.length) return 0;
        let best = longest(index + 1, previous); // skip nums[index]
        if (nums[index] > previous) {
            best = Math.max(best, 1 + longest(index + 1, nums[index])); // take it
        }
        return best;
    };
    return longest(0, -Infinity);
}
"""},
)

C(
    "Longest Repeating Character Replacement",
    fn="longestRepeatingCharacterReplacement",
    params=[("s", "string"), ("k", "number")],
    returns="number",
    ret="0",
    main=r"""
const s = drvLine(L, 0);
const k = drvInt(drvLine(L, 1));
console.log(longestRepeatingCharacterReplacement(s, k));
""",
    solution=r"""
/**
 * Sliding window. A window is valid when (its length - count of its most frequent
 * character) <= k. The window never shrinks below the best size found: when it becomes
 * invalid it just slides, so `maxCount` only needs to grow. Time O(n), space O(alphabet).
 * @param {string} s
 * @param {number} k
 * @return {number}
 */
function longestRepeatingCharacterReplacement(s, k) {
    const counts = new Map();
    let left = 0;
    let maxCount = 0; // highest count of one character seen in any window so far
    let best = 0;
    for (let right = 0; right < s.length; right++) {
        const count = (counts.get(s[right]) || 0) + 1;
        counts.set(s[right], count);
        maxCount = Math.max(maxCount, count);
        if (right - left + 1 - maxCount > k) {
            counts.set(s[left], counts.get(s[left]) - 1);
            left++;
        }
        best = Math.max(best, right - left + 1);
    }
    return best;
}
""",
    approaches={0: r"""
/**
 * Check every substring: extend it from each start while counting characters, and keep
 * it when all but the most frequent character can be replaced with at most k changes.
 * Time O(n^2), space O(alphabet).
 * @param {string} s
 * @param {number} k
 * @return {number}
 */
function longestRepeatingCharacterReplacement(s, k) {
    let best = 0;
    for (let start = 0; start < s.length; start++) {
        const counts = new Map();
        let maxCount = 0;
        for (let end = start; end < s.length; end++) {
            const count = (counts.get(s[end]) || 0) + 1;
            counts.set(s[end], count);
            maxCount = Math.max(maxCount, count);
            const length = end - start + 1;
            if (length - maxCount <= k) best = Math.max(best, length);
        }
    }
    return best;
}
"""},
)

C(
    "Lowest Common Ancestor of a BST",
    fn="lowestCommonAncestorOfABst",
    params=[("root", "TreeNode"), ("p", "TreeNode"), ("q", "TreeNode")],
    returns="TreeNode",
    ret="root",
    needs=("TreeNode",),
    main=r"""
// Line 1: BST in level order. Line 2: value of p. Line 3: value of q.
const root = drvTree(drvLine(L, 0));
const pv = drvInt(drvLine(L, 1));
const qv = drvInt(drvLine(L, 2));
const p = drvFindNode(root, pv) || new TreeNode(pv);
const q = drvFindNode(root, qv) || new TreeNode(qv);
const res = lowestCommonAncestorOfABst(root, p, q);
console.log(res ? String(res.val) : 'None');
""",
    solution=r"""
/**
 * Walk down from the root: while p and q are both smaller (or both larger) than the
 * current node they lie in the same subtree, so go there. The first node that separates
 * them (or equals one of them) is the answer. Time O(height), space O(1).
 * @param {TreeNode} root
 * @param {TreeNode} p
 * @param {TreeNode} q
 * @return {TreeNode}
 */
function lowestCommonAncestorOfABst(root, p, q) {
    let node = root;
    while (node !== null) {
        if (p.val < node.val && q.val < node.val) node = node.left;
        else if (p.val > node.val && q.val > node.val) node = node.right;
        else return node;
    }
    return null;
}
""",
    approaches={0: r"""
/**
 * Record the search path from the root towards p and towards q, then return the last
 * node the two paths have in common. Time O(height), space O(height) for the paths.
 * @param {TreeNode} root
 * @param {TreeNode} p
 * @param {TreeNode} q
 * @return {TreeNode}
 */
function lowestCommonAncestorOfABst(root, p, q) {
    // Nodes visited by a BST search for `target`, starting at the root.
    const pathTo = (target) => {
        const path = [];
        let node = root;
        while (node !== null) {
            path.push(node);
            if (target.val === node.val) break;
            node = target.val < node.val ? node.left : node.right;
        }
        return path;
    };
    const pathP = pathTo(p);
    const pathQ = pathTo(q);
    let ancestor = null;
    for (let i = 0; i < pathP.length && i < pathQ.length && pathP[i] === pathQ[i]; i++) {
        ancestor = pathP[i];
    }
    return ancestor;
}
"""},
)

C(
    "Maximum Depth of Binary Tree",
    fn="maximumDepthOfBinaryTree",
    params=[("root", "TreeNode")],
    returns="number",
    ret="0",
    needs=("TreeNode",),
    main=r"""
console.log(maximumDepthOfBinaryTree(drvTree(data)));
""",
    solution=r"""
/**
 * The depth of a tree is 1 + the depth of its deeper subtree. Time O(n), space O(height).
 * @param {TreeNode} root
 * @return {number}
 */
function maximumDepthOfBinaryTree(root) {
    if (root === null) return 0;
    return 1 + Math.max(maximumDepthOfBinaryTree(root.left), maximumDepthOfBinaryTree(root.right));
}
""",
    approaches={0: r"""
/**
 * Breadth-first search counting the levels. Time O(n), space O(width) - on a wide tree
 * the queue holds far more nodes than the recursion stack of the depth-first version.
 * @param {TreeNode} root
 * @return {number}
 */
function maximumDepthOfBinaryTree(root) {
    let depth = 0;
    let level = root === null ? [] : [root];
    while (level.length > 0) {
        depth++;
        const next = [];
        for (const node of level) {
            if (node.left !== null) next.push(node.left);
            if (node.right !== null) next.push(node.right);
        }
        level = next;
    }
    return depth;
}
"""},
)

C(
    "Maximum Product of Word Lengths",
    fn="maximumProductOfWordLengths",
    params=[("words", "string[]")],
    returns="number",
    ret="0",
    main=r"""
console.log(maximumProductOfWordLengths(drvToks(data)));
""",
    solution=r"""
/**
 * Describe every word by a 26-bit mask of the letters it uses; two words share no letter
 * exactly when their masks have no bit in common. Time O(n^2 + total length), space O(n).
 * @param {string[]} words
 * @return {number}
 */
function maximumProductOfWordLengths(words) {
    const masks = words.map((word) => {
        let mask = 0;
        for (let i = 0; i < word.length; i++) {
            mask |= 1 << (word.charCodeAt(i) - 97);
        }
        return mask;
    });
    let best = 0;
    for (let i = 0; i < words.length; i++) {
        for (let j = i + 1; j < words.length; j++) {
            if ((masks[i] & masks[j]) === 0) {
                best = Math.max(best, words[i].length * words[j].length);
            }
        }
    }
    return best;
}
""",
    approaches={0: r"""
/**
 * Compare every pair of words letter by letter. Time O(n^2 * L) for words of length L.
 * @param {string[]} words
 * @return {number}
 */
function maximumProductOfWordLengths(words) {
    const shareLetter = (a, b) => {
        const letters = new Set(a);
        for (const ch of b) {
            if (letters.has(ch)) return true;
        }
        return false;
    };
    let best = 0;
    for (let i = 0; i < words.length; i++) {
        for (let j = i + 1; j < words.length; j++) {
            if (!shareLetter(words[i], words[j])) {
                best = Math.max(best, words[i].length * words[j].length);
            }
        }
    }
    return best;
}
"""},
)

C(
    "Maximum XOR of Two Numbers in an Array",
    fn="maximumXorOfTwoNumbersInAnArray",
    params=[("nums", "number[]")],
    returns="number",
    ret="0",
    main=r"""
console.log(maximumXorOfTwoNumbersInAnArray(drvInts(drvLine(L, 0))));
""",
    solution=r"""
/**
 * Build the answer bit by bit from the highest bit. With the prefixes (top bits) of all
 * numbers in a set, the next bit of the answer can be 1 exactly when two prefixes XOR to
 * the wanted value: a ^ b = want  <=>  a ^ want = b. Time O(31 * n), space O(n).
 * @param {number[]} nums
 * @return {number}
 */
function maximumXorOfTwoNumbersInAnArray(nums) {
    let best = 0;
    let mask = 0;
    for (let bit = 30; bit >= 0; bit--) {
        mask |= 1 << bit;
        const prefixes = new Set();
        for (const value of nums) prefixes.add(value & mask);
        const want = best | (1 << bit); // the answer so far, with this bit switched on
        for (const prefix of prefixes) {
            if (prefixes.has(prefix ^ want)) {
                best = want;
                break;
            }
        }
    }
    return best;
}
""",
    approaches={0: r"""
/**
 * XOR every pair and keep the largest result. Time O(n^2), space O(1).
 * @param {number[]} nums
 * @return {number}
 */
function maximumXorOfTwoNumbersInAnArray(nums) {
    let best = 0;
    for (let i = 0; i < nums.length; i++) {
        for (let j = i + 1; j < nums.length; j++) {
            best = Math.max(best, nums[i] ^ nums[j]);
        }
    }
    return best;
}
"""},
)

C(
    "Merge Intervals",
    fn="merge",
    params=[("intervals", "number[][]")],
    returns="number[][]",
    ret="[]",
    main=r"""
// The intervals, flattened: "start end start end ...".
console.log(drvRows(merge(drvPairs(drvInts(data)))));
""",
    solution=r"""
/**
 * Sort by start; then an interval either overlaps the last merged one (extend it) or
 * starts a new one. Time O(n log n), space O(n).
 * @param {number[][]} intervals
 * @return {number[][]}
 */
function merge(intervals) {
    const sorted = intervals.map(([start, end]) => [start, end]).sort((a, b) => a[0] - b[0]);
    const merged = [];
    for (const interval of sorted) {
        const last = merged[merged.length - 1];
        if (last !== undefined && interval[0] <= last[1]) {
            last[1] = Math.max(last[1], interval[1]);
        } else {
            merged.push(interval);
        }
    }
    return merged;
}
""",
    approaches={0: r"""
/**
 * Without sorting first: add the intervals one by one, each time absorbing every interval
 * of the result that overlaps the new one. Time O(n^2).
 * @param {number[][]} intervals
 * @return {number[][]}
 */
function merge(intervals) {
    let merged = [];
    for (const [s, e] of intervals) {
        let start = s;
        let end = e;
        const kept = [];
        for (const other of merged) {
            if (other[0] <= end && start <= other[1]) {
                start = Math.min(start, other[0]);
                end = Math.max(end, other[1]);
            } else {
                kept.push(other);
            }
        }
        kept.push([start, end]);
        merged = kept;
    }
    return merged.sort((a, b) => a[0] - b[0]);
}
"""},
)

C(
    "Merge Two Sorted Lists",
    fn="mergeTwoLists",
    params=[("l1", "ListNode"), ("l2", "ListNode")],
    returns="ListNode",
    ret="null",
    needs=("ListNode",),
    main=r"""
// Line 1: first sorted list. Line 2: second sorted list.
const l1 = drvList(drvInts(drvLine(L, 0)));
const l2 = drvList(drvInts(drvLine(L, 1)));
console.log(drvListStr(mergeTwoLists(l1, l2)));
""",
    solution=r"""
/**
 * Splice the nodes together behind a dummy head, always taking the smaller front node.
 * Time O(m + n), space O(1) - no new nodes are created.
 * @param {ListNode} l1
 * @param {ListNode} l2
 * @return {ListNode}
 */
function mergeTwoLists(l1, l2) {
    const dummy = new ListNode(0);
    let tail = dummy;
    while (l1 !== null && l2 !== null) {
        if (l1.val <= l2.val) {
            tail.next = l1;
            l1 = l1.next;
        } else {
            tail.next = l2;
            l2 = l2.next;
        }
        tail = tail.next;
    }
    tail.next = l1 !== null ? l1 : l2; // at most one list still has nodes
    return dummy.next;
}
""",
    approaches={0: r"""
/**
 * Copy all values into an array, sort it and build a new list. Ignores that the inputs
 * are already sorted. Time O((m + n) log(m + n)), space O(m + n).
 * @param {ListNode} l1
 * @param {ListNode} l2
 * @return {ListNode}
 */
function mergeTwoLists(l1, l2) {
    const values = [];
    for (let node = l1; node !== null; node = node.next) values.push(node.val);
    for (let node = l2; node !== null; node = node.next) values.push(node.val);
    values.sort((a, b) => a - b);
    const dummy = new ListNode(0);
    let tail = dummy;
    for (const value of values) {
        tail.next = new ListNode(value);
        tail = tail.next;
    }
    return dummy.next;
}
"""},
)

C(
    "Merge k Sorted Lists",
    fn="mergeKSortedLists",
    params=[("lists", "ListNode[]")],
    returns="ListNode",
    ret="null",
    needs=("ListNode",),
    main=r"""
// Line 1: k. Next k lines: one sorted list per line.
const k = drvInt(drvLine(L, 0));
const lists = [];
for (let i = 0; i < k; i++) lists.push(drvList(drvInts(drvLine(L, i + 1))));
console.log(drvListStr(mergeKSortedLists(lists)));
""",
    solution=r"""
/**
 * Divide and conquer: merge the lists in pairs, halving their number every round, so
 * each node takes part in O(log k) merges. Time O(N log k), space O(1) besides the array.
 * @param {ListNode[]} lists
 * @return {ListNode}
 */
function mergeKSortedLists(lists) {
    const mergeTwo = (a, b) => {
        const dummy = new ListNode(0);
        let tail = dummy;
        while (a !== null && b !== null) {
            if (a.val <= b.val) {
                tail.next = a;
                a = a.next;
            } else {
                tail.next = b;
                b = b.next;
            }
            tail = tail.next;
        }
        tail.next = a !== null ? a : b;
        return dummy.next;
    };

    if (lists.length === 0) return null;
    let round = lists.slice();
    while (round.length > 1) {
        const next = [];
        for (let i = 0; i < round.length; i += 2) {
            next.push(i + 1 < round.length ? mergeTwo(round[i], round[i + 1]) : round[i]);
        }
        round = next;
    }
    return round[0];
}
""",
    approaches={0: r"""
/**
 * Collect every value, sort them all and build one new list.
 * Time O(N log N) for N nodes in total, space O(N).
 * @param {ListNode[]} lists
 * @return {ListNode}
 */
function mergeKSortedLists(lists) {
    const values = [];
    for (const head of lists) {
        for (let node = head; node !== null; node = node.next) values.push(node.val);
    }
    values.sort((a, b) => a - b);
    const dummy = new ListNode(0);
    let tail = dummy;
    for (const value of values) {
        tail.next = new ListNode(value);
        tail = tail.next;
    }
    return dummy.next;
}
"""},
)

C(
    "Min Stack",
    starter=r"""
class MinStack {
    constructor() {
        // Initialize your data structure here
    }

    /**
     * @param {number} val
     * @return {void}
     */
    push(val) {
        // Write your code here
    }

    /**
     * @return {void}
     */
    pop() {
        // Write your code here
    }

    /**
     * @return {number}
     */
    top() {
        // Write your code here
        return 0;
    }

    /**
     * @return {number}
     */
    getMin() {
        // Write your code here
        return 0;
    }
}
""",
    main=r"""
const t = drvToks(data);
const stack = new MinStack();
const out = [];
let size = 0;
for (let i = 0; i < t.length; i++) {
    if (t[i] === 'push') {
        if (i + 1 < t.length) {
            stack.push(drvInt(t[++i]));
            size++;
        }
    } else if (t[i] === 'pop') {
        if (size > 0) {
            stack.pop();
            size--;
        }
    } else if (t[i] === 'top') {
        if (size > 0) out.push(String(stack.top()));
    } else if (t[i] === 'getMin') {
        if (size > 0) out.push(String(stack.getMin()));
    }
}
console.log(out.join(' '));
""",
    solution=r"""
// Every entry stores its value together with the minimum of the stack at the moment it
// was pushed, so the current minimum is always on top. All operations are O(1).
class MinStack {
    constructor() {
        this.entries = []; // [value, minimum of this entry and everything below it]
    }

    /**
     * @param {number} val
     * @return {void}
     */
    push(val) {
        const min = this.entries.length === 0 ? val : Math.min(val, this.getMin());
        this.entries.push([val, min]);
    }

    /**
     * @return {void}
     */
    pop() {
        this.entries.pop();
    }

    /**
     * @return {number}
     */
    top() {
        return this.entries[this.entries.length - 1][0];
    }

    /**
     * @return {number}
     */
    getMin() {
        return this.entries[this.entries.length - 1][1];
    }
}
""",
    approaches={0: r"""
// A plain stack; getMin scans all elements. push/pop/top O(1), getMin O(n).
class MinStack {
    constructor() {
        this.values = [];
    }

    /**
     * @param {number} val
     * @return {void}
     */
    push(val) {
        this.values.push(val);
    }

    /**
     * @return {void}
     */
    pop() {
        this.values.pop();
    }

    /**
     * @return {number}
     */
    top() {
        return this.values[this.values.length - 1];
    }

    /**
     * @return {number}
     */
    getMin() {
        let min = this.values[0];
        for (const value of this.values) {
            if (value < min) min = value;
        }
        return min;
    }
}
"""},
)

C(
    "Minimum Path Sum",
    fn="minPathSum",
    params=[("grid", "number[][]")],
    returns="number",
    ret="0",
    main=r"""
// Line 1: rows. Line 2: columns. Then the grid, one row per line.
const m = drvInt(drvLine(L, 0));
console.log(minPathSum(drvMatrix(L, 2, 2 + m)));
""",
    solution=r"""
/**
 * Dynamic programming row by row: best[c] is the cheapest path to column c of the current
 * row, coming from above (old best[c]) or from the left (best[c - 1]).
 * Time O(m * n), space O(n).
 * @param {number[][]} grid
 * @return {number}
 */
function minPathSum(grid) {
    if (grid.length === 0 || grid[0].length === 0) return 0;
    const cols = grid[0].length;
    const best = new Array(cols).fill(Infinity);
    best[0] = 0;
    for (const row of grid) {
        best[0] += row[0]; // first column: only reachable from above
        for (let c = 1; c < cols; c++) {
            best[c] = Math.min(best[c], best[c - 1]) + row[c];
        }
    }
    return best[cols - 1];
}
""",
    approaches={0: r"""
/**
 * Plain recursion: the cheapest path from a cell is its value plus the cheaper of the
 * paths from the cell below and the cell to the right. Exponential time.
 * @param {number[][]} grid
 * @return {number}
 */
function minPathSum(grid) {
    if (grid.length === 0 || grid[0].length === 0) return 0;
    const rows = grid.length;
    const cols = grid[0].length;
    const cheapest = (r, c) => {
        if (r >= rows || c >= cols) return Infinity; // outside the grid
        if (r === rows - 1 && c === cols - 1) return grid[r][c];
        return grid[r][c] + Math.min(cheapest(r + 1, c), cheapest(r, c + 1));
    };
    return cheapest(0, 0);
}
"""},
)

C(
    "Minimum Window Substring",
    fn="minimumWindowSubstring",
    params=[("s", "string"), ("t", "string")],
    returns="string",
    ret="''",
    main=r"""
const tk = drvToks(data);
const s = tk.length > 0 ? tk[0] : '';
const t = tk.length > 1 ? tk[1] : '';
console.log(minimumWindowSubstring(s, t));
""",
    solution=r"""
/**
 * Sliding window. `need` holds how many of each character the window still lacks and
 * `missing` the total; grow the window on the right until nothing is missing, then shrink
 * it from the left while it stays complete. Time O(|s| + |t|), space O(alphabet).
 * @param {string} s
 * @param {string} t
 * @return {string}
 */
function minimumWindowSubstring(s, t) {
    if (t.length === 0 || s.length < t.length) return '';
    const need = new Map();
    for (const ch of t) need.set(ch, (need.get(ch) || 0) + 1);
    let missing = t.length;
    let bestStart = 0;
    let bestLength = Infinity;
    let left = 0;
    for (let right = 0; right < s.length; right++) {
        const ch = s[right];
        if (need.has(ch)) {
            if (need.get(ch) > 0) missing--;
            need.set(ch, need.get(ch) - 1); // negative: the window has spare copies
        }
        while (missing === 0) {
            if (right - left + 1 < bestLength) {
                bestStart = left;
                bestLength = right - left + 1;
            }
            const out = s[left++];
            if (need.has(out)) {
                need.set(out, need.get(out) + 1);
                if (need.get(out) > 0) missing++; // the window just lost a required character
            }
        }
    }
    return bestLength === Infinity ? '' : s.substr(bestStart, bestLength);
}
""",
    approaches={0: r"""
/**
 * Check every substring, shortest result wins: for each start extend the end and count
 * the characters until the substring covers t. Time O(|s|^2).
 * @param {string} s
 * @param {string} t
 * @return {string}
 */
function minimumWindowSubstring(s, t) {
    if (t.length === 0) return '';
    const required = new Map();
    for (const ch of t) required.set(ch, (required.get(ch) || 0) + 1);
    let best = '';
    for (let start = 0; start < s.length; start++) {
        const need = new Map(required);
        let missing = t.length;
        for (let end = start; end < s.length; end++) {
            const ch = s[end];
            if ((need.get(ch) || 0) > 0) missing--;
            if (need.has(ch)) need.set(ch, need.get(ch) - 1);
            if (missing === 0) {
                // The shortest window for this start; later ends are only longer.
                if (best === '' || end - start + 1 < best.length) {
                    best = s.slice(start, end + 1);
                }
                break;
            }
        }
    }
    return best;
}
"""},
)
