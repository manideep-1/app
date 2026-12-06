"""JavaScript contracts, part A (Add and Search Word ... Insert Interval)."""
from javascript_contracts import C

C(
    "Add and Search Word",
    starter=r"""
class WordDictionary {
    constructor() {
        // Initialize your data structure here
    }

    /**
     * @param {string} word
     * @return {void}
     */
    addWord(word) {
        // Write your code here
    }

    /**
     * @param {string} word may contain '.', which matches any single letter
     * @return {boolean}
     */
    search(word) {
        // Write your code here
        return false;
    }
}
""",
    main=r"""
const t = drvToks(data);
const dict = new WordDictionary();
const out = [];
for (let i = 0; i + 1 < t.length; i += 2) {
    if (t[i] === 'addWord') dict.addWord(t[i + 1]);
    else if (t[i] === 'search') out.push(drvB(dict.search(t[i + 1])));
}
console.log(out.length === 0 ? 'None' : out.join(' '));
""",
    solution=r"""
// Trie of characters; a '.' in a search tries every child of the current node.
// addWord O(L); search O(L) without dots, up to O(26^d * L) with d dots.
class WordDictionary {
    constructor() {
        this.root = { children: new Map(), isWord: false };
    }

    /**
     * @param {string} word
     * @return {void}
     */
    addWord(word) {
        let node = this.root;
        for (const ch of word) {
            if (!node.children.has(ch)) {
                node.children.set(ch, { children: new Map(), isWord: false });
            }
            node = node.children.get(ch);
        }
        node.isWord = true;
    }

    /**
     * @param {string} word may contain '.', which matches any single letter
     * @return {boolean}
     */
    search(word) {
        // matches(node, i): can word[i..] be read starting from node?
        const matches = (node, i) => {
            if (i === word.length) return node.isWord;
            const ch = word[i];
            if (ch === '.') {
                for (const child of node.children.values()) {
                    if (matches(child, i + 1)) return true;
                }
                return false;
            }
            const child = node.children.get(ch);
            return child !== undefined && matches(child, i + 1);
        };
        return matches(this.root, 0);
    }
}
""",
    approaches={0: r"""
// Keep every word in a list and compare the pattern with each of them.
// addWord O(1); search O(n * L) for n stored words.
class WordDictionary {
    constructor() {
        this.words = [];
    }

    /**
     * @param {string} word
     * @return {void}
     */
    addWord(word) {
        this.words.push(word);
    }

    /**
     * @param {string} word may contain '.', which matches any single letter
     * @return {boolean}
     */
    search(word) {
        for (const stored of this.words) {
            if (stored.length !== word.length) continue;
            let same = true;
            for (let i = 0; i < word.length && same; i++) {
                if (word[i] !== '.' && word[i] !== stored[i]) same = false;
            }
            if (same) return true;
        }
        return false;
    }
}
"""},
)

C(
    "Binary Tree Level Order Traversal",
    fn="binaryTreeLevelOrderTraversal",
    params=[("root", "TreeNode")],
    returns="number[][]",
    ret="[]",
    needs=("TreeNode",),
    main=r"""
console.log(drvRows(binaryTreeLevelOrderTraversal(drvTree(data))));
""",
    solution=r"""
/**
 * Breadth-first search, one level per round. Time O(n), space O(width).
 * @param {TreeNode} root
 * @return {number[][]}
 */
function binaryTreeLevelOrderTraversal(root) {
    const result = [];
    if (root === null) return result;
    let level = [root];
    while (level.length > 0) {
        const values = [];
        const next = [];
        for (const node of level) {
            values.push(node.val);
            if (node.left !== null) next.push(node.left);
            if (node.right !== null) next.push(node.right);
        }
        result.push(values);
        level = next;
    }
    return result;
}
""",
    approaches={0: r"""
/**
 * Depth-first search that carries the depth of each node and appends its value to
 * the list of that depth. Time O(n), space O(height) for the recursion.
 * @param {TreeNode} root
 * @return {number[][]}
 */
function binaryTreeLevelOrderTraversal(root) {
    const result = [];
    const visit = (node, depth) => {
        if (node === null) return;
        if (result.length === depth) result.push([]);
        result[depth].push(node.val);
        visit(node.left, depth + 1);
        visit(node.right, depth + 1);
    };
    visit(root, 0);
    return result;
}
"""},
)

C(
    "Binary Tree Maximum Path Sum",
    fn="binaryTreeMaximumPathSum",
    params=[("root", "TreeNode")],
    returns="number",
    ret="0",
    needs=("TreeNode",),
    main=r"""
console.log(binaryTreeMaximumPathSum(drvTree(data)));
""",
    solution=r"""
/**
 * Post-order DFS: every node reports the best downward path starting at it, and is also
 * tried as the highest point ("bend") of a path. Time O(n), space O(height).
 * @param {TreeNode} root
 * @return {number}
 */
function binaryTreeMaximumPathSum(root) {
    if (root === null) return 0;
    let best = root.val;
    // gain(node): largest sum of a path that starts at node and only goes down.
    const gain = (node) => {
        if (node === null) return 0;
        const left = Math.max(0, gain(node.left)); // a negative branch is simply not taken
        const right = Math.max(0, gain(node.right));
        best = Math.max(best, node.val + left + right);
        return node.val + Math.max(left, right);
    };
    gain(root);
    return best;
}
""",
    approaches={0: r"""
/**
 * Try every node as the top of the path and recompute the best downward paths of its
 * two children from scratch. Time O(n^2) on a skewed tree, space O(height).
 * @param {TreeNode} root
 * @return {number}
 */
function binaryTreeMaximumPathSum(root) {
    if (root === null) return 0;
    // Largest sum of a path that starts at node and only goes down (0 when it is not worth taking).
    const down = (node) => {
        if (node === null) return 0;
        return Math.max(0, node.val + Math.max(down(node.left), down(node.right)));
    };
    let best = -Infinity;
    const stack = [root];
    while (stack.length > 0) {
        const node = stack.pop();
        best = Math.max(best, node.val + down(node.left) + down(node.right));
        if (node.left !== null) stack.push(node.left);
        if (node.right !== null) stack.push(node.right);
    }
    return best;
}
"""},
)

