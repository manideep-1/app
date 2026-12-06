"""C# contracts, part D: flat-signature problems whose generated C# driver or stored C# solution was broken."""
from csharp_contracts import C

C(
    "Decode Ways",
    sig="public int decodeWays(string s)",
    ret="0",
    main=r"""
Console.WriteLine(new Solution().decodeWays(Line(L, 0).Trim()));
""",
    solution=r"""
public class Solution {
    public int decodeWays(string s) {
        if (string.IsNullOrEmpty(s) || s[0] == '0') return 0;
        // prev2 / prev1: number of decodings of the prefixes ending two / one characters back.
        int prev2 = 1, prev1 = 1;
        for (int i = 1; i < s.Length; i++) {
            int cur = 0;
            if (s[i] != '0') cur += prev1;
            int two = (s[i - 1] - '0') * 10 + (s[i] - '0');
            if (two >= 10 && two <= 26) cur += prev2;
            prev2 = prev1;
            prev1 = cur;
        }
        return prev1;
    }
}
""",
)

C(
    "Letter Combinations of a Phone Number",
    sig="public List<string> letterCombinationsOfAPhoneNumber(string digits)",
    ret="new List<string>()",
    main=r"""
List<string> res = new Solution().letterCombinationsOfAPhoneNumber(Line(L, 0).Trim());
Console.WriteLine(res == null ? "" : string.Join("\n", res));
""",
    solution=r"""
public class Solution {
    private static readonly string[] Keys = { "", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz" };

    public List<string> letterCombinationsOfAPhoneNumber(string digits) {
        var result = new List<string>();
        if (string.IsNullOrEmpty(digits)) return result;
        Backtrack(digits, 0, new StringBuilder(), result);
        return result;
    }

    private void Backtrack(string digits, int index, StringBuilder current, List<string> result) {
        if (index == digits.Length) {
            result.Add(current.ToString());
            return;
        }
        char d = digits[index];
        if (d < '2' || d > '9') return;
        foreach (char letter in Keys[d - '0']) {
            current.Append(letter);
            Backtrack(digits, index + 1, current, result);
            current.Length--;
        }
    }
}
""",
)

C(
    "Longest Palindromic Substring",
    sig="public string longestPalindrome(string s)",
    ret='""',
    main=r"""
Console.WriteLine(new Solution().longestPalindrome(Line(L, 0).Trim()));
""",
    solution=r"""
public class Solution {
    public string longestPalindrome(string s) {
        if (string.IsNullOrEmpty(s)) return "";
        int bestStart = 0, bestLen = 1;
        for (int center = 0; center < s.Length; center++) {
            // Odd length (center, center) and even length (center, center + 1).
            for (int even = 0; even <= 1; even++) {
                int left = center, right = center + even;
                while (left >= 0 && right < s.Length && s[left] == s[right]) {
                    left--;
                    right++;
                }
                int len = right - left - 1;
                int start = left + 1;
                if (len > bestLen || (len == bestLen && start < bestStart)) {
                    bestLen = len;
                    bestStart = start;
                }
            }
        }
        return s.Substring(bestStart, bestLen);
    }
}
""",
)

C(
    "Longest Substring Without Repeating Characters",
    sig="public int lengthOfLongestSubstring(string s)",
    ret="0",
    main=r"""
Console.WriteLine(new Solution().lengthOfLongestSubstring(Line(L, 0).Trim()));
""",
    solution=r"""
public class Solution {
    public int lengthOfLongestSubstring(string s) {
        var lastSeen = new Dictionary<char, int>();
        int best = 0, left = 0;
        for (int right = 0; right < s.Length; right++) {
            if (lastSeen.TryGetValue(s[right], out int prev) && prev >= left) left = prev + 1;
            lastSeen[s[right]] = right;
            best = Math.Max(best, right - left + 1);
        }
        return best;
    }
}
""",
)

C(
    "Merge Two Sorted Lists",
    sig="public int[] mergeTwoLists(int[] l1, int[] l2)",
    ret="new int[0]",
    main=r"""
// Line 1: first sorted list. Line 2: second sorted list.
Console.WriteLine(Join(new Solution().mergeTwoLists(Ints(Line(L, 0)), Ints(Line(L, 1)))));
""",
    solution=r"""
public class Solution {
    public int[] mergeTwoLists(int[] l1, int[] l2) {
        int[] merged = new int[l1.Length + l2.Length];
        int i = 0, j = 0, k = 0;
        while (i < l1.Length && j < l2.Length) {
            merged[k++] = l1[i] <= l2[j] ? l1[i++] : l2[j++];
        }
        while (i < l1.Length) merged[k++] = l1[i++];
        while (j < l2.Length) merged[k++] = l2[j++];
        return merged;
    }
}
""",
)

C(
    "Move Zeroes",
    sig="public void moveZeroes(int[] nums)",
    main=r"""
// Modify nums in place; the driver prints the array afterwards.
int[] nums = Ints(Line(L, 0));
new Solution().moveZeroes(nums);
Console.WriteLine(Join(nums));
""",
    solution=r"""
public class Solution {
    public void moveZeroes(int[] nums) {
        int write = 0;
        for (int read = 0; read < nums.Length; read++) {
            if (nums[read] != 0) {
                (nums[write], nums[read]) = (nums[read], nums[write]);
                write++;
            }
        }
    }
}
""",
)

