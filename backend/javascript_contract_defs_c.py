"""JavaScript contracts, part C (N-Queens ... Same Tree, Reverse String)."""
from javascript_contracts import C

C(
    "N-Queens",
    fn="nQueens",
    params=[("n", "number")],
    returns="string[][]",
    ret="[]",
    main=r"""
// Each board is a list of n strings made of 'Q' and '.'. Boards are printed separated by a blank line.
const res = nQueens(drvInt(data));
const boards = [];
for (const board of Array.isArray(res) ? res : []) {
    boards.push(Array.from(board, (row) => String(row).split('').join(' ')).join('\n'));
}
boards.sort();
console.log(boards.join('\n\n'));
""",
    solution=r"""
/**
 * Backtracking row by row. Three sets record the attacked columns and diagonals, so
 * testing a square is O(1): squares on one diagonal share row - col, on an anti-diagonal
 * row + col. Time O(n!), space O(n) besides the output.
 * @param {number} n
 * @return {string[][]}
 */
function nQueens(n) {
    const result = [];
    const queenCol = new Array(n).fill(-1); // queenCol[row] = column of the queen in that row
    const cols = new Set();
    const diagonals = new Set();
    const antiDiagonals = new Set();

    const place = (row) => {
        if (row === n) {
            result.push(queenCol.map((col) => '.'.repeat(col) + 'Q' + '.'.repeat(n - col - 1)));
            return;
        }
        for (let col = 0; col < n; col++) {
            if (cols.has(col) || diagonals.has(row - col) || antiDiagonals.has(row + col)) continue;
            queenCol[row] = col;
            cols.add(col);
            diagonals.add(row - col);
            antiDiagonals.add(row + col);
            place(row + 1);
            cols.delete(col);
            diagonals.delete(row - col);
            antiDiagonals.delete(row + col);
        }
    };

    place(0);
    return result;
}
""",
    approaches={0: r"""
/**
 * Backtracking row by row; whether a square is safe is checked by comparing it with the
 * queen of every earlier row. Time O(n! * n).
 * @param {number} n
 * @return {string[][]}
 */
function nQueens(n) {
    const result = [];
    const queenCol = []; // queenCol[row] = column of the queen in that row

    const isSafe = (row, col) => {
        for (let r = 0; r < row; r++) {
            const c = queenCol[r];
            if (c === col || c - r === col - row || c + r === col + row) return false;
        }
        return true;
    };

    const place = (row) => {
        if (row === n) {
            result.push(queenCol.map((col) => '.'.repeat(col) + 'Q' + '.'.repeat(n - col - 1)));
            return;
        }
        for (let col = 0; col < n; col++) {
            if (isSafe(row, col)) {
                queenCol.push(col);
                place(row + 1);
                queenCol.pop();
            }
        }
    };

    place(0);
    return result;
}
"""},
)

C(
    "N-Queens II",
    fn="nQueensIi",
    params=[("n", "number")],
    returns="number",
    ret="0",
    main=r"""
console.log(nQueensIi(drvInt(drvLine(L, 0))));
""",
    solution=r"""
/**
 * Backtracking row by row with bitmasks for the attacked columns and diagonals: the free
 * squares of a row come from one expression and no board is stored. Time O(n!), space O(n).
 * @param {number} n
 * @return {number}
 */
function nQueensIi(n) {
    if (n <= 0) return 0;
    const full = (1 << n) - 1; // n low bits set: all columns occupied
    let count = 0;
    const place = (cols, leftDiagonals, rightDiagonals) => {
        if (cols === full) {
            count++;
            return;
        }
        let free = full & ~(cols | leftDiagonals | rightDiagonals);
        while (free !== 0) {
            const bit = free & -free; // lowest free column of this row
            free -= bit;
            // In the next row a diagonal attack moves one column to the left / right.
            place(cols | bit, ((leftDiagonals | bit) << 1) & full, (rightDiagonals | bit) >> 1);
        }
    };
    place(0, 0, 0);
    return count;
}
""",
    approaches={0: r"""
/**
 * Backtracking row by row; a square is checked against the queen of every earlier row.
 * Time O(n! * n), space O(n).
 * @param {number} n
 * @return {number}
 */
function nQueensIi(n) {
    if (n <= 0) return 0;
    const queenCol = []; // queenCol[row] = column of the queen in that row
    const isSafe = (row, col) => {
        for (let r = 0; r < row; r++) {
            const c = queenCol[r];
            if (c === col || Math.abs(c - col) === row - r) return false;
        }
        return true;
    };
    const place = (row) => {
        if (row === n) return 1;
        let count = 0;
        for (let col = 0; col < n; col++) {
            if (isSafe(row, col)) {
                queenCol.push(col);
                count += place(row + 1);
                queenCol.pop();
            }
        }
        return count;
    };
    return place(0);
}
"""},
)