C(
    "Clone Graph",
    fn="cloneGraph",
    params=[("node", "Node")],
    returns="Node",
    ret="null",
    needs=("Node",),
    main=r"""
// Input: undirected edges as "u v" pairs (a single value is a one-node graph).
// The driver clones from the first node, checks the copy is deep, and prints it back in the same form.
const t = drvToks(data);
if (t.length === 0) {
    console.log('');
    return;
}
const nodes = new Map();
for (const x of t) {
    const v = drvInt(x);
    if (!nodes.has(v)) nodes.set(v, new Node(v));
}
if (t.length >= 2) {
    for (let i = 0; i + 1 < t.length; i += 2) {
        const a = nodes.get(drvInt(t[i]));
        const b = nodes.get(drvInt(t[i + 1]));
        if (!a.neighbors.includes(b)) a.neighbors.push(b);
        if (!b.neighbors.includes(a)) b.neighbors.push(a);
    }
}
const start = nodes.get(drvInt(t[0]));
const copy = cloneGraph(start);
if (copy === null || copy === undefined) {
    console.log('null');
    return;
}
// Walk the original and the copy together: same values and neighbor order, but no shared objects.
const originals = new Set(nodes.values());
const match = new Map([[start, copy]]);
const queue = [start];
for (let head = 0; head < queue.length; head++) {
    const o = queue[head];
    const c = match.get(o);
    if (!c || originals.has(c) || c.val !== o.val || !Array.isArray(c.neighbors) || c.neighbors.length !== o.neighbors.length) {
        console.log('not a deep copy');
        return;
    }
    for (let i = 0; i < o.neighbors.length; i++) {
        const on = o.neighbors[i];
        const cn = c.neighbors[i];
        if (!match.has(on)) {
            match.set(on, cn);
            queue.push(on);
        } else if (match.get(on) !== cn) {
            console.log('not a deep copy');
            return;
        }
    }
}
console.log(data.trim());
""",
    solution=r"""
/**
 * Depth-first copy with a map from each original node to its clone, so every node is
 * created once and cycles end at the map lookup. Time O(V + E), space O(V).
 * @param {Node} node
 * @return {Node}
 */
function cloneGraph(node) {
    const clones = new Map();
    const copy = (original) => {
        if (original === null) return null;
        if (clones.has(original)) return clones.get(original);
        const clone = new Node(original.val);
        clones.set(original, clone); // register before recursing: neighbors may point back here
        for (const neighbor of original.neighbors) {
            clone.neighbors.push(copy(neighbor));
        }
        return clone;
    };
    return copy(node);
}
""",
    approaches={0: r"""
/**
 * Two passes: first collect every reachable node and create its (still unconnected) clone,
 * then wire the neighbor lists of the clones. Time O(V + E), space O(V).
 * @param {Node} node
 * @return {Node}
 */
function cloneGraph(node) {
    if (node === null) return null;
    // Pass 1: breadth-first search to find all nodes.
    const clones = new Map([[node, new Node(node.val)]]);
    const queue = [node];
    for (let head = 0; head < queue.length; head++) {
        for (const neighbor of queue[head].neighbors) {
            if (!clones.has(neighbor)) {
                clones.set(neighbor, new Node(neighbor.val));
                queue.push(neighbor);
            }
        }
    }
    // Pass 2: copy the edges.
    for (const original of queue) {
        const clone = clones.get(original);
        for (const neighbor of original.neighbors) {
            clone.neighbors.push(clones.get(neighbor));
        }
    }
    return clones.get(node);
}
"""},
)

