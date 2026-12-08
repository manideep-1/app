"""Batch 25: two-pointer techniques on arrays and strings."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Valid Triangle Number
# ---------------------------------------------------------------------------------------------

def _rand_triangle(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(3, 80), rng.randint(100, 600)])
    hi = rng.choice([5, 50, 1000])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Valid Triangle Number",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Binary Search", "Greedy", "Sorting"],
    companies=["Bloomberg", "LinkedIn", "Amazon"],
    description="""You are given an array nums of non-negative integers, read as stick lengths. Count the triples of positions i < j < k such that the three sticks nums[i], nums[j] and nums[k] can be the sides of a triangle with positive area, i.e. the sum of any two of them is strictly greater than the third.

Triples are counted by position, so equal lengths at different positions form different triples.

Constraints:
- 1 <= nums.length <= 1000
- 0 <= nums[i] <= 1000""",
    fn="triangleNumber",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([3, 4, 4, 6],), ([1, 2, 3, 10],), ([5, 5, 5, 5, 5],)],
    example_notes=["All four triples work: (3,4,4), (3,4,6) twice and (4,4,6)."],
    cases=[([7],), ([2, 3],), ([0, 0, 0],), ([0, 1, 1],), ([1, 1, 2],), ([1000] * 1000,), ([1, 2, 4, 8, 16, 32],)],
    gen=_rand_triangle,
    hints=[
        "After sorting, three lengths a <= b <= c form a triangle exactly when a + b > c.",
        "Fix the largest side c and look for pairs to its left whose sum beats it.",
        "With two pointers at both ends of the prefix: if the pair sums above c, every left index between them works with the right pointer.",
    ],
    approach={
        "title": "Sort and Two Pointers per Largest Side",
        "pattern": "Two pointers moving towards each other on a sorted array, counting many pairs at once.",
        "intuition": "Once sorted, only the condition a + b > c matters for the largest side c. For a fixed c, if nums[i] + nums[j] > c then every index between i and j also works with j, so j - i pairs are counted at once.",
        "algorithm": "Sort. For k from n - 1 down to 2: i = 0, j = k - 1. While i < j: if nums[i] + nums[j] > nums[k], add j - i and decrement j; otherwise increment i.",
        "complexity": "Time O(n^2), space O(1) besides sorting.",
        "time": "O(n^2)",
        "space": "O(1)",
    },
    edge_cases="Fewer than three sticks; zero lengths (never part of a triangle); all sticks equal.",
    pitfalls="Using >= instead of > (degenerate triangles have zero area); counting each pair separately in an O(n^3) loop.",
    solutions={
        "python": '''
def triangleNumber(nums: List[int]) -> int:
    nums.sort()
    count = 0
    for k in range(len(nums) - 1, 1, -1):
        i, j = 0, k - 1
        while i < j:
            if nums[i] + nums[j] > nums[k]:
                count += j - i
                j -= 1
            else:
                i += 1
    return count
''',
        "javascript": '''
function triangleNumber(nums) {
    nums.sort((a, b) => a - b);
    let count = 0;
    for (let k = nums.length - 1; k >= 2; k--) {
        let i = 0, j = k - 1;
        while (i < j) {
            if (nums[i] + nums[j] > nums[k]) {
                count += j - i;
                j--;
            } else {
                i++;
            }
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int triangleNumber(int[] nums) {
        Arrays.sort(nums);
        int count = 0;
        for (int k = nums.length - 1; k >= 2; k--) {
            int i = 0, j = k - 1;
            while (i < j) {
                if (nums[i] + nums[j] > nums[k]) {
                    count += j - i;
                    j--;
                } else {
                    i++;
                }
            }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int triangleNumber(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        int count = 0;
        for (int k = (int) nums.size() - 1; k >= 2; k--) {
            int i = 0, j = k - 1;
            while (i < j) {
                if (nums[i] + nums[j] > nums[k]) {
                    count += j - i;
                    j--;
                } else {
                    i++;
                }
            }
        }
        return count;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int triangleNumber(int* nums, int numsSize) {
    qsort(nums, numsSize, sizeof(int), cmpInt);
    int count = 0;
    for (int k = numsSize - 1; k >= 2; k--) {
        int i = 0, j = k - 1;
        while (i < j) {
            if (nums[i] + nums[j] > nums[k]) {
                count += j - i;
                j--;
            } else {
                i++;
            }
        }
    }
    return count;
}
''',
        "go": '''
import "sort"

func triangleNumber(nums []int) int {
    sort.Ints(nums)
    count := 0
    for k := len(nums) - 1; k >= 2; k-- {
        i, j := 0, k-1
        for i < j {
            if nums[i]+nums[j] > nums[k] {
                count += j - i
                j--
            } else {
                i++
            }
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int triangleNumber(int[] nums) {
        Array.Sort(nums);
        int count = 0;
        for (int k = nums.Length - 1; k >= 2; k--) {
            int i = 0, j = k - 1;
            while (i < j) {
                if (nums[i] + nums[j] > nums[k]) {
                    count += j - i;
                    j--;
                } else {
                    i++;
                }
            }
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# 3Sum Smaller
# ---------------------------------------------------------------------------------------------

def _rand_3sum_smaller(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(3, 60), rng.randint(200, 800)])
    nums = [rng.randint(-100, 100) for _ in range(n)]
    return (nums, rng.randint(-300, 300))


P(
    "3Sum Smaller",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Binary Search", "Sorting"],
    companies=["Google", "Meta"],
    description="""Given an integer array nums and an integer target, count the index triples (i, j, k) with 0 <= i < j < k < nums.length whose values add up to strictly less than target:

    nums[i] + nums[j] + nums[k] < target

Constraints:
- 1 <= nums.length <= 1000
- -100 <= nums[i] <= 100
- -300 <= target <= 300

Follow-up: an O(n^3) scan is easy; aim for O(n^2).""",
    fn="threeSumSmaller",
    params=[("nums", "int[]"), ("target", "int")],
    returns="int",
    examples=[([-1, 4, 0, 2], 3), ([5, 5, 5], 15), ([1, -3, 2, 0, -1], 0)],
    example_notes=["Only -1 + 0 + 2 = 1 is below 3; -1 + 4 + 0 equals 3, which does not count."],
    cases=[([4], 10), ([1, 2], 100), ([0, 0, 0], 1), ([0, 0, 0], 0), ([-100, -100, -100], -299), ([100] * 1000, 300),
           ([-100] * 1000, -299), ([3, 1, 2], 6)],
    gen=_rand_3sum_smaller,
    hints=[
        "Reordering the array does not change how many value triples qualify, so sort it.",
        "Fix the first element and use two pointers j and k on the rest.",
        "If nums[i] + nums[j] + nums[k] < target, then every index between j and k also works as the third one with j.",
    ],
    approach={
        "title": "Sort, Fix One, Two Pointers",
        "pattern": "Two pointers on a sorted suffix that count a whole range of partners at once.",
        "intuition": "Counting triples does not depend on the order, so sort. For a fixed i, if the sum with j and k is below target, replacing k by anything between j + 1 and k only makes it smaller, so k - j triples are found together.",
        "algorithm": "Sort. For each i: j = i + 1, k = n - 1. While j < k: if nums[i] + nums[j] + nums[k] < target, add k - j and increment j; otherwise decrement k.",
        "complexity": "Time O(n^2), space O(1) besides sorting.",
        "time": "O(n^2)",
        "space": "O(1)",
    },
    edge_cases="Fewer than three numbers (answer 0); sums equal to target (not counted); all values equal.",
    pitfalls="Counting only one triple when the sum is small instead of k - j; using <= target.",
    solutions={
        "python": '''
def threeSumSmaller(nums: List[int], target: int) -> int:
    nums.sort()
    n, count = len(nums), 0
    for i in range(n - 2):
        j, k = i + 1, n - 1
        while j < k:
            if nums[i] + nums[j] + nums[k] < target:
                count += k - j
                j += 1
            else:
                k -= 1
    return count
''',
        "javascript": '''
function threeSumSmaller(nums, target) {
    nums.sort((a, b) => a - b);
    const n = nums.length;
    let count = 0;
    for (let i = 0; i < n - 2; i++) {
        let j = i + 1, k = n - 1;
        while (j < k) {
            if (nums[i] + nums[j] + nums[k] < target) {
                count += k - j;
                j++;
            } else {
                k--;
            }
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int threeSumSmaller(int[] nums, int target) {
        Arrays.sort(nums);
        int n = nums.length, count = 0;
        for (int i = 0; i < n - 2; i++) {
            int j = i + 1, k = n - 1;
            while (j < k) {
                if (nums[i] + nums[j] + nums[k] < target) {
                    count += k - j;
                    j++;
                } else {
                    k--;
                }
            }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int threeSumSmaller(vector<int>& nums, int target) {
        sort(nums.begin(), nums.end());
        int n = nums.size(), count = 0;
        for (int i = 0; i < n - 2; i++) {
            int j = i + 1, k = n - 1;
            while (j < k) {
                if (nums[i] + nums[j] + nums[k] < target) {
                    count += k - j;
                    j++;
                } else {
                    k--;
                }
            }
        }
        return count;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int threeSumSmaller(int* nums, int numsSize, int target) {
    qsort(nums, numsSize, sizeof(int), cmpInt);
    int count = 0;
    for (int i = 0; i < numsSize - 2; i++) {
        int j = i + 1, k = numsSize - 1;
        while (j < k) {
            if (nums[i] + nums[j] + nums[k] < target) {
                count += k - j;
                j++;
            } else {
                k--;
            }
        }
    }
    return count;
}
''',
        "go": '''
import "sort"

func threeSumSmaller(nums []int, target int) int {
    sort.Ints(nums)
    n, count := len(nums), 0
    for i := 0; i < n-2; i++ {
        j, k := i+1, n-1
        for j < k {
            if nums[i]+nums[j]+nums[k] < target {
                count += k - j
                j++
            } else {
                k--
            }
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int threeSumSmaller(int[] nums, int target) {
        Array.Sort(nums);
        int n = nums.Length, count = 0;
        for (int i = 0; i < n - 2; i++) {
            int j = i + 1, k = n - 1;
            while (j < k) {
                if (nums[i] + nums[j] + nums[k] < target) {
                    count += k - j;
                    j++;
                } else {
                    k--;
                }
            }
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Boats to Save People
# ---------------------------------------------------------------------------------------------

def _rand_boats(rng):
    limit = rng.choice([rng.randint(1, 10), rng.randint(10, 1000), rng.randint(1000, 30000)])
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 200), rng.randint(500, 3000)])
    return ([rng.randint(1, limit) for _ in range(n)], limit)


P(
    "Boats to Save People",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Greedy", "Sorting"],
    companies=["Amazon", "Google", "Uber"],
    description="""A group of people must cross a river. people[i] is the weight of person i. Every boat holds at most two people, and the total weight in one boat may not exceed limit. Nobody is heavier than limit.