C(
    "Next Permutation",
    fn="nextPermutation",
    params=[("nums", "number[]")],
    returns="void",
    main=r"""
// Modify nums in place; the driver prints the array afterwards.
const nums = drvInts(data);
nextPermutation(nums);
console.log(drvJoin(nums));
""",
    solution=r"""
/**
 * 1. From the right, find the first value that is smaller than its right neighbour (the pivot).
 * 2. Swap it with the smallest value to its right that is larger than it.
 * 3. Reverse the (descending) tail behind the pivot so it becomes the smallest arrangement.
 * Without a pivot the array is the last permutation and step 3 turns it into the first.
 * Time O(n), space O(1).
 * @param {number[]} nums
 * @return {void} Do not return anything, modify nums in-place instead.
 */
function nextPermutation(nums) {
    let pivot = nums.length - 2;
    while (pivot >= 0 && nums[pivot] >= nums[pivot + 1]) pivot--;
    if (pivot >= 0) {
        let swap = nums.length - 1;
        while (nums[swap] <= nums[pivot]) swap--;
        [nums[pivot], nums[swap]] = [nums[swap], nums[pivot]];
    }
    for (let lo = pivot + 1, hi = nums.length - 1; lo < hi; lo++, hi--) {
        [nums[lo], nums[hi]] = [nums[hi], nums[lo]];
    }
}
""",
    approaches={0: r"""
/**
 * Same idea with simpler steps: find the pivot, swap it with the smallest larger value
 * found by scanning the whole tail, then sort the tail. Time O(n log n) because of the sort.
 * @param {number[]} nums
 * @return {void} Do not return anything, modify nums in-place instead.
 */
function nextPermutation(nums) {
    let pivot = nums.length - 2;
    while (pivot >= 0 && nums[pivot] >= nums[pivot + 1]) pivot--;
    if (pivot >= 0) {
        let swap = -1;
        for (let i = pivot + 1; i < nums.length; i++) {
            if (nums[i] > nums[pivot] && (swap === -1 || nums[i] < nums[swap])) swap = i;
        }
        [nums[pivot], nums[swap]] = [nums[swap], nums[pivot]];
    }
    const tail = nums.slice(pivot + 1).sort((a, b) => a - b);
    for (let i = 0; i < tail.length; i++) nums[pivot + 1 + i] = tail[i];
}
"""},
)

C(
    "Number of Islands",
    fn="numberOfIslands",
    params=[("grid", "character[][]")],
    returns="number",
    ret="0",
    main=r"""
// Line 1: "rows cols". Then the grid, one row per line, cells separated by spaces ('1' = land).
const dims = drvInts(drvLine(L, 0));
const m = dims[0];
const grid = [];
for (let i = 0; i < m; i++) {
    grid.push(drvToks(drvLine(L, i + 1)).map((cell) => (cell === '1' ? '1' : '0')));
}
console.log(numberOfIslands(grid));
""",
    solution=r"""
/**
 * Scan the grid; every unvisited land cell starts a new island, which is then "sunk"
 * (overwritten with water) by a depth-first search so it is never counted again.
 * Time O(m * n), space O(m * n) for the stack in the worst case.
 * @param {character[][]} grid cells are '1' (land) or '0' (water)
 * @return {number}
 */
function numberOfIslands(grid) {
    let islands = 0;
    for (let r = 0; r < grid.length; r++) {
        for (let c = 0; c < grid[r].length; c++) {
            if (grid[r][c] !== '1') continue;
            islands++;
            grid[r][c] = '0';
            const stack = [[r, c]];
            while (stack.length > 0) {
                const [row, col] = stack.pop();
                for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
                    const nr = row + dr;
                    const nc = col + dc;
                    if (nr >= 0 && nr < grid.length && nc >= 0 && nc < grid[nr].length && grid[nr][nc] === '1') {
                        grid[nr][nc] = '0';
                        stack.push([nr, nc]);
                    }
                }
            }
        }
    }
    return islands;
}
""",
    approaches={0: r"""
/**
 * Union-find over the land cells: start with one island per land cell and merge
 * neighbouring cells; each successful merge removes one island.
 * Time O(m * n * alpha), space O(m * n) for the parent table.
 * @param {character[][]} grid cells are '1' (land) or '0' (water)
 * @return {number}
 */
function numberOfIslands(grid) {
    const rows = grid.length;
    const cols = rows > 0 ? Math.max(...grid.map((row) => row.length)) : 0;
    const parent = new Array(rows * cols).fill(-1);
    const isLand = (r, c) => r < rows && c < grid[r].length && grid[r][c] === '1';
    const find = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]]; // path halving
            x = parent[x];
        }
        return x;
    };

    let islands = 0;
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < grid[r].length; c++) {
            if (isLand(r, c)) {
                parent[r * cols + c] = r * cols + c;
                islands++;
            }
        }
    }
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < grid[r].length; c++) {
            if (!isLand(r, c)) continue;
            // Looking right and down covers every pair of neighbours once.
            for (const [nr, nc] of [[r, c + 1], [r + 1, c]]) {
                if (!isLand(nr, nc)) continue;
                const a = find(r * cols + c);
                const b = find(nr * cols + nc);
                if (a !== b) {
                    parent[a] = b;
                    islands--;
                }
            }
        }
    }
    return islands;
}
"""},
)