C(
    "Combination Sum",
    fn="combinationSum",
    params=[("candidates", "number[]"), ("target", "number")],
    returns="number[][]",
    ret="[]",
    main=r"""
const candidates = drvInts(drvLine(L, 0));
const target = drvInt(drvLine(L, 1));
console.log(drvCanonicalRows(combinationSum(candidates, target), true));
""",
    solution=r"""
/**
 * Backtracking over the sorted candidates: a candidate may be reused, and the loop stops
 * as soon as a candidate is larger than what is left. Time is exponential in target/min.
 * @param {number[]} candidates
 * @param {number} target
 * @return {number[][]}
 */
function combinationSum(candidates, target) {
    const sorted = [...candidates].sort((a, b) => a - b);
    const result = [];
    const path = [];
    const search = (start, remaining) => {
        if (remaining === 0) {
            result.push([...path]);
            return;
        }
        for (let i = start; i < sorted.length; i++) {
            if (sorted[i] > remaining) break; // every later candidate is too large as well
            path.push(sorted[i]);
            search(i, remaining - sorted[i]); // i, not i + 1: the same value may be used again
            path.pop();
        }
    };
    search(0, target);
    return result;
}
""",
    approaches={0: r"""
/**
 * Plain backtracking: try every candidate from the current index on and only stop a
 * branch once its sum has passed the target. No sorting, so no early exit from the loop.
 * @param {number[]} candidates
 * @param {number} target
 * @return {number[][]}
 */
function combinationSum(candidates, target) {
    const result = [];
    const backtrack = (start, path, sum) => {
        if (sum === target) {
            result.push([...path]);
            return;
        }
        if (sum > target) return;
        for (let i = start; i < candidates.length; i++) {
            path.push(candidates[i]);
            backtrack(i, path, sum + candidates[i]);
            path.pop();
        }
    };
    backtrack(0, [], 0);
    return result;
}
"""},
)

C(
    "Count of Smaller Numbers After Self",
    fn="countOfSmallerNumbersAfterSelf",
    params=[("nums", "number[]")],
    returns="number[]",
    ret="[]",
    main=r"""
console.log(drvJoin(countOfSmallerNumbersAfterSelf(drvInts(drvLine(L, 0)))));
""",
    solution=r"""
/**
 * Merge sort on the indexes. While merging, when an element of the left half is placed,
 * every right-half element already placed is smaller and was to its right: add that count.
 * Time O(n log n), space O(n).
 * @param {number[]} nums
 * @return {number[]}
 */
function countOfSmallerNumbersAfterSelf(nums) {
    const n = nums.length;
    const counts = new Array(n).fill(0);
    let order = nums.map((_, i) => i); // indexes, sorted by value as the sort proceeds
    let buffer = new Array(n);

    const sort = (lo, hi) => {
        if (hi - lo <= 1) return;
        const mid = (lo + hi) >> 1;
        sort(lo, mid);
        sort(mid, hi);
        let i = lo;
        let j = mid;
        let k = lo;
        while (i < mid || j < hi) {
            if (j === hi || (i < mid && nums[order[i]] <= nums[order[j]])) {
                counts[order[i]] += j - mid; // right-half values already taken are smaller
                buffer[k++] = order[i++];
            } else {
                buffer[k++] = order[j++];
            }
        }
        for (let t = lo; t < hi; t++) order[t] = buffer[t];
    };

    sort(0, n);
    return counts;
}
""",
    approaches={0: r"""
/**
 * For every position count the smaller values to its right. Time O(n^2), space O(1).
 * @param {number[]} nums
 * @return {number[]}
 */
function countOfSmallerNumbersAfterSelf(nums) {
    const result = [];
    for (let i = 0; i < nums.length; i++) {
        let count = 0;
        for (let j = i + 1; j < nums.length; j++) {
            if (nums[j] < nums[i]) count++;
        }
        result.push(count);
    }
    return result;
}
"""},
)

C(
    "Course Schedule",
    fn="courseSchedule",
    params=[("numCourses", "number"), ("prerequisites", "number[][]")],
    returns="boolean",
    ret="false",
    main=r"""
// Line 1: numCourses. Line 2: the pairs "course prerequisite", flattened.
const numCourses = drvInt(drvLine(L, 0));
const prerequisites = drvPairs(drvInts(drvLine(L, 1)));
console.log(drvB(courseSchedule(numCourses, prerequisites)));
""",
    solution=r"""
/**
 * Kahn's topological sort: repeatedly take a course with no unmet prerequisite.
 * All courses can be finished exactly when every course gets taken (no cycle).
 * Time O(V + E), space O(V + E).
 * @param {number} numCourses
 * @param {number[][]} prerequisites pairs [course, prerequisite]
 * @return {boolean}
 */
function courseSchedule(numCourses, prerequisites) {
    const unlocks = Array.from({ length: numCourses }, () => []);
    const missing = new Array(numCourses).fill(0); // unmet prerequisites per course
    for (const [course, pre] of prerequisites) {
        unlocks[pre].push(course);
        missing[course]++;
    }
    const ready = [];
    for (let course = 0; course < numCourses; course++) {
        if (missing[course] === 0) ready.push(course);
    }
    let taken = 0;
    while (ready.length > 0) {
        const course = ready.pop();
        taken++;
        for (const next of unlocks[course]) {
            if (--missing[next] === 0) ready.push(next);
        }
    }
    return taken === numCourses;
}
""",
    approaches={0: r"""
/**
 * Simulate the semesters: in every round take each course whose prerequisites are all
 * done, and stop when a round takes nothing. Time O(V * (V + E)) since every round
 * rescans the whole prerequisite list.
 * @param {number} numCourses
 * @param {number[][]} prerequisites pairs [course, prerequisite]
 * @return {boolean}
 */
function courseSchedule(numCourses, prerequisites) {
    const done = new Array(numCourses).fill(false);
    let finished = 0;
    let progress = true;
    while (progress) {
        progress = false;
        for (let course = 0; course < numCourses; course++) {
            if (done[course]) continue;
            let ready = true;
            for (const [c, pre] of prerequisites) {
                if (c === course && !done[pre]) {
                    ready = false;
                    break;
                }
            }
            if (ready) {
                done[course] = true;
                finished++;
                progress = true;
            }
        }
    }
    return finished === numCourses;
}
"""},
)