Return the smallest number of boats needed to carry everyone.

Constraints:
- 1 <= people.length <= 5 * 10^4
- 1 <= people[i] <= limit <= 3 * 10^4""",
    fn="numRescueBoats",
    params=[("people", "int[]"), ("limit", "int")],
    returns="int",
    examples=[([4, 1, 3, 2], 5), ([6, 2, 5, 5], 7), ([3, 3], 3)],
    example_notes=["Pair 4 with 1 and 3 with 2: two boats."],
    cases=[([1], 1), ([1, 1], 2), ([1, 1], 1), ([5, 5, 5, 5], 10), ([1, 2, 3, 4, 5, 6], 6), ([30000] * 3, 30000),
           ([1] * 999, 30000)],
    gen=_rand_boats,
    hints=[
        "The heaviest person needs a boat anyway. Who is the best partner for them?",
        "If even the lightest person cannot ride with the heaviest one, the heaviest one goes alone.",
        "Sort and move two pointers inward: one boat per step.",
    ],
    approach={
        "title": "Greedy Pairing with Two Pointers",
        "pattern": "Sort, then pair the heaviest remaining with the lightest remaining.",
        "intuition": "The heaviest person always takes a boat. Pairing them with the lightest person is never worse: if the lightest does not fit, no one does; if they fit, using the lightest leaves heavier people with more options.",
        "algorithm": "Sort. i = 0, j = n - 1, boats = 0. While i <= j: if people[i] + people[j] <= limit, increment i; always decrement j and add a boat.",
        "complexity": "Time O(n log n), space O(1) besides sorting.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="One person; everyone weighs exactly limit (one boat each); everyone light enough to pair.",
    pitfalls="Trying to fit more than two people per boat; pairing greedily in input order without sorting.",
    solutions={
        "python": '''
def numRescueBoats(people: List[int], limit: int) -> int:
    people.sort()
    i, j, boats = 0, len(people) - 1, 0
    while i <= j:
        if people[i] + people[j] <= limit:
            i += 1
        j -= 1
        boats += 1
    return boats
''',
        "javascript": '''
function numRescueBoats(people, limit) {
    people.sort((a, b) => a - b);
    let i = 0, j = people.length - 1, boats = 0;
    while (i <= j) {
        if (people[i] + people[j] <= limit) i++;
        j--;
        boats++;
    }
    return boats;
}
''',
        "java": '''
class Solution {
    public int numRescueBoats(int[] people, int limit) {
        Arrays.sort(people);
        int i = 0, j = people.length - 1, boats = 0;
        while (i <= j) {
            if (people[i] + people[j] <= limit) i++;
            j--;
            boats++;
        }
        return boats;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numRescueBoats(vector<int>& people, int limit) {
        sort(people.begin(), people.end());
        int i = 0, j = (int) people.size() - 1, boats = 0;
        while (i <= j) {
            if (people[i] + people[j] <= limit) i++;
            j--;
            boats++;
        }
        return boats;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int numRescueBoats(int* people, int peopleSize, int limit) {
    qsort(people, peopleSize, sizeof(int), cmpInt);
    int i = 0, j = peopleSize - 1, boats = 0;
    while (i <= j) {
        if (people[i] + people[j] <= limit) i++;
        j--;
        boats++;
    }
    return boats;
}
''',
        "go": '''
import "sort"

func numRescueBoats(people []int, limit int) int {
    sort.Ints(people)
    i, j, boats := 0, len(people)-1, 0
    for i <= j {
        if people[i]+people[j] <= limit {
            i++
        }
        j--
        boats++
    }
    return boats
}
''',
        "csharp": '''
public class Solution {
    public int numRescueBoats(int[] people, int limit) {
        Array.Sort(people);
        int i = 0, j = people.Length - 1, boats = 0;
        while (i <= j) {
            if (people[i] + people[j] <= limit) i++;
            j--;
            boats++;
        }
        return boats;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Bag of Tokens
# ---------------------------------------------------------------------------------------------

def _rand_tokens(rng):
    n = rng.choice([rng.randint(1, 6), rng.randint(5, 60), rng.randint(300, 1000)])
    hi = rng.choice([20, 500, 10**4])
    tokens = [rng.randint(0, hi) for _ in range(n)]
    return (tokens, rng.randint(0, hi))


P(
    "Bag of Tokens",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Greedy", "Sorting"],
    companies=["Google", "Amazon"],
    description="""You start a game with an amount of energy power and a score of 0. You also hold a set of tokens; tokens[i] is the value of token i. Each token can be used at most once, in one of two ways:
- Buy: if your energy is at least tokens[i], lose tokens[i] energy and gain 1 point.
- Sell: if your score is at least 1, lose 1 point and gain tokens[i] energy.

You may use the tokens in any order and leave some unused. Return the highest score you can be holding at any moment of the game.

