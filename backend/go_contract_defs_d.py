"""Go contracts, part D (flat-signature problems: strings, arrays and matrices)."""
from go_contracts import C

C(
    "Decode Ways",
    sig="func decodeWays(s string) int",
    ret="0",
    main=r"""
fmt.Println(decodeWays(strings.TrimSpace(drvLine(L, 0))))
""",
    solution=r"""
// DP over prefixes with two rolling values: the ways to decode s[:i] come from taking the
// last digit alone (1-9) and from taking the last two digits together (10-26).
// Time O(n), space O(1).
func decodeWays(s string) int {
    if len(s) == 0 || s[0] == '0' {
        return 0
    }
    prev2, prev1 := 1, 1 // ways for s[:i-2] and s[:i-1]
    for i := 1; i < len(s); i++ {
        cur := 0
        if s[i] != '0' {
            cur += prev1
        }
        if two := int(s[i-1]-'0')*10 + int(s[i]-'0'); two >= 10 && two <= 26 {
            cur += prev2
        }
        prev2, prev1 = prev1, cur
    }
    return prev1
}
""",
)

C(
    "Letter Combinations of a Phone Number",
    sig="func letterCombinationsOfAPhoneNumber(digits string) []string",
    ret="[]string{}",
    main=r"""
fmt.Println(strings.Join(letterCombinationsOfAPhoneNumber(strings.TrimSpace(drvLine(L, 0))), "\n"))
""",
    solution=r"""
// Backtracking: pick one letter for each digit in turn.
// Time O(4^n * n) for n digits, space O(n) besides the output.
func letterCombinationsOfAPhoneNumber(digits string) []string {
    res := []string{}
    if len(digits) == 0 {
        return res
    }
    keys := map[byte]string{
        '2': "abc", '3': "def", '4': "ghi", '5': "jkl",
        '6': "mno", '7': "pqrs", '8': "tuv", '9': "wxyz",
    }
    buf := make([]byte, 0, len(digits))
    var build func(i int)
    build = func(i int) {
        if i == len(digits) {
            res = append(res, string(buf))
            return
        }
        for _, letter := range []byte(keys[digits[i]]) {
            buf = append(buf, letter)
            build(i + 1)
            buf = buf[:len(buf)-1]
        }
    }
    build(0)
    return res
}
""",
)

C(
    "Longest Palindromic Substring",
    sig="func longestPalindrome(s string) string",
    ret='""',
    main=r"""
fmt.Println(longestPalindrome(strings.TrimSpace(drvLine(L, 0))))
""",
    solution=r"""
// Expand around each of the 2n-1 centers (a character, or the gap between two characters)
// and keep the longest palindrome found. Time O(n^2), space O(1).
func longestPalindrome(s string) string {
    start, length := 0, 0
    expand := func(left, right int) {
        for left >= 0 && right < len(s) && s[left] == s[right] {
            left--
            right++
        }
        // The palindrome is s[left+1 : right].
        if right-left-1 > length {
            start, length = left+1, right-left-1
        }
    }
    for i := range s {
        expand(i, i)   // odd length
        expand(i, i+1) // even length
    }
    return s[start : start+length]
}
""",
)

C(
    "Longest Substring Without Repeating Characters",
    sig="func lengthOfLongestSubstring(s string) int",
    ret="0",
    main=r"""
fmt.Println(lengthOfLongestSubstring(strings.TrimSpace(drvLine(L, 0))))
""",
    solution=r"""
// Sliding window: remember where each character was last seen and move the left edge just
// past the previous occurrence whenever a character repeats. Time O(n), space O(alphabet).
func lengthOfLongestSubstring(s string) int {
    lastSeen := map[byte]int{}
    best, left := 0, 0
    for right := 0; right < len(s); right++ {
        if prev, ok := lastSeen[s[right]]; ok && prev >= left {
            left = prev + 1
        }
        lastSeen[s[right]] = right
        best = max(best, right-left+1)
    }
    return best
}
""",
)