C(
    "Decode Ways",
    fn="decodeWays",
    params=[("s", "string")],
    returns="number",
    ret="0",
    main=r"""
console.log(decodeWays(drvLine(L, 0).trim()));
""",
    solution=r"""
/**
 * Dynamic programming from left to right: the ways to decode a prefix are the ways of the
 * prefix one digit shorter (last digit alone, 1-9) plus those of the prefix two digits
 * shorter (last two digits, 10-26). Only the last two counts are kept. Time O(n), space O(1).
 * @param {string} s
 * @return {number}
 */
function decodeWays(s) {
    if (s.length === 0 || s[0] === '0') return 0;
    let twoBack = 1; // ways for the prefix ending two digits before
    let oneBack = 1; // ways for the prefix ending one digit before
    for (let i = 1; i < s.length; i++) {
        let ways = 0;
        if (s[i] !== '0') ways += oneBack;
        const pair = Number(s.slice(i - 1, i + 1));
        if (pair >= 10 && pair <= 26) ways += twoBack;
        twoBack = oneBack;
        oneBack = ways;
    }
    return oneBack;
}
""",
    approaches={0: r"""
/**
 * Plain recursion: at each position decode one digit, or two when they form 10-26.
 * The same suffixes are recounted many times, so the time is exponential.
 * @param {string} s
 * @return {number}
 */
function decodeWays(s) {
    if (s.length === 0) return 0;
    const count = (index) => {
        if (index === s.length) return 1;
        if (s[index] === '0') return 0; // no letter starts with 0
        let ways = count(index + 1);
        if (index + 1 < s.length && (s[index] === '1' || (s[index] === '2' && s[index + 1] <= '6'))) {
            ways += count(index + 2);
        }
        return ways;
    };
    return count(0);
}
"""},
)

C(
    "Edit Distance",
    fn="editDistance",
    params=[("word1", "string"), ("word2", "string")],
    returns="number",
    ret="0",
    main=r"""
const t = drvToks(data);
const word1 = t.length > 0 ? t[0] : '';
const word2 = t.length > 1 ? t[1] : '';
console.log(editDistance(word1, word2));
""",
    solution=r"""
/**
 * Dynamic programming over prefixes: row[j] is the distance between the current prefix of
 * word1 and the first j characters of word2. Only one row is kept. Time O(m * n), space O(n).
 * @param {string} word1
 * @param {string} word2
 * @return {number}
 */
function editDistance(word1, word2) {
    const m = word1.length;
    const n = word2.length;
    const row = Array.from({ length: n + 1 }, (_, j) => j); // empty prefix of word1: j insertions
    for (let i = 1; i <= m; i++) {
        let diagonal = row[0]; // value of row[j - 1] from the previous row
        row[0] = i;
        for (let j = 1; j <= n; j++) {
            const above = row[j];
            if (word1[i - 1] === word2[j - 1]) {
                row[j] = diagonal; // same letter: nothing to do
            } else {
                // replace (diagonal), delete from word1 (above), insert into word1 (left)
                row[j] = 1 + Math.min(diagonal, above, row[j - 1]);
            }
            diagonal = above;
        }
    }
    return row[n];
}
""",
    approaches={0: r"""
/**
 * Plain recursion over the two positions: equal letters cost nothing, otherwise try
 * insert, delete and replace. Exponential time, as the same pairs are solved repeatedly.
 * @param {string} word1
 * @param {string} word2
 * @return {number}
 */
function editDistance(word1, word2) {
    const distance = (i, j) => {
        if (i === word1.length) return word2.length - j; // insert the rest of word2
        if (j === word2.length) return word1.length - i; // delete the rest of word1
        if (word1[i] === word2[j]) return distance(i + 1, j + 1);
        const insert = distance(i, j + 1);
        const remove = distance(i + 1, j);
        const replace = distance(i + 1, j + 1);
        return 1 + Math.min(insert, remove, replace);
    };
    return distance(0, 0);
}
"""},
)

C(
    "Evaluate Reverse Polish Notation",
    fn="evaluateReversePolishNotation",
    params=[("tokens", "string[]")],
    returns="number",
    ret="0",
    main=r"""
console.log(evaluateReversePolishNotation(drvToks(data)));
""",
    solution=r"""
/**
 * One pass with a stack: numbers are pushed, an operator pops its two operands and pushes
 * the result. Division truncates toward zero. Time O(n), space O(n).
 * @param {string[]} tokens
 * @return {number}
 */
function evaluateReversePolishNotation(tokens) {
    const stack = [];
    for (const token of tokens) {
        if (token === '+' || token === '-' || token === '*' || token === '/') {
            const right = stack.pop();
            const left = stack.pop();
            if (token === '+') stack.push(left + right);
            else if (token === '-') stack.push(left - right);
            else if (token === '*') stack.push(left * right);
            else stack.push(Math.trunc(left / right));
        } else {
            stack.push(Number(token));
        }
    }
    return stack.length > 0 ? stack[stack.length - 1] : 0;
}
""",
    approaches={0: r"""
/**
 * Repeatedly find the first operator, replace it and the two values before it by the
 * result, and start again. Every reduction rescans and shifts the list: time O(n^2).
 * @param {string[]} tokens
 * @return {number}
 */
function evaluateReversePolishNotation(tokens) {
    const isOperator = (t) => t === '+' || t === '-' || t === '*' || t === '/';
    const items = tokens.map((t) => (isOperator(t) ? t : Number(t)));
    while (items.length > 1) {
        const at = items.findIndex(isOperator);
        if (at < 2) break; // malformed expression
        const left = items[at - 2];
        const right = items[at - 1];
        let value;
        if (items[at] === '+') value = left + right;
        else if (items[at] === '-') value = left - right;
        else if (items[at] === '*') value = left * right;
        else value = Math.trunc(left / right);
        items.splice(at - 2, 3, value);
    }
    return items.length > 0 ? items[0] : 0;
}
"""},
)