Constraints:
- 1 <= tokens.length <= 1000
- 0 <= tokens[i], power <= 10^4""",
    fn="bagOfTokensScore",
    params=[("tokens", "int[]"), ("power", "int")],
    returns="int",
    examples=[([60, 20, 90, 40], 50), ([150], 100), ([10, 30, 70], 15)],
    example_notes=["Buy 20 (energy 30, score 1), sell 90 (energy 120, score 0), buy 40 and 60 (energy 20, score 2)."],
    cases=[([5], 5), ([5], 4), ([0, 0, 0], 0), ([100, 200], 150), ([1, 2, 3, 4, 5], 0), ([10000] * 1000, 10000),
           ([1, 100, 100, 100, 1000], 1)],
    gen=_rand_tokens,
    hints=[
        "Buying is best done with the cheapest token, selling with the most valuable one.",
        "Sort the tokens and keep a pointer at each end.",
        "Buy from the cheap end while you can; when you cannot, sell one point at the expensive end, but only if that may help later. Track the best score seen.",
    ],
    approach={
        "title": "Greedy Two Pointers on Sorted Tokens",
        "pattern": "Sort, then consume from the cheap end and refuel from the expensive end.",
        "intuition": "Every point costs one token, so buy the cheapest one available. When energy runs short, trading one point for the largest token gives the most energy back. The score may dip, so remember the maximum.",
        "algorithm": "Sort. lo = 0, hi = n - 1, score = best = 0. While lo <= hi: if power >= tokens[lo], buy it (power -= tokens[lo++], score++, best = max(best, score)); else if score > 0, sell tokens[hi--] (power += it, score--); else stop.",
        "complexity": "Time O(n log n), space O(1) besides sorting.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="Not enough energy for even the cheapest token (answer 0); zero-valued tokens (free points); one token.",
    pitfalls="Returning the final score instead of the best one; selling when it cannot lead to a new purchase still works only if you track the maximum.",
    solutions={
        "python": '''
def bagOfTokensScore(tokens: List[int], power: int) -> int:
    tokens.sort()
    lo, hi = 0, len(tokens) - 1
    score = best = 0
    while lo <= hi:
        if power >= tokens[lo]:
            power -= tokens[lo]
            lo += 1
            score += 1
            best = max(best, score)
        elif score > 0:
            power += tokens[hi]
            hi -= 1
            score -= 1
        else:
            break
    return best
''',
        "javascript": '''
function bagOfTokensScore(tokens, power) {
    tokens.sort((a, b) => a - b);
    let lo = 0, hi = tokens.length - 1, score = 0, best = 0;
    while (lo <= hi) {
        if (power >= tokens[lo]) {
            power -= tokens[lo++];
            score++;
            best = Math.max(best, score);
        } else if (score > 0) {
            power += tokens[hi--];
            score--;
        } else {
            break;
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int bagOfTokensScore(int[] tokens, int power) {
        Arrays.sort(tokens);
        int lo = 0, hi = tokens.length - 1, score = 0, best = 0;
        while (lo <= hi) {
            if (power >= tokens[lo]) {
                power -= tokens[lo++];
                score++;
                best = Math.max(best, score);
            } else if (score > 0) {
                power += tokens[hi--];
                score--;
            } else {
                break;
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int bagOfTokensScore(vector<int>& tokens, int power) {
        sort(tokens.begin(), tokens.end());
        int lo = 0, hi = (int) tokens.size() - 1, score = 0, best = 0;
        while (lo <= hi) {
            if (power >= tokens[lo]) {
                power -= tokens[lo++];
                score++;
                best = max(best, score);
            } else if (score > 0) {
                power += tokens[hi--];
                score--;
            } else {
                break;
            }
        }
        return best;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int bagOfTokensScore(int* tokens, int tokensSize, int power) {
    qsort(tokens, tokensSize, sizeof(int), cmpInt);
    int lo = 0, hi = tokensSize - 1, score = 0, best = 0;
    while (lo <= hi) {
        if (power >= tokens[lo]) {
            power -= tokens[lo++];
            score++;
            if (score > best) best = score;
        } else if (score > 0) {
            power += tokens[hi--];
            score--;
        } else {
            break;
        }
    }
    return best;
}
''',
        "go": '''
import "sort"

func bagOfTokensScore(tokens []int, power int) int {
    sort.Ints(tokens)
    lo, hi, score, best := 0, len(tokens)-1, 0, 0
    for lo <= hi {
        if power >= tokens[lo] {
            power -= tokens[lo]
            lo++
            score++
            if score > best {
                best = score
            }
        } else if score > 0 {
            power += tokens[hi]
            hi--
            score--
        } else {
            break
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int bagOfTokensScore(int[] tokens, int power) {
        Array.Sort(tokens);
        int lo = 0, hi = tokens.Length - 1, score = 0, best = 0;
        while (lo <= hi) {
            if (power >= tokens[lo]) {
                power -= tokens[lo++];
                score++;
                best = Math.Max(best, score);
            } else if (score > 0) {
                power += tokens[hi--];
                score--;
            } else {
                break;
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Length of String After Deleting Similar Ends
# ---------------------------------------------------------------------------------------------

def _rand_similar_ends(rng):
    # Mirrored runs make long chains of deletions likely; a random middle adds variety.
    runs = []
    for _ in range(rng.randint(0, 40)):
        runs.append((rng.choice("abc"), rng.randint(1, 4), rng.randint(1, 4)))
    middle = "".join(rng.choice("abc") for _ in range(rng.randint(0, 6)))
    left = "".join(ch * a for ch, a, _ in runs)
    right = "".join(ch * b for ch, _, b in reversed(runs))
    s = left + middle + right
    if rng.random() < 0.2:
        s = "".join(rng.choice("abc") for _ in range(rng.randint(1, 3000)))
    return (s if s else rng.choice("abc"),)


P(
    "Minimum Length of String After Deleting Similar Ends",
    difficulty="medium",
    tags=["Two Pointers", "String"],
    companies=["Amazon", "Goldman Sachs"],
    description="""You are given a string s made of the letters 'a', 'b' and 'c'. You may repeat the following move any number of times:
- choose a non-empty prefix of s whose characters are all the same letter,
- choose a non-empty suffix of s whose characters are all that same letter,
- the prefix and suffix must not overlap (no position belongs to both),
- delete both of them.

Return the smallest length s can be reduced to (possibly 0).

Constraints:
- 1 <= s.length <= 10^5
- s contains only 'a', 'b' and 'c'.""",
    fn="minimumLength",
    params=[("s", "str")],
    returns="int",
    examples=[("bcab",), ("aabccbbaa",), ("cac",)],
    example_notes=["The ends 'b' and 'b' are removed, leaving \"ca\", whose ends differ."],
    cases=[("a",), ("aa",), ("ab",), ("aaa",), ("abba",), ("abcba",), ("cccccc",), ("a" * 5000,), ("ab" * 1000 + "a",)],
    gen=_rand_similar_ends,
    hints=[
        "Only the two ends matter at each step; keep one pointer at each end.",
        "When both ends hold the same letter, it never hurts to delete the whole run of that letter on each side.",
        "Stop when the letters differ or the pointers meet; be careful when a single run spans the whole middle.",
    ],
    approach={
        "title": "Shrink from Both Ends",
        "pattern": "Two pointers moving inward while a condition holds.",
        "intuition": "A move is only possible when the first and last characters match. Deleting the longest run of that letter on both sides is always at least as good as deleting a shorter one, because what remains is a shorter string with the same choices.",
        "algorithm": "i = 0, j = n - 1. While i < j and s[i] == s[j]: let c = s[i]; advance i while i <= j and s[i] == c; move j back while j >= i and s[j] == c. Return j - i + 1.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single character (no move possible, answer 1); a string of one repeated letter of length >= 2 (answer 0); a lone middle character left over.",
    pitfalls="Deleting a single middle character as both prefix and suffix (they would overlap); pointers crossing and giving a negative length.",
    solutions={
        "python": '''
def minimumLength(s: str) -> int:
    i, j = 0, len(s) - 1
    while i < j and s[i] == s[j]:
        c = s[i]
        while i <= j and s[i] == c:
            i += 1
        while j >= i and s[j] == c:
            j -= 1
    return j - i + 1
''',
        "javascript": '''
function minimumLength(s) {
    let i = 0, j = s.length - 1;
    while (i < j && s[i] === s[j]) {
        const c = s[i];
        while (i <= j && s[i] === c) i++;
        while (j >= i && s[j] === c) j--;
    }
    return j - i + 1;
}
''',
        "java": '''
class Solution {
    public int minimumLength(String s) {
        int i = 0, j = s.length() - 1;
        while (i < j && s.charAt(i) == s.charAt(j)) {
            char c = s.charAt(i);
            while (i <= j && s.charAt(i) == c) i++;
            while (j >= i && s.charAt(j) == c) j--;
        }
        return j - i + 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumLength(string s) {
        int i = 0, j = (int) s.size() - 1;
        while (i < j && s[i] == s[j]) {
            char c = s[i];
            while (i <= j && s[i] == c) i++;
            while (j >= i && s[j] == c) j--;
        }
        return j - i + 1;
    }
};
''',
        "c": '''
int minimumLength(char* s) {
    int i = 0, j = (int) strlen(s) - 1;
    while (i < j && s[i] == s[j]) {
        char c = s[i];
        while (i <= j && s[i] == c) i++;
        while (j >= i && s[j] == c) j--;
    }
    return j - i + 1;
}
''',
        "go": '''
func minimumLength(s string) int {
    i, j := 0, len(s)-1
    for i < j && s[i] == s[j] {
        c := s[i]
        for i <= j && s[i] == c {
            i++
        }
        for j >= i && s[j] == c {
            j--
        }
    }
    return j - i + 1
}
''',
        "csharp": '''
public class Solution {
    public int minimumLength(string s) {
        int i = 0, j = s.Length - 1;
        while (i < j && s[i] == s[j]) {
            char c = s[i];
            while (i <= j && s[i] == c) i++;
            while (j >= i && s[j] == c) j--;
        }
        return j - i + 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shortest Distance to a Character
# ---------------------------------------------------------------------------------------------

def _rand_shortest_char(rng):
    alpha = rng.choice(["ab", "abcde", "abcdefghijklmnopqrstuvwxyz"])
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 100), rng.randint(500, 3000)])
    s = "".join(rng.choice(alpha) for _ in range(n))
    return (s, rng.choice(s))


P(
    "Shortest Distance to a Character",
    difficulty="easy",
    tags=["Array", "Two Pointers", "String"],
    companies=["Apple", "Amazon"],
    description="""You are given a lowercase string s and a single lowercase letter c (passed as a string of length 1) that appears in s at least once.

Return an integer array answer of the same length as s where answer[i] is the distance |i - j| from position i to the nearest position j with s[j] == c.

