"""JavaScript contracts, part D (Search a 2D Matrix ... Word Search II)."""
from javascript_contracts import C

C(
    "Search a 2D Matrix",
    fn="searchA2dMatrix",
    params=[("matrix", "number[][]"), ("target", "number")],
    returns="boolean",
    ret="false",
    main=r"""
// One matrix row per line; the last line is the target.
const matrix = drvMatrix(L, 0, L.length - 1);
const target = drvInt(drvLine(L, L.length - 1));
console.log(drvB(searchA2dMatrix(matrix, target)));
""",
    solution=r"""
/**
 * Rows are sorted and each row starts after the previous one ends, so the matrix read row
 * by row is one sorted array of m * n values: binary search it, converting an index to
 * (row, column) with a division. Time O(log(m * n)), space O(1).
 * @param {number[][]} matrix
 * @param {number} target
 * @return {boolean}
 */
function searchA2dMatrix(matrix, target) {
    if (matrix.length === 0 || matrix[0].length === 0) return false;
    const m = matrix.length;
    const n = matrix[0].length;
    let lo = 0;
    let hi = m * n - 1;
    while (lo <= hi) {
        const mid = lo + Math.floor((hi - lo) / 2);
        const value = matrix[Math.floor(mid / n)][mid % n];
        if (value === target) return true;
        if (value < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return false;
}
""",
    approaches={0: r"""
/**
 * Look at every cell. Time O(m * n), space O(1).
 * @param {number[][]} matrix
 * @param {number} target
 * @return {boolean}
 */
function searchA2dMatrix(matrix, target) {
    for (const row of matrix) {
        for (const value of row) {
            if (value === target) return true;
        }
    }
    return false;
}
"""},
)

C(
    "Search a 2D Matrix II",
    fn="searchA2dMatrixIi",
    params=[("matrix", "number[][]"), ("target", "number")],
    returns="boolean",
    ret="false",
    main=r"""
// One matrix row per line; the last line is the target.
const matrix = drvMatrix(L, 0, L.length - 1);
const target = drvInt(drvLine(L, L.length - 1));
console.log(drvB(searchA2dMatrixIi(matrix, target)));
""",
    solution=r"""
/**
 * Staircase search from the top-right corner: everything to the left is smaller and
 * everything below is larger, so each comparison discards a whole column or a whole row.
 * Time O(m + n), space O(1).
 * @param {number[][]} matrix
 * @param {number} target
 * @return {boolean}
 */
function searchA2dMatrixIi(matrix, target) {
    if (matrix.length === 0 || matrix[0].length === 0) return false;
    let row = 0;
    let col = matrix[0].length - 1;
    while (row < matrix.length && col >= 0) {
        const value = matrix[row][col];
        if (value === target) return true;
        if (value > target) col--; // the rest of this column is even larger
        else row++; // the rest of this row is even smaller
    }
    return false;
}
""",
    approaches={0: r"""
/**
 * Look at every cell. Time O(m * n), space O(1).
 * @param {number[][]} matrix
 * @param {number} target
 * @return {boolean}
 */
function searchA2dMatrixIi(matrix, target) {
    for (const row of matrix) {
        for (const value of row) {
            if (value === target) return true;
        }
    }
    return false;
}
"""},
)