C(
    "Find First and Last Position of Element in Sorted Array",
    fn="findFirstAndLastPositionOfElementInSortedArray",
    params=[("nums", "number[]"), ("target", "number")],
    returns="number[]",
    ret="[-1, -1]",
    main=r"""
const nums = drvInts(drvLine(L, 0));
const target = drvInt(drvLine(L, 1));
console.log(drvJoin(findFirstAndLastPositionOfElementInSortedArray(nums, target)));
""",
    solution=r"""
/**
 * Two binary searches: the first index holding a value >= target, and the first index
 * holding a value > target (one past the last occurrence). Time O(log n), space O(1).
 * @param {number[]} nums
 * @param {number} target
 * @return {number[]}
 */
function findFirstAndLastPositionOfElementInSortedArray(nums, target) {
    // First index whose value is >= bound (nums.length when there is none).
    const lowerBound = (bound) => {
        let lo = 0;
        let hi = nums.length;
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (nums[mid] < bound) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    };
    const first = lowerBound(target);
    if (first === nums.length || nums[first] !== target) return [-1, -1];
    return [first, lowerBound(target + 1) - 1];
}
""",
    approaches={0: r"""
/**
 * Linear scan remembering the first and the last index that hold the target. Time O(n).
 * @param {number[]} nums
 * @param {number} target
 * @return {number[]}
 */
function findFirstAndLastPositionOfElementInSortedArray(nums, target) {
    let first = -1;
    let last = -1;
    for (let i = 0; i < nums.length; i++) {
        if (nums[i] === target) {
            if (first === -1) first = i;
            last = i;
        }
    }
    return [first, last];
}
"""},
)

C(
    "Find Median from Data Stream",
    starter=r"""
class MedianFinder {
    constructor() {
        // Initialize your data structure here
    }

    /**
     * @param {number} num
     * @return {void}
     */
    addNum(num) {
        // Write your code here
    }

    /**
     * @return {number}
     */
    findMedian() {
        // Write your code here
        return 0;
    }
}
""",
    main=r"""
const t = drvToks(data);
const finder = new MedianFinder();
const out = [];
let count = 0;
for (let i = 0; i < t.length; i++) {
    if (t[i] === 'addNum' && i + 1 < t.length) {
        finder.addNum(drvInt(t[++i]));
        count++;
    } else if (t[i] === 'findMedian' && count > 0) {
        out.push(drvD(finder.findMedian()));
    }
}
console.log(out.join(' '));
""",
    solution=r"""
// Binary heap ordered by `before(a, b)`: the element that goes before all others is on top.
class Heap {
    constructor(before) {
        this.items = [];
        this.before = before;
    }

    get size() {
        return this.items.length;
    }

    peek() {
        return this.items[0];
    }

    push(value) {
        const items = this.items;
        items.push(value);
        let i = items.length - 1;
        while (i > 0) {
            const parent = (i - 1) >> 1;
            if (!this.before(items[i], items[parent])) break;
            [items[i], items[parent]] = [items[parent], items[i]];
            i = parent;
        }
    }

    pop() {
        const items = this.items;
        const top = items[0];
        const last = items.pop();
        if (items.length > 0) {
            items[0] = last;
            let i = 0;
            for (;;) {
                const left = 2 * i + 1;
                const right = left + 1;
                let first = i;
                if (left < items.length && this.before(items[left], items[first])) first = left;
                if (right < items.length && this.before(items[right], items[first])) first = right;
                if (first === i) break;
                [items[i], items[first]] = [items[first], items[i]];
                i = first;
            }
        }
        return top;
    }
}

// Two heaps: a max-heap with the smaller half and a min-heap with the larger half, kept
// balanced so the median is always at the tops. addNum O(log n), findMedian O(1).
class MedianFinder {
    constructor() {
        this.low = new Heap((a, b) => a > b); // smaller half, largest on top
        this.high = new Heap((a, b) => a < b); // larger half, smallest on top
    }

    /**
     * @param {number} num
     * @return {void}
     */
    addNum(num) {
        // Pass the number through `low` so that everything in `low` stays <= everything in `high`.
        this.low.push(num);
        this.high.push(this.low.pop());
        // Keep `low` the same size as `high`, or one larger.
        if (this.high.size > this.low.size) {
            this.low.push(this.high.pop());
        }
    }

    /**
     * @return {number}
     */
    findMedian() {
        if (this.low.size > this.high.size) return this.low.peek();
        return (this.low.peek() + this.high.peek()) / 2;
    }
}
""",
    approaches={0: r"""
// Keep all numbers in a sorted array: each new number is inserted at its place.
// addNum O(n) because of the shifting, findMedian O(1).
class MedianFinder {
    constructor() {
        this.numbers = [];
    }

    /**
     * @param {number} num
     * @return {void}
     */
    addNum(num) {
        let at = this.numbers.length;
        while (at > 0 && this.numbers[at - 1] > num) at--;
        this.numbers.splice(at, 0, num);
    }

    /**
     * @return {number}
     */
    findMedian() {
        const n = this.numbers.length;
        if (n % 2 === 1) return this.numbers[(n - 1) / 2];
        return (this.numbers[n / 2 - 1] + this.numbers[n / 2]) / 2;
    }
}
"""},
)