C(
    "Pacific Atlantic Water Flow",
    fn="pacificAtlanticWaterFlow",
    params=[("heights", "number[][]")],
    returns="number[][]",
    ret="[]",
    main=r"""
// One row of heights per line. The answer is printed as "row col" pairs in row-major order.
const res = pacificAtlanticWaterFlow(drvMatrix(L, 0, L.length));
const cells = (Array.isArray(res) ? res : []).map((cell) => Array.from(cell));
cells.sort(drvCmpRows);
console.log(drvJoin(cells.flat()));
""",
    solution=r"""
/**
 * Work backwards from the oceans: starting at the cells on each coast, climb to every
 * neighbour that is at least as high (water could flow down from it). The answer is the
 * cells reached from both coasts. Time O(m * n), space O(m * n).
 * @param {number[][]} heights
 * @return {number[][]} list of [row, col]
 */
function pacificAtlanticWaterFlow(heights) {
    const rows = heights.length;
    const cols = rows > 0 ? heights[0].length : 0;
    if (rows === 0 || cols === 0) return [];

    // Marks every cell from which water can reach one of the `starts`.
    const climb = (starts) => {
        const reached = Array.from({ length: rows }, () => new Array(cols).fill(false));
        const stack = [];
        for (const [r, c] of starts) {
            if (!reached[r][c]) {
                reached[r][c] = true;
                stack.push([r, c]);
            }
        }
        while (stack.length > 0) {
            const [r, c] = stack.pop();
            for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
                const nr = r + dr;
                const nc = c + dc;
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols || reached[nr][nc]) continue;
                if (heights[nr][nc] < heights[r][c]) continue; // water cannot flow uphill
                reached[nr][nc] = true;
                stack.push([nr, nc]);
            }
        }
        return reached;
    };

    const pacificCoast = [];
    const atlanticCoast = [];
    for (let r = 0; r < rows; r++) {
        pacificCoast.push([r, 0]);
        atlanticCoast.push([r, cols - 1]);
    }
    for (let c = 0; c < cols; c++) {
        pacificCoast.push([0, c]);
        atlanticCoast.push([rows - 1, c]);
    }
    const pacific = climb(pacificCoast);
    const atlantic = climb(atlanticCoast);

    const result = [];
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (pacific[r][c] && atlantic[r][c]) result.push([r, c]);
        }
    }
    return result;
}
""",
    approaches={0: r"""
/**
 * For every cell, follow the water downhill with its own search and note which oceans it
 * reaches. Time O((m * n)^2), space O(m * n).
 * @param {number[][]} heights
 * @return {number[][]} list of [row, col]
 */
function pacificAtlanticWaterFlow(heights) {
    const rows = heights.length;
    const cols = rows > 0 ? heights[0].length : 0;
    const result = [];
    for (let startRow = 0; startRow < rows; startRow++) {
        for (let startCol = 0; startCol < cols; startCol++) {
            const seen = new Set([startRow * cols + startCol]);
            const stack = [[startRow, startCol]];
            let pacific = false;
            let atlantic = false;
            while (stack.length > 0 && !(pacific && atlantic)) {
                const [r, c] = stack.pop();
                if (r === 0 || c === 0) pacific = true;
                if (r === rows - 1 || c === cols - 1) atlantic = true;
                for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
                    const nr = r + dr;
                    const nc = c + dc;
                    if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;
                    if (heights[nr][nc] > heights[r][c] || seen.has(nr * cols + nc)) continue;
                    seen.add(nr * cols + nc);
                    stack.push([nr, nc]);
                }
            }
            if (pacific && atlantic) result.push([startRow, startCol]);
        }
    }
    return result;
}
"""},
)