C(
    "Serialize and Deserialize Binary Tree",
    needs=("TreeNode",),
    starter=r"""
class Codec {
    /**
     * Encodes a tree to a single string.
     * @param {TreeNode} root
     * @return {string}
     */
    serialize(root) {
        // Write your code here
        return '';
    }

    /**
     * Decodes your encoded data to a tree.
     * @param {string} data
     * @return {TreeNode}
     */
    deserialize(data) {
        // Write your code here
        return null;
    }
}
""",
    main=r"""
// The driver runs deserialize(serialize(tree)) and prints the resulting tree in level order.
const root = drvTree(data);
const codec = new Codec();
const copy = new Codec().deserialize(codec.serialize(root));
const out = drvTreeStr(copy);
console.log(out === '' ? '[]' : out);
""",
    solution=r"""
// Preorder traversal with a marker for every missing child. Because the markers pin down
// the shape, reading the tokens back in the same order rebuilds the tree unambiguously.
// Both directions are O(n) time and space.
class Codec {
    /**
     * Encodes a tree to a single string.
     * @param {TreeNode} root
     * @return {string}
     */
    serialize(root) {
        const parts = [];
        const write = (node) => {
            if (node === null) {
                parts.push('#');
                return;
            }
            parts.push(String(node.val));
            write(node.left);
            write(node.right);
        };
        write(root);
        return parts.join(',');
    }

    /**
     * Decodes your encoded data to a tree.
     * @param {string} data
     * @return {TreeNode}
     */
    deserialize(data) {
        const parts = data.split(',');
        let next = 0;
        const read = () => {
            const token = parts[next++];
            if (token === undefined || token === '#' || token === '') return null;
            const node = new TreeNode(Number(token));
            node.left = read();
            node.right = read();
            return node;
        };
        return read();
    }
}
""",
    approaches={0: r"""
// Level order (breadth-first) encoding: every node is written followed, later in the
// queue order, by its two children, with '#' for a missing child. Decoding walks the
// tokens with a queue of parents waiting for their children. O(n) time, O(n) space.
class Codec {
    /**
     * Encodes a tree to a single string.
     * @param {TreeNode} root
     * @return {string}
     */
    serialize(root) {
        if (root === null) return '';
        const parts = [];
        const queue = [root];
        for (let head = 0; head < queue.length; head++) {
            const node = queue[head];
            if (node === null) {
                parts.push('#');
                continue;
            }
            parts.push(String(node.val));
            queue.push(node.left, node.right);
        }
        return parts.join(',');
    }

    /**
     * Decodes your encoded data to a tree.
     * @param {string} data
     * @return {TreeNode}
     */
    deserialize(data) {
        if (data === '') return null;
        const parts = data.split(',');
        const root = new TreeNode(Number(parts[0]));
        const queue = [root];
        let next = 1;
        for (let head = 0; head < queue.length && next < parts.length; head++) {
            const parent = queue[head];
            if (parts[next] !== '#') {
                parent.left = new TreeNode(Number(parts[next]));
                queue.push(parent.left);
            }
            next++;
            if (next < parts.length && parts[next] !== '#') {
                parent.right = new TreeNode(Number(parts[next]));
                queue.push(parent.right);
            }
            next++;
        }
        return root;
    }
}
"""},
)

C(
    "Set Matrix Zeroes",
    fn="setMatrixZeroes",
    params=[("matrix", "number[][]")],
    returns="void",
    main=r"""
// Line 1: "rows cols". Then the matrix. Modify in place; the driver prints the matrix afterwards.
const rows = drvInts(drvLine(L, 0))[0];
const matrix = drvMatrix(L, 1, 1 + rows);
setMatrixZeroes(matrix);
console.log(drvRows(matrix));
""",
    solution=r"""
/**
 * Use the first row and the first column as the markers: a zero at (r, c) is recorded as
 * matrix[r][0] = 0 and matrix[0][c] = 0. Two flags remember whether the first row and
 * column themselves have to be cleared. Time O(m * n), extra space O(1).
 * @param {number[][]} matrix
 * @return {void} Do not return anything, modify matrix in-place instead.
 */
function setMatrixZeroes(matrix) {
    const rows = matrix.length;
    const cols = rows > 0 ? matrix[0].length : 0;
    if (rows === 0 || cols === 0) return;
    const firstRowZero = matrix[0].includes(0);
    let firstColZero = false;
    for (let r = 0; r < rows; r++) {
        if (matrix[r][0] === 0) firstColZero = true;
    }
    // Record the zeroes of the inner cells in the first row / column.
    for (let r = 1; r < rows; r++) {
        for (let c = 1; c < cols; c++) {
            if (matrix[r][c] === 0) {
                matrix[r][0] = 0;
                matrix[0][c] = 0;
            }
        }
    }
    // Clear the inner cells according to the markers.
    for (let r = 1; r < rows; r++) {
        for (let c = 1; c < cols; c++) {
            if (matrix[r][0] === 0 || matrix[0][c] === 0) matrix[r][c] = 0;
        }
    }
    // Finally the first row and column themselves.
    if (firstRowZero) matrix[0].fill(0);
    if (firstColZero) {
        for (let r = 0; r < rows; r++) matrix[r][0] = 0;
    }
}
""",
    approaches={0: r"""
/**
 * First pass: remember the rows and columns that contain a zero in two sets.
 * Second pass: clear every cell in one of those rows or columns.
 * Time O(m * n), extra space O(m + n).
 * @param {number[][]} matrix
 * @return {void} Do not return anything, modify matrix in-place instead.
 */
function setMatrixZeroes(matrix) {
    const zeroRows = new Set();
    const zeroCols = new Set();
    for (let r = 0; r < matrix.length; r++) {
        for (let c = 0; c < matrix[r].length; c++) {
            if (matrix[r][c] === 0) {
                zeroRows.add(r);
                zeroCols.add(c);
            }
        }
    }
    for (let r = 0; r < matrix.length; r++) {
        for (let c = 0; c < matrix[r].length; c++) {
            if (zeroRows.has(r) || zeroCols.has(c)) matrix[r][c] = 0;
        }
    }
}
"""},
)

