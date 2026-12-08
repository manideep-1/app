"""Batch 30: binary search (on sorted data and on the answer)."""
import random

from extra_problems import P

_R = random.Random("batch_30_large")  # fixed seed for the hand-picked large cases


# ---------------------------------------------------------------------------------------------
# Successful Pairs of Spells and Potions
# ---------------------------------------------------------------------------------------------

def _rand_spells(rng):
    hi = rng.choice([10, 1000, 10**5])
    n, m = rng.randint(1, 30), rng.randint(1, 30)
    spells = [rng.randint(1, hi) for _ in range(n)]
    potions = [rng.randint(1, hi) for _ in range(m)]
    success = rng.choice([rng.randint(1, hi * hi), rng.randint(1, hi), rng.randint(1, 10**10)])
    return (spells, potions, success)


P(
    "Successful Pairs of Spells and Potions",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Binary Search", "Sorting"],
    companies=["Amazon", "Google"],
    description="""A wizard owns a list of spells and an alchemist owns a list of potions. The arrays spells and potions hold their strengths. Casting spell i together with potion j produces power spells[i] * potions[j], and the combination counts as a hit when that power is at least success.

Return an array answer of the same length as spells, where answer[i] is how many potions form a hit with spell i.

Constraints:
- 1 <= spells.length, potions.length <= 2000
- 1 <= spells[i], potions[j] <= 10^5
- 1 <= success <= 10^10""",
    fn="successfulPairs",
    params=[("spells", "int[]"), ("potions", "int[]"), ("success", "long")],
    returns="int[]",
    examples=[([4, 1, 6], [2, 5, 3, 1, 4], 12), ([2, 9], [7, 1, 3], 20)],
    example_notes=["Spell 4 needs a potion of at least 3 (3, 4, 5); spell 1 needs 12 (none); spell 6 needs 2 (2, 3, 4, 5).", ""],
    cases=[
        ([1], [1], 1),
        ([1], [1], 2),
        ([100000], [100000], 10**10),
        ([99999, 100000], [100000, 100000], 10**10),
        ([5, 5, 5], [2, 2, 2, 2], 10),
        ([3, 7], [1, 2, 3, 4, 5, 6], 1),
        ([_R.randint(1, 10**5) for _ in range(2000)], [_R.randint(1, 10**5) for _ in range(2000)], 2 * 10**9),
    ],
    gen=_rand_spells,
    hints=[
        "For a fixed spell s, a potion works exactly when its strength is at least success / s (rounded up).",
        "Sort the potions once. Then the working potions form a suffix of the sorted array.",
        "Binary search for the first potion p with s * p >= success; the count is the number of potions from there to the end.",
    ],
    approach={
        "title": "Sort Potions + Binary Search",
        "pattern": "Binary search on a sorted array for a threshold.",
        "intuition": "With the potions sorted, the predicate s * p >= success is false for a prefix and true for the rest, so each spell only needs the boundary position.",
        "algorithm": "Sort potions. For every spell s, binary search the smallest index i with s * potions[i] >= success (using 64-bit products). The answer for s is m - i.",
        "complexity": "Time O((n + m) log m), space O(m) for the sorted copy.",
        "time": "O((n + m) log m)",
        "space": "O(m)",
    },
    edge_cases="No potion works for a spell (answer 0); every potion works; success at its maximum 10^10.",
    pitfalls="Computing s * p in 32-bit integers overflows; dividing with floating point can be off by one at exact multiples.",
    solutions={
        "python": '''
def successfulPairs(spells: List[int], potions: List[int], success: int) -> List[int]:
    srt = sorted(potions)
    m = len(srt)
    out = []
    for s in spells:
        lo, hi = 0, m
        while lo < hi:  # first index whose product reaches success
            mid = (lo + hi) // 2
            if s * srt[mid] >= success:
                hi = mid
            else:
                lo = mid + 1
        out.append(m - lo)
    return out
''',
        "javascript": '''
function successfulPairs(spells, potions, success) {
    const srt = [...potions].sort((a, b) => a - b);
    const m = srt.length;
    return spells.map(s => {
        let lo = 0, hi = m;
        while (lo < hi) {  // products stay below 2^53, so they are exact
            const mid = (lo + hi) >> 1;
            if (s * srt[mid] >= success) hi = mid;
            else lo = mid + 1;
        }
        return m - lo;
    });
}
''',
        "java": '''
class Solution {
    public int[] successfulPairs(int[] spells, int[] potions, long success) {
        int[] srt = potions.clone();
        Arrays.sort(srt);
        int m = srt.length;
        int[] out = new int[spells.length];
        for (int i = 0; i < spells.length; i++) {
            long s = spells[i];
            int lo = 0, hi = m;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (s * srt[mid] >= success) hi = mid;
                else lo = mid + 1;
            }
            out[i] = m - lo;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> successfulPairs(vector<int>& spells, vector<int>& potions, long long success) {
        vector<int> srt(potions);
        sort(srt.begin(), srt.end());
        int m = srt.size();
        vector<int> out;
        out.reserve(spells.size());
        for (int s : spells) {
            int lo = 0, hi = m;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if ((long long) s * srt[mid] >= success) hi = mid;
                else lo = mid + 1;
            }
            out.push_back(m - lo);
        }
        return out;
    }
};
''',
        "c": '''
static int spCmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int* successfulPairs(int* spells, int spellsSize, int* potions, int potionsSize, long long success, int* returnSize) {
    int* srt = malloc(sizeof(int) * potionsSize);
    memcpy(srt, potions, sizeof(int) * potionsSize);
    qsort(srt, potionsSize, sizeof(int), spCmpInt);
    int* out = malloc(sizeof(int) * spellsSize);
    for (int i = 0; i < spellsSize; i++) {
        long long s = spells[i];
        int lo = 0, hi = potionsSize;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (s * srt[mid] >= success) hi = mid;
            else lo = mid + 1;
        }
        out[i] = potionsSize - lo;
    }
    free(srt);
    *returnSize = spellsSize;
    return out;
}
''',
        "go": '''
import "sort"

func successfulPairs(spells []int, potions []int, success int) []int {
    srt := append([]int(nil), potions...)
    sort.Ints(srt)
    m := len(srt)
    out := make([]int, len(spells))
    for i, s := range spells {
        first := sort.Search(m, func(j int) bool { return s*srt[j] >= success })
        out[i] = m - first
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] successfulPairs(int[] spells, int[] potions, long success) {
        int[] srt = (int[]) potions.Clone();
        Array.Sort(srt);
        int m = srt.Length;
        int[] output = new int[spells.Length];
        for (int i = 0; i < spells.Length; i++) {
            long s = spells[i];
            int lo = 0, hi = m;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (s * srt[mid] >= success) hi = mid;
                else lo = mid + 1;
            }
            output[i] = m - lo;
        }
        return output;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# H-Index II
# ---------------------------------------------------------------------------------------------

def _rand_hindex(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(1, 60)])
    hi = rng.choice([3, 20, 100, 1000])
    return (sorted(rng.randint(0, hi) for _ in range(n)),)


P(
    "H-Index II",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Meta", "Bloomberg"],
    description="""A researcher's papers have been cited citations[i] times each, and the array citations is sorted in non-decreasing order.

The researcher's h-index is the largest integer h such that at least h of the papers have h or more citations each. Return it. Your solution should run in logarithmic time.

Constraints:
- 1 <= citations.length <= 5000
- 0 <= citations[i] <= 1000
- citations is sorted in non-decreasing order.""",
    fn="hIndex",
    params=[("citations", "int[]")],
    returns="int",
    examples=[([0, 2, 3, 7, 9],), ([1, 1, 4],), ([0, 0],)],
    example_notes=["Three papers (3, 7, 9) have at least 3 citations, but there are not four papers with 4 or more.", "", ""],
    cases=[([0],), ([5],), ([1],), ([1000, 1000, 1000],), ([0, 1, 2, 3, 4, 5, 6],),
           (sorted(_R.randint(0, 1000) for _ in range(5000)),), ([2, 2, 2, 2],)],
    gen=_rand_hindex,
    hints=[
        "If the paper at index i has at least n - i citations, then the n - i papers from i to the end all have at least n - i citations.",
        "The condition citations[i] >= n - i is false for a prefix of indices and true afterwards.",
        "Binary search the first index where it holds; the answer is n minus that index.",
    ],
    approach={
        "title": "Binary Search on the Index",
        "pattern": "Binary search for the first index satisfying a monotone predicate.",
        "intuition": "Because citations is sorted, citations[i] grows while n - i shrinks as i increases, so 'citations[i] >= n - i' flips from false to true exactly once.",
        "algorithm": "lo = 0, hi = n. While lo < hi: mid = (lo + hi) / 2; if citations[mid] >= n - mid set hi = mid, else lo = mid + 1. Return n - lo.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="All zeros (answer 0); one paper; every paper with more citations than there are papers.",
    pitfalls="Returning citations[i] instead of n - i; scanning linearly ignores the sorted order.",
    solutions={
        "python": '''
def hIndex(citations: List[int]) -> int:
    n = len(citations)
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi) // 2
        if citations[mid] >= n - mid:
            hi = mid
        else:
            lo = mid + 1
    return n - lo
''',
        "javascript": '''
function hIndex(citations) {
    const n = citations.length;
    let lo = 0, hi = n;
    while (lo < hi) {
        const mid = (lo + hi) >> 1;
        if (citations[mid] >= n - mid) hi = mid;
        else lo = mid + 1;
    }
    return n - lo;
}
''',
        "java": '''
class Solution {
    public int hIndex(int[] citations) {
        int n = citations.length;
        int lo = 0, hi = n;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (citations[mid] >= n - mid) hi = mid;
            else lo = mid + 1;
        }
        return n - lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int hIndex(vector<int>& citations) {
        int n = citations.size();
        int lo = 0, hi = n;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (citations[mid] >= n - mid) hi = mid;
            else lo = mid + 1;
        }
        return n - lo;
    }
};
''',
        "c": '''
int hIndex(int* citations, int citationsSize) {
    int n = citationsSize;
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (citations[mid] >= n - mid) hi = mid;
        else lo = mid + 1;
    }
    return n - lo;
}
''',
        "go": '''
func hIndex(citations []int) int {
    n := len(citations)
    lo, hi := 0, n
    for lo < hi {
        mid := (lo + hi) / 2
        if citations[mid] >= n-mid {
            hi = mid
        } else {
            lo = mid + 1
        }
    }
    return n - lo
}
''',
        "csharp": '''