Constraints:
- 1 <= s.length <= 10^4
- s and c contain only lowercase English letters; c.length == 1 and c occurs in s.""",
    fn="shortestToChar",
    params=[("s", "str"), ("c", "str")],
    returns="int[]",
    examples=[("rocketship", "e"), ("xaxxa", "x"), ("q", "q")],
    cases=[("ab", "a"), ("ab", "b"), ("aaaa", "a"), ("baaab", "b"), ("abbbbbbbbbbbbbbb", "a"), ("z" * 3000 + "y", "y")],
    gen=_rand_shortest_char,
    hints=[
        "The nearest occurrence of c is either the last one to the left or the first one to the right.",
        "One pass left to right records the distance to the previous occurrence; a pass right to left handles the next one.",
    ],
    approach={
        "title": "Two Sweeps",
        "pattern": "Left-to-right and right-to-left passes that remember the last seen position.",
        "intuition": "For each index, only the closest c on each side matters. A forward sweep knows the closest one on the left, a backward sweep the closest one on the right; take the smaller distance.",
        "algorithm": "prev = -n. For i = 0..n-1: if s[i] == c set prev = i; answer[i] = i - prev. Then next = 2n. For i = n-1..0: if s[i] == c set next = i; answer[i] = min(answer[i], next - i).",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="c only at one end; every character equal to c (all zeros); a single character.",
    pitfalls="Using a sentinel like infinity that overflows when subtracted; forgetting the positions before the first occurrence.",
    solutions={
        "python": '''
def shortestToChar(s: str, c: str) -> List[int]:
    n = len(s)
    answer = [0] * n
    prev = -n
    for i in range(n):
        if s[i] == c:
            prev = i
        answer[i] = i - prev
    nxt = 2 * n
    for i in range(n - 1, -1, -1):
        if s[i] == c:
            nxt = i
        answer[i] = min(answer[i], nxt - i)
    return answer
''',
        "javascript": '''
function shortestToChar(s, c) {
    const n = s.length;
    const answer = new Array(n);
    let prev = -n;
    for (let i = 0; i < n; i++) {
        if (s[i] === c) prev = i;
        answer[i] = i - prev;
    }
    let next = 2 * n;
    for (let i = n - 1; i >= 0; i--) {
        if (s[i] === c) next = i;
        answer[i] = Math.min(answer[i], next - i);
    }
    return answer;
}
''',
        "java": '''
class Solution {
    public int[] shortestToChar(String s, String c) {
        int n = s.length();
        char ch = c.charAt(0);
        int[] answer = new int[n];
        int prev = -n;
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == ch) prev = i;
            answer[i] = i - prev;
        }
        int next = 2 * n;
        for (int i = n - 1; i >= 0; i--) {
            if (s.charAt(i) == ch) next = i;
            answer[i] = Math.min(answer[i], next - i);
        }
        return answer;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> shortestToChar(string s, string c) {
        int n = s.size();
        char ch = c[0];
        vector<int> answer(n);
        int prev = -n;
        for (int i = 0; i < n; i++) {
            if (s[i] == ch) prev = i;
            answer[i] = i - prev;
        }
        int next = 2 * n;
        for (int i = n - 1; i >= 0; i--) {
            if (s[i] == ch) next = i;
            answer[i] = min(answer[i], next - i);
        }
        return answer;
    }
};
''',
        "c": '''
int* shortestToChar(char* s, char* c, int* returnSize) {
    int n = (int) strlen(s);
    char ch = c[0];
    int* answer = malloc(sizeof(int) * (n > 0 ? n : 1));
    int prev = -n;
    for (int i = 0; i < n; i++) {
        if (s[i] == ch) prev = i;
        answer[i] = i - prev;
    }
    int next = 2 * n;
    for (int i = n - 1; i >= 0; i--) {
        if (s[i] == ch) next = i;
        if (next - i < answer[i]) answer[i] = next - i;
    }
    *returnSize = n;
    return answer;
}
''',
        "go": '''
func shortestToChar(s string, c string) []int {
    n := len(s)
    ch := c[0]
    answer := make([]int, n)
    prev := -n
    for i := 0; i < n; i++ {
        if s[i] == ch {
            prev = i
        }
        answer[i] = i - prev
    }
    next := 2 * n
    for i := n - 1; i >= 0; i-- {
        if s[i] == ch {
            next = i
        }
        if next-i < answer[i] {
            answer[i] = next - i
        }
    }
    return answer
}
''',
        "csharp": '''
public class Solution {
    public int[] shortestToChar(string s, string c) {
        int n = s.Length;
        char ch = c[0];
        int[] answer = new int[n];
        int prev = -n;
        for (int i = 0; i < n; i++) {
            if (s[i] == ch) prev = i;
            answer[i] = i - prev;
        }
        int next = 2 * n;
        for (int i = n - 1; i >= 0; i--) {
            if (s[i] == ch) next = i;
            answer[i] = Math.Min(answer[i], next - i);
        }
        return answer;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Next Greater Element III
# ---------------------------------------------------------------------------------------------

def _rand_next_greater(rng):
    kind = rng.randint(0, 4)
    if kind == 0:
        return (rng.randint(1, 2**31 - 1),)
    if kind == 1:
        return (rng.randint(1, 10**rng.randint(1, 6)),)
    if kind == 2:  # few distinct digits -> repeated digits
        digits = rng.choice(["12", "019", "55", "38"])
        s = "".join(rng.choice(digits) for _ in range(rng.randint(1, 9))).lstrip("0") or "1"
        return (int(s),)
    if kind == 3:  # descending digits -> no answer
        s = "".join(sorted((rng.choice("0123456789") for _ in range(rng.randint(1, 9))), reverse=True)).lstrip("0") or "7"
        return (int(s),)
    return (rng.randint(2 * 10**9, 2**31 - 1),)


P(
    "Next Greater Element III",
    difficulty="medium",
    tags=["Math", "Two Pointers", "String"],
    companies=["Microsoft", "Bloomberg", "Amazon"],
    description="""Given a positive integer n, find the smallest integer that is strictly greater than n and is written with exactly the same multiset of decimal digits as n (each digit used as many times as it appears in n).

Return that integer, or -1 when no such integer exists or when it does not fit in a signed 32-bit integer (it is larger than 2^31 - 1).

Constraints:
- 1 <= n <= 2^31 - 1""",
    fn="nextGreaterElement",
    params=[("n", "int")],
    returns="int",
    examples=[(1243,), (54,), (2147483476,)],
    example_notes=["Rearranging 1, 2, 4, 3 gives 1324 as the next larger value."],
    cases=[(1,), (12,), (21,), (11,), (101,), (2147483647,), (2147483486,), (1999999999,), (230241,), (115,), (12443322,)],
    gen=_rand_next_greater,
    hints=[
        "This is the next permutation of the digit sequence.",
        "Scan from the right for the first digit that is smaller than the digit after it. If none exists, the digits are in descending order and there is no answer.",
        "Swap that digit with the smallest larger digit to its right, then reverse the tail. Check the result against 2^31 - 1 using a 64-bit value.",
    ],
    approach={
        "title": "Next Permutation of the Digits",
        "pattern": "Find the pivot from the right, swap, then reverse the suffix with two pointers.",
        "intuition": "To grow the number as little as possible, change the rightmost position that can grow. Everything right of the pivot is descending; swapping in the next larger digit from there and putting the tail in ascending order gives the smallest larger arrangement.",
        "algorithm": "Split n into digits. i = the largest index with d[i] < d[i+1]; if none, return -1. j = the largest index with d[j] > d[i]; swap d[i], d[j]; reverse d[i+1..]. Rebuild the value in 64 bits and return it if it is <= 2^31 - 1, else -1.",
        "complexity": "Time O(k), space O(k) for k = number of digits (at most 10).",
        "time": "O(log n)",
        "space": "O(log n)",
    },
    edge_cases="Single-digit n; digits already in descending order (e.g. 54); results that exceed 2^31 - 1; repeated digits.",
    pitfalls="Using > instead of >= when finding the pivot with repeated digits; 32-bit overflow when rebuilding the number.",
    solutions={
        "python": '''
def nextGreaterElement(n: int) -> int:
    d = list(str(n))
    i = len(d) - 2
    while i >= 0 and d[i] >= d[i + 1]:
        i -= 1
    if i < 0:
        return -1
    j = len(d) - 1
    while d[j] <= d[i]:
        j -= 1
    d[i], d[j] = d[j], d[i]
    d[i + 1:] = reversed(d[i + 1:])
    value = int("".join(d))
    return value if value <= 2**31 - 1 else -1
''',
        "javascript": '''
function nextGreaterElement(n) {
    const d = String(n).split("");
    let i = d.length - 2;
    while (i >= 0 && d[i] >= d[i + 1]) i--;
    if (i < 0) return -1;
    let j = d.length - 1;
    while (d[j] <= d[i]) j--;
    [d[i], d[j]] = [d[j], d[i]];
    for (let a = i + 1, b = d.length - 1; a < b; a++, b--) [d[a], d[b]] = [d[b], d[a]];
    const value = Number(d.join(""));
    return value <= 2147483647 ? value : -1;
}
''',
        "java": '''
class Solution {
    public int nextGreaterElement(int n) {
        char[] d = Integer.toString(n).toCharArray();
        int i = d.length - 2;
        while (i >= 0 && d[i] >= d[i + 1]) i--;
        if (i < 0) return -1;
        int j = d.length - 1;
        while (d[j] <= d[i]) j--;
        char t = d[i]; d[i] = d[j]; d[j] = t;
        for (int a = i + 1, b = d.length - 1; a < b; a++, b--) {
            t = d[a]; d[a] = d[b]; d[b] = t;
        }
        long value = Long.parseLong(new String(d));
        return value <= Integer.MAX_VALUE ? (int) value : -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int nextGreaterElement(int n) {
        string d = to_string(n);
        int i = (int) d.size() - 2;
        while (i >= 0 && d[i] >= d[i + 1]) i--;
        if (i < 0) return -1;
        int j = (int) d.size() - 1;
        while (d[j] <= d[i]) j--;
        swap(d[i], d[j]);
        reverse(d.begin() + i + 1, d.end());
        long long value = stoll(d);
        return value <= INT_MAX ? (int) value : -1;
    }
};
''',
        "c": '''
int nextGreaterElement(int n) {
    int d[12], len = 0;
    for (int x = n; x > 0; x /= 10) d[len++] = x % 10;
    /* d holds the digits least significant first; put the most significant first */
    for (int a = 0, b = len - 1; a < b; a++, b--) { int t = d[a]; d[a] = d[b]; d[b] = t; }
    int i = len - 2;
    while (i >= 0 && d[i] >= d[i + 1]) i--;
    if (i < 0) return -1;
    int j = len - 1;
    while (d[j] <= d[i]) j--;
    int t = d[i]; d[i] = d[j]; d[j] = t;
    for (int a = i + 1, b = len - 1; a < b; a++, b--) { t = d[a]; d[a] = d[b]; d[b] = t; }
    long long value = 0;
    for (int k = 0; k < len; k++) value = value * 10 + d[k];
    return value <= INT_MAX ? (int) value : -1;
}
''',
        "go": '''
func nextGreaterElement(n int) int {
    d := []int{}
    for x := n; x > 0; x /= 10 {
        d = append(d, x%10)
    }
    // d holds the digits least significant first; put the most significant first
    for a, b := 0, len(d)-1; a < b; a, b = a+1, b-1 {
        d[a], d[b] = d[b], d[a]
    }
    i := len(d) - 2
    for i >= 0 && d[i] >= d[i+1] {
        i--
    }
    if i < 0 {
        return -1
    }
    j := len(d) - 1
    for d[j] <= d[i] {
        j--
    }
    d[i], d[j] = d[j], d[i]
    for a, b := i+1, len(d)-1; a < b; a, b = a+1, b-1 {
        d[a], d[b] = d[b], d[a]
    }
    value := 0
    for _, x := range d {
        value = value*10 + x
    }
    if value > 2147483647 {
        return -1
    }
    return value
}
''',
        "csharp": '''
public class Solution {
    public int nextGreaterElement(int n) {
        char[] d = n.ToString().ToCharArray();
        int i = d.Length - 2;
        while (i >= 0 && d[i] >= d[i + 1]) i--;
        if (i < 0) return -1;
        int j = d.Length - 1;
        while (d[j] <= d[i]) j--;
        (d[i], d[j]) = (d[j], d[i]);
        Array.Reverse(d, i + 1, d.Length - i - 1);
        long value = long.Parse(new string(d));
        return value <= int.MaxValue ? (int) value : -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Mountain in Array
# ---------------------------------------------------------------------------------------------

def _rand_mountain(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(8, 100), rng.randint(500, 3000)])
    hi = rng.choice([2, 5, 10**4])
    if rng.random() < 0.4:
        # Build from up/down/flat segments to create several mountains.
        arr, cur = [], rng.randint(0, 50)
        while len(arr) < n:
            step = rng.choice([1, -1, 0])
            for _ in range(rng.randint(1, 8)):
                cur = max(0, min(10**4, cur + step * rng.randint(1, 3)))
                arr.append(cur)
        return (arr[:n],)
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Longest Mountain in Array",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Dynamic Programming", "Enumeration"],
    companies=["Google", "Amazon"],
    description="""A mountain is a contiguous subarray of length at least 3 that strictly increases up to some peak and then strictly decreases: there is a peak position p inside it, not at either end, with every step before p going up and every step after p going down.

