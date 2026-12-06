"""C++ contracts, part D (see cpp_contracts.py): flat-signature problems whose generated C++ driver
is not enough (boolean results must print as true/false, and solutions need the full header set)."""
from cpp_contracts import C

C(
    "Contains Duplicate",
    sig="bool containsDuplicate(vector<int>& nums)",
    ret="false",
    main=r"""
vector<int> nums = ints(line(L, 0));
cout << b(Solution().containsDuplicate(nums)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool containsDuplicate(vector<int>& nums) {
        unordered_set<int> seen;
        for (int num : nums) {
            // insert() reports whether the value was new.
            if (!seen.insert(num).second) return true;
        }
        return false;
    }
};
""",
)

C(
    "Continuous Subarray Sum",
    sig="bool checkSubarraySum(vector<int>& nums, int k)",
    ret="false",
    main=r"""
// Line 1: nums. Line 2: k.
vector<int> nums = ints(line(L, 0));
int k = trim(line(L, 1)).empty() ? 0 : toInt(line(L, 1));
cout << b(Solution().checkSubarraySum(nums, k)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool checkSubarraySum(vector<int>& nums, int k) {
        // Two prefix sums with the same remainder mod k enclose a subarray whose sum is a multiple of k.
        unordered_map<int, int> firstIndex;  // remainder -> earliest index where it occurred
        firstIndex[0] = -1;
        int sum = 0;
        for (int i = 0; i < (int)nums.size(); i++) {
            sum += nums[i];
            if (k != 0) sum %= k;
            auto it = firstIndex.find(sum);
            if (it != firstIndex.end()) {
                if (i - it->second > 1) return true;  // at least two elements
            } else {
                firstIndex[sum] = i;
            }
        }
        return false;
    }
};
""",
)

C(
    "Happy Number",
    sig="bool isHappy(int n)",
    ret="false",
    main=r"""
int n = trim(line(L, 0)).empty() ? 0 : toInt(line(L, 0));
cout << b(Solution().isHappy(n)) << "\n";
""",
    solution=r"""
class Solution {
    int sumOfSquaredDigits(int n) {
        int total = 0;
        while (n > 0) {
            int digit = n % 10;
            total += digit * digit;
            n /= 10;
        }
        return total;
    }

public:
    bool isHappy(int n) {
        // Floyd's cycle detection on the sequence n -> sum of squared digits: O(1) extra space.
        int slow = n, fast = n;
        do {
            slow = sumOfSquaredDigits(slow);
            fast = sumOfSquaredDigits(sumOfSquaredDigits(fast));
        } while (slow != fast);
        return slow == 1;
    }
};
""",
)

C(
    "Isomorphic Strings",
    sig="bool isIsomorphic(string s, string t)",
    ret="false",
    main=r"""
string s = trim(line(L, 0));
string t = trim(line(L, 1));
cout << b(Solution().isIsomorphic(s, t)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool isIsomorphic(string s, string t) {
        if (s.size() != t.size()) return false;
        // The mapping must be consistent in both directions.
        unsigned char sToT[256] = {}, tToS[256] = {};
        bool sSeen[256] = {}, tSeen[256] = {};
        for (size_t i = 0; i < s.size(); i++) {
            unsigned char a = s[i], c = t[i];
            if (sSeen[a] && sToT[a] != c) return false;
            if (tSeen[c] && tToS[c] != a) return false;
            sSeen[a] = tSeen[c] = true;
            sToT[a] = c;
            tToS[c] = a;
        }
        return true;
    }
};
""",
)

C(
    "Jump Game",
    sig="bool canJump(vector<int>& nums)",
    ret="false",
    main=r"""
vector<int> nums = ints(line(L, 0));
cout << b(Solution().canJump(nums)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool canJump(vector<int>& nums) {
        int n = nums.size();
        int maxReach = 0;  // farthest index reachable so far
        for (int i = 0; i < n; i++) {
            if (i > maxReach) return false;  // stuck before reaching index i
            maxReach = max(maxReach, i + nums[i]);
            if (maxReach >= n - 1) return true;
        }
        return false;
    }
};
""",
)