C(
    "Find the Duplicate Number",
    fn="findTheDuplicateNumber",
    params=[("nums", "number[]")],
    returns="number",
    ret="0",
    main=r"""
console.log(findTheDuplicateNumber(drvInts(data)));
""",
    solution=r"""
/**
 * Floyd's cycle detection. Reading i -> nums[i] as "next" pointers, the repeated value is
 * where two pointers lead into the same index, i.e. the entrance of a cycle.
 * Time O(n), space O(1), and the array is not modified.
 * @param {number[]} nums
 * @return {number}
 */
function findTheDuplicateNumber(nums) {
    // Phase 1: the two walkers meet somewhere inside the cycle.
    let slow = nums[0];
    let fast = nums[0];
    do {
        slow = nums[slow];
        fast = nums[nums[fast]];
    } while (slow !== fast);
    // Phase 2: one walker restarts; walking at the same speed they meet at the cycle entrance.
    slow = nums[0];
    while (slow !== fast) {
        slow = nums[slow];
        fast = nums[fast];
    }
    return slow;
}
""",
    approaches={0: r"""
/**
 * Compare every pair of positions. Time O(n^2), space O(1).
 * @param {number[]} nums
 * @return {number}
 */
function findTheDuplicateNumber(nums) {
    for (let i = 0; i < nums.length; i++) {
        for (let j = i + 1; j < nums.length; j++) {
            if (nums[i] === nums[j]) return nums[i];
        }
    }
    return 0;
}
"""},
)

C(
    "First Bad Version",
    fn="firstBadVersion",
    params=[("n", "number")],
    returns="number",
    ret="0",
    needs=("isBadVersion",),
    main=r"""
// Line 1: n. Line 2: the first bad version (hidden behind isBadVersion).
const n = drvInt(drvLine(L, 0));
drvFirstBad = drvInt(drvLine(L, 1));
console.log(firstBadVersion(n));
""",
    solution=r"""
/**
 * Binary search for the first version where isBadVersion turns true.
 * Time O(log n) calls to the API, space O(1).
 * @param {number} n
 * @return {number}
 */
function firstBadVersion(n) {
    let lo = 1;
    let hi = n;
    while (lo < hi) {
        const mid = lo + Math.floor((hi - lo) / 2);
        if (isBadVersion(mid)) hi = mid; // mid may be the first bad one
        else lo = mid + 1; // everything up to mid is good
    }
    return lo;
}
""",
    approaches={0: r"""
/**
 * Linear scan: check the versions in order. Time O(n) calls to isBadVersion.
 * @param {number} n
 * @return {number}
 */
function firstBadVersion(n) {
    for (let version = 1; version <= n; version++) {
        if (isBadVersion(version)) return version;
    }
    return n;
}
"""},
)

C(
    "Generate Parentheses",
    fn="generateParentheses",
    params=[("n", "number")],
    returns="string[]",
    ret="[]",
    main=r"""
const res = generateParentheses(drvInt(data));
console.log(Array.isArray(res) ? res.join('\n') : '');
""",
    solution=r"""
/**
 * Backtracking that only ever builds valid prefixes: '(' while some are left,
 * ')' while it closes an open one. Time O(4^n / sqrt(n)) - the size of the output.
 * @param {number} n
 * @return {string[]}
 */
function generateParentheses(n) {
    const result = [];
    const build = (current, open, close) => {
        if (current.length === 2 * n) {
            result.push(current);
            return;
        }
        if (open < n) build(current + '(', open + 1, close);
        if (close < open) build(current + ')', open, close + 1);
    };
    build('', 0, 0);
    return result;
}
""",
    approaches={0: r"""
/**
 * Generate all 2^(2n) strings of brackets and keep the balanced ones.
 * Time O(2^(2n) * n).
 * @param {number} n
 * @return {string[]}
 */
function generateParentheses(n) {
    const isBalanced = (s) => {
        let open = 0;
        for (const ch of s) {
            open += ch === '(' ? 1 : -1;
            if (open < 0) return false;
        }
        return open === 0;
    };
    const result = [];
    const build = (current) => {
        if (current.length === 2 * n) {
            if (isBalanced(current)) result.push(current);
            return;
        }
        build(current + '(');
        build(current + ')');
    };
    build('');
    return result;
}
"""},
)