Given an integer array arr, return the length of the longest mountain in it, or 0 if it contains none.

Constraints:
- 1 <= arr.length <= 10^4
- 0 <= arr[i] <= 10^4

Follow-up: can you do it in one pass with O(1) extra space?""",
    fn="longestMountain",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([1, 3, 6, 2, 0, 4, 4],), ([5, 5, 5],), ([0, 2, 1, 3, 5, 4, 2, 1],)],
    example_notes=["The mountain [1, 3, 6, 2, 0] has length 5."],
    cases=[([1],), ([1, 2],), ([1, 2, 1],), ([1, 2, 3],), ([3, 2, 1],), ([1, 2, 2, 1],), ([0, 1, 0, 1, 0],),
           (list(range(1500)) + list(range(1500, -1, -1)),)],
    gen=_rand_mountain,
    hints=[
        "A mountain starts at a point where the array begins to go up.",
        "From a start, walk up as long as values increase, then walk down as long as they decrease; a mountain needs at least one step in each direction.",
        "The next mountain can start where this one ended, so the whole scan is linear.",
    ],
    approach={
        "title": "One Pass Walk Up and Down",
        "pattern": "Two pointers: a base marking the start and an end pointer that climbs and descends.",
        "intuition": "Every mountain is an increasing run immediately followed by a decreasing run. Mountains can share only their boundary points, so after measuring one, the search continues from where it ended.",
        "algorithm": "base = 0. While base < n: end = base. If arr[end] < arr[end+1], climb while increasing; then, if arr[end] > arr[end+1], descend while decreasing and record end - base + 1. Set base = max(end, base + 1).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Arrays shorter than 3; only increasing or only decreasing; plateaus (equal neighbours break a mountain).",
    pitfalls="Counting a slope without a peak (only up or only down); treating equal neighbours as part of a slope.",
    solutions={
        "python": '''
def longestMountain(arr: List[int]) -> int:
    n, best, base = len(arr), 0, 0
    while base < n:
        end = base
        if end + 1 < n and arr[end] < arr[end + 1]:
            while end + 1 < n and arr[end] < arr[end + 1]:
                end += 1
            if end + 1 < n and arr[end] > arr[end + 1]:
                while end + 1 < n and arr[end] > arr[end + 1]:
                    end += 1
                best = max(best, end - base + 1)
        base = max(end, base + 1)
    return best
''',
        "javascript": '''
function longestMountain(arr) {
    const n = arr.length;
    let best = 0, base = 0;
    while (base < n) {
        let end = base;
        if (end + 1 < n && arr[end] < arr[end + 1]) {
            while (end + 1 < n && arr[end] < arr[end + 1]) end++;
            if (end + 1 < n && arr[end] > arr[end + 1]) {
                while (end + 1 < n && arr[end] > arr[end + 1]) end++;
                best = Math.max(best, end - base + 1);
            }
        }
        base = Math.max(end, base + 1);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestMountain(int[] arr) {
        int n = arr.length, best = 0, base = 0;
        while (base < n) {
            int end = base;
            if (end + 1 < n && arr[end] < arr[end + 1]) {
                while (end + 1 < n && arr[end] < arr[end + 1]) end++;
                if (end + 1 < n && arr[end] > arr[end + 1]) {
                    while (end + 1 < n && arr[end] > arr[end + 1]) end++;
                    best = Math.max(best, end - base + 1);
                }
            }
            base = Math.max(end, base + 1);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestMountain(vector<int>& arr) {
        int n = arr.size(), best = 0, base = 0;
        while (base < n) {
            int end = base;
            if (end + 1 < n && arr[end] < arr[end + 1]) {
                while (end + 1 < n && arr[end] < arr[end + 1]) end++;
                if (end + 1 < n && arr[end] > arr[end + 1]) {
                    while (end + 1 < n && arr[end] > arr[end + 1]) end++;
                    best = max(best, end - base + 1);
                }
            }
            base = max(end, base + 1);
        }
        return best;
    }
};
''',
        "c": '''
int longestMountain(int* arr, int arrSize) {
    int n = arrSize, best = 0, base = 0;
    while (base < n) {
        int end = base;
        if (end + 1 < n && arr[end] < arr[end + 1]) {
            while (end + 1 < n && arr[end] < arr[end + 1]) end++;
            if (end + 1 < n && arr[end] > arr[end + 1]) {
                while (end + 1 < n && arr[end] > arr[end + 1]) end++;
                if (end - base + 1 > best) best = end - base + 1;
            }
        }
        base = end > base + 1 ? end : base + 1;
    }
    return best;
}
''',
        "go": '''
func longestMountain(arr []int) int {
    n, best, base := len(arr), 0, 0
    for base < n {
        end := base
        if end+1 < n && arr[end] < arr[end+1] {
            for end+1 < n && arr[end] < arr[end+1] {
                end++
            }
            if end+1 < n && arr[end] > arr[end+1] {
                for end+1 < n && arr[end] > arr[end+1] {
                    end++
                }
                if end-base+1 > best {
                    best = end - base + 1
                }
            }
        }
        if end > base+1 {
            base = end
        } else {
            base++
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int longestMountain(int[] arr) {
        int n = arr.Length, best = 0, b = 0;
        while (b < n) {
            int end = b;
            if (end + 1 < n && arr[end] < arr[end + 1]) {
                while (end + 1 < n && arr[end] < arr[end + 1]) end++;
                if (end + 1 < n && arr[end] > arr[end + 1]) {
                    while (end + 1 < n && arr[end] > arr[end + 1]) end++;
                    best = Math.Max(best, end - b + 1);
                }
            }
            b = Math.Max(end, b + 1);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shortest Unsorted Continuous Subarray
# ---------------------------------------------------------------------------------------------

def _rand_unsorted(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(8, 100), rng.randint(500, 3000)])
    hi = rng.choice([3, 100, 10**5])
    nums = sorted(rng.randint(-hi, hi) for _ in range(n))
    mode = rng.random()
    if mode < 0.6 and n >= 2:
        a = rng.randint(0, n - 1)
        b = rng.randint(a, min(n - 1, a + rng.randint(1, 40)))
        seg = nums[a:b + 1]
        rng.shuffle(seg)
        nums[a:b + 1] = seg
    elif mode < 0.8:
        rng.shuffle(nums)
    return (nums,)


P(
    "Shortest Unsorted Continuous Subarray",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Stack", "Greedy", "Sorting", "Monotonic Stack"],
    companies=["Amazon", "Microsoft", "Google"],
    description="""Given an integer array nums, find the shortest contiguous subarray with this property: if only that subarray is sorted in non-decreasing order, the entire array becomes sorted in non-decreasing order.