C(
    "Palindromic Substrings",
    fn="palindromicSubstrings",
    params=[("s", "string")],
    returns="number",
    ret="0",
    main=r"""
console.log(palindromicSubstrings(drvLine(L, 0).trim()));
""",
    solution=r"""
/**
 * Expand around each of the 2n - 1 centers (a letter, or the gap between two letters):
 * every successful expansion is one more palindrome. Time O(n^2), space O(1).
 * @param {string} s
 * @return {number}
 */
function palindromicSubstrings(s) {
    let count = 0;
    const expand = (left, right) => {
        while (left >= 0 && right < s.length && s[left] === s[right]) {
            count++;
            left--;
            right++;
        }
    };
    for (let i = 0; i < s.length; i++) {
        expand(i, i); // odd length
        expand(i, i + 1); // even length
    }
    return count;
}
""",
    approaches={0: r"""
/**
 * Test every substring with a two-pointer palindrome check. Time O(n^3), space O(1).
 * @param {string} s
 * @return {number}
 */
function palindromicSubstrings(s) {
    const isPalindrome = (left, right) => {
        while (left < right) {
            if (s[left] !== s[right]) return false;
            left++;
            right--;
        }
        return true;
    };
    let count = 0;
    for (let start = 0; start < s.length; start++) {
        for (let end = start; end < s.length; end++) {
            if (isPalindrome(start, end)) count++;
        }
    }
    return count;
}
"""},
)

C(
    "Partition Equal Subset Sum",
    fn="partitionEqualSubsetSum",
    params=[("nums", "number[]")],
    returns="boolean",
    ret="false",
    main=r"""
console.log(drvB(partitionEqualSubsetSum(drvInts(drvLine(L, 0)))));
""",
    solution=r"""
/**
 * The array splits into two equal halves exactly when some subset sums to total / 2.
 * Subset-sum DP: reachable[s] says whether a subset of the numbers seen so far sums to s.
 * Time O(n * total), space O(total).
 * @param {number[]} nums non-negative integers
 * @return {boolean}
 */
function partitionEqualSubsetSum(nums) {
    const total = nums.reduce((sum, value) => sum + value, 0);
    if (total % 2 !== 0) return false;
    const target = total / 2;
    const reachable = new Array(target + 1).fill(false);
    reachable[0] = true; // the empty subset
    for (const value of nums) {
        // Downwards, so that each number is used at most once.
        for (let s = target; s >= value; s--) {
            if (reachable[s - value]) reachable[s] = true;
        }
        if (reachable[target]) return true;
    }
    return reachable[target];
}
""",
    approaches={0: r"""
/**
 * Try both choices for every number: put it in the first half or leave it out.
 * Time O(2^n).
 * @param {number[]} nums non-negative integers
 * @return {boolean}
 */
function partitionEqualSubsetSum(nums) {
    const total = nums.reduce((sum, value) => sum + value, 0);
    if (total % 2 !== 0) return false;
    const target = total / 2;
    const canReach = (index, sum) => {
        if (sum === target) return true;
        if (index === nums.length || sum > target) return false;
        return canReach(index + 1, sum + nums[index]) || canReach(index + 1, sum);
    };
    return canReach(0, 0);
}
"""},
)

