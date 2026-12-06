"""Go contracts, part E: flat-signature problems whose generated Go driver could not host a
solution with imports. Input formats follow the generated Java drivers."""
from go_contracts import C

C(
    "Count of Smaller Numbers After Self",
    sig="func countOfSmallerNumbersAfterSelf(nums []int) []int",
    ret="[]int{}",
    main=r"""
fmt.Println(drvJoin(countOfSmallerNumbersAfterSelf(drvInts(drvLine(L, 0)))))
""",
    solution=r"""
// Merge sort over indexes. While merging two sorted halves, every right-half value that is
// moved ahead of a left-half value is a smaller number that came after it, so the number of
// right-half values already merged is added to that left value's count.
// Time O(n log n), space O(n).
func countOfSmallerNumbersAfterSelf(nums []int) []int {
    n := len(nums)
    counts := make([]int, n)
    order := make([]int, n) // indexes into nums, sorted by value as the sort proceeds
    for i := range order {
        order[i] = i
    }
    buf := make([]int, n)

    var sortRange func(lo, hi int)
    sortRange = func(lo, hi int) { // sorts order[lo:hi]
        if hi-lo < 2 {
            return
        }
        mid := (lo + hi) / 2
        sortRange(lo, mid)
        sortRange(mid, hi)
        i, j, k := lo, mid, lo
        for i < mid || j < hi {
            if j == hi || (i < mid && nums[order[i]] <= nums[order[j]]) {
                counts[order[i]] += j - mid // right-half values smaller than this one
                buf[k] = order[i]
                i++
            } else {
                buf[k] = order[j]
                j++
            }
            k++
        }
        copy(order[lo:hi], buf[lo:hi])
    }
    sortRange(0, n)
    return counts
}
""",
)

C(
    "Happy Number",
    sig="func isHappy(n int) bool",
    ret="false",
    main=r"""
n := 0
if strings.TrimSpace(drvLine(L, 0)) != "" {
    n = drvInt(drvLine(L, 0))
}
fmt.Println(drvB(isHappy(n)))
""",
    solution=r"""
// The sequence n -> sum of squared digits either reaches 1 or falls into a cycle.
// Floyd's cycle detection finds out which without storing the visited numbers.
// Time O(log n), space O(1).
func isHappy(n int) bool {
    next := func(x int) int {
        sum := 0
        for ; x > 0; x /= 10 {
            d := x % 10
            sum += d * d
        }
        return sum
    }
    slow, fast := n, next(n)
    for fast != 1 && slow != fast {
        slow = next(slow)
        fast = next(next(fast))
    }
    return fast == 1
}
""",
)

C(
    "House Robber",
    sig="func rob(nums []int) int",
    ret="0",
    main=r"""
fmt.Println(rob(drvInts(drvLine(L, 0))))
""",
    solution=r"""
// For each house either skip it (keep the best so far) or rob it (best up to two houses
// back plus its money). Only the last two results are needed. Time O(n), space O(1).
func rob(nums []int) int {
    prev, best := 0, 0 // best loot up to two houses back / up to the previous house
    for _, money := range nums {
        prev, best = best, max(best, prev+money)
    }
    return best
}
""",
)

C(
    "Isomorphic Strings",
    sig="func isIsomorphic(s string, t string) bool",
    ret="false",
    main=r"""
fmt.Println(drvB(isIsomorphic(strings.TrimSpace(drvLine(L, 0)), strings.TrimSpace(drvLine(L, 1)))))
""",
    solution=r"""
// Keep the mapping in both directions: a character of s must always map to the same
// character of t, and no two characters may share a target. Time O(n), space O(alphabet).
func isIsomorphic(s string, t string) bool {
    if len(s) != len(t) {
        return false
    }
    var forward, backward [256]int // 0 = unmapped, otherwise mapped byte + 1
    for i := 0; i < len(s); i++ {
        a, b := s[i], t[i]
        if forward[a] == 0 && backward[b] == 0 {
            forward[a] = int(b) + 1
            backward[b] = int(a) + 1
        } else if forward[a] != int(b)+1 || backward[b] != int(a)+1 {
            return false
        }
    }
    return true
}
""",
)

