"""Batch 21: math warm-ups and classic number puzzles (part B)."""
from extra_problems import P


def _rand_scale(rng, top):
    """A positive integer whose magnitude is spread across many orders (1 .. top)."""
    hi = rng.choice([10, 100, 10**4, 10**6, top])
    return rng.randint(1, min(hi, top))


# ---------------------------------------------------------------------------------------------
# Number of Steps to Reduce a Number to Zero
# ---------------------------------------------------------------------------------------------

def _rand_steps(rng):
    return (rng.randint(0, 10**9) if rng.random() < 0.3 else _rand_scale(rng, 10**9),)


P(
    "Number of Steps to Reduce a Number to Zero",
    difficulty="easy",
    tags=["Math", "Bit Manipulation"],
    companies=["Amazon", "Microsoft", "Bloomberg"],
    description="""You start with a non-negative integer num and repeat one move until the value reaches 0:
- if the current value is even, halve it;
- if it is odd, take 1 away from it.

Return how many moves are made in total (0 if num is already 0).

Constraints:
- 0 <= num <= 10^9""",
    fn="numberOfSteps",
    params=[("num", "int")],
    returns="int",
    examples=[(13,), (40,), (1,)],
    example_notes=["13 -> 12 -> 6 -> 3 -> 2 -> 1 -> 0 takes 6 moves."],
    cases=[(0,), (2,), (3,), (1023,), (1024,), (10**9,), (536870911,)],
    gen=_rand_steps,
    hints=[
        "Simulating is fast enough: the value at least halves every two moves.",
        "Think in binary: halving drops the last bit, subtracting 1 clears a trailing 1 bit.",
        "So every 1 bit costs one subtraction and every bit except the leading one costs one halving.",
    ],
    approach={
        "title": "Count Bits",
        "pattern": "Bit manipulation: each move either clears the lowest set bit or shifts right.",
        "intuition": "In binary, an odd value ends in 1 and subtracting 1 turns that bit into 0; an even value ends in 0 and halving removes it. Every set bit needs one subtraction, and every position below the highest bit needs one shift.",
        "algorithm": "While num > 0: if num is odd, subtract 1, otherwise halve it; count the moves. (Equivalently: popcount(num) + bitLength(num) - 1 for num > 0.)",
        "complexity": "Time O(log num), space O(1).",
        "time": "O(log num)",
        "space": "O(1)",
    },
    edge_cases="num = 0 needs no moves; powers of two need only halvings plus one final subtraction.",
    pitfalls="Returning 1 for num = 0 with the closed formula; forgetting the last subtraction from 1 to 0.",
    solutions={
        "python": '''
def numberOfSteps(num: int) -> int:
    steps = 0
    while num > 0:
        num = num - 1 if num & 1 else num >> 1
        steps += 1
    return steps
''',
        "javascript": '''
function numberOfSteps(num) {
    let steps = 0;
    while (num > 0) {
        num = (num & 1) ? num - 1 : num >> 1;
        steps++;
    }
    return steps;
}
''',
        "java": '''
class Solution {
    public int numberOfSteps(int num) {
        int steps = 0;
        while (num > 0) {
            num = (num & 1) == 1 ? num - 1 : num >> 1;
            steps++;
        }
        return steps;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numberOfSteps(int num) {
        int steps = 0;
        while (num > 0) {
            num = (num & 1) ? num - 1 : num >> 1;
            steps++;
        }
        return steps;
    }
};
''',
        "c": '''
int numberOfSteps(int num) {
    int steps = 0;
    while (num > 0) {
        num = (num & 1) ? num - 1 : num >> 1;
        steps++;
    }
    return steps;
}
''',
        "go": '''
func numberOfSteps(num int) int {
    steps := 0
    for num > 0 {
        if num&1 == 1 {
            num--
        } else {
            num >>= 1
        }
        steps++
    }
    return steps
}
''',
        "csharp": '''
public class Solution {
    public int numberOfSteps(int num) {
        int steps = 0;
        while (num > 0) {
            num = (num & 1) == 1 ? num - 1 : num >> 1;
            steps++;
        }
        return steps;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Subtract the Product and Sum of Digits of an Integer
# ---------------------------------------------------------------------------------------------

def _rand_digits_num(rng):
    return (_rand_scale(rng, 10**9),)


P(
    "Subtract the Product and Sum of Digits of an Integer",
    difficulty="easy",
    tags=["Math"],
    companies=["Google", "Quora"],
    description="""Take the decimal digits of a positive integer n. Multiply all of them together, add all of them together, and return the product minus the sum.

Constraints:
- 1 <= n <= 10^9""",
    fn="subtractProductAndSum",
    params=[("n", "int")],
    returns="int",
    examples=[(352,), (4021,)],
    example_notes=["Product 3 * 5 * 2 = 30, sum 3 + 5 + 2 = 10, so the answer is 20."],
    cases=[(1,), (9,), (10,), (999999999,), (10**9,), (111,), (123456789,)],
    gen=_rand_digits_num,
    hints=[
        "n % 10 gives the last digit and n / 10 (integer division) drops it.",
        "Keep a running product (starting at 1) and a running sum (starting at 0) while you peel digits off.",
    ],
    approach={
        "title": "Digit Extraction",
        "pattern": "Math: peel digits with modulo and division.",
        "intuition": "Every digit is visited once from the right, so both aggregates can be updated in the same loop.",
        "algorithm": "product = 1, total = 0. While n > 0: d = n % 10; product *= d; total += d; n /= 10. Return product - total.",
        "complexity": "Time O(number of digits), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="A single digit (product equals sum, answer 0); any zero digit makes the product 0.",
    pitfalls="Starting the product at 0; the largest product here is 9^9, which still fits in a 32-bit int.",
    solutions={
        "python": '''
def subtractProductAndSum(n: int) -> int:
    product, total = 1, 0
    while n > 0:
        d = n % 10
        product *= d
        total += d
        n //= 10
    return product - total
''',
        "javascript": '''
function subtractProductAndSum(n) {
    let product = 1, total = 0;
    while (n > 0) {
        const d = n % 10;
        product *= d;
        total += d;
        n = Math.floor(n / 10);
    }
    return product - total;
}
''',
        "java": '''
class Solution {
    public int subtractProductAndSum(int n) {
        int product = 1, total = 0;
        while (n > 0) {
            int d = n % 10;
            product *= d;
            total += d;
            n /= 10;
        }
        return product - total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int subtractProductAndSum(int n) {
        int product = 1, total = 0;
        while (n > 0) {
            int d = n % 10;
            product *= d;
            total += d;
            n /= 10;
        }
        return product - total;
    }
};
''',
        "c": '''
int subtractProductAndSum(int n) {
    int product = 1, total = 0;
    while (n > 0) {
        int d = n % 10;
        product *= d;
        total += d;
        n /= 10;
    }
    return product - total;
}
''',
        "go": '''
func subtractProductAndSum(n int) int {
    product, total := 1, 0
    for n > 0 {
        d := n % 10
        product *= d
        total += d
        n /= 10
    }
    return product - total
}
''',
        "csharp": '''
public class Solution {
    public int subtractProductAndSum(int n) {
        int product = 1, total = 0;
        while (n > 0) {
            int d = n % 10;
            product *= d;
            total += d;
            n /= 10;
        }
        return product - total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum 69 Number
# ---------------------------------------------------------------------------------------------

def _rand_69(rng):
    k = rng.randint(1, 9)
    return (int("".join(rng.choice("69") for _ in range(k))),)


P(
    "Maximum 69 Number",
    difficulty="easy",
    tags=["Math", "Greedy"],
    companies=["Hudson River Trading", "Amazon"],
    description="""You are given a positive integer num written only with the digits 6 and 9. You may pick at most one digit and turn it into the other one (a 6 into a 9, or a 9 into a 6).

Return the largest value you can end up with.

Constraints:
- 1 <= num <= 999999999
- Every decimal digit of num is 6 or 9.""",
    fn="maximum69Number",
    params=[("num", "int")],
    returns="int",
    examples=[(9696,), (999,), (6,)],
    example_notes=["Changing the first 6 (the hundreds digit) gives 9996, the best option."],
    cases=[(9,), (66,), (96,), (69,), (999999999,), (666666666,), (999999996,), (699999999,)],
    gen=_rand_69,
    hints=[
        "Turning a 9 into a 6 never helps, so only consider changing a 6.",
        "A change in a more significant position is worth more than any change further right.",
    ],
    approach={
        "title": "Greedy: Flip the Leftmost 6",
        "pattern": "Greedy on digits: the most significant improvable digit dominates.",
        "intuition": "Changing a 6 to a 9 at place value p adds 3 * p. The leftmost 6 has the largest place value, so flip that one; if there is no 6, keep num as it is.",
        "algorithm": "Walk the digits from the right while tracking the place value; remember the place value of the last 6 seen (which is the leftmost one). Return num + 3 * that place value (0 if no 6).",
        "complexity": "Time O(number of digits), space O(1).",
        "time": "O(log num)",
        "space": "O(1)",
    },
    edge_cases="All nines (no change); a single digit 6.",
    pitfalls="Flipping the rightmost 6 instead of the leftmost; flipping a 9 to a 6 when there is no 6.",
    solutions={
        "python": '''
def maximum69Number(num: int) -> int:
    return int(str(num).replace("6", "9", 1))
''',
        "javascript": '''
function maximum69Number(num) {
    let rest = num, place = 1, best = 0;
    while (rest > 0) {
        if (rest % 10 === 6) best = place;  // last one seen is the leftmost 6
        rest = Math.floor(rest / 10);
        place *= 10;
    }
    return num + 3 * best;
}
''',
        "java": '''
class Solution {
    public int maximum69Number(int num) {
        int rest = num, place = 1, best = 0;
        while (rest > 0) {
            if (rest % 10 == 6) best = place;  // last one seen is the leftmost 6
            rest /= 10;
            if (rest > 0) place *= 10;
        }
        return num + 3 * best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximum69Number(int num) {
        int rest = num, place = 1, best = 0;
        while (rest > 0) {
            if (rest % 10 == 6) best = place;  // last one seen is the leftmost 6
            rest /= 10;
            if (rest > 0) place *= 10;
        }
        return num + 3 * best;
    }
};
''',
        "c": '''
int maximum69Number(int num) {
    int rest = num, place = 1, best = 0;
    while (rest > 0) {
        if (rest % 10 == 6) best = place;  /* last one seen is the leftmost 6 */
        rest /= 10;
        if (rest > 0) place *= 10;
    }
    return num + 3 * best;
}
''',
        "go": '''
func maximum69Number(num int) int {
    rest, place, best := num, 1, 0
    for rest > 0 {
        if rest%10 == 6 {
            best = place // last one seen is the leftmost 6
        }
        rest /= 10
        place *= 10
    }
    return num + 3*best
}
''',
        "csharp": '''
public class Solution {
    public int maximum69Number(int num) {
        int rest = num, place = 1, best = 0;
        while (rest > 0) {
            if (rest % 10 == 6) best = place;  // last one seen is the leftmost 6
            rest /= 10;
            if (rest > 0) place *= 10;
        }
        return num + 3 * best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Largest Group
# ---------------------------------------------------------------------------------------------

def _rand_largest_group(rng):
    return (rng.randint(1, rng.choice([30, 500, 10**4])),)


P(
    "Count Largest Group",
    difficulty="easy",
    tags=["Hash Table", "Math", "Counting"],
    companies=["Mercari", "Amazon"],
    description="""Put every integer from 1 to n into a bucket labelled by the sum of its decimal digits (for example 25 and 7 share bucket 7).

Find the size of the fullest bucket, and return how many buckets have exactly that size.

Constraints:
- 1 <= n <= 10^4""",
    fn="countLargestGroup",
    params=[("n", "int")],
    returns="int",
    examples=[(12,), (3,)],
    example_notes=["Buckets 1 = {1, 10}, 2 = {2, 11}, 3 = {3, 12} have two members each; buckets 4..9 have one. Three buckets share the maximum size 2."],
    cases=[(1,), (9,), (10,), (19,), (99,), (100,), (9999,), (10**4,), (46,)],
    gen=_rand_largest_group,
    hints=[
        "For n <= 10^4 the digit sum is at most 36, so a small array of counters is enough.",
        "Fill the counters in one pass, then scan them once for the maximum and once more to count how often it occurs.",
    ],
    approach={
        "title": "Counting by Digit Sum",
        "pattern": "Counting: bucket values by a small key.",
        "intuition": "The key (digit sum) has very few possible values, so an array indexed by it replaces a hash map.",
        "algorithm": "For i in 1..n add 1 to count[digitSum(i)]. Let best be the largest count; return the number of keys whose count equals best.",
        "complexity": "Time O(n log n) for digit sums, space O(1) (37 counters).",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (one bucket of size 1); n < 10, where every bucket has size 1.",
    pitfalls="Returning the largest bucket size instead of how many buckets reach it; counting empty buckets.",
    solutions={
        "python": '''
def countLargestGroup(n: int) -> int:
    count = [0] * 40
    for i in range(1, n + 1):
        s, x = 0, i
        while x:
            s += x % 10
            x //= 10
        count[s] += 1
    best = max(count)
    return count.count(best)
''',
        "javascript": '''
function countLargestGroup(n) {
    const count = new Array(40).fill(0);
    for (let i = 1; i <= n; i++) {
        let s = 0;
        for (let x = i; x > 0; x = Math.floor(x / 10)) s += x % 10;
        count[s]++;
    }
    const best = Math.max(...count);
    return count.filter(c => c === best).length;
}
''',
        "java": '''
class Solution {
    public int countLargestGroup(int n) {
        int[] count = new int[40];
        for (int i = 1; i <= n; i++) {
            int s = 0;
            for (int x = i; x > 0; x /= 10) s += x % 10;
            count[s]++;
        }
        int best = 0, ways = 0;
        for (int c : count) {
            if (c > best) { best = c; ways = 1; }
            else if (c == best) ways++;
        }
        return ways;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countLargestGroup(int n) {
        int count[40] = {0};
        for (int i = 1; i <= n; i++) {
            int s = 0;
            for (int x = i; x > 0; x /= 10) s += x % 10;
            count[s]++;
        }
        int best = 0, ways = 0;
        for (int c : count) {
            if (c > best) { best = c; ways = 1; }
            else if (c == best) ways++;
        }
        return ways;
    }
};
''',
        "c": '''
int countLargestGroup(int n) {
    int count[40] = {0};
    for (int i = 1; i <= n; i++) {
        int s = 0;
        for (int x = i; x > 0; x /= 10) s += x % 10;
        count[s]++;
    }
    int best = 0, ways = 0;
    for (int k = 0; k < 40; k++) {
        if (count[k] > best) { best = count[k]; ways = 1; }
        else if (count[k] == best) ways++;
    }
    return ways;
}
''',
        "go": '''
func countLargestGroup(n int) int {
    count := make([]int, 40)
    for i := 1; i <= n; i++ {
        s := 0
        for x := i; x > 0; x /= 10 {
            s += x % 10
        }
        count[s]++
    }
    best, ways := 0, 0
    for _, c := range count {
        if c > best {
            best, ways = c, 1
        } else if c == best {
            ways++
        }
    }
    return ways
}
''',
        "csharp": '''
public class Solution {
    public int countLargestGroup(int n) {
        int[] count = new int[40];
        for (int i = 1; i <= n; i++) {
            int s = 0;
            for (int x = i; x > 0; x /= 10) s += x % 10;
            count[s]++;
        }
        int best = 0, ways = 0;
        foreach (int c in count) {
            if (c > best) { best = c; ways = 1; }
            else if (c == best) ways++;
        }
        return ways;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Digits in Base K
# ---------------------------------------------------------------------------------------------

def _rand_sum_base(rng):
    return (_rand_scale(rng, 10**9), rng.randint(2, 10))


P(
    "Sum of Digits in Base K",
    difficulty="easy",
    tags=["Math"],
    companies=["Salesforce", "Amazon"],
    description="""Write the positive integer n (given in decimal) in base k. Each digit of that representation is a number between 0 and k - 1; read each of them as an ordinary decimal value and return their total.

Constraints:
- 1 <= n <= 10^9
- 2 <= k <= 10""",
    fn="sumBase",
    params=[("n", "int"), ("k", "int")],
    returns="int",
    examples=[(29, 4), (64, 10), (7, 2)],
    example_notes=["29 in base 4 is 131, and 1 + 3 + 1 = 5."],
    cases=[(1, 2), (1, 10), (10**9, 10), (10**9, 2), (1023, 2), (1024, 2), (80, 3), (999999999, 9)],
    gen=_rand_sum_base,
    hints=[
        "n % k is the lowest base-k digit and n / k removes it.",
        "Add up the remainders as you repeatedly divide by k.",
    ],
    approach={
        "title": "Repeated Division",
        "pattern": "Math: base conversion by repeated division.",
        "intuition": "Base-k digits come out from least to most significant as remainders of repeated division by k; their order does not matter for a sum.",
        "algorithm": "total = 0. While n > 0: total += n % k; n /= k. Return total.",
        "complexity": "Time O(log_k n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="k = 10 (plain digit sum); n smaller than k (one digit); n a power of k (sum 1).",
    pitfalls="Building the base-k string and then summing characters works but is unnecessary.",
    solutions={
        "python": '''
def sumBase(n: int, k: int) -> int:
    total = 0
    while n > 0:
        total += n % k
        n //= k
    return total
''',
        "javascript": '''
function sumBase(n, k) {
    let total = 0;
    while (n > 0) {
        total += n % k;
        n = Math.floor(n / k);
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int sumBase(int n, int k) {
        int total = 0;
        while (n > 0) {
            total += n % k;
            n /= k;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int sumBase(int n, int k) {
        int total = 0;
        while (n > 0) {
            total += n % k;
            n /= k;
        }
        return total;
    }
};
''',
        "c": '''
int sumBase(int n, int k) {
    int total = 0;
    while (n > 0) {
        total += n % k;
        n /= k;
    }
    return total;
}
''',
        "go": '''
func sumBase(n int, k int) int {
    total := 0
    for n > 0 {
        total += n % k
        n /= k
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int sumBase(int n, int k) {
        int total = 0;
        while (n > 0) {
            total += n % k;
            n /= k;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Smallest Integer Divisible by K
# ---------------------------------------------------------------------------------------------

def _rand_repunit(rng):
    return (_rand_scale(rng, 10**5),)


P(
    "Smallest Integer Divisible by K",
    difficulty="medium",
    tags=["Hash Table", "Math"],
    companies=["Google", "Amazon"],
    description="""Consider the numbers 1, 11, 111, 1111, ... whose decimal digits are all ones. Given a positive integer k, find the shortest of these numbers that is a multiple of k and return how many digits it has.

If none of them is a multiple of k, return -1. Note that the number itself may be far too large for any built-in integer type; only its length is returned.

Constraints:
- 1 <= k <= 10^5""",
    fn="smallestRepunitDivByK",
    params=[("k", "int")],
    returns="int",
    examples=[(3,), (4,), (41,)],
    example_notes=["111 = 3 * 37, and neither 1 nor 11 is a multiple of 3, so the answer is 3."],
    cases=[(1,), (2,), (5,), (7,), (11,), (10**5,), (99999,), (99991,), (9,), (81,)],
    gen=_rand_repunit,
    hints=[
        "You only need the remainder modulo k: the next all-ones number is previous * 10 + 1.",
        "There are only k possible remainders. If none of the first k lengths gives remainder 0, the remainders are cycling and 0 never appears.",
        "Multiples of 2 or 5 can never divide a number that ends in 1.",
    ],
    approach={
        "title": "Remainder Iteration (Pigeonhole)",
        "pattern": "Modular arithmetic: track only the remainder; pigeonhole bounds the search.",
        "intuition": "(10 * x + 1) mod k depends only on x mod k, so the remainders form a sequence over k states. If 0 has not appeared after k steps, some state repeats and the sequence cycles without 0.",
        "algorithm": "If k is divisible by 2 or 5 return -1. r = 0; for length = 1..k: r = (r * 10 + 1) % k; if r == 0 return length. Return -1.",
        "complexity": "Time O(k), space O(1).",
        "time": "O(k)",
        "space": "O(1)",
    },
    edge_cases="k = 1 (answer 1); even k or multiples of 5 (answer -1); k with a long period such as a large prime.",
    pitfalls="Building the actual number (overflow); looping forever without the k-step bound.",
    solutions={
        "python": '''
def smallestRepunitDivByK(k: int) -> int:
    if k % 2 == 0 or k % 5 == 0:
        return -1
    r = 0
    for length in range(1, k + 1):
        r = (r * 10 + 1) % k
        if r == 0:
            return length
    return -1
''',
        "javascript": '''
function smallestRepunitDivByK(k) {
    if (k % 2 === 0 || k % 5 === 0) return -1;
    let r = 0;
    for (let length = 1; length <= k; length++) {
        r = (r * 10 + 1) % k;
        if (r === 0) return length;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int smallestRepunitDivByK(int k) {
        if (k % 2 == 0 || k % 5 == 0) return -1;
        int r = 0;
        for (int length = 1; length <= k; length++) {
            r = (r * 10 + 1) % k;
            if (r == 0) return length;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int smallestRepunitDivByK(int k) {
        if (k % 2 == 0 || k % 5 == 0) return -1;
        int r = 0;
        for (int length = 1; length <= k; length++) {
            r = (r * 10 + 1) % k;
            if (r == 0) return length;
        }
        return -1;
    }
};
''',
        "c": '''
int smallestRepunitDivByK(int k) {
    if (k % 2 == 0 || k % 5 == 0) return -1;
    int r = 0;
    for (int length = 1; length <= k; length++) {
        r = (r * 10 + 1) % k;
        if (r == 0) return length;
    }
    return -1;
}
''',
        "go": '''
func smallestRepunitDivByK(k int) int {
    if k%2 == 0 || k%5 == 0 {
        return -1
    }
    r := 0
    for length := 1; length <= k; length++ {
        r = (r*10 + 1) % k
        if r == 0 {
            return length
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int smallestRepunitDivByK(int k) {
        if (k % 2 == 0 || k % 5 == 0) return -1;
        int r = 0;
        for (int length = 1; length <= k; length++) {
            r = (r * 10 + 1) % k;
            if (r == 0) return length;
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Moves to Equal Array Elements
# ---------------------------------------------------------------------------------------------

def _rand_int_array(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 60), rng.randint(500, 3000)])
    lim = rng.choice([5, 1000, 10**9])
    return ([rng.randint(-lim, lim) for _ in range(n)],)


P(
    "Minimum Moves to Equal Array Elements",
    difficulty="medium",
    tags=["Array", "Math"],
    companies=["Amazon", "Apple", "Coursera"],
    description="""You are given an integer array nums of length n. In one move you choose n - 1 of the positions and add 1 to each of them (every position except one).

Return the fewest moves needed to make all values in nums equal. The answer can exceed the 32-bit range, so return it as a 64-bit integer.

Constraints:
- 1 <= n <= 3000
- -10^9 <= nums[i] <= 10^9""",
    fn="minMoves",
    params=[("nums", "int[]")],
    returns="long",
    examples=[([2, 5, 3],), ([4, 4],), ([-1, 0, 6, 2],)],
    example_notes=["Raising everything except one element is the same, relatively, as lowering that one element by 1. Lowering 5 three times and 3 once makes all values 2: 4 moves."],
    cases=[([7],), ([0, 0, 0],), ([-10**9, 10**9],), ([10**9] * 5 + [-10**9],), ([1, 2],), ([-3, -2, -1],)],
    gen=_rand_int_array,
    hints=[
        "Only the differences between the values matter. What does one move do to those differences?",
        "Adding 1 to everyone but x has the same effect on differences as subtracting 1 from x alone.",
        "So every element must be lowered down to the minimum: sum the gaps to the minimum.",
    ],
    approach={
        "title": "Reverse the Move",
        "pattern": "Math reformulation: an operation on n - 1 elements equals the opposite operation on one element.",
        "intuition": "Equality only depends on relative values. Incrementing all but one element is equivalent to decrementing that one element. Decrementing can never raise anything, so the target is the minimum, and each element needs nums[i] - min single-element decrements.",
        "algorithm": "Find min and the sum (in 64 bits). Return sum - n * min.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One element or all equal (0 moves); negatives; a wide spread needing a 64-bit result.",
    pitfalls="Simulating the moves (far too slow); computing sum - n * min in 32-bit arithmetic.",
    solutions={
        "python": '''
def minMoves(nums: List[int]) -> int:
    return sum(nums) - len(nums) * min(nums)
''',
        "javascript": '''
function minMoves(nums) {
    const low = Math.min(...nums);
    let moves = 0;
    for (const x of nums) moves += x - low;
    return moves;
}
''',
        "java": '''
class Solution {
    public long minMoves(int[] nums) {
        int low = Integer.MAX_VALUE;
        for (int x : nums) low = Math.min(low, x);
        long moves = 0;
        for (int x : nums) moves += (long) x - low;
        return moves;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long minMoves(vector<int>& nums) {
        int low = *min_element(nums.begin(), nums.end());
        long long moves = 0;
        for (int x : nums) moves += (long long) x - low;
        return moves;
    }
};
''',
        "c": '''
long long minMoves(int* nums, int numsSize) {
    int low = nums[0];
    for (int i = 1; i < numsSize; i++) if (nums[i] < low) low = nums[i];
    long long moves = 0;
    for (int i = 0; i < numsSize; i++) moves += (long long) nums[i] - low;
    return moves;
}
''',
        "go": '''
func minMoves(nums []int) int {
    low := nums[0]
    for _, x := range nums {
        if x < low {
            low = x
        }
    }
    moves := 0
    for _, x := range nums {
        moves += x - low
    }
    return moves
}
''',
        "csharp": '''
public class Solution {
    public long minMoves(int[] nums) {
        int low = nums.Min();
        long moves = 0;
        foreach (int x in nums) moves += (long) x - low;
        return moves;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Moves to Equal Array Elements II
# ---------------------------------------------------------------------------------------------

P(
    "Minimum Moves to Equal Array Elements II",
    difficulty="medium",
    tags=["Array", "Math", "Sorting"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given an integer array nums of length n. In one move you pick a single element and either add 1 to it or subtract 1 from it.

Return the fewest moves needed to make all values in nums equal. The answer can exceed the 32-bit range, so return it as a 64-bit integer.

Constraints:
- 1 <= n <= 3000
- -10^9 <= nums[i] <= 10^9""",
    fn="minMoves2",
    params=[("nums", "int[]")],
    returns="long",
    examples=[([1, 8, 3],), ([5, 5, 5, 5],), ([2, -4, 10, 0],)],
    example_notes=["Bring every value to 3: 2 + 5 + 0 = 7 moves."],
    cases=[([7],), ([1, 2],), ([-10**9, 10**9],), ([10**9, -10**9, 10**9, -10**9, 0],), ([0, 0, 100],),
           ([-5, -1, -9],)],
    gen=_rand_int_array,
    hints=[
        "The moves needed for a target t are the sum of |nums[i] - t|. Which t minimizes that?",
        "Moving t past a point changes the cost by (points on one side) - (points on the other side).",
        "Any median works; after sorting, use nums[n / 2].",
    ],
    approach={
        "title": "Median",
        "pattern": "Math: the median minimizes the sum of absolute deviations.",
        "intuition": "If more values lie above t than below, raising t lowers the total cost, and vice versa. The cost stops improving exactly when as many values lie on each side, i.e. at a median.",
        "algorithm": "Sort nums, take m = nums[n / 2], and return the sum of |nums[i] - m| using 64-bit arithmetic. (Quickselect gives O(n) on average.)",
        "complexity": "Time O(n log n) with sorting, space O(1) beyond the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="One element; even length (any value between the two middle elements is optimal); extreme values.",
    pitfalls="Using the mean instead of the median; 32-bit overflow in the differences or the sum.",
    solutions={
        "python": '''
def minMoves2(nums: List[int]) -> int:
    nums = sorted(nums)
    mid = nums[len(nums) // 2]
    return sum(abs(x - mid) for x in nums)
''',
        "javascript": '''
function minMoves2(nums) {
    const sorted = [...nums].sort((a, b) => a - b);
    const mid = sorted[sorted.length >> 1];
    let moves = 0;
    for (const x of sorted) moves += Math.abs(x - mid);
    return moves;
}
''',
        "java": '''
class Solution {
    public long minMoves2(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        long mid = sorted[sorted.length / 2], moves = 0;
        for (int x : sorted) moves += Math.abs(x - mid);
        return moves;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long minMoves2(vector<int>& nums) {
        vector<int> sorted(nums);
        sort(sorted.begin(), sorted.end());
        long long mid = sorted[sorted.size() / 2], moves = 0;
        for (int x : sorted) moves += llabs(x - mid);
        return moves;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

long long minMoves2(int* nums, int numsSize) {
    int* sorted = malloc(sizeof(int) * numsSize);
    memcpy(sorted, nums, sizeof(int) * numsSize);
    qsort(sorted, numsSize, sizeof(int), cmpInt);
    long long mid = sorted[numsSize / 2], moves = 0;
    for (int i = 0; i < numsSize; i++) moves += llabs(sorted[i] - mid);
    free(sorted);
    return moves;
}
''',
        "go": '''
import "sort"

func minMoves2(nums []int) int {
    sorted := append([]int(nil), nums...)
    sort.Ints(sorted)
    mid := sorted[len(sorted)/2]
    moves := 0
    for _, x := range sorted {
        if x > mid {
            moves += x - mid
        } else {
            moves += mid - x
        }
    }
    return moves
}
''',
        "csharp": '''
public class Solution {
    public long minMoves2(int[] nums) {
        int[] sorted = (int[]) nums.Clone();
        Array.Sort(sorted);
        long mid = sorted[sorted.Length / 2], moves = 0;
        foreach (int x in sorted) moves += Math.Abs(x - mid);
        return moves;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Bulb Switcher
# ---------------------------------------------------------------------------------------------

def _rand_bulbs(rng):
    if rng.random() < 0.3:
        r = rng.randint(1, 31622)
        return (min(10**9, r * r + rng.choice([-1, 0])),)
    return (rng.randint(0, rng.choice([20, 1000, 10**9])),)


P(
    "Bulb Switcher",
    difficulty="medium",
    tags=["Math", "Brainteaser"],
    companies=["Microsoft", "Amazon", "Bloomberg"],
    description="""A corridor has n lamps numbered 1 to n, all switched off. You make n passes: during pass i (for i = 1, 2, ..., n) you flip the switch of every lamp whose number is a multiple of i (off becomes on, on becomes off).

Return how many lamps are on after the last pass.

Constraints:
- 0 <= n <= 10^9""",
    fn="bulbSwitch",
    params=[("n", "int")],
    returns="int",
    examples=[(5,), (0,), (16,)],
    example_notes=["Lamp j is flipped once per divisor of j. Among 1..5 only lamps 1 and 4 have an odd number of divisors, so 2 lamps are on."],
    cases=[(1,), (2,), (3,), (4,), (99,), (100,), (10**9,), (999950883,), (999950884,)],
    gen=_rand_bulbs,
    hints=[
        "How many times is lamp j flipped in total?",
        "Divisors come in pairs (d, j / d). When can a number have an odd count of divisors?",
        "Only perfect squares stay on; count the squares up to n.",
    ],
    approach={
        "title": "Count Perfect Squares",
        "pattern": "Number theory: divisor pairing.",
        "intuition": "Lamp j changes state once for each divisor of j. Divisors pair up as d and j / d, except when d = j / d, which happens only for perfect squares. So exactly the lamps with square numbers are flipped an odd number of times.",
        "algorithm": "Return floor(sqrt(n)), computed with an integer correction step so floating-point rounding cannot be off by one.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="n = 0; n exactly a perfect square; n one less than a perfect square.",
    pitfalls="Simulating the passes (O(n log n) and far too slow); trusting a floating sqrt without correcting it.",
    solutions={
        "python": '''
def bulbSwitch(n: int) -> int:
    return isqrt(n)
''',
        "javascript": '''
function bulbSwitch(n) {
    let r = Math.floor(Math.sqrt(n));
    while (r * r > n) r--;
    while ((r + 1) * (r + 1) <= n) r++;
    return r;
}
''',
        "java": '''
class Solution {
    public int bulbSwitch(int n) {
        long r = (long) Math.sqrt(n);
        while (r * r > n) r--;
        while ((r + 1) * (r + 1) <= n) r++;
        return (int) r;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int bulbSwitch(int n) {
        long long r = (long long) sqrt((double) n);
        while (r * r > n) r--;
        while ((r + 1) * (r + 1) <= n) r++;
        return (int) r;
    }
};
''',
        "c": '''
#include <math.h>

int bulbSwitch(int n) {
    long long r = (long long) sqrt((double) n);
    while (r * r > n) r--;
    while ((r + 1) * (r + 1) <= n) r++;
    return (int) r;
}
''',
        "go": '''
import "math"

func bulbSwitch(n int) int {
    r := int(math.Sqrt(float64(n)))
    for r*r > n {
        r--
    }
    for (r+1)*(r+1) <= n {
        r++
    }
    return r
}
''',
        "csharp": '''
public class Solution {
    public int bulbSwitch(int n) {
        long r = (long) Math.Sqrt(n);
        while (r * r > n) r--;
        while ((r + 1) * (r + 1) <= n) r++;
        return (int) r;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Elimination Game
# ---------------------------------------------------------------------------------------------

def _rand_elim(rng):
    return (_rand_scale(rng, 10**9),)


P(
    "Elimination Game",
    difficulty="medium",
    tags=["Math", "Recursion"],
    companies=["Bloomberg", "Amazon"],
    description="""Write the integers 1 to n in increasing order in a row. Then repeat the following rounds until a single number is left:
- In odd-numbered rounds (1st, 3rd, ...) go from left to right: remove the first remaining number and then every second number after it.
- In even-numbered rounds go from right to left: remove the last remaining number and then every second number before it.

Return the number that survives.

Constraints:
- 1 <= n <= 10^9""",
    fn="lastRemaining",
    params=[("n", "int")],
    returns="int",
    examples=[(9,), (1,), (6,)],
    example_notes=["1..9 -> (left to right) 2 4 6 8 -> (right to left) 2 6 -> (left to right) 6."],
    cases=[(2,), (3,), (4,), (5,), (7,), (8,), (10**9,), (536870912,), (999999999,)],
    gen=_rand_elim,
    hints=[
        "After every round the survivors are still an arithmetic sequence: describe it by its first value, its step and its length.",
        "Each round halves the length and doubles the step. The first value changes when sweeping from the left, and when sweeping from the right with an odd length.",
    ],
    approach={
        "title": "Track the Head of an Arithmetic Sequence",
        "pattern": "Math simulation on a compressed representation (head, step, count).",
        "intuition": "The remaining numbers always form head, head + step, head + 2 * step, ... A left-to-right sweep always removes the head. A right-to-left sweep removes the head only when the count is odd (then the removal pattern reaches the front).",
        "algorithm": "head = 1, step = 1, count = n, fromLeft = true. While count > 1: if fromLeft or count is odd, head += step; count /= 2; step *= 2; fromLeft = !fromLeft. Return head.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (answer 1); small n where the direction rule for odd counts matters (n = 3, 5).",
    pitfalls="Simulating with an actual list (O(n) memory, too slow for 10^9); moving the head on every right-to-left sweep.",
    solutions={
        "python": '''
def lastRemaining(n: int) -> int:
    head, step, count, from_left = 1, 1, n, True
    while count > 1:
        if from_left or count % 2 == 1:
            head += step
        count //= 2
        step *= 2
        from_left = not from_left
    return head
''',
        "javascript": '''
function lastRemaining(n) {
    let head = 1, step = 1, count = n, fromLeft = true;
    while (count > 1) {
        if (fromLeft || count % 2 === 1) head += step;
        count = Math.floor(count / 2);
        step *= 2;
        fromLeft = !fromLeft;
    }
    return head;
}
''',
        "java": '''
class Solution {
    public int lastRemaining(int n) {
        int head = 1, step = 1, count = n;
        boolean fromLeft = true;
        while (count > 1) {
            if (fromLeft || count % 2 == 1) head += step;
            count /= 2;
            step *= 2;
            fromLeft = !fromLeft;
        }
        return head;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int lastRemaining(int n) {
        int head = 1, step = 1, count = n;
        bool fromLeft = true;
        while (count > 1) {
            if (fromLeft || count % 2 == 1) head += step;
            count /= 2;
            step *= 2;
            fromLeft = !fromLeft;
        }
        return head;
    }
};
''',
        "c": '''
int lastRemaining(int n) {
    int head = 1, step = 1, count = n;
    bool fromLeft = true;
    while (count > 1) {
        if (fromLeft || count % 2 == 1) head += step;
        count /= 2;
        step *= 2;
        fromLeft = !fromLeft;
    }
    return head;
}
''',
        "go": '''
func lastRemaining(n int) int {
    head, step, count, fromLeft := 1, 1, n, true
    for count > 1 {
        if fromLeft || count%2 == 1 {
            head += step
        }
        count /= 2
        step *= 2
        fromLeft = !fromLeft
    }
    return head
}
''',
        "csharp": '''
public class Solution {
    public int lastRemaining(int n) {
        int head = 1, step = 1, count = n;
        bool fromLeft = true;
        while (count > 1) {
            if (fromLeft || count % 2 == 1) head += step;
            count /= 2;
            step *= 2;
            fromLeft = !fromLeft;
        }
        return head;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Winner of the Circular Game
# ---------------------------------------------------------------------------------------------

def _rand_circle(rng):
    n = rng.randint(1, rng.choice([10, 100, 500]))
    return (n, rng.randint(1, n))


P(
    "Find the Winner of the Circular Game",
    difficulty="medium",
    tags=["Array", "Math", "Recursion", "Queue", "Simulation"],
    companies=["Bloomberg", "Goldman Sachs", "Amazon"],
    description="""n players numbered 1 to n stand in a circle in clockwise order (after player n comes player 1 again). The game starts at player 1 and goes like this:
1. Starting with the current player and moving clockwise, count k players (the current player counts as the first).
2. The k-th player counted leaves the circle.
3. If more than one player is left, the player just clockwise of the one who left becomes the current player, and you go back to step 1.

Return the number of the last player remaining.

Constraints:
- 1 <= k <= n <= 500""",
    fn="findTheWinner",
    params=[("n", "int"), ("k", "int")],
    returns="int",
    examples=[(6, 2), (4, 4), (1, 1)],
    example_notes=["Players leave in the order 2, 4, 6, 3, 1, so player 5 wins."],
    cases=[(2, 1), (2, 2), (5, 1), (5, 5), (500, 1), (500, 500), (500, 2), (7, 3), (10, 3)],
    gen=_rand_circle,
    hints=[
        "A direct simulation with a list or queue is O(n * k), which is fine here, but there is a neat recurrence.",
        "After the first player leaves, the game continues on n - 1 players starting right after them: the same game, just with shifted labels.",
        "With 0-based positions: winner(1) = 0 and winner(m) = (winner(m - 1) + k) mod m.",
    ],
    approach={
        "title": "Josephus Recurrence",
        "pattern": "Recursion / math: reduce the game to a smaller instance with relabelled players.",
        "intuition": "Removing the k-th player leaves a circle of m - 1 players where counting restarts k positions further on. So the survivor of m players is the survivor of m - 1 players shifted by k (mod m).",
        "algorithm": "w = 0 (the winner with one player, 0-based). For m = 2..n: w = (w + k) % m. Return w + 1.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1; k = 1 (players leave in order, last player n wins); k = n.",
    pitfalls="Mixing 0-based and 1-based labels; starting the next count at the removed player instead of the one after.",
    solutions={
        "python": '''
def findTheWinner(n: int, k: int) -> int:
    w = 0
    for m in range(2, n + 1):
        w = (w + k) % m
    return w + 1
''',
        "javascript": '''
function findTheWinner(n, k) {
    let w = 0;
    for (let m = 2; m <= n; m++) w = (w + k) % m;
    return w + 1;
}
''',
        "java": '''
class Solution {
    public int findTheWinner(int n, int k) {
        int w = 0;
        for (int m = 2; m <= n; m++) w = (w + k) % m;
        return w + 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findTheWinner(int n, int k) {
        int w = 0;
        for (int m = 2; m <= n; m++) w = (w + k) % m;
        return w + 1;
    }
};
''',
        "c": '''
int findTheWinner(int n, int k) {
    int w = 0;
    for (int m = 2; m <= n; m++) w = (w + k) % m;
    return w + 1;
}
''',
        "go": '''
func findTheWinner(n int, k int) int {
    w := 0
    for m := 2; m <= n; m++ {
        w = (w + k) % m
    }
    return w + 1
}
''',
        "csharp": '''
public class Solution {
    public int findTheWinner(int n, int k) {
        int w = 0;
        for (int m = 2; m <= n; m++) w = (w + k) % m;
        return w + 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Super Pow
# ---------------------------------------------------------------------------------------------

def _rand_super_pow(rng):
    num = rng.choice([rng.randint(1, 10), rng.randint(1, 5000), rng.randint(1, 2**31 - 1),
                      1337 * rng.randint(1, 1000)])
    length = rng.choice([rng.randint(1, 5), rng.randint(1, 50), rng.randint(500, 2000)])
    digits = [rng.randint(1, 9)] + [rng.randint(0, 9) for _ in range(length - 1)]
    return (num, digits)


P(
    "Super Pow",
    difficulty="medium",
    tags=["Math", "Divide and Conquer"],
    companies=["Amazon", "Google"],
    description="""You are given a positive integer num and a huge positive exponent written as an array of its decimal digits, digits (most significant digit first, no leading zeros).

Compute num raised to that exponent and return the result modulo 1337.

Constraints:
- 1 <= num <= 2^31 - 1
- 1 <= digits.length <= 2000
- 0 <= digits[i] <= 9, and digits[0] != 0""",
    fn="superPow",
    params=[("num", "int"), ("digits", "int[]")],
    returns="int",
    examples=[(3, [5]), (2, [1, 2]), (1337, [4, 2])],
    example_notes=["3^5 = 243, which is already below 1337."],
    cases=[(1, [9, 9, 9]), (2147483647, [2, 0, 0]), (1336, [1]), (1336, [2]), (2, [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
           (7, [9] * 2000), (1338, [5, 5])],
    gen=_rand_super_pow,
    hints=[
        "Reduce num modulo 1337 first; every intermediate product then stays below 1337^2.",
        "If the exponent's digits are e followed by d, then num^(10 * e + d) = (num^e)^10 * num^d.",
        "Process the digits left to right: result = result^10 * num^digit (mod 1337).",
    ],
    approach={
        "title": "Digit-by-Digit Modular Exponentiation",
        "pattern": "Modular arithmetic: Horner's rule applied to an exponent.",
        "intuition": "Appending a digit d to the exponent e multiplies it by 10 and adds d, which turns num^e into (num^e)^10 * num^d. Working modulo 1337 keeps all numbers small.",
        "algorithm": "base = num % 1337, result = 1. For each digit d: result = pow(result, 10) * pow(base, d) mod 1337, where pow is fast (or a short loop, since exponents are at most 10). Return result.",
        "complexity": "Time O(L) for L digits (constant work per digit), space O(1).",
        "time": "O(L)",
        "space": "O(1)",
    },
    edge_cases="num a multiple of 1337 (answer 0); num = 1; a very long exponent.",
    pitfalls="Overflowing by not reducing num first; trying to build the exponent as a number.",
    solutions={
        "python": '''
def superPow(num: int, digits: List[int]) -> int:
    mod = 1337
    base = num % mod
    result = 1
    for d in digits:
        result = pow(result, 10, mod) * pow(base, d, mod) % mod
    return result
''',
        "javascript": '''
function superPow(num, digits) {
    const MOD = 1337;
    const powMod = (b, e) => {
        let r = 1;
        for (let i = 0; i < e; i++) r = (r * b) % MOD;
        return r;
    };
    const base = num % MOD;
    let result = 1;
    for (const d of digits) result = (powMod(result, 10) * powMod(base, d)) % MOD;
    return result;
}
''',
        "java": '''
class Solution {
    private static final int MOD = 1337;

    private int powMod(int b, int e) {
        int r = 1;
        for (int i = 0; i < e; i++) r = r * b % MOD;
        return r;
    }

    public int superPow(int num, int[] digits) {
        int base = num % MOD, result = 1;
        for (int d : digits) result = powMod(result, 10) * powMod(base, d) % MOD;
        return result;
    }
}
''',
        "cpp": '''
class Solution {
    static const int MOD = 1337;

    int powMod(int b, int e) {
        int r = 1;
        for (int i = 0; i < e; i++) r = r * b % MOD;
        return r;
    }

public:
    int superPow(int num, vector<int>& digits) {
        int base = num % MOD, result = 1;
        for (int d : digits) result = powMod(result, 10) * powMod(base, d) % MOD;
        return result;
    }
};
''',
        "c": '''
static int powMod1337(int b, int e) {
    int r = 1;
    for (int i = 0; i < e; i++) r = r * b % 1337;
    return r;
}

int superPow(int num, int* digits, int digitsSize) {
    int base = num % 1337, result = 1;
    for (int i = 0; i < digitsSize; i++) result = powMod1337(result, 10) * powMod1337(base, digits[i]) % 1337;
    return result;
}
''',
        "go": '''
func powMod1337(b, e int) int {
    r := 1
    for i := 0; i < e; i++ {
        r = r * b % 1337
    }
    return r
}

func superPow(num int, digits []int) int {
    base, result := num%1337, 1
    for _, d := range digits {
        result = powMod1337(result, 10) * powMod1337(base, d) % 1337
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    private const int MOD = 1337;

    private int powMod(int b, int e) {
        int r = 1;
        for (int i = 0; i < e; i++) r = r * b % MOD;
        return r;
    }

    public int superPow(int num, int[] digits) {
        int base_ = num % MOD, result = 1;
        foreach (int d in digits) result = powMod(result, 10) * powMod(base_, d) % MOD;
        return result;
    }
}
''',
    },
)