C(
    "Partition to K Equal Sum Subsets",
    fn="partitionToKEqualSumSubsets",
    params=[("nums", "number[]"), ("k", "number")],
    returns="boolean",
    ret="false",
    main=r"""
// Line 1: nums. Line 2: k.
const all = drvInts(data);
const k = all[all.length - 1];
const nums = all.slice(0, all.length - 1);
console.log(drvB(partitionToKEqualSumSubsets(nums, k)));
""",
    solution=r"""
/**
 * Backtracking: put the numbers, largest first, into k buckets that must each reach
 * total / k. Two prunings keep it fast: a number never goes into a bucket it would
 * overflow, and it is tried in only one of the still empty buckets (they are all alike).
 * Worst case O(k^n), far less in practice.
 * @param {number[]} nums
 * @param {number} k
 * @return {boolean}
 */
function partitionToKEqualSumSubsets(nums, k) {
    const total = nums.reduce((sum, value) => sum + value, 0);
    if (k <= 0 || total % k !== 0) return false;
    const target = total / k;
    const sorted = nums.slice().sort((a, b) => b - a); // big numbers first fail early
    const buckets = new Array(k).fill(0);

    const place = (index) => {
        if (index === sorted.length) return buckets.every((sum) => sum === target);
        for (let i = 0; i < k; i++) {
            if (buckets[i] + sorted[index] <= target) {
                buckets[i] += sorted[index];
                if (place(index + 1)) return true;
                buckets[i] -= sorted[index];
            }
            if (buckets[i] === 0) break; // every empty bucket is equivalent
        }
        return false;
    };

    return place(0);
}
""",
    approaches={0: r"""
/**
 * Try every assignment of the numbers to the k buckets and check the sums at the end.
 * No ordering and no pruning: time O(k^n).
 * @param {number[]} nums
 * @param {number} k
 * @return {boolean}
 */
function partitionToKEqualSumSubsets(nums, k) {
    const total = nums.reduce((sum, value) => sum + value, 0);
    if (k <= 0 || total % k !== 0) return false;
    const target = total / k;
    const buckets = new Array(k).fill(0);
    const assign = (index) => {
        if (index === nums.length) return buckets.every((sum) => sum === target);
        for (let i = 0; i < k; i++) {
            buckets[i] += nums[index];
            if (assign(index + 1)) return true;
            buckets[i] -= nums[index];
        }
        return false;
    };
    return assign(0);
}
"""},
)

C(
    "Permutations",
    fn="permutations",
    params=[("nums", "number[]")],
    returns="number[][]",
    ret="[]",
    main=r"""
console.log(drvCanonicalRows(permutations(drvInts(data)), false));
""",
    solution=r"""
/**
 * Backtracking by swapping in place: position `start` takes each remaining value in turn,
 * then the rest is permuted recursively. Time O(n * n!), space O(n) besides the output.
 * @param {number[]} nums
 * @return {number[][]}
 */
function permutations(nums) {
    const result = [];
    const current = nums.slice();
    const permute = (start) => {
        if (start >= current.length) {
            result.push(current.slice());
            return;
        }
        for (let i = start; i < current.length; i++) {
            [current[start], current[i]] = [current[i], current[start]];
            permute(start + 1);
            [current[start], current[i]] = [current[i], current[start]]; // undo
        }
    };
    permute(0);
    return result;
}
""",
    approaches={0: r"""
/**
 * Build the permutations iteratively: insert each number at every possible position of
 * every permutation of the numbers before it. Creates many intermediate arrays.
 * Time O(n * n!), space O(n * n!).
 * @param {number[]} nums
 * @return {number[][]}
 */
function permutations(nums) {
    let result = [[]];
    for (const value of nums) {
        const extended = [];
        for (const permutation of result) {
            for (let at = 0; at <= permutation.length; at++) {
                extended.push([...permutation.slice(0, at), value, ...permutation.slice(at)]);
            }
        }
        result = extended;
    }
    return result;
}
"""},
)

C(
    "Pow(x, n)",
    fn="powxN",
    params=[("x", "number"), ("n", "number")],
    returns="number",
    ret="0",
    main=r"""
// Line 1: x. Line 2: n.
const t = drvToks(data);
const x = parseFloat(t[0]);
const n = Math.trunc(parseFloat(t[1]));
console.log(drvD(powxN(x, n)));
""",
    solution=r"""
/**
 * Exponentiation by squaring: read the exponent bit by bit, squaring the base each step
 * and multiplying it into the result where the bit is set. Time O(log n), space O(1).
 * @param {number} x
 * @param {number} n integer exponent, may be negative
 * @return {number}
 */
function powxN(x, n) {
    let exponent = Math.abs(n);
    let base = n < 0 ? 1 / x : x;
    let result = 1;
    while (exponent > 0) {
        if (exponent % 2 === 1) result *= base;
        base *= base;
        exponent = Math.floor(exponent / 2);
    }
    return result;
}
""",
    approaches={0: r"""
/**
 * Multiply x by itself |n| times; a negative exponent inverts the result. Time O(|n|).
 * @param {number} x
 * @param {number} n integer exponent, may be negative
 * @return {number}
 */
function powxN(x, n) {
    let result = 1;
    for (let i = 0; i < Math.abs(n); i++) {
        result *= x;
    }
    return n < 0 ? 1 / result : result;
}
"""},
)