C(
    "Sliding Window Maximum",
    fn="slidingWindowMaximum",
    params=[("nums", "number[]"), ("k", "number")],
    returns="number[]",
    ret="[]",
    main=r"""
const nums = drvInts(drvLine(L, 0));
const k = drvInt(drvLine(L, 1));
console.log(drvJoin(slidingWindowMaximum(nums, k)));
""",
    solution=r"""
/**
 * Monotonic deque of indexes whose values are decreasing: the front is always the maximum
 * of the window. A new value removes every smaller value behind it (they can never be a
 * maximum again), and the front leaves when it slides out. Time O(n), space O(k).
 * @param {number[]} nums
 * @param {number} k
 * @return {number[]}
 */
function slidingWindowMaximum(nums, k) {
    const result = [];
    const deque = []; // indexes; `front` is where the live part of the array starts
    let front = 0;
    for (let i = 0; i < nums.length; i++) {
        while (deque.length > front && nums[deque[deque.length - 1]] <= nums[i]) deque.pop();
        deque.push(i);
        if (deque[front] <= i - k) front++; // the old maximum left the window
        if (i >= k - 1) result.push(nums[deque[front]]);
    }
    return result;
}
""",
    approaches={0: r"""
/**
 * Scan each window for its maximum. Time O(n * k), space O(1) besides the output.
 * @param {number[]} nums
 * @param {number} k
 * @return {number[]}
 */
function slidingWindowMaximum(nums, k) {
    const result = [];
    for (let start = 0; start + k <= nums.length; start++) {
        let max = nums[start];
        for (let i = start + 1; i < start + k; i++) {
            if (nums[i] > max) max = nums[i];
        }
        result.push(max);
    }
    return result;
}
"""},
)