Return its length. If the array is already sorted, return 0.

Constraints:
- 1 <= nums.length <= 10^4
- -10^5 <= nums[i] <= 10^5

Follow-up: solve it in O(n) time.""",
    fn="findUnsortedSubarray",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([1, 4, 8, 6, 5, 9, 12],), ([2, 2, 3, 7],), ([3, 1, 1, 2, 2, 2],)],
    example_notes=["Sorting [8, 6, 5] (indices 2..4) makes the whole array sorted."],
    cases=[([1],), ([2, 1],), ([1, 2],), ([5, 5, 5, 5],), ([1, 3, 2, 2, 2],), ([2, 3, 3, 2, 4],), ([9, 8, 7, 6, 5],),
           (list(range(3000, 0, -1)),), ([-100000, 100000, -100000],)],
    gen=_rand_unsorted,
    hints=[
        "Compare with a sorted copy: the answer spans the first and last positions that differ. That is O(n log n).",
        "Scanning left to right with a running maximum, any element smaller than that maximum is out of place. The last such index is the right end.",
        "Symmetrically, scanning right to left with a running minimum finds the left end.",
    ],
    approach={
        "title": "Running Max from the Left, Running Min from the Right",
        "pattern": "Two sweeps from opposite ends tracking an extreme value.",
        "intuition": "An element must move if something bigger appears before it or something smaller appears after it. The rightmost element with a bigger value before it ends the window; the leftmost element with a smaller value after it starts it.",
        "algorithm": "end = -1, mx = nums[0]; for i ascending: if nums[i] < mx, end = i, else mx = nums[i]. start = 0, mn = nums[n-1]; for i descending: if nums[i] > mn, start = i, else mn = nums[i]. Return 0 if end == -1 else end - start + 1.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Already sorted (0); reversed array (whole length); duplicates equal to the boundary values.",
    pitfalls="Treating equal values as out of order (non-decreasing is allowed); stopping at the first descent instead of extending the window to cover values that belong further out.",
    solutions={
        "python": '''
def findUnsortedSubarray(nums: List[int]) -> int:
    n = len(nums)
    end, mx = -1, nums[0]
    for i in range(n):
        if nums[i] < mx:
            end = i
        else:
            mx = nums[i]
    start, mn = 0, nums[-1]
    for i in range(n - 1, -1, -1):
        if nums[i] > mn:
            start = i
        else:
            mn = nums[i]
    return 0 if end == -1 else end - start + 1
''',
        "javascript": '''
function findUnsortedSubarray(nums) {
    const n = nums.length;
    let end = -1, mx = nums[0];
    for (let i = 0; i < n; i++) {
        if (nums[i] < mx) end = i;
        else mx = nums[i];
    }
    let start = 0, mn = nums[n - 1];
    for (let i = n - 1; i >= 0; i--) {
        if (nums[i] > mn) start = i;
        else mn = nums[i];
    }
    return end === -1 ? 0 : end - start + 1;
}
''',
        "java": '''
class Solution {
    public int findUnsortedSubarray(int[] nums) {
        int n = nums.length, end = -1, mx = nums[0];
        for (int i = 0; i < n; i++) {
            if (nums[i] < mx) end = i;
            else mx = nums[i];
        }
        int start = 0, mn = nums[n - 1];
        for (int i = n - 1; i >= 0; i--) {
            if (nums[i] > mn) start = i;
            else mn = nums[i];
        }
        return end == -1 ? 0 : end - start + 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findUnsortedSubarray(vector<int>& nums) {
        int n = nums.size(), end = -1, mx = nums[0];
        for (int i = 0; i < n; i++) {
            if (nums[i] < mx) end = i;
            else mx = nums[i];
        }
        int start = 0, mn = nums[n - 1];
        for (int i = n - 1; i >= 0; i--) {
            if (nums[i] > mn) start = i;
            else mn = nums[i];
        }
        return end == -1 ? 0 : end - start + 1;
    }
};
''',
        "c": '''
int findUnsortedSubarray(int* nums, int numsSize) {
    int n = numsSize, end = -1, mx = nums[0];
    for (int i = 0; i < n; i++) {
        if (nums[i] < mx) end = i;
        else mx = nums[i];
    }
    int start = 0, mn = nums[n - 1];
    for (int i = n - 1; i >= 0; i--) {
        if (nums[i] > mn) start = i;
        else mn = nums[i];
    }
    return end == -1 ? 0 : end - start + 1;
}
''',
        "go": '''
func findUnsortedSubarray(nums []int) int {
    n := len(nums)
    end, mx := -1, nums[0]
    for i := 0; i < n; i++ {
        if nums[i] < mx {
            end = i
        } else {
            mx = nums[i]
        }
    }
    start, mn := 0, nums[n-1]
    for i := n - 1; i >= 0; i-- {
        if nums[i] > mn {
            start = i
        } else {
            mn = nums[i]
        }
    }
    if end == -1 {
        return 0
    }
    return end - start + 1
}
''',
        "csharp": '''
public class Solution {
    public int findUnsortedSubarray(int[] nums) {
        int n = nums.Length, end = -1, mx = nums[0];
        for (int i = 0; i < n; i++) {
            if (nums[i] < mx) end = i;
            else mx = nums[i];
        }
        int start = 0, mn = nums[n - 1];
        for (int i = n - 1; i >= 0; i--) {
            if (nums[i] > mn) start = i;
            else mn = nums[i];
        }
        return end == -1 ? 0 : end - start + 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Subsequences That Satisfy the Given Sum Condition
# ---------------------------------------------------------------------------------------------

def _rand_subseq_sum(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(8, 200), rng.randint(1000, 5000)])
    hi = rng.choice([10, 1000, 10**6])
    nums = [rng.randint(1, hi) for _ in range(n)]
    return (nums, rng.randint(1, 2 * hi if 2 * hi <= 10**6 else 10**6))


P(
    "Number of Subsequences That Satisfy the Given Sum Condition",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Binary Search", "Sorting"],
    companies=["Amazon", "Google", "Meta"],
    description="""You are given an array of positive integers nums and an integer target. Count the non-empty subsequences of nums (choices of a non-empty set of positions) in which the smallest chosen value plus the largest chosen value is at most target.

Subsequences are different when they use different sets of positions, even if the values are the same. Because the count can be huge, return it modulo 10^9 + 7.