C(
    "Remove Invalid Parentheses",
    fn="removeInvalidParentheses",
    params=[("s", "string")],
    returns="string[]",
    ret="[]",
    main=r"""
// Any order is accepted: the results are printed sorted, one per line.
const sorted = drvSortedSet(removeInvalidParentheses(data.trim())).filter((x) => x !== '');
console.log(sorted.length === 0 ? "['']" : sorted.join('\n'));
""",
    solution=r"""
/**
 * First count how many '(' and ')' have to go (one pass), then backtrack removing exactly
 * that many: a ')' is only kept when it closes an open '(', so no invalid prefix is ever
 * extended. A set drops the duplicates that come from removing different equal brackets.
 * Time O(2^n) in the worst case, usually far less.
 * @param {string} s
 * @return {string[]}
 */
function removeInvalidParentheses(s) {
    // Minimum removals: unmatched ')' are counted directly, unmatched '(' are what stays open.
    let removeOpen = 0;
    let removeClose = 0;
    for (const ch of s) {
        if (ch === '(') removeOpen++;
        else if (ch === ')') {
            if (removeOpen > 0) removeOpen--;
            else removeClose++;
        }
    }

    const result = new Set();
    // index: next character; open: currently unclosed '('; path: characters kept so far.
    const search = (index, open, toRemoveOpen, toRemoveClose, path) => {
        if (index === s.length) {
            if (open === 0 && toRemoveOpen === 0 && toRemoveClose === 0) result.add(path.join(''));
            return;
        }
        const ch = s[index];
        if (ch !== '(' && ch !== ')') {
            path.push(ch);
            search(index + 1, open, toRemoveOpen, toRemoveClose, path);
            path.pop();
            return;
        }
        // Option 1: remove this bracket, while removals of its kind are left.
        if (ch === '(' && toRemoveOpen > 0) search(index + 1, open, toRemoveOpen - 1, toRemoveClose, path);
        if (ch === ')' && toRemoveClose > 0) search(index + 1, open, toRemoveOpen, toRemoveClose - 1, path);
        // Option 2: keep it, as long as the prefix stays valid.
        if (ch === '(') {
            path.push(ch);
            search(index + 1, open + 1, toRemoveOpen, toRemoveClose, path);
            path.pop();
        } else if (open > 0) {
            path.push(ch);
            search(index + 1, open - 1, toRemoveOpen, toRemoveClose, path);
            path.pop();
        }
    };
    search(0, 0, removeOpen, removeClose, []);
    return Array.from(result);
}
""",
    approaches={0: r"""
/**
 * Breadth-first search over "number of removed characters": level d holds every string
 * obtained by deleting d brackets. The first level that contains valid strings is the
 * answer, because it uses the fewest removals. Time O(n * 2^n).
 * @param {string} s
 * @return {string[]}
 */
function removeInvalidParentheses(s) {
    const isValid = (text) => {
        let open = 0;
        for (const ch of text) {
            if (ch === '(') open++;
            else if (ch === ')') {
                if (open === 0) return false;
                open--;
            }
        }
        return open === 0;
    };

    let level = new Set([s]);
    while (level.size > 0) {
        const valid = Array.from(level).filter(isValid);
        if (valid.length > 0) return valid;
        const next = new Set();
        for (const text of level) {
            for (let i = 0; i < text.length; i++) {
                if (text[i] === '(' || text[i] === ')') {
                    next.add(text.slice(0, i) + text.slice(i + 1));
                }
            }
        }
        level = next;
    }
    return [''];
}
"""},
)