C(
    "Merge Two Sorted Lists",
    sig="func mergeTwoLists(l1 []int, l2 []int) []int",
    ret="[]int{}",
    main=r"""
// Line 1: first sorted list. Line 2: second sorted list.
fmt.Println(drvJoin(mergeTwoLists(drvInts(drvLine(L, 0)), drvInts(drvLine(L, 1)))))
""",
    solution=r"""
// Two pointers: repeatedly take the smaller front value, then append whatever is left.
// Time O(m + n), space O(m + n) for the result.
func mergeTwoLists(l1 []int, l2 []int) []int {
    merged := make([]int, 0, len(l1)+len(l2))
    i, j := 0, 0
    for i < len(l1) && j < len(l2) {
        if l1[i] <= l2[j] {
            merged = append(merged, l1[i])
            i++
        } else {
            merged = append(merged, l2[j])
            j++
        }
    }
    merged = append(merged, l1[i:]...)
    return append(merged, l2[j:]...)
}
""",
)

C(
    "Move Zeroes",
    sig="func moveZeroes(nums []int)",
    main=r"""
// Modify nums in place; the driver prints the array afterwards.
nums := drvInts(drvLine(L, 0))
moveZeroes(nums)
fmt.Println(drvJoin(nums))
""",
    solution=r"""
// `write` marks where the next non-zero value belongs; swapping keeps the non-zero values
// in their original order and pushes zeroes to the back. Time O(n), space O(1).
func moveZeroes(nums []int) {
    write := 0
    for read, v := range nums {
        if v != 0 {
            nums[write], nums[read] = nums[read], nums[write]
            write++
        }
    }
}
""",
)

C(
    "Palindromic Substrings",
    sig="func palindromicSubstrings(s string) int",
    ret="0",
    main=r"""
fmt.Println(palindromicSubstrings(strings.TrimSpace(drvLine(L, 0))))
""",
    solution=r"""
// Expand around every center (each character and each gap): every successful expansion
// step is one more palindromic substring. Time O(n^2), space O(1).
func palindromicSubstrings(s string) int {
    count := 0
    expand := func(left, right int) {
        for left >= 0 && right < len(s) && s[left] == s[right] {
            count++
            left--
            right++
        }
    }
    for i := range s {
        expand(i, i)   // odd length
        expand(i, i+1) // even length
    }
    return count
}
""",
)

C(
    "Reverse Words in a String",
    sig="func reverseWords(s string) string",
    ret='""',
    main=r"""
fmt.Println(reverseWords(strings.TrimSpace(drvLine(L, 0))))
""",
    solution=r"""
import "strings"

// Split on whitespace (which also drops extra spaces), reverse the words, join with one space.
// Time O(n), space O(n).
func reverseWords(s string) string {
    words := strings.Fields(s)
    for i, j := 0, len(words)-1; i < j; i, j = i+1, j-1 {
        words[i], words[j] = words[j], words[i]
    }
    return strings.Join(words, " ")
}
""",
)

C(
    "Rotate Array",
    sig="func rotate(nums []int, k int)",
    main=r"""
// Line 1: nums. Line 2: k. Rotate in place; the driver prints the array afterwards.
nums := drvInts(drvLine(L, 0))
k := 0
if strings.TrimSpace(drvLine(L, 1)) != "" {
    k = drvInt(drvLine(L, 1))
}
rotate(nums, k)
fmt.Println(drvJoin(nums))
""",
    solution=r"""
// Three reversals: reverse everything, then the first k values, then the rest.
// Time O(n), space O(1).
func rotate(nums []int, k int) {
    n := len(nums)
    if n == 0 {
        return
    }
    k = ((k % n) + n) % n // also handles k >= n and negative k
    reverse := func(lo, hi int) {
        for ; lo < hi; lo, hi = lo+1, hi-1 {
            nums[lo], nums[hi] = nums[hi], nums[lo]
        }
    }
    reverse(0, n-1)
    reverse(0, k-1)
    reverse(k, n-1)
}
""",
)