C(
    "Spiral Matrix",
    fn="spiralMatrix",
    params=[("matrix", "number[][]")],
    returns="number[]",
    ret="[]",
    main=r"""
// Line 1: "rows cols". Then the matrix, one row per line.
const dims = drvInts(drvLine(L, 0));
let matrix = drvMatrix(L, 1, 1 + dims[0]);
if (dims.length > 1) matrix = matrix.map((row) => row.slice(0, dims[1]));
console.log(drvJoin(spiralMatrix(matrix)));
""",
    solution=r"""
/**
 * Keep the four borders of the part not yet visited; walk along the top row, the right
 * column, the bottom row and the left column, moving each border inwards after its walk.
 * Time O(m * n), space O(1) besides the output.
 * @param {number[][]} matrix
 * @return {number[]}
 */
function spiralMatrix(matrix) {
    const result = [];
    if (matrix.length === 0 || matrix[0].length === 0) return result;
    let top = 0;
    let bottom = matrix.length - 1;
    let left = 0;
    let right = matrix[0].length - 1;
    while (top <= bottom && left <= right) {
        for (let c = left; c <= right; c++) result.push(matrix[top][c]);
        top++;
        for (let r = top; r <= bottom; r++) result.push(matrix[r][right]);
        right--;
        if (top <= bottom) {
            for (let c = right; c >= left; c--) result.push(matrix[bottom][c]);
            bottom--;
        }
        if (left <= right) {
            for (let r = bottom; r >= top; r--) result.push(matrix[r][left]);
            left++;
        }
    }
    return result;
}
""",
    approaches={0: r"""
/**
 * Simulate the walk: keep moving in the current direction and turn clockwise whenever the
 * next cell is outside the matrix or already visited. Time O(m * n), space O(m * n) for
 * the visited table.
 * @param {number[][]} matrix
 * @return {number[]}
 */
function spiralMatrix(matrix) {
    const rows = matrix.length;
    const cols = rows > 0 ? matrix[0].length : 0;
    const visited = Array.from({ length: rows }, () => new Array(cols).fill(false));
    const moves = [[0, 1], [1, 0], [0, -1], [-1, 0]]; // right, down, left, up
    const result = [];
    let r = 0;
    let c = 0;
    let direction = 0;
    for (let step = 0; step < rows * cols; step++) {
        result.push(matrix[r][c]);
        visited[r][c] = true;
        let nr = r + moves[direction][0];
        let nc = c + moves[direction][1];
        if (nr < 0 || nr >= rows || nc < 0 || nc >= cols || visited[nr][nc]) {
            direction = (direction + 1) % 4;
            nr = r + moves[direction][0];
            nc = c + moves[direction][1];
        }
        r = nr;
        c = nc;
    }
    return result;
}
"""},
)

C(
    "Subarray Sum Equals K",
    fn="subarraySumEqualsK",
    params=[("nums", "number[]"), ("k", "number")],
    returns="number",
    ret="0",
    main=r"""
const nums = drvInts(drvLine(L, 0));
const k = drvInt(drvLine(L, 1));
console.log(subarraySumEqualsK(nums, k));
""",
    solution=r"""
/**
 * Prefix sums with a hash map: a subarray ending here sums to k exactly when some earlier
 * prefix equals (current prefix - k). The map counts how often each prefix sum occurred.
 * Time O(n), space O(n).
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
function subarraySumEqualsK(nums, k) {
    const seen = new Map([[0, 1]]); // the empty prefix
    let prefix = 0;
    let count = 0;
    for (const value of nums) {
        prefix += value;
        count += seen.get(prefix - k) || 0;
        seen.set(prefix, (seen.get(prefix) || 0) + 1);
    }
    return count;
}
""",
    approaches={0: r"""
/**
 * Try every start and extend the subarray while keeping a running sum.
 * Time O(n^2), space O(1).
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
function subarraySumEqualsK(nums, k) {
    let count = 0;
    for (let start = 0; start < nums.length; start++) {
        let sum = 0;
        for (let end = start; end < nums.length; end++) {
            sum += nums[end];
            if (sum === k) count++;
        }
    }
    return count;
}
"""},
)

C(
    "Subsets",
    fn="subsets",
    params=[("nums", "number[]")],
    returns="number[][]",
    ret="[]",
    main=r"""
// Any order is accepted. Each subset is printed in the order its values appear in the input.
const nums = drvInts(data);
const position = new Map();
nums.forEach((v, i) => {
    if (!position.has(v)) position.set(v, i);
});
const pos = (v) => (position.has(v) ? position.get(v) : 0);
const res = subsets(nums);
const keyed = (Array.isArray(res) ? res : []).map((s) => {
    const c = Array.from(s).sort((a, b) => pos(a) - pos(b));
    // Canonical order: by the bitmask of chosen positions (empty set first).
    const chosen = new Set(c.map(pos));
    let mask = 0;
    for (const p of chosen) mask += 2 ** p;
    return [mask, c];
});
keyed.sort((a, b) => a[0] - b[0]);
console.log(drvRows(keyed.map((entry) => entry[1])));
""",
    solution=r"""
/**
 * Backtracking: every recursion level decides which element comes next, and each partial
 * selection is itself a subset. Time O(n * 2^n), space O(n) besides the output.
 * @param {number[]} nums
 * @return {number[][]}
 */
function subsets(nums) {
    const result = [];
    const current = [];
    const extend = (start) => {
        result.push(current.slice());
        for (let i = start; i < nums.length; i++) {
            current.push(nums[i]);
            extend(i + 1);
            current.pop();
        }
    };
    extend(0);
    return result;
}
""",
    approaches={0: r"""
/**
 * Count from 0 to 2^n - 1: the bits of each number say which elements are in the subset.
 * Time O(n * 2^n) - every subset costs a full pass over the bits.
 * @param {number[]} nums
 * @return {number[][]}
 */
function subsets(nums) {
    const result = [];
    for (let mask = 0; mask < 2 ** nums.length; mask++) {
        const subset = [];
        for (let i = 0; i < nums.length; i++) {
            if (Math.floor(mask / 2 ** i) % 2 === 1) subset.push(nums[i]);
        }
        result.push(subset);
    }
    return result;
}
"""},
)