public class Solution {
    public int hIndex(int[] citations) {
        int n = citations.Length;
        int lo = 0, hi = n;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (citations[mid] >= n - mid) hi = mid;
            else lo = mid + 1;
        }
        return n - lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Search Suggestions System
# ---------------------------------------------------------------------------------------------

def _rand_word(rng, alpha, lo, hi):
    return "".join(rng.choice(alpha) for _ in range(rng.randint(lo, hi)))


def _rand_suggest(rng, count=None):
    alpha = rng.choice(["ab", "abc", "abcd", "abcdefghij"])
    count = count or rng.randint(1, 30)
    words = sorted({_rand_word(rng, alpha, 1, 7) for _ in range(count)})
    rng.shuffle(words)
    if rng.random() < 0.7:
        base = rng.choice(words)
        query = base[:rng.randint(1, len(base))] + _rand_word(rng, alpha, 0, 4)
    else:
        query = _rand_word(rng, alpha, 1, 8)
    return (words, query)


P(
    "Search Suggestions System",
    difficulty="medium",
    tags=["Array", "String", "Binary Search", "Sorting", "Trie"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""An online shop has a catalogue of distinct product names, products. A shopper types searchWord one letter at a time. After each typed letter, the search box shows at most three products that start with the letters typed so far; when more than three match, it shows the three that come first in lexicographic (dictionary) order.

Return an array with one entry per typed letter: the list shown after typing the first k letters, for k = 1 .. searchWord.length. Write each list as one string with the product names in lexicographic order joined by "|", and write "-" (a single dash) when no product matches.

Constraints:
- 1 <= products.length <= 1000
- 1 <= products[i].length <= 10
- All products are distinct.
- 1 <= searchWord.length <= 12
- products[i] and searchWord contain only lowercase English letters.""",
    fn="suggestedProducts",
    params=[("products", "str[]"), ("searchWord", "str")],
    returns="str[]",
    examples=[(["melon", "mint", "mango", "maple", "moss", "mug"], "map"), (["kiwi", "lime"], "lid")],
    example_notes=["After \"m\" six names match and the first three alphabetically are shown; after \"ma\" only mango and maple remain.", ""],
    cases=[
        (["a"], "a"),
        (["a"], "b"),
        (["abc", "abd", "abe", "abf"], "abg"),
        (["zz", "z", "zzz", "zzzz"], "zzzzz"),
        (["b", "ba", "bab", "baba", "babab"], "babab"),
        (sorted({_rand_word(_R, "abc", 1, 10) for _ in range(1000)}), "abcabcab"),
    ],
    gen=_rand_suggest,
    hints=[
        "Sort the products. All names that start with a given prefix form one contiguous block of the sorted list.",
        "That block begins at the first name that is not smaller than the prefix, which binary search finds.",
        "Take up to three names from that position and keep only those that really start with the prefix. As the prefix grows the start never moves left.",
    ],
    approach={
        "title": "Sort + Lower Bound per Prefix",
        "pattern": "Binary search over sorted strings: names sharing a prefix are contiguous.",
        "intuition": "In sorted order every name beginning with p sits in one run, and the run starts at the lower bound of p. The first three names of that run are exactly the suggestions.",
        "algorithm": "Sort products. For k = 1..L let p = searchWord[0..k). Binary search the first index i with products[i] >= p (starting from the previous i). Collect products[i..i+2] that start with p, join with '|', or use '-' when none match.",
        "complexity": "Time O(n log n * W + L * (log n + 3) * W) for word length W, space O(n) for the sorted copy.",
        "time": "O((n log n + L log n) * W)",
        "space": "O(n)",
    },
    edge_cases="A prefix that matches nothing (all later prefixes match nothing too); a product equal to the typed prefix; fewer than three matches.",
    pitfalls="Showing names that merely sort after the prefix without starting with it; forgetting the '-' for empty lists.",
    solutions={
        "python": '''
def suggestedProducts(products: List[str], searchWord: str) -> List[str]:
    words = sorted(products)
    out = []
    lo = 0
    for k in range(1, len(searchWord) + 1):
        prefix = searchWord[:k]
        lo = bisect_left(words, prefix, lo)
        picks = [w for w in words[lo:lo + 3] if w.startswith(prefix)]
        out.append("|".join(picks) if picks else "-")
    return out
''',
        "javascript": '''
function suggestedProducts(products, searchWord) {
    const words = [...products].sort();
    const out = [];
    let lo = 0;
    for (let k = 1; k <= searchWord.length; k++) {
        const prefix = searchWord.slice(0, k);
        let a = lo, b = words.length;
        while (a < b) {
            const mid = (a + b) >> 1;
            if (words[mid] < prefix) a = mid + 1;
            else b = mid;
        }
        lo = a;
        const picks = [];
        for (let i = lo; i < Math.min(lo + 3, words.length); i++) {
            if (words[i].startsWith(prefix)) picks.push(words[i]);
        }
        out.push(picks.length ? picks.join("|") : "-");
    }
    return out;
}
''',
        "java": '''
class Solution {
    public String[] suggestedProducts(String[] products, String searchWord) {
        String[] words = products.clone();
        Arrays.sort(words);
        int n = words.length;
        String[] out = new String[searchWord.length()];
        int lo = 0;
        for (int k = 1; k <= searchWord.length(); k++) {
            String prefix = searchWord.substring(0, k);
            int a = lo, b = n;
            while (a < b) {
                int mid = (a + b) >>> 1;
                if (words[mid].compareTo(prefix) < 0) a = mid + 1;
                else b = mid;
            }
            lo = a;
            List<String> picks = new ArrayList<>();
            for (int i = lo; i < Math.min(lo + 3, n); i++) {
                if (words[i].startsWith(prefix)) picks.add(words[i]);
            }
            out[k - 1] = picks.isEmpty() ? "-" : String.join("|", picks);
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> suggestedProducts(vector<string>& products, string searchWord) {
        vector<string> words(products);
        sort(words.begin(), words.end());
        vector<string> out;
        auto lo = words.begin();
        for (size_t k = 1; k <= searchWord.size(); k++) {
            string prefix = searchWord.substr(0, k);
            lo = lower_bound(lo, words.end(), prefix);
            string joined;
            for (auto it = lo; it != words.end() && it - lo < 3; ++it) {
                if (it->compare(0, k, prefix) != 0) break;
                if (!joined.empty()) joined += "|";
                joined += *it;
            }
            out.push_back(joined.empty() ? "-" : joined);
        }
        return out;
    }
};
''',
        "c": '''
static int ssCmpStr(const void* a, const void* b) {
    return strcmp(*(char* const*) a, *(char* const*) b);
}

char** suggestedProducts(char** products, int productsSize, char* searchWord, int* returnSize) {
    char** words = malloc(sizeof(char*) * productsSize);
    memcpy(words, products, sizeof(char*) * productsSize);
    qsort(words, productsSize, sizeof(char*), ssCmpStr);
    int len = (int) strlen(searchWord);
    char** out = malloc(sizeof(char*) * len);
    char* prefix = malloc(len + 1);
    int lo = 0;
    for (int k = 1; k <= len; k++) {
        memcpy(prefix, searchWord, k);
        prefix[k] = 0;
        int a = lo, b = productsSize;
        while (a < b) {
            int mid = (a + b) / 2;
            if (strcmp(words[mid], prefix) < 0) a = mid + 1;
            else b = mid;
        }
        lo = a;
        int end = lo;  /* matches are words[lo .. end) */
        size_t cap = 2;
        while (end < productsSize && end < lo + 3 && strncmp(words[end], prefix, k) == 0) {
            cap += strlen(words[end]) + 1;
            end++;
        }
        char* s = malloc(cap);
        s[0] = 0;
        if (end == lo) strcpy(s, "-");
        for (int i = lo; i < end; i++) {
            if (i > lo) strcat(s, "|");
            strcat(s, words[i]);
        }
        out[k - 1] = s;
    }
    free(prefix);
    free(words);
    *returnSize = len;
    return out;
}
''',
        "go": '''
import (
    "sort"
    "strings"
)

func suggestedProducts(products []string, searchWord string) []string {
    words := append([]string(nil), products...)
    sort.Strings(words)
    out := make([]string, 0, len(searchWord))
    lo := 0
    for k := 1; k <= len(searchWord); k++ {
        prefix := searchWord[:k]
        lo += sort.SearchStrings(words[lo:], prefix)
        picks := []string{}
        for i := lo; i < len(words) && i < lo+3 && strings.HasPrefix(words[i], prefix); i++ {
            picks = append(picks, words[i])
        }
        if len(picks) == 0 {
            out = append(out, "-")
        } else {
            out = append(out, strings.Join(picks, "|"))
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public string[] suggestedProducts(string[] products, string searchWord) {
        string[] words = (string[]) products.Clone();
        Array.Sort(words, StringComparer.Ordinal);
        int n = words.Length;
        string[] output = new string[searchWord.Length];
        int lo = 0;
        for (int k = 1; k <= searchWord.Length; k++) {
            string prefix = searchWord.Substring(0, k);
            int a = lo, b = n;
            while (a < b) {
                int mid = (a + b) / 2;
                if (string.CompareOrdinal(words[mid], prefix) < 0) a = mid + 1;
                else b = mid;
            }
            lo = a;
            var picks = new List<string>();
            for (int i = lo; i < Math.Min(lo + 3, n); i++) {
                if (words[i].StartsWith(prefix, StringComparison.Ordinal)) picks.Add(words[i]);
            }
            output[k - 1] = picks.Count == 0 ? "-" : string.Join("|", picks);
        }
        return output;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Right Interval
# ---------------------------------------------------------------------------------------------

def _make_intervals(rng, n, span, maxlen):
    starts = rng.sample(range(-span, span + 1), n)
    return [[s, s + rng.randint(0, maxlen)] for s in starts]


def _rand_right(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 40)])
    span = rng.choice([n + 5, 50, 1000, 10**6])
    return (_make_intervals(rng, n, span, rng.choice([0, 5, 100, 10**5])),)


P(
    "Find Right Interval",
    difficulty="medium",
    tags=["Array", "Binary Search", "Sorting"],
    companies=["Amazon", "Google"],
    description="""You are given an array of closed intervals, where intervals[i] = [start_i, end_i] and start_i <= end_i. No two intervals share the same start.

For each interval i, look for the interval j whose start is the smallest value that is still greater than or equal to end_i (j may be i itself). Return an array where position i holds that index j, or -1 when no interval starts at or after end_i.

Constraints:
- 1 <= intervals.length <= 2000
- -10^6 <= start_i <= end_i <= 1.1 * 10^6
- All start_i are distinct.""",
    fn="findRightInterval",
    params=[("intervals", "int[][]")],
    returns="int[]",
    examples=[([[4, 6], [1, 3], [7, 8]],), ([[2, 2]],), ([[5, 9], [0, 4], [3, 5]],)],
    example_notes=["Interval 0 ends at 6, the first start at or after 6 is 7 (index 2). Interval 1 ends at 3 and the next start is 4 (index 0).",
                   "The interval is its own right interval because its start equals its end.", ""],
    cases=[
        ([[0, 1]],),
        ([[1, 4], [2, 3], [3, 4]],),
        ([[-5, -5], [-4, 0], [10, 20]],),
        ([[1, 10], [2, 9], [3, 8], [4, 7]],),
        (_make_intervals(_R, 2000, 10**6, 10**5),),
    ],
    gen=_rand_right,
    hints=[
        "For each interval you need the smallest start that is >= its end: a lower-bound query.",
        "Sort the (start, original index) pairs by start so you can binary search them.",
    ],
    approach={
        "title": "Sorted Starts + Lower Bound",
        "pattern": "Sort once, then answer many 'first value >= x' queries with binary search.",
        "intuition": "The right interval of i is determined only by the multiset of starts, so put all starts in sorted order together with their original indices and look each end up.",
        "algorithm": "Build pairs (start_j, j) and sort by start. For every interval i, binary search the first pair with start >= end_i; record its index, or -1 if the search falls off the end.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="An interval that is a single point is its own right interval; the interval with the largest end usually has none (-1).",
    pitfalls="Requiring start > end instead of >=; returning the position in the sorted array instead of the original index.",
    solutions={
        "python": '''
def findRightInterval(intervals: List[List[int]]) -> List[int]:
    order = sorted(range(len(intervals)), key=lambda j: intervals[j][0])
    starts = [intervals[j][0] for j in order]
    out = []
    for _, end in intervals:
        pos = bisect_left(starts, end)
        out.append(order[pos] if pos < len(starts) else -1)
    return out
''',
        "javascript": '''
function findRightInterval(intervals) {
    const n = intervals.length;
    const order = [...Array(n).keys()].sort((a, b) => intervals[a][0] - intervals[b][0]);
    return intervals.map(([, end]) => {
        let lo = 0, hi = n;
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (intervals[order[mid]][0] < end) lo = mid + 1;
            else hi = mid;
        }
        return lo < n ? order[lo] : -1;
    });
}
''',
        "java": '''
class Solution {
    public int[] findRightInterval(int[][] intervals) {
        int n = intervals.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(intervals[a][0], intervals[b][0]));
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            int end = intervals[i][1];
            int lo = 0, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (intervals[order[mid]][0] < end) lo = mid + 1;
                else hi = mid;
            }
            out[i] = lo < n ? order[lo] : -1;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findRightInterval(vector<vector<int>>& intervals) {
        int n = intervals.size();
        vector<pair<int, int>> starts;  // (start, original index)
        for (int i = 0; i < n; i++) starts.push_back({intervals[i][0], i});
        sort(starts.begin(), starts.end());
        vector<int> out(n);
        for (int i = 0; i < n; i++) {
            auto it = lower_bound(starts.begin(), starts.end(), make_pair(intervals[i][1], INT_MIN));
            out[i] = it == starts.end() ? -1 : it->second;
        }
        return out;
    }
};
''',
        "c": '''
static int riCmpPair(const void* a, const void* b) {
    int x = ((const int*) a)[0], y = ((const int*) b)[0];
    return (x > y) - (x < y);
}

int* findRightInterval(int** intervals, int intervalsSize, int* intervalsColSize, int* returnSize) {
    int n = intervalsSize;
    int* pairs = malloc(sizeof(int) * 2 * n);  /* (start, original index) */
    for (int i = 0; i < n; i++) {
        pairs[2 * i] = intervals[i][0];
        pairs[2 * i + 1] = i;
    }
    qsort(pairs, n, 2 * sizeof(int), riCmpPair);
    int* out = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) {
        int end = intervals[i][1];
        int lo = 0, hi = n;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (pairs[2 * mid] < end) lo = mid + 1;
            else hi = mid;
        }
        out[i] = lo < n ? pairs[2 * lo + 1] : -1;
    }
    free(pairs);
    *returnSize = n;
    return out;
}
''',
        "go": '''
import "sort"

func findRightInterval(intervals [][]int) []int {
    n := len(intervals)
    order := make([]int, n)
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool { return intervals[order[a]][0] < intervals[order[b]][0] })
    out := make([]int, n)
    for i, iv := range intervals {
        end := iv[1]
        pos := sort.Search(n, func(k int) bool { return intervals[order[k]][0] >= end })
        if pos < n {
            out[i] = order[pos]
        } else {
            out[i] = -1
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] findRightInterval(int[][] intervals) {
        int n = intervals.Length;
        int[] starts = new int[n];
        int[] order = new int[n];
        for (int i = 0; i < n; i++) { starts[i] = intervals[i][0]; order[i] = i; }
        Array.Sort(starts, order);  // sorts the indices along with the starts
        int[] output = new int[n];
        for (int i = 0; i < n; i++) {
            int end = intervals[i][1];
            int lo = 0, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (starts[mid] < end) lo = mid + 1;
                else hi = mid;
            }
            output[i] = lo < n ? order[lo] : -1;
        }
        return output;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Speed to Arrive on Time
# ---------------------------------------------------------------------------------------------

def _rand_speed(rng):
    n = rng.choice([1, rng.randint(1, 6), rng.randint(1, 40)])
    hi = rng.choice([10, 1000, 10**5])
    dist = [rng.randint(1, hi) for _ in range(n)]
    base = 100 * (n - 1)
    limit = rng.choice([base + rng.randint(-100, 100), base + rng.randint(1, 50),
                        base + rng.randint(1, 5000), rng.randint(1, 10**9)])
    return (dist, max(1, limit))


P(
    "Minimum Speed to Arrive on Time",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Google", "Amazon"],
    description="""You must reach the office using n trains taken one after another; train i covers dist[i] kilometres. Every train runs at the same speed, a positive integer number of kilometres per hour that you choose.

Trains only depart at whole hours. If a ride ends part-way through an hour, you wait until the next whole hour before the next train leaves (for example, a ride of 1.4 hours means the next train leaves 2 hours after the previous one did). The last ride has no waiting after it.

The time limit is given as an integer limitHundredths: the limit in hours multiplied by 100 (so 237 means 2.37 hours). Return the minimum speed that gets you to the office within the limit (arriving exactly at the limit is fine), or -1 if no speed works. Whenever an answer exists it is at most 10^7.

Constraints:
- 1 <= n <= 2000
- 1 <= dist[i] <= 10^5
- 1 <= limitHundredths <= 10^9""",
    fn="minSpeedOnTime",
    params=[("dist", "int[]"), ("limitHundredths", "int")],
    returns="int",
    examples=[([2, 5, 4], 300), ([2, 5, 4], 250), ([6, 3, 1], 210)],
    example_notes=["At speed 3 the rides take 1 hour (rounded up from 0.67), 2 hours (from 1.67) and 1.33 hours: 4.33 > 3. At speed 5 they take 1 + 1 + 0.8 = 2.8 <= 3, and speed 4 gives 1 + 2 + 1 = 4.",
                   "", "Two full hours are spent on the first two rides, so the last ride must take at most 0.1 hours: speed 10."],
    cases=[
        ([1], 1),
        ([1], 100),
        ([100000], 1),
        ([5, 5], 100),
        ([5, 5], 101),
        ([1, 1, 100000], 201),
        ([100000] * 3, 10**9),
        ([_R.randint(1, 10**5) for _ in range(2000)], 210000),
        ([_R.randint(1, 10**5) for _ in range(2000)], 199901),
    ],
    gen=_rand_speed,
    hints=[
        "If some speed works, every faster speed works too, so the feasible speeds form a range [answer, infinity).",
        "Binary search the speed between 1 and 10^7, computing the travel time for a candidate speed in O(n).",
        "Avoid floating point: with speed s, the first n - 1 rides take ceil(d / s) whole hours, and the last takes d / s hours; compare everything multiplied by 100.",
    ],
    approach={
        "title": "Binary Search on the Speed",
        "pattern": "Binary search on the answer with a monotone feasibility check.",
        "intuition": "Going faster never makes any ride longer, so feasibility is monotone in the speed. Check a speed by adding up the rounded-up hours of all rides but the last, then seeing whether the time left covers the last ride.",
        "algorithm": "ok(s): T = sum of ceil(dist[i] / s) for i < n - 1; spare = limitHundredths - 100 * T; ok iff spare > 0 and spare >= ceil(100 * dist[n-1] / s). If ok(10^7) is false return -1; otherwise binary search the smallest s in [1, 10^7] with ok(s).",
        "complexity": "Time O(n log 10^7), space O(1).",
        "time": "O(n log C)",
        "space": "O(1)",
    },
    edge_cases="A single train (no waiting at all); a limit of at most 100 * (n - 1) hundredths, which is impossible because every ride before the last takes at least one hour.",
    pitfalls="Rounding up the last ride too; comparing floating-point times; letting 100 * T overflow 32-bit integers.",
    solutions={
        "python": '''
def minSpeedOnTime(dist: List[int], limitHundredths: int) -> int:
    last = dist[-1]

    def ok(s: int) -> bool:
        whole = sum((d + s - 1) // s for d in dist[:-1])
        spare = limitHundredths - 100 * whole  # hundredths left for the last ride
        return spare > 0 and spare >= (100 * last + s - 1) // s

    lo, hi = 1, 10**7
    if not ok(hi):
        return -1
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function minSpeedOnTime(dist, limitHundredths) {
    const n = dist.length, last = dist[n - 1];
    const ok = (s) => {
        let whole = 0;
        for (let i = 0; i < n - 1; i++) whole += Math.floor((dist[i] + s - 1) / s);
        const spare = limitHundredths - 100 * whole;  // hundredths left for the last ride
        return spare > 0 && spare >= Math.floor((100 * last + s - 1) / s);
    };
    let lo = 1, hi = 10000000;
    if (!ok(hi)) return -1;
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (ok(mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    private boolean ok(int[] dist, long limit, long s) {
        int n = dist.length;
        long whole = 0;
        for (int i = 0; i < n - 1; i++) whole += (dist[i] + s - 1) / s;
        long spare = limit - 100 * whole;  // hundredths left for the last ride
        return spare > 0 && spare >= (100L * dist[n - 1] + s - 1) / s;
    }

    public int minSpeedOnTime(int[] dist, int limitHundredths) {
        int lo = 1, hi = 10000000;
        if (!ok(dist, limitHundredths, hi)) return -1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (ok(dist, limitHundredths, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
    bool ok(const vector<int>& dist, long long limit, long long s) {
        int n = dist.size();
        long long whole = 0;
        for (int i = 0; i < n - 1; i++) whole += (dist[i] + s - 1) / s;
        long long spare = limit - 100 * whole;  // hundredths left for the last ride
        return spare > 0 && spare >= (100LL * dist[n - 1] + s - 1) / s;
    }
public:
    int minSpeedOnTime(vector<int>& dist, int limitHundredths) {
        int lo = 1, hi = 10000000;
        if (!ok(dist, limitHundredths, hi)) return -1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (ok(dist, limitHundredths, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
static bool speedOk(const int* dist, int n, long long limit, long long s) {
    long long whole = 0;
    for (int i = 0; i < n - 1; i++) whole += (dist[i] + s - 1) / s;
    long long spare = limit - 100 * whole;  /* hundredths left for the last ride */
    return spare > 0 && spare >= (100LL * dist[n - 1] + s - 1) / s;
}

int minSpeedOnTime(int* dist, int distSize, int limitHundredths) {
    int lo = 1, hi = 10000000;
    if (!speedOk(dist, distSize, limitHundredths, hi)) return -1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (speedOk(dist, distSize, limitHundredths, mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "go": '''
func minSpeedOnTime(dist []int, limitHundredths int) int {
    n := len(dist)
    ok := func(s int) bool {
        whole := 0
        for i := 0; i < n-1; i++ {
            whole += (dist[i] + s - 1) / s
        }
        spare := limitHundredths - 100*whole // hundredths left for the last ride
        return spare > 0 && spare >= (100*dist[n-1]+s-1)/s
    }
    lo, hi := 1, 10000000
    if !ok(hi) {
        return -1
    }
    for lo < hi {
        mid := (lo + hi) / 2
        if ok(mid) {
            hi = mid
        } else {
            lo = mid + 1
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    private static bool Ok(int[] dist, long limit, long s) {
        int n = dist.Length;
        long whole = 0;
        for (int i = 0; i < n - 1; i++) whole += (dist[i] + s - 1) / s;
        long spare = limit - 100 * whole;  // hundredths left for the last ride
        return spare > 0 && spare >= (100L * dist[n - 1] + s - 1) / s;
    }

    public int minSpeedOnTime(int[] dist, int limitHundredths) {
        int lo = 1, hi = 10000000;
        if (!Ok(dist, limitHundredths, hi)) return -1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (Ok(dist, limitHundredths, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Minimum in Rotated Sorted Array II
# ---------------------------------------------------------------------------------------------

def _rotated(rng, n, lo, hi):
    vals = sorted(rng.randint(lo, hi) for _ in range(n))
    k = rng.randint(0, n - 1)
    return vals[k:] + vals[:k]


def _rand_rotmin(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 50)])
    r = rng.choice([2, 5, 50, 5000])
    return (_rotated(rng, n, -r, r),)


P(
    "Find Minimum in Rotated Sorted Array II",
    difficulty="hard",
    tags=["Array", "Binary Search"],
    companies=["Amazon", "Microsoft", "Google"],
    description="""An array sorted in non-decreasing order, which may contain repeated values, was rotated: some number of its leading elements (possibly none) were moved, in order, to the back. For example [1, 3, 3, 6, 8] might become [6, 8, 1, 3, 3].

Given the rotated array nums, return its smallest value, doing as little work as possible.

Constraints:
- 1 <= nums.length <= 5000
- -5000 <= nums[i] <= 5000
- nums is a rotation of a non-decreasing array.

Follow-up: how do the repeated values affect the running time compared with an array of distinct values?""",
    fn="findMin",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([6, 8, 1, 3, 3],), ([4, 4, 4, 0, 4],), ([2, 5, 7],)],
    example_notes=["", "The equal values at both ends hide which side the drop is on.", "An unrotated array: the first value is the smallest."],
    cases=[([7],), ([3, 3, 3, 3],), ([1, 1, 1, 0, 1, 1, 1, 1, 1],), ([1, 1, 1, 1, 1, 0, 1],),
           ([5000, -5000],), ([2, 2, 3, 1, 2],), (_rotated(_R, 5000, -5000, 5000),),
           ([0] * 2500 + [-1] + [0] * 2499,)],
    gen=_rand_rotmin,
    hints=[
        "Compare the middle element with the last element of the current range: if it is larger, the minimum lies to its right.",
        "If the middle is smaller than the last element, the minimum is at mid or to its left.",
        "When they are equal you cannot tell which side, but the last element can be dropped safely because an equal copy remains at mid.",
    ],
    approach={
        "title": "Binary Search with Shrinking on Ties",
        "pattern": "Modified binary search on a rotated sorted array.",
        "intuition": "The right end of the range tells you which half is sorted. Ties are the only ambiguity, and discarding the right end on a tie never loses the minimum value because nums[mid] has the same value.",
        "algorithm": "lo = 0, hi = n - 1. While lo < hi: mid = (lo + hi) / 2. If nums[mid] > nums[hi], lo = mid + 1; else if nums[mid] < nums[hi], hi = mid; else hi -= 1. Return nums[lo].",
        "complexity": "Time O(log n) on average, O(n) in the worst case (many equal values); space O(1).",
        "time": "O(log n) average, O(n) worst",
        "space": "O(1)",
    },
    edge_cases="All values equal; a single element; no rotation; a lone smaller value hidden among equal values.",
    pitfalls="Comparing with nums[lo] instead of nums[hi]; moving lo past mid when nums[mid] == nums[hi].",
    solutions={
        "python": '''
def findMin(nums: List[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        elif nums[mid] < nums[hi]:
            hi = mid
        else:
            hi -= 1  # nums[mid] keeps an equal copy
    return nums[lo]
''',
        "javascript": '''
function findMin(nums) {
    let lo = 0, hi = nums.length - 1;
    while (lo < hi) {
        const mid = (lo + hi) >> 1;
        if (nums[mid] > nums[hi]) lo = mid + 1;
        else if (nums[mid] < nums[hi]) hi = mid;
        else hi--;  // nums[mid] keeps an equal copy
    }
    return nums[lo];
}
''',
        "java": '''
class Solution {
    public int findMin(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else if (nums[mid] < nums[hi]) hi = mid;
            else hi--;  // nums[mid] keeps an equal copy
        }
        return nums[lo];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findMin(vector<int>& nums) {
        int lo = 0, hi = nums.size() - 1;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else if (nums[mid] < nums[hi]) hi = mid;
            else hi--;  // nums[mid] keeps an equal copy
        }
        return nums[lo];
    }
};
''',
        "c": '''
int findMin(int* nums, int numsSize) {
    int lo = 0, hi = numsSize - 1;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (nums[mid] > nums[hi]) lo = mid + 1;
        else if (nums[mid] < nums[hi]) hi = mid;
        else hi--;  /* nums[mid] keeps an equal copy */
    }
    return nums[lo];
}
''',
        "go": '''
func findMin(nums []int) int {
    lo, hi := 0, len(nums)-1
    for lo < hi {
        mid := (lo + hi) / 2
        if nums[mid] > nums[hi] {
            lo = mid + 1
        } else if nums[mid] < nums[hi] {
            hi = mid
        } else {
            hi-- // nums[mid] keeps an equal copy
        }
    }
    return nums[lo]
}
''',
        "csharp": '''
public class Solution {
    public int findMin(int[] nums) {
        int lo = 0, hi = nums.Length - 1;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else if (nums[mid] < nums[hi]) hi = mid;
            else hi--;  // nums[mid] keeps an equal copy
        }
        return nums[lo];
    }
}
''',
    },
)

# ---------------------------------------------------------------------------------------------
# Maximum Value at a Given Index in a Bounded Array
# ---------------------------------------------------------------------------------------------

def _rand_bounded(rng):
    n = rng.randint(1, rng.choice([5, 1000, 10**6, 10**9]))
    max_sum = rng.randint(n, min(10**9, rng.choice([n + 10, 2 * n, n + 10**5, 10**9])))
    max_sum = max(max_sum, n)
    index = rng.choice([0, n - 1, rng.randint(0, n - 1)])
    return (n, index, max_sum)


P(
    "Maximum Value at a Given Index in a Bounded Array",
    difficulty="medium",
    tags=["Binary Search", "Greedy", "Math"],
    companies=["Microsoft", "Amazon"],
    description="""You want to build an array nums of n positive integers such that any two neighbouring values differ by at most 1 and the sum of all values is at most maxSum.

Among all such arrays, return the largest possible value of nums[index] (indices start at 0).

Constraints:
- 1 <= n <= maxSum <= 10^9
- 0 <= index < n""",
    fn="maxValue",
    params=[("n", "int"), ("index", "int"), ("maxSum", "int")],
    returns="int",
    examples=[(5, 1, 9), (3, 0, 10), (4, 3, 4)],
    example_notes=["[2, 3, 2, 1, 1] has sum 9; a 4 at index 1 would need at least 3 + 4 + 3 + 2 + 1 = 13.",
                   "[4, 3, 2] (sum 9) fits, while a 5 at index 0 needs at least 5 + 4 + 3 = 12.",
                   "With maxSum equal to n every value must be 1."],
    cases=[(1, 0, 1), (1, 0, 10**9), (10**9, 0, 10**9), (10**9, 5 * 10**8, 10**9), (2, 1, 3),
           (6, 2, 931), (8, 7, 100), (100000, 4321, 999999999)],
    gen=_rand_bounded,
    hints=[
        "If a peak value v at index is achievable, every smaller peak is too, so binary search v.",
        "For a fixed peak v, the cheapest array decreases by 1 per step away from index and never goes below 1.",
        "The minimal sum of one side with c cells next to a peak v is an arithmetic series v-1, v-2, ... possibly followed by a run of 1s; compute it in O(1) with 64-bit arithmetic.",
    ],
    approach={
        "title": "Binary Search on the Peak Value",
        "pattern": "Binary search on the answer with an O(1) closed-form check.",
        "intuition": "Fixing nums[index] = v, the smallest total uses v at index and drops by one per step on each side until it reaches 1. That total grows with v, so the largest feasible v can be found by binary search.",
        "algorithm": "side(v, c) = sum of c values next to the peak: if v - 1 >= c it is (v - 1 + v - c) * c / 2, else (v - 1) * v / 2 + (c - v + 1). Binary search v in [1, maxSum - n + 1] for the largest v with v + side(v, index) + side(v, n - index - 1) <= maxSum.",
        "complexity": "Time O(log maxSum), space O(1).",
        "time": "O(log maxSum)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (the answer is maxSum); maxSum = n (all ones); index at either end of the array.",
    pitfalls="Overflowing 32-bit integers in the series sums; forgetting that values may not drop below 1.",
    solutions={
        "python": '''
def maxValue(n: int, index: int, maxSum: int) -> int:
    def side(v: int, c: int) -> int:
        # cheapest c cells next to a peak v: v-1, v-2, ..., never below 1
        if v - 1 >= c:
            return (v - 1 + v - c) * c // 2
        return (v - 1) * v // 2 + (c - (v - 1))

    left, right = index, n - index - 1
    lo, hi = 1, maxSum - n + 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid + side(mid, left) + side(mid, right) <= maxSum:
            lo = mid
        else:
            hi = mid - 1
    return lo
''',
        "javascript": '''
function maxValue(n, index, maxSum) {
    // cheapest c cells next to a peak v: v-1, v-2, ..., never below 1
    const side = (v, c) => v - 1 >= c ? (v - 1 + v - c) * c / 2 : (v - 1) * v / 2 + (c - (v - 1));
    const left = index, right = n - index - 1;
    let lo = 1, hi = maxSum - n + 1;
    while (lo < hi) {
        const mid = Math.floor((lo + hi + 1) / 2);
        if (mid + side(mid, left) + side(mid, right) <= maxSum) lo = mid;
        else hi = mid - 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    // cheapest c cells next to a peak v: v-1, v-2, ..., never below 1
    private long side(long v, long c) {
        if (v - 1 >= c) return (v - 1 + v - c) * c / 2;
        return (v - 1) * v / 2 + (c - (v - 1));
    }

    public int maxValue(int n, int index, int maxSum) {
        long left = index, right = n - index - 1;
        int lo = 1, hi = maxSum - n + 1;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (mid + side(mid, left) + side(mid, right) <= maxSum) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
    // cheapest c cells next to a peak v: v-1, v-2, ..., never below 1
    long long side(long long v, long long c) {
        if (v - 1 >= c) return (v - 1 + v - c) * c / 2;
        return (v - 1) * v / 2 + (c - (v - 1));
    }
public:
    int maxValue(int n, int index, int maxSum) {
        long long left = index, right = n - index - 1;
        int lo = 1, hi = maxSum - n + 1;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (mid + side(mid, left) + side(mid, right) <= maxSum) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
};
''',
        "c": '''
/* cheapest c cells next to a peak v: v-1, v-2, ..., never below 1 */
static long long peakSide(long long v, long long c) {
    if (v - 1 >= c) return (v - 1 + v - c) * c / 2;
    return (v - 1) * v / 2 + (c - (v - 1));
}

int maxValue(int n, int index, int maxSum) {
    long long left = index, right = (long long) n - index - 1;
    int lo = 1, hi = maxSum - n + 1;
    while (lo < hi) {
        int mid = lo + (hi - lo + 1) / 2;
        if (mid + peakSide(mid, left) + peakSide(mid, right) <= maxSum) lo = mid;
        else hi = mid - 1;
    }
    return lo;
}
''',
        "go": '''
func maxValue(n int, index int, maxSum int) int {
    // cheapest c cells next to a peak v: v-1, v-2, ..., never below 1
    side := func(v, c int) int {
        if v-1 >= c {
            return (v - 1 + v - c) * c / 2
        }
        return (v-1)*v/2 + (c - (v - 1))
    }
    left, right := index, n-index-1
    lo, hi := 1, maxSum-n+1
    for lo < hi {
        mid := (lo + hi + 1) / 2
        if mid+side(mid, left)+side(mid, right) <= maxSum {
            lo = mid
        } else {
            hi = mid - 1
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    // cheapest c cells next to a peak v: v-1, v-2, ..., never below 1
    private static long Side(long v, long c) {
        if (v - 1 >= c) return (v - 1 + v - c) * c / 2;
        return (v - 1) * v / 2 + (c - (v - 1));
    }

    public int maxValue(int n, int index, int maxSum) {
        long left = index, right = n - index - 1;
        int lo = 1, hi = maxSum - n + 1;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (mid + Side(mid, left) + Side(mid, right) <= maxSum) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Heaters
# ---------------------------------------------------------------------------------------------

def _rand_heaters(rng):
    hi = rng.choice([10, 200, 10**5, 10**9])
    n = rng.choice([rng.randint(1, 6), rng.randint(1, 40)])
    m = rng.choice([1, rng.randint(1, 6), rng.randint(1, 40)])
    return ([rng.randint(1, hi) for _ in range(n)], [rng.randint(1, hi) for _ in range(m)])


P(
    "Heaters",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Binary Search", "Sorting"],
    companies=["Google", "Amazon"],
    description="""Houses and heaters stand on a straight street. The arrays houses and heaters give their positions (not necessarily sorted; positions may repeat). Every heater warms all positions within distance r of it, and all heaters share the same radius r.

Return the smallest integer radius r such that every house is warmed by at least one heater.

Constraints:
- 1 <= houses.length, heaters.length <= 3000
- 1 <= houses[i], heaters[j] <= 10^9""",
    fn="findRadius",
    params=[("houses", "int[]"), ("heaters", "int[]")],
    returns="int",
    examples=[([2, 9, 5], [4],), ([1, 6, 10, 15], [3, 12]), ([7, 3], [3, 7])],
    example_notes=["The single heater at 4 must reach the house at 9, which is 5 away.",
                   "House 6 is 3 from the heater at 3 and house 15 is 3 from the heater at 12.",
                   "Every house has a heater on it, so radius 0 is enough."],
    cases=[([1], [1]), ([1], [10**9]), ([10**9, 1], [500000000]), ([5, 5, 5], [1, 9]),
           ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
           ([_R.randint(1, 10**9) for _ in range(3000)], [_R.randint(1, 10**9) for _ in range(300)])],
    gen=_rand_heaters,
    hints=[
        "Each house only cares about the nearest heater; the answer is the largest of those nearest distances.",
        "Sort the heaters. For a house, binary search the first heater at or after it; the nearest heater is that one or the one just before.",
    ],
    approach={
        "title": "Sort Heaters + Binary Search",
        "pattern": "Nearest neighbour in a sorted array via lower bound.",
        "intuition": "A radius works when it covers each house's distance to its closest heater, so the minimum radius is the maximum over houses of that closest distance.",
        "algorithm": "Sort heaters. For each house h, find i = first index with heaters[i] >= h. The closest distance is min(heaters[i] - h if i < m, h - heaters[i-1] if i > 0). Return the maximum of these.",
        "complexity": "Time O((n + m) log m), space O(m) for the sorted copy.",
        "time": "O((n + m) log m)",
        "space": "O(m)",
    },
    edge_cases="A single heater; houses on top of heaters (radius 0); houses before the first or after the last heater.",
    pitfalls="Only checking the heater on one side of a house; sorting houses is unnecessary but harmless.",
    solutions={
        "python": '''
def findRadius(houses: List[int], heaters: List[int]) -> int:
    hs = sorted(heaters)
    best = 0
    for h in houses:
        i = bisect_left(hs, h)
        near = hs[i] - h if i < len(hs) else float("inf")
        if i > 0:
            near = min(near, h - hs[i - 1])
        best = max(best, near)
    return best
''',
        "javascript": '''
function findRadius(houses, heaters) {
    const hs = [...heaters].sort((a, b) => a - b);
    const m = hs.length;
    let best = 0;
    for (const h of houses) {
        let lo = 0, hi = m;
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (hs[mid] < h) lo = mid + 1;
            else hi = mid;
        }
        let near = lo < m ? hs[lo] - h : Infinity;
        if (lo > 0) near = Math.min(near, h - hs[lo - 1]);
        best = Math.max(best, near);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int findRadius(int[] houses, int[] heaters) {
        int[] hs = heaters.clone();
        Arrays.sort(hs);
        int m = hs.length;
        int best = 0;
        for (int h : houses) {
            int lo = 0, hi = m;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (hs[mid] < h) lo = mid + 1;
                else hi = mid;
            }
            int near = Integer.MAX_VALUE;
            if (lo < m) near = hs[lo] - h;
            if (lo > 0) near = Math.min(near, h - hs[lo - 1]);
            best = Math.max(best, near);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findRadius(vector<int>& houses, vector<int>& heaters) {
        vector<int> hs(heaters);
        sort(hs.begin(), hs.end());
        int best = 0;
        for (int h : houses) {
            auto it = lower_bound(hs.begin(), hs.end(), h);
            int near = INT_MAX;
            if (it != hs.end()) near = *it - h;
            if (it != hs.begin()) near = min(near, h - *prev(it));
            best = max(best, near);
        }
        return best;
    }
};
''',
        "c": '''
static int htCmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int findRadius(int* houses, int housesSize, int* heaters, int heatersSize) {
    int* hs = malloc(sizeof(int) * heatersSize);
    memcpy(hs, heaters, sizeof(int) * heatersSize);
    qsort(hs, heatersSize, sizeof(int), htCmpInt);
    int best = 0;
    for (int k = 0; k < housesSize; k++) {
        int h = houses[k];
        int lo = 0, hi = heatersSize;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (hs[mid] < h) lo = mid + 1;
            else hi = mid;
        }
        int near = INT_MAX;
        if (lo < heatersSize) near = hs[lo] - h;
        if (lo > 0 && h - hs[lo - 1] < near) near = h - hs[lo - 1];
        if (near > best) best = near;
    }
    free(hs);
    return best;
}
''',
        "go": '''
import "sort"

func findRadius(houses []int, heaters []int) int {
    hs := append([]int(nil), heaters...)
    sort.Ints(hs)
    best := 0
    for _, h := range houses {
        i := sort.SearchInts(hs, h)
        near := 1 << 62
        if i < len(hs) {
            near = hs[i] - h
        }
        if i > 0 && h-hs[i-1] < near {
            near = h - hs[i-1]
        }
        if near > best {
            best = near
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int findRadius(int[] houses, int[] heaters) {
        int[] hs = (int[]) heaters.Clone();
        Array.Sort(hs);
        int m = hs.Length;
        int best = 0;
        foreach (int h in houses) {
            int lo = 0, hi = m;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (hs[mid] < h) lo = mid + 1;
                else hi = mid;
            }
            int near = int.MaxValue;
            if (lo < m) near = hs[lo] - h;
            if (lo > 0) near = Math.Min(near, h - hs[lo - 1]);
            best = Math.Max(best, near);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Russian Doll Envelopes
# ---------------------------------------------------------------------------------------------

def _rand_envelopes(rng):
    n = rng.choice([rng.randint(1, 6), rng.randint(1, 40), rng.randint(1, 40)])
    hi = rng.choice([3, 10, 50, 10**5])
    return ([[rng.randint(1, hi), rng.randint(1, hi)] for _ in range(n)],)


P(
    "Russian Doll Envelopes",
    difficulty="hard",
    tags=["Array", "Binary Search", "Dynamic Programming", "Sorting"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""You have a pile of envelopes; envelopes[i] = [w_i, h_i] gives the width and height of envelope i. An envelope fits inside another only when it is strictly narrower and strictly shorter. Envelopes cannot be rotated.

Return the largest number of envelopes you can nest one inside the next, like a set of Russian dolls.

Constraints:
- 1 <= envelopes.length <= 3000
- 1 <= w_i, h_i <= 10^5""",
    fn="maxEnvelopes",
    params=[("envelopes", "int[][]")],
    returns="int",
    examples=[([[3, 5], [6, 7], [4, 6], [6, 9], [2, 8]],), ([[2, 2], [2, 2], [2, 2]],), ([[1, 9], [9, 1]],)],
    example_notes=["[3, 5] fits in [4, 6], which fits in [6, 7] (or [6, 9]): three envelopes.",
                   "Equal envelopes cannot be nested.", ""],
    cases=[([[1, 1]],), ([[1, 2], [2, 3], [3, 4], [4, 5]],), ([[4, 5], [4, 6], [6, 7], [2, 3], [1, 1]],),
           ([[5, 1], [5, 2], [5, 3], [5, 4]],), ([[1, 5], [2, 4], [3, 3], [4, 2], [5, 1]],),
           ([[_R.randint(1, 10**5), _R.randint(1, 10**5)] for _ in range(3000)],),
           ([[i % 97 + 1, i % 89 + 1] for i in range(2000)],)],
    gen=_rand_envelopes,
    hints=[
        "After sorting by width, the problem looks like a longest strictly increasing subsequence on the heights.",
        "Envelopes with the same width must not be chained. Sort equal widths by height in decreasing order so that no increasing subsequence can pick two of them.",
        "Compute the LIS in O(n log n) with a 'tails' array and binary search.",
    ],
    approach={
        "title": "Sort + Longest Increasing Subsequence",
        "pattern": "2-D nesting reduced to 1-D LIS with patience sorting (binary search on tails).",
        "intuition": "Once widths are in increasing order, a chain is exactly a strictly increasing run of heights, except that equal widths must not chain; listing equal widths with heights descending makes them unable to appear together in an increasing subsequence.",
        "algorithm": "Sort by (width ascending, height descending). Keep tails, where tails[k] is the smallest possible last height of an increasing subsequence of length k + 1. For each height h, find the first tail >= h by binary search and replace it, or append h if none. Return the length of tails.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="All envelopes identical (answer 1); all the same width; widths and heights in opposite orders.",
    pitfalls="Sorting equal widths by ascending height lets them chain; using a non-strict LIS (upper bound) counts equal heights.",
    solutions={
        "python": '''
def maxEnvelopes(envelopes: List[List[int]]) -> int:
    env = sorted(envelopes, key=lambda e: (e[0], -e[1]))
    tails = []
    for _, h in env:
        i = bisect_left(tails, h)
        if i == len(tails):
            tails.append(h)
        else:
            tails[i] = h
    return len(tails)
''',
        "javascript": '''
function maxEnvelopes(envelopes) {
    const env = [...envelopes].sort((a, b) => a[0] - b[0] || b[1] - a[1]);
    const tails = [];
    for (const [, h] of env) {
        let lo = 0, hi = tails.length;
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (tails[mid] < h) lo = mid + 1;
            else hi = mid;
        }
        tails[lo] = h;
    }
    return tails.length;
}
''',
        "java": '''
class Solution {
    public int maxEnvelopes(int[][] envelopes) {
        int[][] env = envelopes.clone();
        Arrays.sort(env, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int[] tails = new int[env.length];
        int len = 0;
        for (int[] e : env) {
            int h = e[1];
            int lo = 0, hi = len;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (tails[mid] < h) lo = mid + 1;
                else hi = mid;
            }
            tails[lo] = h;
            if (lo == len) len++;
        }
        return len;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxEnvelopes(vector<vector<int>>& envelopes) {
        vector<vector<int>> env(envelopes);
        sort(env.begin(), env.end(), [](const vector<int>& a, const vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] > b[1];
        });
        vector<int> tails;
        for (const auto& e : env) {
            auto it = lower_bound(tails.begin(), tails.end(), e[1]);
            if (it == tails.end()) tails.push_back(e[1]);
            else *it = e[1];
        }
        return tails.size();
    }
};
''',
        "c": '''
static int envCmp(const void* a, const void* b) {
    const int* x = (const int*) a;
    const int* y = (const int*) b;
    if (x[0] != y[0]) return (x[0] > y[0]) - (x[0] < y[0]);
    return (y[1] > x[1]) - (y[1] < x[1]);  /* equal widths: taller first */
}

int maxEnvelopes(int** envelopes, int envelopesSize, int* envelopesColSize) {
    int n = envelopesSize;
    int* env = malloc(sizeof(int) * 2 * n);
    for (int i = 0; i < n; i++) {
        env[2 * i] = envelopes[i][0];
        env[2 * i + 1] = envelopes[i][1];
    }
    qsort(env, n, 2 * sizeof(int), envCmp);
    int* tails = malloc(sizeof(int) * n);
    int len = 0;
    for (int i = 0; i < n; i++) {
        int h = env[2 * i + 1];
        int lo = 0, hi = len;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (tails[mid] < h) lo = mid + 1;
            else hi = mid;
        }
        tails[lo] = h;
        if (lo == len) len++;
    }
    free(env);
    free(tails);
    return len;
}
''',
        "go": '''
import "sort"

func maxEnvelopes(envelopes [][]int) int {
    env := append([][]int(nil), envelopes...)
    sort.Slice(env, func(a, b int) bool {
        if env[a][0] != env[b][0] {
            return env[a][0] < env[b][0]
        }
        return env[a][1] > env[b][1]
    })
    tails := []int{}
    for _, e := range env {
        i := sort.SearchInts(tails, e[1])
        if i == len(tails) {
            tails = append(tails, e[1])
        } else {
            tails[i] = e[1]
        }
    }
    return len(tails)
}
''',
        "csharp": '''
public class Solution {
    public int maxEnvelopes(int[][] envelopes) {
        int[][] env = (int[][]) envelopes.Clone();
        Array.Sort(env, (a, b) => a[0] != b[0] ? a[0].CompareTo(b[0]) : b[1].CompareTo(a[1]));
        int[] tails = new int[env.Length];
        int len = 0;
        foreach (int[] e in env) {
            int h = e[1];
            int lo = 0, hi = len;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (tails[mid] < h) lo = mid + 1;
                else hi = mid;
            }
            tails[lo] = h;
            if (lo == len) len++;
        }
        return len;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count of Range Sum
# ---------------------------------------------------------------------------------------------

def _rand_rangesum(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 60)])
    r = rng.choice([3, 20, 1000, 2**31 - 1])
    nums = [rng.randint(-r - (1 if r == 2**31 - 1 else 0), r) for _ in range(n)]
    span = rng.choice([0, 5, 100, 10**5])
    lower = rng.randint(-span, span)
    upper = min(10**5, lower + rng.randint(0, max(1, span)))
    return (nums, lower, upper)


P(
    "Count of Range Sum",
    difficulty="hard",
    tags=["Array", "Binary Search", "Divide and Conquer", "Merge Sort", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""Given an integer array nums and two integers lower <= upper, count the non-empty contiguous subarrays nums[i..j] (i <= j) whose sum lies in the closed range [lower, upper].

Constraints:
- 1 <= nums.length <= 3000
- -2^31 <= nums[i] <= 2^31 - 1
- -10^5 <= lower <= upper <= 10^5

Follow-up: an O(n^2) scan is straightforward. Can you reach O(n log n)?""",
    fn="countRangeSum",
    params=[("nums", "int[]"), ("lower", "int"), ("upper", "int")],
    returns="int",
    examples=[([3, -4, 2], -1, 2), ([5], 5, 5), ([1, -1, 1, -1], 0, 0)],
    example_notes=["[3, -4] sums to -1, [3, -4, 2] to 1 and [2] to 2; the other subarrays fall outside [-1, 2].",
                   "", "Every even-length subarray sums to 0."],
    cases=[([0], 0, 0), ([0], 1, 2), ([-2147483648, -2147483648], -100000, 100000),
           ([2147483647, -2147483648, 2147483647], -1, 1), ([2, 2, 2, 2], 4, 6),
           ([_R.randint(-50, 50) for _ in range(3000)], -20, 20),
           ([_R.randint(-2**31, 2**31 - 1) for _ in range(2500)], -100000, 100000)],
    gen=_rand_rangesum,
    hints=[
        "With prefix sums P (P[0] = 0), the subarray i..j has sum P[j + 1] - P[i]. You need pairs a < b with lower <= P[b] - P[a] <= upper.",
        "Count such pairs while merge-sorting P: when both halves are sorted, for each left value the valid right values form a window that only moves forward.",
        "Prefix sums can exceed 32 bits; keep them in 64-bit integers.",
    ],
    approach={
        "title": "Merge Sort on Prefix Sums",
        "pattern": "Divide and conquer counting of pairs (like counting inversions).",
        "intuition": "Every valid pair (a, b) with a < b is split by exactly one merge step: a in the left half, b in the right half. With both halves sorted, the right-half values within [P[a] + lower, P[a] + upper] form a contiguous window that slides right as P[a] grows.",
        "algorithm": "Build prefix sums P of length n + 1. sort_count(lo, hi): split in two, count recursively, then for each a in the sorted left half advance pointers x (first P[x] - P[a] >= lower) and y (first P[y] - P[a] > upper) in the right half and add y - x. Merge the halves. Return the total.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Extreme values whose sums overflow 32 bits; lower = upper; arrays of zeros.",
    pitfalls="Using 32-bit prefix sums; counting the empty subarray; resetting the window pointers for every left element (quadratic).",
    solutions={
        "python": '''
def countRangeSum(nums: List[int], lower: int, upper: int) -> int:
    pre = [0]
    for x in nums:
        pre.append(pre[-1] + x)

    def solve(lo: int, hi: int) -> int:  # counts pairs inside pre[lo:hi] and sorts it
        if hi - lo <= 1:
            return 0
        mid = (lo + hi) // 2
        cnt = solve(lo, mid) + solve(mid, hi)
        x = y = mid
        for a in range(lo, mid):
            while x < hi and pre[x] - pre[a] < lower:
                x += 1
            while y < hi and pre[y] - pre[a] <= upper:
                y += 1
            cnt += y - x
        pre[lo:hi] = sorted(pre[lo:hi])  # merges the two sorted runs
        return cnt

    return solve(0, len(pre))
''',
        "javascript": '''
function countRangeSum(nums, lower, upper) {
    const n = nums.length;
    const pre = new Array(n + 1).fill(0);
    for (let i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];  // exact: |sum| < 2^53
    const buf = new Array(n + 1);
    const solve = (lo, hi) => {
        if (hi - lo <= 1) return 0;
        const mid = (lo + hi) >> 1;
        let cnt = solve(lo, mid) + solve(mid, hi);
        let x = mid, y = mid;
        for (let a = lo; a < mid; a++) {
            while (x < hi && pre[x] - pre[a] < lower) x++;
            while (y < hi && pre[y] - pre[a] <= upper) y++;
            cnt += y - x;
        }
        let i = lo, j = mid, k = lo;
        while (i < mid || j < hi) {
            if (j >= hi || (i < mid && pre[i] <= pre[j])) buf[k++] = pre[i++];
            else buf[k++] = pre[j++];
        }
        for (let t = lo; t < hi; t++) pre[t] = buf[t];
        return cnt;
    };
    return solve(0, n + 1);
}
''',
        "java": '''
class Solution {
    private long[] pre, buf;
    private int lower, upper;

    private int solve(int lo, int hi) {
        if (hi - lo <= 1) return 0;
        int mid = (lo + hi) >>> 1;
        int cnt = solve(lo, mid) + solve(mid, hi);
        int x = mid, y = mid;
        for (int a = lo; a < mid; a++) {
            while (x < hi && pre[x] - pre[a] < lower) x++;
            while (y < hi && pre[y] - pre[a] <= upper) y++;
            cnt += y - x;
        }
        int i = lo, j = mid, k = lo;
        while (i < mid || j < hi) {
            if (j >= hi || (i < mid && pre[i] <= pre[j])) buf[k++] = pre[i++];
            else buf[k++] = pre[j++];
        }
        System.arraycopy(buf, lo, pre, lo, hi - lo);
        return cnt;
    }

    public int countRangeSum(int[] nums, int lower, int upper) {
        int n = nums.length;
        this.lower = lower;
        this.upper = upper;
        pre = new long[n + 1];
        buf = new long[n + 1];
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
        return solve(0, n + 1);
    }
}
''',
        "cpp": '''
class Solution {
    vector<long long> pre, buf;
    long long lower, upper;

    int solve(int lo, int hi) {
        if (hi - lo <= 1) return 0;
        int mid = (lo + hi) / 2;
        int cnt = solve(lo, mid) + solve(mid, hi);
        int x = mid, y = mid;
        for (int a = lo; a < mid; a++) {
            while (x < hi && pre[x] - pre[a] < lower) x++;
            while (y < hi && pre[y] - pre[a] <= upper) y++;
            cnt += y - x;
        }
        merge(pre.begin() + lo, pre.begin() + mid, pre.begin() + mid, pre.begin() + hi, buf.begin() + lo);
        copy(buf.begin() + lo, buf.begin() + hi, pre.begin() + lo);
        return cnt;
    }
public:
    int countRangeSum(vector<int>& nums, int lower, int upper) {
        int n = nums.size();
        this->lower = lower;
        this->upper = upper;
        pre.assign(n + 1, 0);
        buf.assign(n + 1, 0);
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
        return solve(0, n + 1);
    }
};
''',
        "c": '''
static int rsSolve(long long* pre, long long* buf, int lo, int hi, long long lower, long long upper) {
    if (hi - lo <= 1) return 0;
    int mid = (lo + hi) / 2;
    int cnt = rsSolve(pre, buf, lo, mid, lower, upper) + rsSolve(pre, buf, mid, hi, lower, upper);
    int x = mid, y = mid;
    for (int a = lo; a < mid; a++) {
        while (x < hi && pre[x] - pre[a] < lower) x++;
        while (y < hi && pre[y] - pre[a] <= upper) y++;
        cnt += y - x;
    }
    int i = lo, j = mid, k = lo;
    while (i < mid || j < hi) {
        if (j >= hi || (i < mid && pre[i] <= pre[j])) buf[k++] = pre[i++];
        else buf[k++] = pre[j++];
    }
    memcpy(pre + lo, buf + lo, sizeof(long long) * (hi - lo));
    return cnt;
}

int countRangeSum(int* nums, int numsSize, int lower, int upper) {
    long long* pre = malloc(sizeof(long long) * (numsSize + 1));
    long long* buf = malloc(sizeof(long long) * (numsSize + 1));
    pre[0] = 0;
    for (int i = 0; i < numsSize; i++) pre[i + 1] = pre[i] + nums[i];
    int cnt = rsSolve(pre, buf, 0, numsSize + 1, lower, upper);
    free(pre);
    free(buf);
    return cnt;
}
''',
        "go": '''
func countRangeSum(nums []int, lower int, upper int) int {
    n := len(nums)
    pre := make([]int, n+1)
    for i, x := range nums {
        pre[i+1] = pre[i] + x
    }
    buf := make([]int, n+1)
    var solve func(lo, hi int) int
    solve = func(lo, hi int) int {
        if hi-lo <= 1 {
            return 0
        }
        mid := (lo + hi) / 2
        cnt := solve(lo, mid) + solve(mid, hi)
        x, y := mid, mid
        for a := lo; a < mid; a++ {
            for x < hi && pre[x]-pre[a] < lower {
                x++
            }
            for y < hi && pre[y]-pre[a] <= upper {
                y++
            }
            cnt += y - x
        }
        i, j, k := lo, mid, lo
        for i < mid || j < hi {
            if j >= hi || (i < mid && pre[i] <= pre[j]) {
                buf[k] = pre[i]
                i++
            } else {
                buf[k] = pre[j]
                j++
            }
            k++
        }
        copy(pre[lo:hi], buf[lo:hi])
        return cnt
    }
    return solve(0, n+1)
}
''',
        "csharp": '''
public class Solution {
    private long[] pre, buf;
    private long lower, upper;

    private int Solve(int lo, int hi) {
        if (hi - lo <= 1) return 0;
        int mid = (lo + hi) / 2;
        int cnt = Solve(lo, mid) + Solve(mid, hi);
        int x = mid, y = mid;
        for (int a = lo; a < mid; a++) {
            while (x < hi && pre[x] - pre[a] < lower) x++;
            while (y < hi && pre[y] - pre[a] <= upper) y++;
            cnt += y - x;
        }
        int i = lo, j = mid, k = lo;
        while (i < mid || j < hi) {
            if (j >= hi || (i < mid && pre[i] <= pre[j])) buf[k++] = pre[i++];
            else buf[k++] = pre[j++];
        }
        Array.Copy(buf, lo, pre, lo, hi - lo);
        return cnt;
    }

    public int countRangeSum(int[] nums, int lower, int upper) {
        int n = nums.Length;
        this.lower = lower;
        this.upper = upper;
        pre = new long[n + 1];
        buf = new long[n + 1];
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
        return Solve(0, n + 1);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reverse Pairs
# ---------------------------------------------------------------------------------------------

def _rand_revpairs(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 60)])
    r = rng.choice([3, 50, 10**6, 2**31 - 1])
    lo = -r - (1 if r == 2**31 - 1 else 0)
    return ([rng.randint(lo, r) for _ in range(n)],)


P(
    "Reverse Pairs",
    difficulty="hard",
    tags=["Array", "Binary Search", "Divide and Conquer", "Merge Sort"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""Given an integer array nums, count the index pairs (i, j) with i < j and nums[i] > 2 * nums[j]. Call such a pair an important pair and return how many there are.

Constraints:
- 1 <= nums.length <= 4000
- -2^31 <= nums[i] <= 2^31 - 1""",
    fn="reversePairs",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([5, 1, 4, 2],), ([3, 6, 1],), ([-4, -3],)],
    example_notes=["5 > 2 * 1 and 5 > 2 * 2; the pair (4, 2) does not count because 4 is not greater than 4.", "6 > 2 and 3 > 2: two pairs.", "-4 > -6 holds: one pair."],
    cases=[([1],), ([0, 0, 0],), ([2147483647, 2147483647, 2147483647],), ([-2147483648, -2147483648],),
           ([2147483647, -2147483648],), ([1, 2, 3, 4, 5],), ([10, 8, 6, 4, 2, 1],),
           ([_R.randint(-2**31, 2**31 - 1) for _ in range(4000)],),
           ([_R.randint(-100, 100) for _ in range(4000)],)],
    gen=_rand_revpairs,
    hints=[
        "Brute force checks all O(n^2) pairs. Think of how merge sort counts inversions.",
        "When both halves are sorted, for each value in the left half the right-half values v with left > 2 * v form a prefix of the right half, and that prefix only grows as the left value grows.",
        "Compute 2 * v in 64-bit arithmetic to avoid overflow.",
    ],
    approach={
        "title": "Merge Sort with a Counting Pass",
        "pattern": "Divide and conquer pair counting (inversion counting variant).",
        "intuition": "Every pair (i, j) is split by exactly one merge step. With both halves sorted ascending, the number of right values below half of a left value is a prefix length that is monotone in the left value, so one forward pointer counts all pairs in linear time per level.",
        "algorithm": "sort_count(lo, hi): split, recurse into both halves. Then with j = mid, for each i in [lo, mid) advance j while j < hi and nums[i] > 2 * nums[j]; add j - mid. Merge the halves. Return the sum.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Negative numbers (doubling a negative makes it smaller); extreme values near the 32-bit limits; all equal values.",
    pitfalls="Overflow in 2 * nums[j]; counting during the merge comparison itself (the merge condition differs from the pair condition).",
    solutions={
        "python": '''
def reversePairs(nums: List[int]) -> int:
    a = list(nums)

    def solve(lo: int, hi: int) -> int:  # counts pairs inside a[lo:hi] and sorts it
        if hi - lo <= 1:
            return 0
        mid = (lo + hi) // 2
        cnt = solve(lo, mid) + solve(mid, hi)
        j = mid
        for i in range(lo, mid):
            while j < hi and a[i] > 2 * a[j]:
                j += 1
            cnt += j - mid
        a[lo:hi] = sorted(a[lo:hi])  # merges the two sorted runs
        return cnt

    return solve(0, len(a))
''',
        "javascript": '''
function reversePairs(nums) {
    const a = [...nums];
    const buf = new Array(a.length);
    const solve = (lo, hi) => {
        if (hi - lo <= 1) return 0;
        const mid = (lo + hi) >> 1;
        let cnt = solve(lo, mid) + solve(mid, hi);
        let j = mid;
        for (let i = lo; i < mid; i++) {
            while (j < hi && a[i] > 2 * a[j]) j++;
            cnt += j - mid;
        }
        let i = lo, r = mid, k = lo;
        while (i < mid || r < hi) {
            if (r >= hi || (i < mid && a[i] <= a[r])) buf[k++] = a[i++];
            else buf[k++] = a[r++];
        }
        for (let t = lo; t < hi; t++) a[t] = buf[t];
        return cnt;
    };
    return solve(0, a.length);
}
''',
        "java": '''
class Solution {
    private int[] a, buf;

    private int solve(int lo, int hi) {
        if (hi - lo <= 1) return 0;
        int mid = (lo + hi) >>> 1;
        int cnt = solve(lo, mid) + solve(mid, hi);
        int j = mid;
        for (int i = lo; i < mid; i++) {
            while (j < hi && a[i] > 2L * a[j]) j++;
            cnt += j - mid;
        }
        int i = lo, r = mid, k = lo;
        while (i < mid || r < hi) {
            if (r >= hi || (i < mid && a[i] <= a[r])) buf[k++] = a[i++];
            else buf[k++] = a[r++];
        }
        System.arraycopy(buf, lo, a, lo, hi - lo);
        return cnt;
    }

    public int reversePairs(int[] nums) {
        a = nums.clone();
        buf = new int[a.length];
        return solve(0, a.length);
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> a, buf;

    int solve(int lo, int hi) {
        if (hi - lo <= 1) return 0;
        int mid = (lo + hi) / 2;
        int cnt = solve(lo, mid) + solve(mid, hi);
        int j = mid;
        for (int i = lo; i < mid; i++) {
            while (j < hi && (long long) a[i] > 2LL * a[j]) j++;
            cnt += j - mid;
        }
        merge(a.begin() + lo, a.begin() + mid, a.begin() + mid, a.begin() + hi, buf.begin() + lo);
        copy(buf.begin() + lo, buf.begin() + hi, a.begin() + lo);
        return cnt;
    }
public:
    int reversePairs(vector<int>& nums) {
        a = nums;
        buf.assign(a.size(), 0);
        return solve(0, a.size());
    }
};
''',
        "c": '''
static int rpSolve(int* a, int* buf, int lo, int hi) {
    if (hi - lo <= 1) return 0;
    int mid = (lo + hi) / 2;
    int cnt = rpSolve(a, buf, lo, mid) + rpSolve(a, buf, mid, hi);
    int j = mid;
    for (int i = lo; i < mid; i++) {
        while (j < hi && (long long) a[i] > 2LL * a[j]) j++;
        cnt += j - mid;
    }
    int i = lo, r = mid, k = lo;
    while (i < mid || r < hi) {
        if (r >= hi || (i < mid && a[i] <= a[r])) buf[k++] = a[i++];
        else buf[k++] = a[r++];
    }
    memcpy(a + lo, buf + lo, sizeof(int) * (hi - lo));
    return cnt;
}

int reversePairs(int* nums, int numsSize) {
    int* a = malloc(sizeof(int) * numsSize);
    int* buf = malloc(sizeof(int) * numsSize);
    memcpy(a, nums, sizeof(int) * numsSize);
    int cnt = rpSolve(a, buf, 0, numsSize);
    free(a);
    free(buf);
    return cnt;
}
''',
        "go": '''
func reversePairs(nums []int) int {
    a := append([]int(nil), nums...)
    buf := make([]int, len(a))
    var solve func(lo, hi int) int
    solve = func(lo, hi int) int {
        if hi-lo <= 1 {
            return 0
        }
        mid := (lo + hi) / 2
        cnt := solve(lo, mid) + solve(mid, hi)
        j := mid
        for i := lo; i < mid; i++ {
            for j < hi && a[i] > 2*a[j] {
                j++
            }
            cnt += j - mid
        }
        i, r, k := lo, mid, lo
        for i < mid || r < hi {
            if r >= hi || (i < mid && a[i] <= a[r]) {
                buf[k] = a[i]
                i++
            } else {
                buf[k] = a[r]
                r++
            }
            k++
        }
        copy(a[lo:hi], buf[lo:hi])
        return cnt
    }
    return solve(0, len(a))
}
''',
        "csharp": '''
public class Solution {
    private int[] a, buf;

    private int Solve(int lo, int hi) {
        if (hi - lo <= 1) return 0;
        int mid = (lo + hi) / 2;
        int cnt = Solve(lo, mid) + Solve(mid, hi);
        int j = mid;
        for (int i = lo; i < mid; i++) {
            while (j < hi && a[i] > 2L * a[j]) j++;
            cnt += j - mid;
        }
        int p = lo, r = mid, k = lo;
        while (p < mid || r < hi) {
            if (r >= hi || (p < mid && a[p] <= a[r])) buf[k++] = a[p++];
            else buf[k++] = a[r++];
        }
        Array.Copy(buf, lo, a, lo, hi - lo);
        return cnt;
    }

    public int reversePairs(int[] nums) {
        a = (int[]) nums.Clone();
        buf = new int[a.Length];
        return Solve(0, a.Length);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Limit of Balls in a Bag
# ---------------------------------------------------------------------------------------------

def _rand_balls(rng):
    n = rng.choice([rng.randint(1, 6), rng.randint(1, 40)])
    hi = rng.choice([10, 1000, 10**9])
    nums = [rng.randint(1, hi) for _ in range(n)]
    ops = rng.randint(1, rng.choice([3, 50, 10**5, 10**9]))
    return (nums, ops)


P(
    "Minimum Limit of Balls in a Bag",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Amazon", "Google"],
    description="""Bag i holds nums[i] balls. You may perform at most maxOperations operations; one operation takes a bag and splits it into two new bags, each holding a positive number of balls, whose counts add up to the original.

Your penalty is the number of balls in the fullest bag at the end. Return the smallest penalty you can achieve.

Constraints:
- 1 <= nums.length <= 3000
- 1 <= nums[i] <= 10^9
- 1 <= maxOperations <= 10^9""",
    fn="minimumSize",
    params=[("nums", "int[]"), ("maxOperations", "int")],
    returns="int",
    examples=[([10], 2), ([3, 8, 5], 3), ([1, 1, 1], 5)],
    example_notes=["Split 10 into 4 + 6, then 6 into 3 + 3: bags 4, 3, 3 give penalty 4.",
                   "Cut 8 into 3 + 3 + 2 (two operations) and 5 into 3 + 2 (one operation): no bag holds more than 3. Reaching 2 would need six operations.",
                   "No bag can be split below 1 ball."],
    cases=[([1], 1), ([10**9], 1), ([10**9], 10**9), ([10**9] * 5, 10**9), ([7, 7, 7], 3), ([2, 4, 8, 16], 7),
           ([_R.randint(1, 10**9) for _ in range(3000)], 500000),
           ([_R.randint(1, 1000) for _ in range(3000)], 7)],
    gen=_rand_balls,
    hints=[
        "Turn the question around: for a given limit p, how many operations are needed so that no bag exceeds p?",
        "A bag with x balls needs ceil(x / p) - 1 = (x - 1) / p (integer division) splits. Sum this over all bags.",
        "The needed operations only decrease as p grows, so binary search the smallest p whose count is at most maxOperations.",
    ],
    approach={
        "title": "Binary Search on the Penalty",
        "pattern": "Binary search on the answer with a greedy feasibility count.",
        "intuition": "For a fixed cap p, the cheapest way to bring a bag of x balls under p is to cut it into ceil(x / p) pieces, costing (x - 1) / p operations. The total cost is non-increasing in p, so the smallest feasible p is found by binary search.",
        "algorithm": "lo = 1, hi = max(nums). While lo < hi: mid = (lo + hi) / 2; need = sum((x - 1) / mid) as a 64-bit sum; if need <= maxOperations then hi = mid else lo = mid + 1. Return lo.",
        "complexity": "Time O(n log max(nums)), space O(1).",
        "time": "O(n log M)",
        "space": "O(1)",
    },
    edge_cases="Every bag already holds one ball (answer 1); a single huge bag with few operations; more operations than could ever be used.",
    pitfalls="Summing the operation counts in 32-bit integers overflows; using x / p instead of (x - 1) / p overcounts exact multiples.",
    solutions={
        "python": '''
def minimumSize(nums: List[int], maxOperations: int) -> int:
    lo, hi = 1, max(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        need = sum((x - 1) // mid for x in nums)
        if need <= maxOperations:
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function minimumSize(nums, maxOperations) {
    let lo = 1, hi = Math.max(...nums);
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        let need = 0;
        for (const x of nums) need += Math.floor((x - 1) / mid);
        if (need <= maxOperations) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int minimumSize(int[] nums, int maxOperations) {
        int lo = 1, hi = 0;
        for (int x : nums) hi = Math.max(hi, x);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long need = 0;
            for (int x : nums) need += (x - 1) / mid;
            if (need <= maxOperations) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumSize(vector<int>& nums, int maxOperations) {
        int lo = 1, hi = *max_element(nums.begin(), nums.end());
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long long need = 0;
            for (int x : nums) need += (x - 1) / mid;
            if (need <= maxOperations) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
int minimumSize(int* nums, int numsSize, int maxOperations) {
    int lo = 1, hi = 0;
    for (int i = 0; i < numsSize; i++) if (nums[i] > hi) hi = nums[i];
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        long long need = 0;
        for (int i = 0; i < numsSize; i++) need += (nums[i] - 1) / mid;
        if (need <= maxOperations) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "go": '''
func minimumSize(nums []int, maxOperations int) int {
    lo, hi := 1, 0
    for _, x := range nums {
        if x > hi {
            hi = x
        }
    }
    for lo < hi {
        mid := (lo + hi) / 2
        need := 0
        for _, x := range nums {
            need += (x - 1) / mid
        }
        if need <= maxOperations {
            hi = mid
        } else {
            lo = mid + 1
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    public int minimumSize(int[] nums, int maxOperations) {
        int lo = 1, hi = nums.Max();
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long need = 0;
            foreach (int x in nums) need += (x - 1) / mid;
            if (need <= maxOperations) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
    },
)