C(
    "Remove Nth Node From End of List",
    fn="removeNthNodeFromEndOfList",
    params=[("head", "ListNode"), ("n", "number")],
    returns="ListNode",
    ret="head",
    needs=("ListNode",),
    main=r"""
// Line 1: list values. Line 2: n.
const all = drvInts(data);
const n = all[all.length - 1];
const head = drvList(all.slice(0, all.length - 1));
console.log(drvListStr(removeNthNodeFromEndOfList(head, n)));
""",
    solution=r"""
/**
 * One pass with two pointers n nodes apart: when the front pointer reaches the last node,
 * the back pointer is just before the node to remove. A dummy head covers removing the
 * first node. Time O(length), space O(1).
 * @param {ListNode} head
 * @param {number} n
 * @return {ListNode}
 */
function removeNthNodeFromEndOfList(head, n) {
    const dummy = new ListNode(0, head);
    let fast = dummy;
    let slow = dummy;
    for (let i = 0; i < n && fast.next !== null; i++) fast = fast.next;
    while (fast.next !== null) {
        fast = fast.next;
        slow = slow.next;
    }
    if (slow.next !== null) slow.next = slow.next.next;
    return dummy.next;
}
""",
    approaches={0: r"""
/**
 * Two passes: count the nodes, then walk to the node before the one to remove.
 * Time O(length), space O(1).
 * @param {ListNode} head
 * @param {number} n
 * @return {ListNode}
 */
function removeNthNodeFromEndOfList(head, n) {
    let length = 0;
    for (let node = head; node !== null; node = node.next) length++;
    if (n <= 0 || n > length) return head;
    if (n === length) return head.next; // the first node goes
    let before = head;
    for (let i = 0; i < length - n - 1; i++) before = before.next;
    before.next = before.next.next;
    return head;
}
"""},
)

C(
    "Reorder List",
    fn="reorderList",
    params=[("head", "ListNode")],
    returns="void",
    needs=("ListNode",),
    main=r"""
// Reorder in place; the driver prints the list afterwards.
const head = drvList(drvInts(data));
reorderList(head);
console.log(drvListStr(head));
""",
    solution=r"""
/**
 * 1. Find the middle with slow/fast pointers.  2. Reverse the second half.
 * 3. Weave the two halves together.  Time O(n), space O(1).
 * @param {ListNode} head
 * @return {void} Do not return anything, modify head in-place instead.
 */
function reorderList(head) {
    if (head === null || head.next === null) return;
    // 1. slow stops at the end of the first half.
    let slow = head;
    let fast = head;
    while (fast.next !== null && fast.next.next !== null) {
        slow = slow.next;
        fast = fast.next.next;
    }
    // 2. Cut the list and reverse the second half.
    let second = null;
    let node = slow.next;
    slow.next = null;
    while (node !== null) {
        const next = node.next;
        node.next = second;
        second = node;
        node = next;
    }
    // 3. Alternate: first half node, second half node, ...
    let first = head;
    while (second !== null) {
        const firstNext = first.next;
        const secondNext = second.next;
        first.next = second;
        second.next = firstNext;
        first = firstNext;
        second = secondNext;
    }
}
""",
    approaches={0: r"""
/**
 * Copy the nodes into an array, then relink them taking one from the front and one from
 * the back in turn. Time O(n), space O(n) for the array.
 * @param {ListNode} head
 * @return {void} Do not return anything, modify head in-place instead.
 */
function reorderList(head) {
    const nodes = [];
    for (let node = head; node !== null; node = node.next) nodes.push(node);
    let lo = 0;
    let hi = nodes.length - 1;
    while (lo < hi) {
        nodes[lo].next = nodes[hi];
        lo++;
        if (lo === hi) break;
        nodes[hi].next = nodes[lo];
        hi--;
    }
    if (nodes.length > 0) nodes[lo].next = null; // the last node of the new order
}
"""},
)

C(
    "Reverse Linked List",
    fn="reverseLinkedList",
    params=[("head", "ListNode")],
    returns="ListNode",
    ret="head",
    needs=("ListNode",),
    main=r"""
console.log(drvListStr(reverseLinkedList(drvList(drvInts(data)))));
""",
    solution=r"""
/**
 * Walk the list once, turning every `next` pointer around. Time O(n), space O(1).
 * @param {ListNode} head
 * @return {ListNode}
 */
function reverseLinkedList(head) {
    let previous = null;
    let current = head;
    while (current !== null) {
        const next = current.next; // remember the rest before overwriting the pointer
        current.next = previous;
        previous = current;
        current = next;
    }
    return previous;
}
""",
    approaches={0: r"""
/**
 * Read the values into an array and build a new list from its end.
 * Time O(n), space O(n) for the array and the new nodes.
 * @param {ListNode} head
 * @return {ListNode}
 */
function reverseLinkedList(head) {
    const values = [];
    for (let node = head; node !== null; node = node.next) values.push(node.val);
    const dummy = new ListNode(0);
    let tail = dummy;
    for (let i = values.length - 1; i >= 0; i--) {
        tail.next = new ListNode(values[i]);
        tail = tail.next;
    }
    return dummy.next;
}
"""},
)