C(
    "Symmetric Tree",
    fn="symmetricTree",
    params=[("root", "TreeNode")],
    returns="boolean",
    ret="false",
    needs=("TreeNode",),
    main=r"""
console.log(drvB(symmetricTree(drvTree(data))));
""",
    solution=r"""
/**
 * A tree is symmetric when its left and right subtrees are mirror images: equal roots,
 * and the outer and the inner pairs of grandchildren mirror each other.
 * Time O(n), space O(height).
 * @param {TreeNode} root
 * @return {boolean}
 */
function symmetricTree(root) {
    const isMirror = (a, b) => {
        if (a === null && b === null) return true;
        if (a === null || b === null || a.val !== b.val) return false;
        return isMirror(a.left, b.right) && isMirror(a.right, b.left);
    };
    return root === null || isMirror(root.left, root.right);
}
""",
    approaches={0: r"""
/**
 * Level by level: write down every level including the missing children and check that
 * it reads the same in both directions. Time O(n), space O(width).
 * @param {TreeNode} root
 * @return {boolean}
 */
function symmetricTree(root) {
    let level = [root];
    while (level.some((node) => node !== null)) {
        const values = level.map((node) => (node === null ? null : node.val));
        for (let lo = 0, hi = values.length - 1; lo < hi; lo++, hi--) {
            if (values[lo] !== values[hi]) return false;
        }
        const next = [];
        for (const node of level) {
            if (node !== null) next.push(node.left, node.right);
        }
        level = next;
    }
    return true;
}
"""},
)

C(
    "Target Sum",
    fn="targetSum",
    params=[("nums", "number[]"), ("target", "number")],
    returns="number",
    ret="0",
    main=r"""
// Line 1: nums. Line 2: target.
const all = drvInts(data);
const target = all[all.length - 1];
const nums = all.slice(0, all.length - 1);
console.log(targetSum(nums, target));
""",
    solution=r"""
/**
 * Dynamic programming over the reachable sums: `ways` maps a sum to the number of sign
 * choices for the numbers seen so far that produce it. Each number moves every sum up and
 * down. Time O(n * S) for S distinct sums (at most 2 * sum(|nums|) + 1), space O(S).
 * @param {number[]} nums
 * @param {number} target
 * @return {number}
 */
function targetSum(nums, target) {
    let ways = new Map([[0, 1]]);
    for (const value of nums) {
        const next = new Map();
        for (const [sum, count] of ways) {
            next.set(sum + value, (next.get(sum + value) || 0) + count);
            next.set(sum - value, (next.get(sum - value) || 0) + count);
        }
        ways = next;
    }
    return ways.get(target) || 0;
}
""",
    approaches={0: r"""
/**
 * Try both signs for every number. Time O(2^n), space O(n) for the recursion.
 * @param {number[]} nums
 * @param {number} target
 * @return {number}
 */
function targetSum(nums, target) {
    const count = (index, sum) => {
        if (index === nums.length) return sum === target ? 1 : 0;
        return count(index + 1, sum + nums[index]) + count(index + 1, sum - nums[index]);
    };
    return count(0, 0);
}
"""},
)