C(
    "Jump Game",
    sig="func canJump(nums []int) bool",
    ret="false",
    main=r"""
fmt.Println(drvB(canJump(drvInts(drvLine(L, 0)))))
""",
    solution=r"""
// Greedy: track the farthest index reachable so far. An index beyond it can never be
// reached, and neither can anything after it. Time O(n), space O(1).
func canJump(nums []int) bool {
    farthest := 0
    for i, jump := range nums {
        if i > farthest {
            return false
        }
        farthest = max(farthest, i+jump)
    }
    return true
}
""",
)

C(
    "Jump Game II",
    sig="func jump(nums []int) int",
    ret="0",
    main=r"""
fmt.Println(jump(drvInts(drvLine(L, 0))))
""",
    solution=r"""
// Greedy breadth-first idea: [.., end] is the range reachable with the current number of
// jumps. While scanning it, track the farthest index one more jump can reach; passing the
// end of the range costs one jump. Time O(n), space O(1).
func jump(nums []int) int {
    jumps, end, farthest := 0, 0, 0
    for i := 0; i < len(nums)-1; i++ {
        farthest = max(farthest, i+nums[i])
        if i == end {
            jumps++
            end = farthest
        }
    }
    return jumps
}
""",
)

C(
    "Longest Increasing Subsequence",
    sig="func longestIncreasingSubsequence(nums []int) int",
    ret="0",
    main=r"""
fmt.Println(longestIncreasingSubsequence(drvInts(drvLine(L, 0))))
""",
    solution=r"""
import "sort"

// Patience sorting: tails[k] is the smallest value that can end an increasing subsequence
// of length k+1. Each number replaces the first tail >= it (binary search) or extends the
// list. Time O(n log n), space O(n).
func longestIncreasingSubsequence(nums []int) int {
    tails := []int{}
    for _, v := range nums {
        i := sort.SearchInts(tails, v) // first index with tails[i] >= v
        if i == len(tails) {
            tails = append(tails, v)
        } else {
            tails[i] = v
        }
    }
    return len(tails)
}
""",
)

C(
    "Missing Number",
    sig="func missingNumber(nums []int) int",
    ret="0",
    main=r"""
fmt.Println(missingNumber(drvInts(drvLine(L, 0))))
""",
    solution=r"""
// The numbers 0..n sum to n(n+1)/2; subtracting the values that are present leaves the
// missing one. Time O(n), space O(1).
func missingNumber(nums []int) int {
    n := len(nums)
    missing := n * (n + 1) / 2
    for _, v := range nums {
        missing -= v
    }
    return missing
}
""",
)

C(
    "Partition Equal Subset Sum",
    sig="func partitionEqualSubsetSum(nums []int) bool",
    ret="false",
    main=r"""
fmt.Println(drvB(partitionEqualSubsetSum(drvInts(drvLine(L, 0)))))
""",
    solution=r"""
// The array splits into two equal halves exactly when some subset sums to total/2.
// Subset-sum DP: reachable[s] says whether a subset of the numbers seen so far sums to s.
// Sums are stored relative to `low` (the sum of all negative numbers), so the same table
// also works when the input contains negative values. Time O(n * range), space O(range).
func partitionEqualSubsetSum(nums []int) bool {
    total, low, high := 0, 0, 0
    for _, v := range nums {
        total += v
        if v < 0 {
            low += v
        } else {
            high += v
        }
    }
    if total%2 != 0 {
        return false
    }
    target := total / 2

    reachable := make([]bool, high-low+1)
    reachable[-low] = true // the empty subset sums to 0
    for _, v := range nums {
        // Walk away from the direction of v so each number is used at most once.
        if v >= 0 {
            for s := high; s-v >= low; s-- {
                reachable[s-low] = reachable[s-low] || reachable[s-v-low]
            }
        } else {
            for s := low; s-v <= high; s++ {
                reachable[s-low] = reachable[s-low] || reachable[s-v-low]
            }
        }
    }
    return reachable[target-low]
}
""",
)