C(
    "Implement Queue using Stacks",
    starter=r"""
class MyQueue {
    constructor() {
        // Initialize your data structure here
    }

    /**
     * @param {number} x
     * @return {void}
     */
    push(x) {
        // Write your code here
    }

    /**
     * @return {number}
     */
    pop() {
        // Write your code here
        return 0;
    }

    /**
     * @return {number}
     */
    peek() {
        // Write your code here
        return 0;
    }

    /**
     * @return {boolean}
     */
    empty() {
        // Write your code here
        return true;
    }
}
""",
    main=r"""
const t = drvToks(data);
const queue = new MyQueue();
const out = [];
let size = 0;
for (let i = 0; i < t.length; i++) {
    if (t[i] === 'push') {
        if (i + 1 < t.length) {
            queue.push(drvInt(t[++i]));
            size++;
        }
    } else if (t[i] === 'peek') {
        out.push(size > 0 ? String(queue.peek()) : 'None');
    } else if (t[i] === 'pop') {
        if (size > 0) {
            out.push(String(queue.pop()));
            size--;
        } else {
            out.push('None');
        }
    }
}
console.log(out.length === 0 ? 'None' : out.join(' '));
""",
    solution=r"""
// Two stacks: pushes go to `inbox`; pops and peeks come from `outbox`, which is refilled
// (reversing the order) only when it is empty. Every element moves at most once, so each
// operation is O(1) amortized.
class MyQueue {
    constructor() {
        this.inbox = [];
        this.outbox = [];
    }

    /**
     * @param {number} x
     * @return {void}
     */
    push(x) {
        this.inbox.push(x);
    }

    /**
     * @return {number}
     */
    pop() {
        this.refill();
        return this.outbox.pop();
    }

    /**
     * @return {number}
     */
    peek() {
        this.refill();
        return this.outbox[this.outbox.length - 1];
    }

    /**
     * @return {boolean}
     */
    empty() {
        return this.inbox.length === 0 && this.outbox.length === 0;
    }

    // Move everything from inbox to outbox, but only when outbox has run dry.
    refill() {
        if (this.outbox.length === 0) {
            while (this.inbox.length > 0) {
                this.outbox.push(this.inbox.pop());
            }
        }
    }
}
""",
    approaches={0: r"""
// Two stacks, with the work done on push: the main stack always has the oldest element
// on top, so every push first moves everything aside, adds the new element at the bottom
// and moves everything back. push O(n), pop/peek O(1).
class MyQueue {
    constructor() {
        this.stack = [];
        this.helper = [];
    }

    /**
     * @param {number} x
     * @return {void}
     */
    push(x) {
        while (this.stack.length > 0) this.helper.push(this.stack.pop());
        this.stack.push(x);
        while (this.helper.length > 0) this.stack.push(this.helper.pop());
    }

    /**
     * @return {number}
     */
    pop() {
        return this.stack.pop();
    }

    /**
     * @return {number}
     */
    peek() {
        return this.stack[this.stack.length - 1];
    }

    /**
     * @return {boolean}
     */
    empty() {
        return this.stack.length === 0;
    }
}
"""},
)

C(
    "Implement Stack using Queues",
    starter=r"""
class MyStack {
    constructor() {
        // Initialize your data structure here
    }

    /**
     * @param {number} x
     * @return {void}
     */
    push(x) {
        // Write your code here
    }

    /**
     * @return {number}
     */
    pop() {
        // Write your code here
        return 0;
    }

    /**
     * @return {number}
     */
    top() {
        // Write your code here
        return 0;
    }

    /**
     * @return {boolean}
     */
    empty() {
        // Write your code here
        return true;
    }
}
""",
    main=r"""
const t = drvToks(data);
const stack = new MyStack();
const out = [];
let size = 0;
for (let i = 0; i < t.length; i++) {
    if (t[i] === 'push') {
        if (i + 1 < t.length) {
            stack.push(drvInt(t[++i]));
            size++;
        }
    } else if (t[i] === 'pop' && size > 0) {
        out.push(String(stack.pop()));
        size--;
    } else if (t[i] === 'top' && size > 0) {
        out.push(String(stack.top()));
    }
}
console.log(out.join(' '));
""",
    solution=r"""
// One queue (array used only with push at the back and shift at the front). After every
// push the older elements are rotated behind the new one, so the front of the queue is
// always the top of the stack. push O(n), pop/top O(1).
class MyStack {
    constructor() {
        this.queue = [];
    }

    /**
     * @param {number} x
     * @return {void}
     */
    push(x) {
        this.queue.push(x);
        for (let i = 0; i < this.queue.length - 1; i++) {
            this.queue.push(this.queue.shift());
        }
    }

    /**
     * @return {number}
     */
    pop() {
        return this.queue.shift();
    }

    /**
     * @return {number}
     */
    top() {
        return this.queue[0];
    }

    /**
     * @return {boolean}
     */
    empty() {
        return this.queue.length === 0;
    }
}
""",
    approaches={0: r"""
// Two queues, with the work done on pop: all elements but the last are moved to the
// second queue, the last one is the top of the stack. push O(1), pop/top O(n).
class MyStack {
    constructor() {
        this.main = [];
        this.spare = [];
    }

    /**
     * @param {number} x
     * @return {void}
     */
    push(x) {
        this.main.push(x);
    }

    /**
     * @return {number}
     */
    pop() {
        while (this.main.length > 1) this.spare.push(this.main.shift());
        const top = this.main.shift();
        [this.main, this.spare] = [this.spare, this.main];
        return top;
    }

    /**
     * @return {number}
     */
    top() {
        const top = this.pop();
        this.main.push(top); // put it back: it is again the newest element
        return top;
    }

    /**
     * @return {boolean}
     */
    empty() {
        return this.main.length === 0;
    }
}
"""},
)