C(
    "Top K Frequent Elements",
    fn="topKFrequentElements",
    params=[("nums", "number[]"), ("k", "number")],
    returns="number[]",
    ret="[]",
    main=r"""
// Line 1: nums. Line 2: k. Any order is accepted: printed most frequent first (ties by first appearance).
const nums = drvInts(drvLine(L, 0));
const k = drvInt(drvLine(L, 1));
const res = topKFrequentElements(nums, k);
const freq = new Map();
const first = new Map();
nums.forEach((v, i) => {
    freq.set(v, (freq.get(v) || 0) + 1);
    if (!first.has(v)) first.set(v, i);
});
const out = res && typeof res[Symbol.iterator] === 'function' ? Array.from(res) : [];
const firstOf = (v) => (first.has(v) ? first.get(v) : nums.length);
out.sort((a, b) => {
    const fa = freq.get(a) || 0;
    const fb = freq.get(b) || 0;
    return fa !== fb ? fb - fa : firstOf(a) - firstOf(b);
});
console.log(drvJoin(out));
""",
    solution=r"""
/**
 * Bucket sort by frequency: a value occurs at most n times, so bucket f collects the
 * values that occur exactly f times; reading the buckets from the highest frequency down
 * yields the answer without sorting. Time O(n), space O(n).
 * @param {number[]} nums
 * @param {number} k
 * @return {number[]}
 */
function topKFrequentElements(nums, k) {
    const counts = new Map();
    for (const value of nums) counts.set(value, (counts.get(value) || 0) + 1);

    const buckets = Array.from({ length: nums.length + 1 }, () => []);
    for (const [value, count] of counts) buckets[count].push(value);

    const result = [];
    for (let f = buckets.length - 1; f >= 1 && result.length < k; f--) {
        for (const value of buckets[f]) {
            if (result.length < k) result.push(value);
        }
    }
    return result;
}
""",
    approaches={0: r"""
/**
 * Count the values, sort the distinct ones by count and take the first k.
 * Time O(n log n) in the worst case because of the sort.
 * @param {number[]} nums
 * @param {number} k
 * @return {number[]}
 */
function topKFrequentElements(nums, k) {
    const counts = new Map();
    for (const value of nums) counts.set(value, (counts.get(value) || 0) + 1);
    return Array.from(counts.keys())
        .sort((a, b) => counts.get(b) - counts.get(a))
        .slice(0, k);
}
"""},
)

C(
    "Trapping Rain Water",
    fn="trappingRainWater",
    params=[("height", "number[]")],
    returns="number",
    ret="0",
    main=r"""
console.log(trappingRainWater(drvInts(drvLine(L, 0))));
""",
    solution=r"""
/**
 * Two pointers. The water above a bar is min(highest bar to its left, highest to its
 * right) minus its own height. Always advance the side whose running maximum is lower:
 * that maximum is then the smaller of the two for the bar under the pointer.
 * Time O(n), space O(1).
 * @param {number[]} height
 * @return {number}
 */
function trappingRainWater(height) {
    let left = 0;
    let right = height.length - 1;
    let leftMax = 0;
    let rightMax = 0;
    let water = 0;
    while (left <= right) {
        if (leftMax <= rightMax) {
            leftMax = Math.max(leftMax, height[left]);
            water += leftMax - height[left];
            left++;
        } else {
            rightMax = Math.max(rightMax, height[right]);
            water += rightMax - height[right];
            right--;
        }
    }
    return water;
}
""",
    approaches={0: r"""
/**
 * For every bar scan to the left and to the right for the highest bars; the lower of the
 * two limits the water above this bar. Time O(n^2), space O(1).
 * @param {number[]} height
 * @return {number}
 */
function trappingRainWater(height) {
    let water = 0;
    for (let i = 0; i < height.length; i++) {
        let leftMax = 0;
        let rightMax = 0;
        for (let j = 0; j <= i; j++) leftMax = Math.max(leftMax, height[j]);
        for (let j = i; j < height.length; j++) rightMax = Math.max(rightMax, height[j]);
        water += Math.min(leftMax, rightMax) - height[i];
    }
    return water;
}
"""},
)