Constraints:
- 1 <= nums.length <= 10^5
- 1 <= nums[i] <= 10^6
- 1 <= target <= 10^6""",
    fn="numSubseq",
    params=[("nums", "int[]"), ("target", "int")],
    returns="int",
    examples=[([2, 4, 5, 7], 9), ([3, 3, 6, 8], 10), ([5, 1], 1)],
    example_notes=["Qualifying: [2], [4], [2,4], [2,5], [2,4,5], [2,7], [2,4,7], [2,5,7], [2,4,5,7] and [4,5]; that is 10."],
    cases=[([1], 2), ([1], 1), ([1, 1, 1], 2), ([10, 10], 5), ([1, 2, 3, 4, 5], 1000000), ([1] * 3000, 2),
           ([1000000] * 10, 1000000), ([7, 1, 6, 2, 5, 3, 4], 8)],
    gen=_rand_subseq_sum,
    hints=[
        "Only the minimum and maximum matter, and the order of positions does not change which sets qualify, so sort.",
        "Fix the minimum at index i and let j be the largest index with nums[i] + nums[j] <= target. Any subset of positions i+1..j may join i.",
        "That gives 2^(j - i) subsequences; move i forward and j backward with two pointers, and precompute powers of two modulo 10^9 + 7.",
    ],
    approach={
        "title": "Sort, Two Pointers, Powers of Two",
        "pattern": "Two pointers on a sorted array where each valid left end contributes a power of two.",
        "intuition": "With the array sorted, choose the smallest element at index i. The largest element may be anything up to the last j with nums[i] + nums[j] <= target, and each element strictly between can be taken or left: 2^(j - i) choices.",
        "algorithm": "Sort; precompute pow2[k] mod M. l = 0, r = n - 1, ans = 0. While l <= r: if nums[l] + nums[r] <= target, ans += pow2[r - l], l++; else r--. Return ans mod M.",
        "complexity": "Time O(n log n), space O(n) for the powers of two.",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="A single element counts when 2 * nums[i] <= target; no valid subsequence at all; many equal values.",
    pitfalls="Computing 2^k without the modulus (overflow); counting a single-element subsequence wrongly (it is both min and max).",
    solutions={
        "python": '''
def numSubseq(nums: List[int], target: int) -> int:
    MOD = 10**9 + 7
    nums.sort()
    n = len(nums)
    pow2 = [1] * n
    for i in range(1, n):
        pow2[i] = pow2[i - 1] * 2 % MOD
    l, r, ans = 0, n - 1, 0
    while l <= r:
        if nums[l] + nums[r] <= target:
            ans = (ans + pow2[r - l]) % MOD
            l += 1
        else:
            r -= 1
    return ans
''',
        "javascript": '''
function numSubseq(nums, target) {
    const MOD = 1000000007;
    nums.sort((a, b) => a - b);
    const n = nums.length;
    const pow2 = new Array(n).fill(1);
    for (let i = 1; i < n; i++) pow2[i] = pow2[i - 1] * 2 % MOD;
    let l = 0, r = n - 1, ans = 0;
    while (l <= r) {
        if (nums[l] + nums[r] <= target) {
            ans = (ans + pow2[r - l]) % MOD;
            l++;
        } else {
            r--;
        }
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int numSubseq(int[] nums, int target) {
        final int MOD = 1_000_000_007;
        Arrays.sort(nums);
        int n = nums.length;
        int[] pow2 = new int[n];
        pow2[0] = 1;
        for (int i = 1; i < n; i++) pow2[i] = (int) ((pow2[i - 1] * 2L) % MOD);
        int l = 0, r = n - 1;
        long ans = 0;
        while (l <= r) {
            if (nums[l] + nums[r] <= target) {
                ans = (ans + pow2[r - l]) % MOD;
                l++;
            } else {
                r--;
            }
        }
        return (int) ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numSubseq(vector<int>& nums, int target) {
        const long long MOD = 1000000007LL;
        sort(nums.begin(), nums.end());
        int n = nums.size();
        vector<long long> pow2(n, 1);
        for (int i = 1; i < n; i++) pow2[i] = pow2[i - 1] * 2 % MOD;
        int l = 0, r = n - 1;
        long long ans = 0;
        while (l <= r) {
            if (nums[l] + nums[r] <= target) {
                ans = (ans + pow2[r - l]) % MOD;
                l++;
            } else {
                r--;
            }
        }
        return (int) ans;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int numSubseq(int* nums, int numsSize, int target) {
    const long long MOD = 1000000007LL;
    qsort(nums, numsSize, sizeof(int), cmpInt);
    long long* pow2 = malloc(sizeof(long long) * numsSize);
    pow2[0] = 1;
    for (int i = 1; i < numsSize; i++) pow2[i] = pow2[i - 1] * 2 % MOD;
    int l = 0, r = numsSize - 1;
    long long ans = 0;
    while (l <= r) {
        if (nums[l] + nums[r] <= target) {
            ans = (ans + pow2[r - l]) % MOD;
            l++;
        } else {
            r--;
        }
    }
    free(pow2);
    return (int) ans;
}
''',
        "go": '''
import "sort"

func numSubseq(nums []int, target int) int {
    const MOD = 1000000007
    sort.Ints(nums)
    n := len(nums)
    pow2 := make([]int, n)
    pow2[0] = 1
    for i := 1; i < n; i++ {
        pow2[i] = pow2[i-1] * 2 % MOD
    }
    l, r, ans := 0, n-1, 0
    for l <= r {
        if nums[l]+nums[r] <= target {
            ans = (ans + pow2[r-l]) % MOD
            l++
        } else {
            r--
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int numSubseq(int[] nums, int target) {
        const long MOD = 1000000007L;
        Array.Sort(nums);
        int n = nums.Length;
        long[] pow2 = new long[n];
        pow2[0] = 1;
        for (int i = 1; i < n; i++) pow2[i] = pow2[i - 1] * 2 % MOD;
        int l = 0, r = n - 1;
        long ans = 0;
        while (l <= r) {
            if (nums[l] + nums[r] <= target) {
                ans = (ans + pow2[r - l]) % MOD;
                l++;
            } else {
                r--;
            }
        }
        return (int) ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Two City Scheduling
# ---------------------------------------------------------------------------------------------

def _rand_two_city(rng):
    half = rng.choice([rng.randint(1, 4), rng.randint(4, 50)])
    hi = rng.choice([10, 1000])
    return ([[rng.randint(1, hi), rng.randint(1, hi)] for _ in range(2 * half)],)


P(
    "Two City Scheduling",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting"],
    companies=["Bloomberg", "Amazon"],
    description="""A company is flying 2n candidates to interviews. Half of them must go to city A and the other half to city B. costs[i] = [aCost, bCost] gives what it costs to send candidate i to city A and to city B respectively.

Return the minimum total cost so that exactly n candidates go to each city.