C(
    "Rotate Image",
    fn="rotateImage",
    params=[("matrix", "number[][]")],
    returns="void",
    main=r"""
// Line 1: n. Then n rows. Rotate in place; the driver prints the matrix afterwards.
const n = drvInt(drvLine(L, 0));
const matrix = drvMatrix(L, 1, 1 + n);
rotateImage(matrix);
console.log(drvRows(matrix));
""",
    solution=r"""
/**
 * A clockwise quarter turn is a transpose (mirror over the main diagonal) followed by
 * reversing every row. Both steps work in place. Time O(n^2), space O(1).
 * @param {number[][]} matrix
 * @return {void} Do not return anything, modify matrix in-place instead.
 */
function rotateImage(matrix) {
    const n = matrix.length;
    for (let r = 0; r < n; r++) {
        for (let c = r + 1; c < n; c++) {
            [matrix[r][c], matrix[c][r]] = [matrix[c][r], matrix[r][c]];
        }
    }
    for (const row of matrix) row.reverse();
}
""",
    approaches={0: r"""
/**
 * Build the rotated matrix in a copy - the value at (r, c) moves to (c, n - 1 - r) - and
 * write it back. Time O(n^2), space O(n^2) for the copy.
 * @param {number[][]} matrix
 * @return {void} Do not return anything, modify matrix in-place instead.
 */
function rotateImage(matrix) {
    const n = matrix.length;
    const rotated = Array.from({ length: n }, () => new Array(n).fill(0));
    for (let r = 0; r < n; r++) {
        for (let c = 0; c < n; c++) {
            rotated[c][n - 1 - r] = matrix[r][c];
        }
    }
    for (let r = 0; r < n; r++) {
        for (let c = 0; c < n; c++) {
            matrix[r][c] = rotated[r][c];
        }
    }
}
"""},
)

C(
    "Same Tree",
    fn="sameTree",
    params=[("p", "TreeNode"), ("q", "TreeNode")],
    returns="boolean",
    ret="false",
    needs=("TreeNode",),
    main=r"""
// Line 1: first tree in level order. Line 2: second tree.
console.log(drvB(sameTree(drvTree(drvLine(L, 0)), drvTree(drvLine(L, 1)))));
""",
    solution=r"""
/**
 * Two trees are the same when their roots match and both pairs of subtrees are the same.
 * Time O(n), space O(height).
 * @param {TreeNode} p
 * @param {TreeNode} q
 * @return {boolean}
 */
function sameTree(p, q) {
    if (p === null && q === null) return true;
    if (p === null || q === null || p.val !== q.val) return false;
    return sameTree(p.left, q.left) && sameTree(p.right, q.right);
}
""",
    approaches={0: r"""
/**
 * Write each tree down as a preorder string that also records the missing children, and
 * compare the two strings. Time O(n), space O(n) for the strings.
 * @param {TreeNode} p
 * @param {TreeNode} q
 * @return {boolean}
 */
function sameTree(p, q) {
    const describe = (node, parts) => {
        if (node === null) {
            parts.push('#');
            return parts;
        }
        parts.push(String(node.val));
        describe(node.left, parts);
        describe(node.right, parts);
        return parts;
    };
    return describe(p, []).join(',') === describe(q, []).join(',');
}
"""},
)

C(
    "Reverse String",
    fn="reverseString",
    params=[("s", "character[]")],
    returns="void",
    main=r"""
// Characters are separated by spaces. Reverse in place; the driver prints the array afterwards.
const s = drvToks(data).map((x) => x[0]);
reverseString(s);
console.log(drvJoin(s));
""",
    solution=r"""
/**
 * Two pointers moving towards each other, swapping as they go. Time O(n), space O(1).
 * @param {character[]} s
 * @return {void} Do not return anything, modify s in-place instead.
 */
function reverseString(s) {
    let left = 0;
    let right = s.length - 1;
    while (left < right) {
        [s[left], s[right]] = [s[right], s[left]];
        left++;
        right--;
    }
}
""",
    approaches={0: r"""
/**
 * Copy the characters, then write them back in the opposite order.
 * Time O(n), space O(n) for the copy.
 * @param {character[]} s
 * @return {void} Do not return anything, modify s in-place instead.
 */
function reverseString(s) {
    const copy = s.slice();
    for (let i = 0; i < s.length; i++) {
        s[i] = copy[s.length - 1 - i];
    }
}
"""},
)