C(
    "Unique Binary Search Trees",
    fn="uniqueBinarySearchTrees",
    params=[("n", "number")],
    returns="number",
    ret="0",
    main=r"""
console.log(uniqueBinarySearchTrees(drvInt(drvLine(L, 0))));
""",
    solution=r"""
/**
 * Dynamic programming (Catalan numbers): with `root` as the root, the root - 1 smaller
 * values form the left subtree and the size - root larger values the right one, and the
 * two shapes can be combined freely. Time O(n^2), space O(n).
 * @param {number} n
 * @return {number}
 */
function uniqueBinarySearchTrees(n) {
    const trees = new Array(n + 1).fill(0); // trees[size] = number of BSTs with `size` nodes
    trees[0] = 1; // the empty tree
    for (let size = 1; size <= n; size++) {
        for (let root = 1; root <= size; root++) {
            trees[size] += trees[root - 1] * trees[size - root];
        }
    }
    return trees[n];
}
""",
    approaches={0: r"""
/**
 * Plain recursion: pick each value as the root and multiply the counts of the left and
 * right subtrees. No memoization, so the same sizes are recounted: exponential time.
 * @param {number} n
 * @return {number}
 */
function uniqueBinarySearchTrees(n) {
    const count = (size) => {
        if (size <= 1) return 1;
        let total = 0;
        for (let root = 1; root <= size; root++) {
            total += count(root - 1) * count(size - root);
        }
        return total;
    };
    return count(n);
}
"""},
)

C(
    "Validate Binary Search Tree",
    fn="validateBinarySearchTree",
    params=[("root", "TreeNode")],
    returns="boolean",
    ret="false",
    needs=("TreeNode",),
    main=r"""
console.log(drvB(validateBinarySearchTree(drvTree(data))));
""",
    solution=r"""
/**
 * Pass down the open interval every value of a subtree must stay in: going left the
 * current value becomes the upper bound, going right the lower bound.
 * Time O(n), space O(height).
 * @param {TreeNode} root
 * @return {boolean}
 */
function validateBinarySearchTree(root) {
    const isValid = (node, low, high) => {
        if (node === null) return true;
        if (node.val <= low || node.val >= high) return false;
        return isValid(node.left, low, node.val) && isValid(node.right, node.val, high);
    };
    return isValid(root, -Infinity, Infinity);
}
""",
    approaches={0: r"""
/**
 * An inorder traversal of a BST lists the values in strictly increasing order: collect
 * them all and check. Time O(n), space O(n) for the list.
 * @param {TreeNode} root
 * @return {boolean}
 */
function validateBinarySearchTree(root) {
    const values = [];
    const inorder = (node) => {
        if (node === null) return;
        inorder(node.left);
        values.push(node.val);
        inorder(node.right);
    };
    inorder(root);
    for (let i = 1; i < values.length; i++) {
        if (values[i] <= values[i - 1]) return false;
    }
    return true;
}
"""},
)

C(
    "Word Break II",
    fn="wordBreakIi",
    params=[("s", "string"), ("wordDict", "string[]")],
    returns="string[]",
    ret="[]",
    main=r"""
// Line 1: s. Line 2: dictionary words. Any order is accepted: sentences are printed sorted, one per line.
const s = drvLine(L, 0).trim();
const wordDict = drvToks(drvLine(L, 1));
console.log(drvSortedSet(wordBreakIi(s, wordDict)).join('\n'));
""",
    solution=r"""
/**
 * Depth-first search with memoization: sentences(start) lists every way to split the
 * suffix s[start..]. Each suffix is solved once, so dead ends are not explored again.
 * Time O(n^2) substring checks plus the size of the output.
 * @param {string} s
 * @param {string[]} wordDict
 * @return {string[]}
 */
function wordBreakIi(s, wordDict) {
    const words = new Set(wordDict);
    const longest = wordDict.reduce((max, word) => Math.max(max, word.length), 0);
    const memo = new Map();

    const sentences = (start) => {
        if (start === s.length) return ['']; // one way to split nothing
        if (memo.has(start)) return memo.get(start);
        const result = [];
        for (let end = start + 1; end <= s.length && end - start <= longest; end++) {
            const word = s.slice(start, end);
            if (!words.has(word)) continue;
            for (const rest of sentences(end)) {
                result.push(rest === '' ? word : word + ' ' + rest);
            }
        }
        memo.set(start, result);
        return result;
    };

    return sentences(0);
}
""",
    approaches={0: r"""
/**
 * Plain backtracking: try every dictionary word that matches at the current position and
 * recurse on what is left. Dead ends are explored again and again: exponential time.
 * @param {string} s
 * @param {string[]} wordDict
 * @return {string[]}
 */
function wordBreakIi(s, wordDict) {
    const words = new Set(wordDict);
    const result = [];
    const backtrack = (start, path) => {
        if (start === s.length) {
            result.push(path.join(' '));
            return;
        }
        for (let end = start + 1; end <= s.length; end++) {
            const word = s.slice(start, end);
            if (words.has(word)) {
                path.push(word);
                backtrack(end, path);
                path.pop();
            }
        }
    };
    backtrack(0, []);
    return result;
}
"""},
)