C(
    "Plus One",
    sig="func plusOne(digits []int) []int",
    ret="[]int{}",
    main=r"""
fmt.Println(drvJoin(plusOne(drvInts(drvLine(L, 0)))))
""",
    solution=r"""
// Add one from the last digit: a digit below 9 absorbs the carry and ends the work; a 9
// becomes 0 and the carry moves left. All nines need one extra leading digit.
// Time O(n), space O(1) unless the number grows.
func plusOne(digits []int) []int {
    for i := len(digits) - 1; i >= 0; i-- {
        if digits[i] < 9 {
            digits[i]++
            return digits
        }
        digits[i] = 0
    }
    return append([]int{1}, digits...)
}
""",
)

C(
    "Squares of a Sorted Array",
    sig="func sortedSquares(nums []int) []int",
    ret="[]int{}",
    main=r"""
fmt.Println(drvJoin(sortedSquares(drvInts(drvLine(L, 0)))))
""",
    solution=r"""
import "sort"

// In a sorted array the largest squares are at the two ends, so two pointers fill the
// result from the back in O(n). Input that is not sorted in non-decreasing order is
// sorted first, which keeps the function correct for any array.
func sortedSquares(nums []int) []int {
    if !sort.IntsAreSorted(nums) {
        sort.Ints(nums)
    }
    res := make([]int, len(nums))
    left, right := 0, len(nums)-1
    for pos := len(nums) - 1; pos >= 0; pos-- {
        l, r := nums[left]*nums[left], nums[right]*nums[right]
        if l > r {
            res[pos] = l
            left++
        } else {
            res[pos] = r
            right--
        }
    }
    return res
}
""",
)

C(
    "Unique Paths",
    sig="func uniquePaths(m int, n int) int",
    ret="0",
    main=r"""
// Line 1: m (rows). Line 2: n (columns).
m, n := 0, 0
if strings.TrimSpace(drvLine(L, 0)) != "" {
    m = drvInt(drvLine(L, 0))
}
if strings.TrimSpace(drvLine(L, 1)) != "" {
    n = drvInt(drvLine(L, 1))
}
fmt.Println(uniquePaths(m, n))
""",
    solution=r"""
// DP with a single row: the paths into a cell are the paths into the cell above
// (old row[c]) plus the paths into the cell on its left (row[c-1]).
// Time O(m * n), space O(n).
func uniquePaths(m int, n int) int {
    if m <= 0 || n <= 0 {
        return 0
    }
    row := make([]int, n)
    for c := range row {
        row[c] = 1 // one way along the top edge
    }
    for r := 1; r < m; r++ {
        for c := 1; c < n; c++ {
            row[c] += row[c-1]
        }
    }
    return row[n-1]
}
""",
)

C(
    "Valid Palindrome",
    sig="func isPalindrome(s string) bool",
    ret="false",
    main=r"""
fmt.Println(drvB(isPalindrome(strings.TrimSpace(drvLine(L, 0)))))
""",
    solution=r"""
// Two pointers moving inwards, skipping everything that is not a letter or digit and
// comparing case-insensitively. Time O(n), space O(1).
func isPalindrome(s string) bool {
    isAlnum := func(c byte) bool {
        return (c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') || (c >= '0' && c <= '9')
    }
    lower := func(c byte) byte {
        if c >= 'A' && c <= 'Z' {
            return c + 'a' - 'A'
        }
        return c
    }
    left, right := 0, len(s)-1
    for left < right {
        switch {
        case !isAlnum(s[left]):
            left++
        case !isAlnum(s[right]):
            right--
        case lower(s[left]) != lower(s[right]):
            return false
        default:
            left++
            right--
        }
    }
    return true
}
""",
)