C(
    "Set Matrix Zeroes",
    sig="func setMatrixZeroes(matrix [][]int)",
    main=r"""
// Line 1: "rows cols". Then the matrix. Modify in place; the driver prints the matrix afterwards.
rows := drvInts(drvLine(L, 0))[0]
matrix := drvMatrix(L, 1, 1+rows)
setMatrixZeroes(matrix)
fmt.Println(drvRows(matrix))
""",
    solution=r"""
// Use the first row and first column as markers for the rows and columns to clear; two
// flags remember whether the first row/column themselves contain a zero.
// Time O(m * n), space O(1).
func setMatrixZeroes(matrix [][]int) {
    if len(matrix) == 0 || len(matrix[0]) == 0 {
        return
    }
    rows, cols := len(matrix), len(matrix[0])
    firstRowZero, firstColZero := false, false
    for c := 0; c < cols; c++ {
        if matrix[0][c] == 0 {
            firstRowZero = true
        }
    }
    for r := 0; r < rows; r++ {
        if matrix[r][0] == 0 {
            firstColZero = true
        }
    }
    for r := 1; r < rows; r++ {
        for c := 1; c < cols; c++ {
            if matrix[r][c] == 0 {
                matrix[r][0], matrix[0][c] = 0, 0
            }
        }
    }
    for r := 1; r < rows; r++ {
        for c := 1; c < cols; c++ {
            if matrix[r][0] == 0 || matrix[0][c] == 0 {
                matrix[r][c] = 0
            }
        }
    }
    if firstRowZero {
        for c := 0; c < cols; c++ {
            matrix[0][c] = 0
        }
    }
    if firstColZero {
        for r := 0; r < rows; r++ {
            matrix[r][0] = 0
        }
    }
}
""",
)

C(
    "Sort Colors",
    sig="func sortColors(nums []int)",
    main=r"""
// Sort in place; the driver prints the array afterwards.
nums := drvInts(drvLine(L, 0))
sortColors(nums)
fmt.Println(drvJoin(nums))
""",
    solution=r"""
// Counting sort: one pass to count each colour, one pass to write them back in order.
// Time O(n + k), space O(k) for k distinct colour values.
func sortColors(nums []int) {
    if len(nums) == 0 {
        return
    }
    lo, hi := nums[0], nums[0]
    for _, v := range nums {
        lo, hi = min(lo, v), max(hi, v)
    }
    count := make([]int, hi-lo+1)
    for _, v := range nums {
        count[v-lo]++
    }
    write := 0
    for value, c := range count {
        for ; c > 0; c-- {
            nums[write] = value + lo
            write++
        }
    }
}
""",
)

C(
    "Spiral Matrix",
    sig="func spiralMatrix(matrix [][]int) []int",
    ret="[]int{}",
    main=r"""
// Line 1: "rows cols". Then the matrix, one row per line.
dims := drvInts(drvLine(L, 0))
rows := dims[0]
matrix := drvMatrix(L, 1, 1+rows)
if len(dims) > 1 {
    for i := range matrix {
        if len(matrix[i]) > dims[1] {
            matrix[i] = matrix[i][:dims[1]]
        }
    }
}
fmt.Println(drvJoin(spiralMatrix(matrix)))
""",
    solution=r"""
// Peel the matrix layer by layer with four moving boundaries:
// right along the top, down the right side, left along the bottom, up the left side.
// Time O(m * n), space O(1) besides the output.
func spiralMatrix(matrix [][]int) []int {
    res := []int{}
    if len(matrix) == 0 || len(matrix[0]) == 0 {
        return res
    }
    top, bottom := 0, len(matrix)-1
    left, right := 0, len(matrix[0])-1
    for top <= bottom && left <= right {
        for c := left; c <= right; c++ {
            res = append(res, matrix[top][c])
        }
        top++
        for r := top; r <= bottom; r++ {
            res = append(res, matrix[r][right])
        }
        right--
        if top <= bottom {
            for c := right; c >= left; c-- {
                res = append(res, matrix[bottom][c])
            }
            bottom--
        }
        if left <= right {
            for r := bottom; r >= top; r-- {
                res = append(res, matrix[r][left])
            }
            left++
        }
    }
    return res
}
""",
)

C(
    "Valid Anagram",
    sig="func isAnagram(s string, t string) bool",
    ret="false",
    main=r"""
fmt.Println(drvB(isAnagram(strings.TrimSpace(drvLine(L, 0)), strings.TrimSpace(drvLine(L, 1)))))
""",
    solution=r"""
// Count the characters of s, then subtract those of t: the strings are anagrams exactly
// when every count returns to zero. Runes keep it correct for Unicode text.
// Time O(n), space O(alphabet).
func isAnagram(s string, t string) bool {
    if len(s) != len(t) {
        return false
    }
    counts := map[rune]int{}
    for _, r := range s {
        counts[r]++
    }
    for _, r := range t {
        counts[r]--
        if counts[r] < 0 {
            return false
        }
    }
    return true
}
""",
)