C(
    "Word Search II",
    fn="wordSearchIi",
    params=[("board", "character[][]"), ("words", "string[]")],
    returns="string[]",
    ret="[]",
    main=r"""
// One board row per line (letters separated by spaces); the last line is the word list.
// Any order is accepted: found words are printed in word-list order.
const board = [];
for (let i = 0; i < L.length - 1; i++) {
    board.push(drvToks(L[i]).map((cell) => cell[0]));
}
const words = drvToks(drvLine(L, L.length - 1));
const res = wordSearchIi(board, words);
const found = new Set(Array.isArray(res) ? res : []);
const out = [];
for (const w of words) {
    if (found.delete(w)) out.push(w);
}
console.log(out.join(' '));
""",
    solution=r"""
/**
 * Put all words in a trie and run one depth-first search from every cell, walking the
 * board and the trie together: a path is abandoned as soon as no word starts with it, and
 * all words are searched at once. Found words are removed from the trie so they are
 * reported once. Time O(m * n * 4 * 3^(L-1)) for words of length L.
 * @param {character[][]} board
 * @param {string[]} words
 * @return {string[]}
 */
function wordSearchIi(board, words) {
    const root = { children: new Map(), word: null };
    for (const word of words) {
        let node = root;
        for (const ch of word) {
            if (!node.children.has(ch)) node.children.set(ch, { children: new Map(), word: null });
            node = node.children.get(ch);
        }
        node.word = word;
    }

    const result = [];
    const search = (r, c, parent) => {
        if (r < 0 || r >= board.length || c < 0 || c >= board[r].length) return;
        const ch = board[r][c];
        const node = parent.children.get(ch);
        if (ch === '#' || node === undefined) return; // visited, or no word continues this way
        if (node.word !== null) {
            result.push(node.word);
            node.word = null; // report each word once
        }
        board[r][c] = '#'; // mark as used on the current path
        search(r + 1, c, node);
        search(r - 1, c, node);
        search(r, c + 1, node);
        search(r, c - 1, node);
        board[r][c] = ch;
        if (node.children.size === 0) parent.children.delete(ch); // prune exhausted branches
    };

    for (let r = 0; r < board.length; r++) {
        for (let c = 0; c < board[r].length; c++) {
            search(r, c, root);
        }
    }
    return result;
}
""",
    approaches={0: r"""
/**
 * Search the board separately for every word: from each cell, a depth-first search that
 * follows the letters of the word without reusing a cell.
 * Time O(words * m * n * 3^L) for words of length L.
 * @param {character[][]} board
 * @param {string[]} words
 * @return {string[]}
 */
function wordSearchIi(board, words) {
    const exists = (word) => {
        const visited = board.map((row) => row.map(() => false));
        const search = (r, c, index) => {
            if (index === word.length) return true;
            if (r < 0 || r >= board.length || c < 0 || c >= board[r].length) return false;
            if (visited[r][c] || board[r][c] !== word[index]) return false;
            visited[r][c] = true;
            const found =
                search(r + 1, c, index + 1) ||
                search(r - 1, c, index + 1) ||
                search(r, c + 1, index + 1) ||
                search(r, c - 1, index + 1);
            visited[r][c] = false;
            return found;
        };
        for (let r = 0; r < board.length; r++) {
            for (let c = 0; c < board[r].length; c++) {
                if (search(r, c, 0)) return true;
            }
        }
        return false;
    };
    return Array.from(new Set(words)).filter(exists);
}
"""},
)