C(
    "Jump Game II",
    sig="int jump(vector<int>& nums)",
    ret="0",
    main=r"""
vector<int> nums = ints(line(L, 0));
cout << Solution().jump(nums) << "\n";
""",
    solution=r"""
class Solution {
public:
    int jump(vector<int>& nums) {
        int n = nums.size();
        if (n <= 1) return 0;
        // Greedy BFS by levels: [.., currentEnd] is everything reachable with `jumps` jumps.
        int jumps = 0, currentEnd = 0, farthest = 0;
        for (int i = 0; i < n - 1; i++) {
            farthest = max(farthest, i + nums[i]);
            if (i == currentEnd) {
                jumps++;
                currentEnd = farthest;
            }
        }
        return jumps;
    }
};
""",
)

C(
    "Number of 1 Bits",
    sig="int hammingWeight(int n)",
    ret="0",
    main=r"""
int n = trim(line(L, 0)).empty() ? 0 : toInt(line(L, 0));
cout << Solution().hammingWeight(n) << "\n";
""",
    solution=r"""
class Solution {
public:
    int hammingWeight(int n) {
        int count = 0;
        while (n > 0) {
            n &= n - 1;  // clears the lowest set bit
            count++;
        }
        return count;
    }
};
""",
)

C(
    "Partition Equal Subset Sum",
    sig="bool partitionEqualSubsetSum(vector<int>& data)",
    ret="false",
    main=r"""
vector<int> nums = ints(line(L, 0));
cout << b(Solution().partitionEqualSubsetSum(nums)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool partitionEqualSubsetSum(vector<int>& data) {
        int total = 0, lowest = 0, highest = 0;  // lowest/highest: smallest and largest subset sums
        for (int num : data) {
            total += num;
            if (num < 0) lowest += num;
            else highest += num;
        }
        if (total % 2 != 0) return false;
        int target = total / 2;
        // Subset-sum DP: reachable[s - lowest] says some subset sums to s.
        // The offset keeps the table valid when the input contains negative numbers.
        vector<bool> reachable(highest - lowest + 1, false);
        reachable[0 - lowest] = true;
        for (int num : data) {
            // Walk away from the direction of the shift so every number is used at most once.
            if (num >= 0) {
                for (int s = highest; s - num >= lowest; s--) {
                    if (reachable[s - num - lowest]) reachable[s - lowest] = true;
                }
            } else {
                for (int s = lowest; s - num <= highest; s++) {
                    if (reachable[s - num - lowest]) reachable[s - lowest] = true;
                }
            }
        }
        return reachable[target - lowest];
    }
};
""",
)

C(
    "Plus One",
    sig="vector<int> plusOne(vector<int>& digits)",
    ret="{}",
    main=r"""
vector<int> digits = ints(line(L, 0));
vector<int> res = Solution().plusOne(digits);
cout << join(res) << "\n";
""",
    solution=r"""
class Solution {
public:
    vector<int> plusOne(vector<int>& digits) {
        // Add one from the last digit; a 9 becomes 0 and the carry moves left.
        for (int i = (int)digits.size() - 1; i >= 0; i--) {
            if (digits[i] < 9) {
                digits[i]++;
                return digits;
            }
            digits[i] = 0;
        }
        // Every digit was 9: the result is 1 followed by zeros.
        vector<int> result(digits.size() + 1, 0);
        result[0] = 1;
        return result;
    }
};
""",
)

C(
    "Valid Palindrome",
    sig="bool isPalindrome(string s)",
    ret="false",
    main=r"""
string s = trim(line(L, 0));
cout << b(Solution().isPalindrome(s)) << "\n";
""",
    solution=r"""
class Solution {
public:
    bool isPalindrome(string s) {
        // Two pointers moving inward, skipping everything that is not a letter or digit.
        int left = 0, right = (int)s.size() - 1;
        while (left < right) {
            if (!isalnum((unsigned char)s[left])) {
                left++;
            } else if (!isalnum((unsigned char)s[right])) {
                right--;
            } else {
                if (tolower((unsigned char)s[left]) != tolower((unsigned char)s[right])) return false;
                left++;
                right--;
            }
        }
        return true;
    }
};
""",
)