C(
    "Implement Trie",
    starter=r"""
class Trie {
    constructor() {
        // Initialize your data structure here
    }

    /**
     * @param {string} word
     * @return {void}
     */
    insert(word) {
        // Write your code here
    }

    /**
     * @param {string} word
     * @return {boolean}
     */
    search(word) {
        // Write your code here
        return false;
    }

    /**
     * @param {string} prefix
     * @return {boolean}
     */
    startsWith(prefix) {
        // Write your code here
        return false;
    }
}
""",
    main=r"""
const t = drvToks(data);
const trie = new Trie();
const out = [];
for (let i = 0; i + 1 < t.length; i += 2) {
    if (t[i] === 'insert') trie.insert(t[i + 1]);
    else if (t[i] === 'search') out.push(drvB(trie.search(t[i + 1])));
    else if (t[i] === 'startsWith') out.push(drvB(trie.startsWith(t[i + 1])));
    else i--;
}
console.log(out.length === 0 ? 'None' : out.join(' '));
""",
    solution=r"""
// Prefix tree: one node per character, with a flag on the nodes where a word ends.
// insert / search / startsWith are all O(L) for a string of length L.
class Trie {
    constructor() {
        this.root = { children: new Map(), isWord: false };
    }

    /**
     * @param {string} word
     * @return {void}
     */
    insert(word) {
        let node = this.root;
        for (const ch of word) {
            if (!node.children.has(ch)) {
                node.children.set(ch, { children: new Map(), isWord: false });
            }
            node = node.children.get(ch);
        }
        node.isWord = true;
    }

    /**
     * @param {string} word
     * @return {boolean}
     */
    search(word) {
        const node = this.walk(word);
        return node !== null && node.isWord;
    }

    /**
     * @param {string} prefix
     * @return {boolean}
     */
    startsWith(prefix) {
        return this.walk(prefix) !== null;
    }

    // The node reached by reading `text` from the root, or null when the path does not exist.
    walk(text) {
        let node = this.root;
        for (const ch of text) {
            node = node.children.get(ch);
            if (node === undefined) return null;
        }
        return node;
    }
}
""",
    approaches={0: r"""
// Keep the inserted words in a list and scan it for every query.
// insert O(1); search and startsWith O(n * L) for n stored words.
class Trie {
    constructor() {
        this.words = [];
    }

    /**
     * @param {string} word
     * @return {void}
     */
    insert(word) {
        this.words.push(word);
    }

    /**
     * @param {string} word
     * @return {boolean}
     */
    search(word) {
        return this.words.includes(word);
    }

    /**
     * @param {string} prefix
     * @return {boolean}
     */
    startsWith(prefix) {
        return this.words.some((word) => word.startsWith(prefix));
    }
}
"""},
)

C(
    "Insert Interval",
    fn="insert",
    params=[("intervals", "number[][]"), ("newInterval", "number[]")],
    returns="number[][]",
    ret="[]",
    main=r"""
// Line 1: the sorted intervals, flattened ("start end start end ..."). Line 2: the new interval.
const intervals = drvPairs(drvInts(drvLine(L, 0)));
const nv = drvInts(drvLine(L, 1));
const newInterval = nv.length >= 2 ? [nv[0], nv[1]] : [0, 0];
console.log(drvRows(insert(intervals, newInterval)));
""",
    solution=r"""
/**
 * One pass over the sorted intervals: copy those that end before the new one starts, merge
 * every interval that overlaps it, then copy the rest. Time O(n), space O(n) for the result.
 * @param {number[][]} intervals sorted by start, not overlapping
 * @param {number[]} newInterval
 * @return {number[][]}
 */
function insert(intervals, newInterval) {
    const result = [];
    let [start, end] = newInterval;
    let i = 0;
    // Entirely to the left of the new interval.
    while (i < intervals.length && intervals[i][1] < start) {
        result.push(intervals[i++]);
    }
    // Overlapping: grow the new interval to cover them.
    while (i < intervals.length && intervals[i][0] <= end) {
        start = Math.min(start, intervals[i][0]);
        end = Math.max(end, intervals[i][1]);
        i++;
    }
    result.push([start, end]);
    // Entirely to the right.
    while (i < intervals.length) {
        result.push(intervals[i++]);
    }
    return result;
}
""",
    approaches={0: r"""
/**
 * Build a new list while classifying every interval: it lies completely before the new
 * interval, completely after it, or overlaps it (then it is absorbed into the new one).
 * Time O(n), space O(n).
 * @param {number[][]} intervals sorted by start, not overlapping
 * @param {number[]} newInterval
 * @return {number[][]}
 */
function insert(intervals, newInterval) {
    const result = [];
    let current = [newInterval[0], newInterval[1]];
    let placed = false;
    for (const interval of intervals) {
        if (placed || interval[1] < current[0]) {
            result.push(interval); // before the new interval, or after it was placed
        } else if (interval[0] > current[1]) {
            result.push(current, interval); // first interval behind the new one
            placed = true;
        } else {
            current = [Math.min(current[0], interval[0]), Math.max(current[1], interval[1])];
        }
    }
    if (!placed) result.push(current);
    return result;
}
"""},
)