Constraints:
- 2 <= costs.length <= 100, and costs.length is even.
- costs[i].length == 2
- 1 <= aCost, bCost <= 1000""",
    fn="twoCitySchedCost",
    params=[("costs", "int[][]")],
    returns="int",
    examples=[([[15, 40], [70, 20], [35, 35], [10, 90]],), ([[5, 5], [8, 2]],)],
    example_notes=["Send candidates 0 and 3 to A (15 + 10) and 1 and 2 to B (20 + 35): total 80."],
    cases=[([[1, 1], [1, 1]],), ([[1000, 1], [1000, 1]],), ([[1, 1000], [1000, 1]],), ([[3, 9], [4, 8], [5, 7], [6, 6], [7, 5], [8, 4]],),
           ([[1000, 1000]] * 100,), ([[i + 1, 100 - i] for i in range(100)],)],
    gen=_rand_two_city,
    hints=[
        "Imagine sending everyone to city B first. What changes when you move one candidate to city A?",
        "Moving candidate i to A changes the total by aCost - bCost.",
        "Pick the n candidates with the smallest aCost - bCost for city A.",
    ],
    approach={
        "title": "Greedy on the Cost Difference",
        "pattern": "Sort by the marginal cost of a choice.",
        "intuition": "Start with everyone in city B. Exactly n candidates must switch to A, and each switch changes the total by aCost - bCost independently of the others, so switch the n candidates with the smallest differences.",
        "algorithm": "total = sum of all bCost. Build the differences aCost - bCost, sort them, and add the smallest n to total.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Two candidates; equal costs everywhere; all candidates cheaper in the same city (half must still go to the other).",
    pitfalls="Sending each candidate to their cheaper city, ignoring the n / n balance.",
    solutions={
        "python": '''
def twoCitySchedCost(costs: List[List[int]]) -> int:
    n = len(costs) // 2
    total = sum(b for _, b in costs)
    diffs = sorted(a - b for a, b in costs)
    return total + sum(diffs[:n])
''',
        "javascript": '''
function twoCitySchedCost(costs) {
    const n = costs.length / 2;
    let total = 0;
    const diffs = [];
    for (const [a, b] of costs) {
        total += b;
        diffs.push(a - b);
    }
    diffs.sort((x, y) => x - y);
    for (let i = 0; i < n; i++) total += diffs[i];
    return total;
}
''',
        "java": '''
class Solution {
    public int twoCitySchedCost(int[][] costs) {
        int m = costs.length, total = 0;
        int[] diffs = new int[m];
        for (int i = 0; i < m; i++) {
            total += costs[i][1];
            diffs[i] = costs[i][0] - costs[i][1];
        }
        Arrays.sort(diffs);
        for (int i = 0; i < m / 2; i++) total += diffs[i];
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int twoCitySchedCost(vector<vector<int>>& costs) {
        int m = costs.size(), total = 0;
        vector<int> diffs(m);
        for (int i = 0; i < m; i++) {
            total += costs[i][1];
            diffs[i] = costs[i][0] - costs[i][1];
        }
        sort(diffs.begin(), diffs.end());
        for (int i = 0; i < m / 2; i++) total += diffs[i];
        return total;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int twoCitySchedCost(int** costs, int costsSize, int* costsColSize) {
    int total = 0;
    int* diffs = malloc(sizeof(int) * costsSize);
    for (int i = 0; i < costsSize; i++) {
        total += costs[i][1];
        diffs[i] = costs[i][0] - costs[i][1];
    }
    qsort(diffs, costsSize, sizeof(int), cmpInt);
    for (int i = 0; i < costsSize / 2; i++) total += diffs[i];
    free(diffs);
    return total;
}
''',
        "go": '''
import "sort"

func twoCitySchedCost(costs [][]int) int {
    m, total := len(costs), 0
    diffs := make([]int, m)
    for i, c := range costs {
        total += c[1]
        diffs[i] = c[0] - c[1]
    }
    sort.Ints(diffs)
    for i := 0; i < m/2; i++ {
        total += diffs[i]
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int twoCitySchedCost(int[][] costs) {
        int m = costs.Length, total = 0;
        int[] diffs = new int[m];
        for (int i = 0; i < m; i++) {
            total += costs[i][1];
            diffs[i] = costs[i][0] - costs[i][1];
        }
        Array.Sort(diffs);
        for (int i = 0; i < m / 2; i++) total += diffs[i];
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Partition Array According to Given Pivot
# ---------------------------------------------------------------------------------------------

def _rand_pivot(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(8, 100), rng.randint(500, 3000)])
    hi = rng.choice([3, 50, 10**6])
    nums = [rng.randint(-hi, hi) for _ in range(n)]
    return (nums, rng.choice(nums))


P(
    "Partition Array According to Given Pivot",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Simulation"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an integer array nums and an integer pivot that occurs in nums. Return a new array holding the same values, arranged in three blocks:
- first every value smaller than pivot,
- then every value equal to pivot,
- then every value larger than pivot.

Inside the "smaller" block and inside the "larger" block, values keep the order in which they appear in nums. This makes the answer unique.

Constraints:
- 1 <= nums.length <= 10^5
- -10^6 <= nums[i] <= 10^6
- pivot equals some element of nums.""",
    fn="pivotArray",
    params=[("nums", "int[]"), ("pivot", "int")],
    returns="int[]",
    examples=[([7, 2, 5, 9, 5, 1], 5), ([-4, 6, -4, 0, 3], 0), ([8], 8)],
    cases=[([1, 2], 1), ([2, 1], 1), ([3, 3, 3], 3), ([5, 4, 3, 2, 1], 3), ([1, 2, 3, 4, 5], 3), ([-1000000, 1000000, 0], 0),
           ([10, -10] * 1000, 10)],
    gen=_rand_pivot,
    hints=[
        "You need three groups in input order; nothing has to be sorted.",
        "Count the smaller and equal values first: that tells you where each block starts.",
        "Or fill smaller values from the front and larger values from the back with two pointers (scanning the larger ones from the end), then fill the gap with pivot.",
    ],
    approach={
        "title": "Two Pointers from Both Ends",
        "pattern": "Fill an output array from both ends in one simultaneous scan.",
        "intuition": "Scanning nums forward finds the smaller values in their order; scanning it backward finds the larger values in reverse order, which is exactly what is needed when they are written from the back. What is left in the middle is pivot.",
        "algorithm": "res = array of n copies of pivot; lo = 0, hi = n - 1. For i = 0..n-1 with j = n - 1 - i: if nums[i] < pivot, res[lo++] = nums[i]; if nums[j] > pivot, res[hi--] = nums[j]. Return res.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Every value equal to pivot; pivot is the smallest or largest value; a single element.",
    pitfalls="Using an unstable in-place partition (it changes the relative order); reversing the order of the larger block.",
    solutions={
        "python": '''
def pivotArray(nums: List[int], pivot: int) -> List[int]:
    n = len(nums)
    res = [pivot] * n
    lo, hi = 0, n - 1
    for i in range(n):
        j = n - 1 - i
        if nums[i] < pivot:
            res[lo] = nums[i]
            lo += 1
        if nums[j] > pivot:
            res[hi] = nums[j]
            hi -= 1
    return res
''',
        "javascript": '''
function pivotArray(nums, pivot) {
    const n = nums.length;
    const res = new Array(n).fill(pivot);
    let lo = 0, hi = n - 1;
    for (let i = 0; i < n; i++) {
        const j = n - 1 - i;
        if (nums[i] < pivot) res[lo++] = nums[i];
        if (nums[j] > pivot) res[hi--] = nums[j];
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] pivotArray(int[] nums, int pivot) {
        int n = nums.length;
        int[] res = new int[n];
        Arrays.fill(res, pivot);
        int lo = 0, hi = n - 1;
        for (int i = 0; i < n; i++) {
            int j = n - 1 - i;
            if (nums[i] < pivot) res[lo++] = nums[i];
            if (nums[j] > pivot) res[hi--] = nums[j];
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> pivotArray(vector<int>& nums, int pivot) {
        int n = nums.size();
        vector<int> res(n, pivot);
        int lo = 0, hi = n - 1;
        for (int i = 0; i < n; i++) {
            int j = n - 1 - i;
            if (nums[i] < pivot) res[lo++] = nums[i];
            if (nums[j] > pivot) res[hi--] = nums[j];
        }
        return res;
    }
};
''',
        "c": '''
int* pivotArray(int* nums, int numsSize, int pivot, int* returnSize) {
    int n = numsSize;
    int* res = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) res[i] = pivot;
    int lo = 0, hi = n - 1;
    for (int i = 0; i < n; i++) {
        int j = n - 1 - i;
        if (nums[i] < pivot) res[lo++] = nums[i];
        if (nums[j] > pivot) res[hi--] = nums[j];
    }
    *returnSize = n;
    return res;
}
''',
        "go": '''
func pivotArray(nums []int, pivot int) []int {
    n := len(nums)
    res := make([]int, n)
    for i := range res {
        res[i] = pivot
    }
    lo, hi := 0, n-1
    for i := 0; i < n; i++ {
        j := n - 1 - i
        if nums[i] < pivot {
            res[lo] = nums[i]
            lo++
        }
        if nums[j] > pivot {
            res[hi] = nums[j]
            hi--
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] pivotArray(int[] nums, int pivot) {
        int n = nums.Length;
        int[] res = new int[n];
        Array.Fill(res, pivot);
        int lo = 0, hi = n - 1;
        for (int i = 0; i < n; i++) {
            int j = n - 1 - i;
            if (nums[i] < pivot) res[lo++] = nums[i];
            if (nums[j] > pivot) res[hi--] = nums[j];
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Rearrange Array Elements by Sign
# ---------------------------------------------------------------------------------------------

def _rand_by_sign(rng):
    half = rng.choice([rng.randint(1, 4), rng.randint(4, 50), rng.randint(300, 1500)])
    hi = rng.choice([9, 1000, 10**5])
    vals = [rng.randint(1, hi) for _ in range(half)] + [-rng.randint(1, hi) for _ in range(half)]
    rng.shuffle(vals)
    return (vals,)


P(
    "Rearrange Array Elements by Sign",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Simulation"],
    companies=["Amazon", "Adobe"],
    description="""You are given an integer array nums of even length containing no zeros, with exactly as many positive values as negative values.

Return a new array in which:
- the signs alternate, starting with a positive value (positive, negative, positive, ...);
- the positive values appear in the same relative order as in nums, and so do the negative values.

These rules determine the answer uniquely.

Constraints:
- 2 <= nums.length <= 2 * 10^5, and nums.length is even.
- 1 <= |nums[i]| <= 10^5
- nums has the same number of positive and negative values.""",
    fn="rearrangeArray",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([4, -2, -7, 1, 6, -3],), ([-5, 9],), ([-1, -2, 3, 4],)],
    cases=[([1, -1],), ([-1, 1],), ([1, 2, -1, -2],), ([-3, -2, -1, 3, 2, 1],), ([100000, -100000],), ([5, -5] * 1000,),
           ([-7] * 1000 + [7] * 1000,)],
    gen=_rand_by_sign,
    hints=[
        "Positive values go to even indices 0, 2, 4, ... and negative values to odd indices 1, 3, 5, ...",
        "Keep one write pointer for the next even slot and one for the next odd slot, and scan nums once.",
    ],
    approach={
        "title": "Two Write Pointers",
        "pattern": "Two pointers advancing by two through the output array.",
        "intuition": "The output position of each value is fixed by its sign and by how many values of the same sign came before it. A positive value is the k-th positive, so it lands at index 2k; a negative one at 2k + 1.",
        "algorithm": "res of size n; pos = 0, neg = 1. For each x in nums: if x > 0, res[pos] = x and pos += 2; else res[neg] = x and neg += 2.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All positives before all negatives (or the reverse); the smallest length 2.",
    pitfalls="Starting with a negative value; swapping in place, which breaks the relative order.",
    solutions={
        "python": '''
def rearrangeArray(nums: List[int]) -> List[int]:
    res = [0] * len(nums)
    pos, neg = 0, 1
    for x in nums:
        if x > 0:
            res[pos] = x
            pos += 2
        else:
            res[neg] = x
            neg += 2
    return res
''',
        "javascript": '''
function rearrangeArray(nums) {
    const res = new Array(nums.length);
    let pos = 0, neg = 1;
    for (const x of nums) {
        if (x > 0) { res[pos] = x; pos += 2; }
        else { res[neg] = x; neg += 2; }
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] rearrangeArray(int[] nums) {
        int[] res = new int[nums.length];
        int pos = 0, neg = 1;
        for (int x : nums) {
            if (x > 0) { res[pos] = x; pos += 2; }
            else { res[neg] = x; neg += 2; }
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> rearrangeArray(vector<int>& nums) {
        vector<int> res(nums.size());
        int pos = 0, neg = 1;
        for (int x : nums) {
            if (x > 0) { res[pos] = x; pos += 2; }
            else { res[neg] = x; neg += 2; }
        }
        return res;
    }
};
''',
        "c": '''
int* rearrangeArray(int* nums, int numsSize, int* returnSize) {
    int* res = malloc(sizeof(int) * numsSize);
    int pos = 0, neg = 1;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] > 0) { res[pos] = nums[i]; pos += 2; }
        else { res[neg] = nums[i]; neg += 2; }
    }
    *returnSize = numsSize;
    return res;
}
''',
        "go": '''
func rearrangeArray(nums []int) []int {
    res := make([]int, len(nums))
    pos, neg := 0, 1
    for _, x := range nums {
        if x > 0 {
            res[pos] = x
            pos += 2
        } else {
            res[neg] = x
            neg += 2
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] rearrangeArray(int[] nums) {
        int[] res = new int[nums.Length];
        int pos = 0, neg = 1;
        foreach (int x in nums) {
            if (x > 0) { res[pos] = x; pos += 2; }
            else { res[neg] = x; neg += 2; }
        }
        return res;
    }
}
''',
    },
)