C(
    "Palindromic Substrings",
    sig="public int palindromicSubstrings(string s)",
    ret="0",
    main=r"""
Console.WriteLine(new Solution().palindromicSubstrings(Line(L, 0).Trim()));
""",
    solution=r"""
public class Solution {
    public int palindromicSubstrings(string s) {
        int count = 0;
        for (int center = 0; center < s.Length; center++) {
            count += Expand(s, center, center);     // odd length
            count += Expand(s, center, center + 1); // even length
        }
        return count;
    }

    private int Expand(string s, int left, int right) {
        int found = 0;
        while (left >= 0 && right < s.Length && s[left] == s[right]) {
            found++;
            left--;
            right++;
        }
        return found;
    }
}
""",
)

C(
    "Reverse Words in a String",
    sig="public string reverseWords(string s)",
    ret='""',
    main=r"""
Console.WriteLine(new Solution().reverseWords(Line(L, 0).Trim()));
""",
    solution=r"""
public class Solution {
    public string reverseWords(string s) {
        string[] words = s.Split(' ', StringSplitOptions.RemoveEmptyEntries);
        Array.Reverse(words);
        return string.Join(" ", words);
    }
}
""",
)

C(
    "Rotate Array",
    sig="public void rotate(int[] nums, int k)",
    main=r"""
// Line 1: nums. Line 2: k. Rotate in place; the driver prints the array afterwards.
int[] nums = Ints(Line(L, 0));
int k = Line(L, 1).Trim().Length > 0 ? int.Parse(Line(L, 1).Trim()) : 0;
new Solution().rotate(nums, k);
Console.WriteLine(Join(nums));
""",
    solution=r"""
public class Solution {
    public void rotate(int[] nums, int k) {
        int n = nums.Length;
        if (n == 0) return;
        k %= n;
        // Reverse everything, then reverse the two parts.
        Array.Reverse(nums);
        Array.Reverse(nums, 0, k);
        Array.Reverse(nums, k, n - k);
    }
}
""",
)

C(
    "Set Matrix Zeroes",
    sig="public void setMatrixZeroes(int[][] matrix)",
    main=r"""
// Line 1: "rows cols". Then the matrix. Modify in place; the driver prints the matrix afterwards.
int[] dims = Ints(Line(L, 0));
int rows = dims[0], cols = dims.Length > 1 ? dims[1] : int.MaxValue;
int[][] matrix = Matrix(L, 1, 1 + rows).Select(r => r.Take(cols).ToArray()).ToArray();
new Solution().setMatrixZeroes(matrix);
Console.WriteLine(Rows(matrix));
""",
    solution=r"""
public class Solution {
    public void setMatrixZeroes(int[][] matrix) {
        int m = matrix.Length;
        if (m == 0) return;
        int n = matrix[0].Length;
        bool[] zeroRow = new bool[m], zeroCol = new bool[n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (matrix[i][j] == 0) {
                    zeroRow[i] = true;
                    zeroCol[j] = true;
                }
            }
        }
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (zeroRow[i] || zeroCol[j]) matrix[i][j] = 0;
            }
        }
    }
}
""",
)

C(
    "Sort Colors",
    sig="public void sortColors(int[] nums)",
    main=r"""
// Sort in place; the driver prints the array afterwards.
int[] nums = Ints(Line(L, 0));
new Solution().sortColors(nums);
Console.WriteLine(Join(nums));
""",
    solution=r"""
public class Solution {
    public void sortColors(int[] nums) {
        if (nums.Length == 0) return;
        // Counting sort: one pass to count each colour, one pass to write them back in order.
        int min = nums.Min(), max = nums.Max();
        int[] count = new int[max - min + 1];
        foreach (int num in nums) count[num - min]++;
        int write = 0;
        for (int value = 0; value < count.Length; value++) {
            for (int c = 0; c < count[value]; c++) nums[write++] = value + min;
        }
    }
}
""",
)

C(
    "Spiral Matrix",
    sig="public List<int> spiralMatrix(int[][] matrix)",
    ret="new List<int>()",
    main=r"""
// Line 1: "rows cols". Then the matrix, one row per line.
int[] dims = Ints(Line(L, 0));
int rows = dims[0], cols = dims.Length > 1 ? dims[1] : int.MaxValue;
int[][] matrix = Matrix(L, 1, 1 + rows).Select(r => r.Take(cols).ToArray()).ToArray();
Console.WriteLine(Join(new Solution().spiralMatrix(matrix)));
""",
    solution=r"""
public class Solution {
    public List<int> spiralMatrix(int[][] matrix) {
        var result = new List<int>();
        if (matrix.Length == 0 || matrix[0].Length == 0) return result;
        int top = 0, bottom = matrix.Length - 1, left = 0, right = matrix[0].Length - 1;
        while (top <= bottom && left <= right) {
            for (int c = left; c <= right; c++) result.Add(matrix[top][c]);
            top++;
            for (int r = top; r <= bottom; r++) result.Add(matrix[r][right]);
            right--;
            if (top <= bottom) {
                for (int c = right; c >= left; c--) result.Add(matrix[bottom][c]);
                bottom--;
            }
            if (left <= right) {
                for (int r = bottom; r >= top; r--) result.Add(matrix[r][left]);
                left++;
            }
        }
        return result;
    }
}
""",
)

C(
    "Valid Anagram",
    sig="public bool isAnagram(string s, string t)",
    ret="false",
    main=r"""
Console.WriteLine(B(new Solution().isAnagram(Line(L, 0).Trim(), Line(L, 1).Trim())));
""",
    solution=r"""
public class Solution {
    public bool isAnagram(string s, string t) {
        if (s.Length != t.Length) return false;
        var count = new Dictionary<char, int>();
        foreach (char c in s) count[c] = count.GetValueOrDefault(c) + 1;
        foreach (char c in t) {
            if (!count.TryGetValue(c, out int left) || left == 0) return false;
            count[c] = left - 1;
        }
        return true;
    }
}
""",
)
