"""Batch 62: medium string problems (tries, suffix tricks, counting, greedy construction)."""
import random

from extra_problems import P


def _rand_word(rng, alpha, lo, hi):
    return "".join(rng.choice(alpha) for _ in range(rng.randint(lo, hi)))


# ---------------------------------------------------------------------------------------------
# Short Encoding of Words
# ---------------------------------------------------------------------------------------------

def _rand_short_encoding(rng):
    alpha = rng.choice(["ab", "abc", "xy", "abcde"])
    words = [_rand_word(rng, alpha, 1, 7) for _ in range(rng.randint(1, 40))]
    # Add some suffixes of existing words so that sharing actually happens.
    for _ in range(rng.randint(0, 10)):
        w = rng.choice(words)
        words.append(w[rng.randint(0, len(w) - 1):])
    rng.shuffle(words)
    return (words,)


def _big_short_encoding():
    rng = random.Random(6201)
    words = [_rand_word(rng, "abcd", 1, 7) for _ in range(1500)]
    for _ in range(500):
        w = rng.choice(words)
        words.append(w[rng.randint(0, len(w) - 1):])
    rng.shuffle(words)
    return (words,)


P(
    "Short Encoding of Words",
    difficulty="medium",
    tags=["Array", "Hash Table", "String", "Trie"],
    companies=["Google", "Amazon"],
    description="""You want to pack a list of lowercase words into a single reference string. The reference string is made of pieces, each piece being some text followed by the marker character '#'. A word is stored if it can be read off the reference string by starting at some position and stopping exactly in front of a '#'.

For example, the piece "plane#" stores "plane", "lane", "ane", "ne" and "e" at once, because every one of them ends right before the same '#'.

Given the array words, return the length of the shortest reference string that stores every word of the array.

Constraints:
- 1 <= words.length <= 2000
- 1 <= words[i].length <= 7
- words[i] contains only lowercase English letters (words may repeat).""",
    fn="minimumLengthEncoding",
    params=[("words", "str[]")],
    returns="int",
    examples=[(["pen", "open", "go"],), (["ink", "think", "nk", "k"],), (["sky"],)],
    example_notes=[
        "\"open#go#\" stores all three words: \"pen\" is read inside \"open\" before the first '#'.",
        "All four words end where \"think\" ends, so \"think#\" (length 6) is enough.",
    ],
    cases=[
        (["a"],), (["a", "a", "a"],), (["ab", "b", "cb"],), (["abc", "bc", "c", "abc"],),
        (["time", "me", "bell", "ll", "l"],), (["ba", "ab"],), (["aaaaaaa", "aaaa", "a"],),
        _big_short_encoding(),
    ],
    gen=_rand_short_encoding,
    hints=[
        "A word costs nothing extra when it is a suffix of another word in the list: it can share that word's '#'.",
        "So the answer is the sum of (length + 1) over the distinct words that are not a suffix of some other word.",
        "Put all words in a set, then for every word delete each of its proper suffixes from the set.",
    ],
    approach={
        "title": "Remove Every Proper Suffix",
        "pattern": "Hash set of strings (equivalently, a trie of reversed words).",
        "intuition": "A piece \"text#\" stores exactly the suffixes of text. So a word needs its own piece only if no other word ends with it; every other word is covered for free.",
        "algorithm": "Put all words into a set (this also removes duplicates). For each word w and each k from 1 to len(w) - 1, remove w[k:] from the set. Return the sum of len(w) + 1 over the words that remain.",
        "complexity": "Time O(sum of L^2) where L <= 7 is the word length, space O(total characters).",
        "time": "O(N * L^2)",
        "space": "O(N * L)",
    },
    edge_cases="Repeated words (counted once); a chain of nested suffixes such as \"aaaa\", \"aa\", \"a\"; a single word.",
    pitfalls="Treating prefixes instead of suffixes as shareable; counting duplicate words twice; forgetting the '#' for each kept word.",
    solutions={
        "python": '''
def minimumLengthEncoding(words: List[str]) -> int:
    good = set(words)
    for w in words:
        for k in range(1, len(w)):
            good.discard(w[k:])
    return sum(len(w) + 1 for w in good)
''',
        "javascript": '''
function minimumLengthEncoding(words) {
    const good = new Set(words);
    for (const w of words) {
        for (let k = 1; k < w.length; k++) good.delete(w.slice(k));
    }
    let total = 0;
    for (const w of good) total += w.length + 1;
    return total;
}
''',
        "java": '''
class Solution {
    public int minimumLengthEncoding(String[] words) {
        Set<String> good = new HashSet<>(Arrays.asList(words));
        for (String w : words) {
            for (int k = 1; k < w.length(); k++) good.remove(w.substring(k));
        }
        int total = 0;
        for (String w : good) total += w.length() + 1;
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumLengthEncoding(vector<string>& words) {
        unordered_set<string> good(words.begin(), words.end());
        for (const string& w : words) {
            for (size_t k = 1; k < w.size(); k++) good.erase(w.substr(k));
        }
        int total = 0;
        for (const string& w : good) total += (int) w.size() + 1;
        return total;
    }
};
''',
        "c": '''
static int cmpStr(const void* a, const void* b) {
    return strcmp(*(char* const*) a, *(char* const*) b);
}

int minimumLengthEncoding(char** words, int wordsSize) {
    /* A word is a suffix of another exactly when its reverse is a prefix of the other's reverse. */
    char** rev = malloc(sizeof(char*) * wordsSize);
    for (int i = 0; i < wordsSize; i++) {
        int len = (int) strlen(words[i]);
        rev[i] = malloc(len + 1);
        for (int j = 0; j < len; j++) rev[i][j] = words[i][len - 1 - j];
        rev[i][len] = 0;
    }
    qsort(rev, wordsSize, sizeof(char*), cmpStr);
    int total = 0;
    for (int i = 0; i < wordsSize; i++) {
        int len = (int) strlen(rev[i]);
        /* After sorting, a string that extends rev[i] (or equals it) is right after it. */
        if (i + 1 < wordsSize && strncmp(rev[i + 1], rev[i], len) == 0) continue;
        total += len + 1;
    }
    for (int i = 0; i < wordsSize; i++) free(rev[i]);
    free(rev);
    return total;
}
''',
        "go": '''
func minimumLengthEncoding(words []string) int {
    good := map[string]bool{}
    for _, w := range words {
        good[w] = true
    }
    for _, w := range words {
        for k := 1; k < len(w); k++ {
            delete(good, w[k:])
        }
    }
    total := 0
    for w := range good {
        total += len(w) + 1
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int minimumLengthEncoding(string[] words) {
        var good = new HashSet<string>(words);
        foreach (string w in words) {
            for (int k = 1; k < w.Length; k++) good.Remove(w.Substring(k));
        }
        int total = 0;
        foreach (string w in good) total += w.Length + 1;
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Word in Dictionary
# ---------------------------------------------------------------------------------------------

def _rand_longest_word(rng):
    alpha = rng.choice(["ab", "abc", "xyz", "abcdef"])
    words = set()
    for _ in range(rng.randint(1, 12)):
        w = ""
        for _ in range(rng.randint(1, 7)):
            w += rng.choice(alpha)
            if rng.random() < 0.85:
                words.add(w)
    if not words:
        words.add(rng.choice(alpha) * 2)
    words = sorted(words)
    rng.shuffle(words)
    return (words,)


def _big_longest_word():
    rng = random.Random(6202)
    words = set()
    while len(words) < 1000:
        w = ""
        for _ in range(rng.randint(1, 30)):
            w += rng.choice("abcdefghij")
            if rng.random() < 0.97:
                words.add(w)
    words = sorted(words)
    rng.shuffle(words)
    return (words,)


P(
    "Longest Word in Dictionary",
    difficulty="medium",
    tags=["Array", "Hash Table", "String", "Trie", "Sorting"],
    companies=["Google", "Amazon", "Pinterest"],
    description="""You are given an array words of lowercase words. A word is buildable when it can be grown one letter at a time from a single letter, appending to the right, so that every intermediate word (each of its proper prefixes) is also in the array. A one-letter word is always buildable if it is in the array.

Return the longest buildable word. If several buildable words have that length, return the lexicographically smallest of them. If no word is buildable, return "-".

Constraints:
- 1 <= words.length <= 1000
- 1 <= words[i].length <= 30
- words[i] contains only lowercase English letters.""",
    fn="longestWord",
    params=[("words", "str[]")],
    returns="str",
    examples=[(["c", "ca", "cat", "cab", "cabs", "ab"],), (["b", "ba", "bat", "a", "an", "and", "ant"],), (["xy", "xyz"],)],
    example_notes=[
        "\"cabs\" grows from \"c\", \"ca\", \"cab\"; \"ab\" is not buildable because \"a\" is missing.",
        "\"and\", \"ant\" and \"bat\" all have length 3; \"and\" is the smallest.",
        "No one-letter word exists, so nothing can be built.",
    ],
    cases=[
        (["q"],), (["zz"],), (["b", "a"],), (["a", "ab", "abc", "abd", "abde", "abcf"],),
        (["m", "mo", "mon", "mont", "month", "mons", "monst"],), (["a", "aa", "aaa", "aaaa"],),
        (["k", "ka", "kab", "kabc", "z", "zy", "zyx", "zyxw"],),
        _big_longest_word(),
    ],
    gen=_rand_longest_word,
    hints=[
        "A word is buildable exactly when the word without its last letter is buildable (and a one-letter word always is).",
        "If you process words in sorted order, every prefix of a word is handled before the word itself.",
        "Keep a set of buildable words; the first buildable word of each new maximum length in sorted order is the smallest one.",
    ],
    approach={
        "title": "Sort, Then Grow a Set of Buildable Words",
        "pattern": "Sorting + hash set (a trie walk works as well).",
        "intuition": "Buildability depends only on the word minus its last letter. In lexicographic order a prefix always comes before the longer word, so one pass decides every word.",
        "algorithm": "Sort the words. Start the set with the empty string. For each word w, if w[:-1] is in the set, add w and, if w is longer than the best so far, make it the best. Ties keep the earlier (smaller) word. Return the best or \"-\".",
        "complexity": "Time O(S log n) for sorting, where S is the total number of characters; space O(S).",
        "time": "O(S log n)",
        "space": "O(S)",
    },
    edge_cases="No one-letter word at all (answer \"-\"); several longest words; a chain with a gap in the middle.",
    pitfalls="Checking only that some prefix exists instead of every prefix; breaking ties by input order rather than lexicographically.",
    solutions={
        "python": '''
def longestWord(words: List[str]) -> str:
    built = {""}
    best = ""
    for w in sorted(words):
        if w[:-1] in built:
            built.add(w)
            if len(w) > len(best):
                best = w
    return best if best else "-"
''',
        "javascript": '''
function longestWord(words) {
    const sorted = [...words].sort();
    const built = new Set([""]);
    let best = "";
    for (const w of sorted) {
        if (built.has(w.slice(0, -1))) {
            built.add(w);
            if (w.length > best.length) best = w;
        }
    }
    return best || "-";
}
''',
        "java": '''
class Solution {
    public String longestWord(String[] words) {
        String[] sorted = words.clone();
        Arrays.sort(sorted);
        Set<String> built = new HashSet<>();
        built.add("");
        String best = "";
        for (String w : sorted) {
            if (built.contains(w.substring(0, w.length() - 1))) {
                built.add(w);
                if (w.length() > best.length()) best = w;
            }
        }
        return best.isEmpty() ? "-" : best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    string longestWord(vector<string>& words) {
        vector<string> sorted(words);
        sort(sorted.begin(), sorted.end());
        unordered_set<string> built{""};
        string best;
        for (const string& w : sorted) {
            if (built.count(w.substr(0, w.size() - 1))) {
                built.insert(w);
                if (w.size() > best.size()) best = w;
            }
        }
        return best.empty() ? "-" : best;
    }
};
''',
        "c": '''
static int cmpStr(const void* a, const void* b) {
    return strcmp(*(char* const*) a, *(char* const*) b);
}

char* longestWord(char** words, int wordsSize) {
    char** w = malloc(sizeof(char*) * wordsSize);
    memcpy(w, words, sizeof(char*) * wordsSize);
    qsort(w, wordsSize, sizeof(char*), cmpStr);
    bool* built = calloc(wordsSize, sizeof(bool));
    int best = -1, bestLen = 0;
    char buf[64];
    for (int i = 0; i < wordsSize; i++) {
        int len = (int) strlen(w[i]);
        bool ok = len == 1;
        if (!ok) {
            memcpy(buf, w[i], len - 1);
            buf[len - 1] = 0;
            /* The prefix sorts before w[i]: binary search for its first copy in w[0..i). */
            int lo = 0, hi = i;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (strcmp(w[mid], buf) < 0) lo = mid + 1; else hi = mid;
            }
            ok = lo < i && strcmp(w[lo], buf) == 0 && built[lo];
        }
        if (ok) {
            built[i] = true;
            if (len > bestLen) { bestLen = len; best = i; }
        }
    }
    char* out;
    if (best < 0) {
        out = malloc(2);
        strcpy(out, "-");
    } else {
        out = malloc(bestLen + 1);
        strcpy(out, w[best]);
    }
    free(built);
    free(w);
    return out;
}
''',
        "go": '''
import "sort"

func longestWord(words []string) string {
    sorted := append([]string(nil), words...)
    sort.Strings(sorted)
    built := map[string]bool{"": true}
    best := ""
    for _, w := range sorted {
        if built[w[:len(w)-1]] {
            built[w] = true
            if len(w) > len(best) {
                best = w
            }
        }
    }
    if best == "" {
        return "-"
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public string longestWord(string[] words) {
        string[] sorted = (string[]) words.Clone();
        Array.Sort(sorted, StringComparer.Ordinal);
        var built = new HashSet<string> { "" };
        string best = "";
        foreach (string w in sorted) {
            if (built.Contains(w.Substring(0, w.Length - 1))) {
                built.Add(w);
                if (w.Length > best.Length) best = w;
            }
        }
        return best.Length == 0 ? "-" : best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Replace Words
# ---------------------------------------------------------------------------------------------

def _rand_replace_words(rng):
    alpha = rng.choice(["ab", "abc", "abcd", "xyz"])
    roots = [_rand_word(rng, alpha, 1, 4) for _ in range(rng.randint(1, 8))]
    words = []
    for _ in range(rng.randint(1, 15)):
        if rng.random() < 0.6:
            words.append(rng.choice(roots) + _rand_word(rng, alpha, 0, 4))
        else:
            words.append(_rand_word(rng, alpha, 1, 7))
    return (roots, " ".join(words))


def _big_replace_words():
    rng = random.Random(6203)
    alpha = "abcdefgh"
    roots = [_rand_word(rng, alpha, 1, 6) for _ in range(300)]
    words = []
    for _ in range(2500):
        if rng.random() < 0.6:
            words.append(rng.choice(roots) + _rand_word(rng, alpha, 0, 5))
        else:
            words.append(_rand_word(rng, alpha, 1, 9))
    return (roots, " ".join(words))


P(
    "Replace Words",
    difficulty="medium",
    tags=["Array", "Hash Table", "String", "Trie"],
    companies=["Uber", "Amazon"],
    description="""You are given a list dictionary of lowercase roots and a string sentence made of lowercase words separated by single spaces.

Rewrite the sentence: every word that begins with at least one root is replaced by the shortest root it begins with; a word that begins with no root stays as it is. (A word that equals a root also counts as beginning with it.)

Return the rewritten sentence, with the words still separated by single spaces.

Constraints:
- 1 <= dictionary.length <= 1000
- 1 <= dictionary[i].length <= 100
- 1 <= sentence.length <= 3 * 10^4
- sentence consists of lowercase words of length 1 to 100 separated by single spaces, with no leading or trailing space.""",
    fn="replaceWords",
    params=[("dictionary", "str[]"), ("sentence", "str")],
    returns="str",
    examples=[
        (["sun", "moon", "mo"], "sunlight and moonbeams on the motorway"),
        (["x", "y"], "xylophone yards zebra"),
    ],
    example_notes=[
        "\"moonbeams\" starts with both \"mo\" and \"moon\"; the shorter root \"mo\" wins.",
    ],
    cases=[
        (["a"], "a"), (["abc"], "ab"), (["ab", "a"], "abc abd b"), (["cat", "ca"], "cattle cat ca c"),
        (["zz"], "z zz zzz zzzz"), (["re", "rest"], "rest restore rested"),
        _big_replace_words(),
    ],
    gen=_rand_replace_words,
    hints=[
        "For each word you need the shortest root that is a prefix of it.",
        "Checking every root against every word is slow. Store the roots in a trie.",
        "Walk the trie along the word's letters and stop at the first node that ends a root, or when the path breaks.",
    ],
    approach={
        "title": "Trie of Roots",
        "pattern": "Trie (prefix tree) lookup of the shortest stored prefix.",
        "intuition": "While reading a word letter by letter, the first time we reach the end of a root we have found the shortest root that prefixes the word. A trie lets us follow all roots at once.",
        "algorithm": "Insert every root into a trie, marking the node where it ends. For each word of the sentence, walk the trie from the root: if a letter has no child, keep the word; if a node marks a root end, replace the word by its prefix up to that letter. Join the results with spaces.",
        "complexity": "Time O(D + S) where D is the total root length and S the sentence length; space O(D) for the trie.",
        "time": "O(D + S)",
        "space": "O(D)",
    },
    edge_cases="A root equal to a whole word; a root longer than the word; nested roots such as \"a\" and \"ab\".",
    pitfalls="Using the first matching root in dictionary order instead of the shortest one; replacing when the root appears in the middle of the word.",
    solutions={
        "python": '''
def replaceWords(dictionary: List[str], sentence: str) -> str:
    trie = {}
    for root in dictionary:
        node = trie
        for c in root:
            node = node.setdefault(c, {})
        node["$"] = True
    out = []
    for w in sentence.split(" "):
        node, rep = trie, w
        for i, c in enumerate(w):
            if c not in node:
                break
            node = node[c]
            if "$" in node:
                rep = w[:i + 1]
                break
        out.append(rep)
    return " ".join(out)
''',
        "javascript": '''
function replaceWords(dictionary, sentence) {
    const trie = new Map();
    for (const root of dictionary) {
        let node = trie;
        for (const c of root) {
            if (!node.has(c)) node.set(c, new Map());
            node = node.get(c);
        }
        node.set("$", true);
    }
    return sentence.split(" ").map((w) => {
        let node = trie;
        for (let i = 0; i < w.length; i++) {
            node = node.get(w[i]);
            if (!node) break;
            if (node.has("$")) return w.slice(0, i + 1);
        }
        return w;
    }).join(" ");
}
''',
        "java": '''
class Solution {
    private static class Node {
        Node[] next = new Node[26];
        boolean end;
    }

    public String replaceWords(String[] dictionary, String sentence) {
        Node root = new Node();
        for (String r : dictionary) {
            Node node = root;
            for (char c : r.toCharArray()) {
                if (node.next[c - 'a'] == null) node.next[c - 'a'] = new Node();
                node = node.next[c - 'a'];
            }
            node.end = true;
        }
        StringBuilder sb = new StringBuilder();
        for (String w : sentence.split(" ")) {
            if (sb.length() > 0) sb.append(' ');
            Node node = root;
            int cut = w.length();
            for (int i = 0; i < w.length(); i++) {
                node = node.next[w.charAt(i) - 'a'];
                if (node == null) break;
                if (node.end) { cut = i + 1; break; }
            }
            sb.append(w, 0, cut);
        }
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string replaceWords(vector<string>& dictionary, string sentence) {
        vector<array<int, 26>> next(1);
        vector<bool> endHere(1, false);
        next[0].fill(0);
        for (const string& r : dictionary) {
            int cur = 0;
            for (char ch : r) {
                int c = ch - 'a';
                if (!next[cur][c]) {
                    next[cur][c] = (int) next.size();
                    next.emplace_back();
                    next.back().fill(0);
                    endHere.push_back(false);
                }
                cur = next[cur][c];
            }
            endHere[cur] = true;
        }
        string out;
        stringstream ss(sentence);
        string w;
        while (ss >> w) {
            if (!out.empty()) out += ' ';
            int cur = 0;
            size_t cut = w.size();
            for (size_t i = 0; i < w.size(); i++) {
                cur = next[cur][w[i] - 'a'];
                if (!cur) break;
                if (endHere[cur]) { cut = i + 1; break; }
            }
            out.append(w, 0, cut);
        }
        return out;
    }
};
''',
        "c": '''
char* replaceWords(char** dictionary, int dictionarySize, char* sentence) {
    int cap = 1;
    for (int i = 0; i < dictionarySize; i++) cap += (int) strlen(dictionary[i]);
    int (*next)[26] = calloc(cap, sizeof *next);
    bool* endHere = calloc(cap, sizeof(bool));
    int nodes = 1;
    for (int i = 0; i < dictionarySize; i++) {
        int cur = 0;
        for (const char* p = dictionary[i]; *p; p++) {
            int c = *p - 'a';
            if (!next[cur][c]) next[cur][c] = nodes++;
            cur = next[cur][c];
        }
        endHere[cur] = true;
    }
    int n = (int) strlen(sentence);
    char* out = malloc(n + 1);
    int len = 0, i = 0;
    while (i < n) {
        int j = i;
        while (j < n && sentence[j] != ' ') j++;
        /* The word is sentence[i..j); node 0 is the root, so a 0 child means "missing". */
        int cur = 0, cut = j;
        for (int k = i; k < j; k++) {
            cur = next[cur][sentence[k] - 'a'];
            if (!cur) break;
            if (endHere[cur]) { cut = k + 1; break; }
        }
        if (len > 0) out[len++] = ' ';
        memcpy(out + len, sentence + i, cut - i);
        len += cut - i;
        i = j + 1;
    }
    out[len] = 0;
    free(next);
    free(endHere);
    return out;
}
''',
        "go": '''
import "strings"

func replaceWords(dictionary []string, sentence string) string {
    next := [][26]int32{{}}
    endHere := []bool{false}
    for _, r := range dictionary {
        cur := 0
        for i := 0; i < len(r); i++ {
            c := r[i] - 'a'
            if next[cur][c] == 0 {
                next[cur][c] = int32(len(next))
                next = append(next, [26]int32{})
                endHere = append(endHere, false)
            }
            cur = int(next[cur][c])
        }
        endHere[cur] = true
    }
    words := strings.Split(sentence, " ")
    for idx, w := range words {
        cur := 0
        for i := 0; i < len(w); i++ {
            cur = int(next[cur][w[i]-'a'])
            if cur == 0 {
                break
            }
            if endHere[cur] {
                words[idx] = w[:i+1]
                break
            }
        }
    }
    return strings.Join(words, " ")
}
''',
        "csharp": '''
public class Solution {
    public string replaceWords(string[] dictionary, string sentence) {
        var next = new List<int[]> { new int[26] };
        var endHere = new List<bool> { false };
        foreach (string r in dictionary) {
            int cur = 0;
            foreach (char ch in r) {
                int c = ch - 'a';
                if (next[cur][c] == 0) {
                    next[cur][c] = next.Count;
                    next.Add(new int[26]);
                    endHere.Add(false);
                }
                cur = next[cur][c];
            }
            endHere[cur] = true;
        }
        string[] words = sentence.Split(' ');
        for (int idx = 0; idx < words.Length; idx++) {
            string w = words[idx];
            int cur = 0;
            for (int i = 0; i < w.Length; i++) {
                cur = next[cur][w[i] - 'a'];
                if (cur == 0) break;
                if (endHere[cur]) { words[idx] = w.Substring(0, i + 1); break; }
            }
        }
        return string.Join(" ", words);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Vowel Spellchecker
# ---------------------------------------------------------------------------------------------

def _mutate_spelling(rng, w):
    out = []
    for c in w:
        if c.lower() in "aeiou" and rng.random() < 0.3:
            c = rng.choice("aeiouAEIOU")
        elif rng.random() < 0.3:
            c = c.swapcase()
        out.append(c)
    return "".join(out)


def _rand_spellchecker(rng):
    alpha = rng.choice(["kKaAeE", "tToOiIuU", "bBaAcCeE", "mMnNaAoOeE"])
    wordlist = [_rand_word(rng, alpha, 1, 5) for _ in range(rng.randint(1, 15))]
    queries = []
    for _ in range(rng.randint(1, 15)):
        r = rng.random()
        if r < 0.25:
            queries.append(rng.choice(wordlist))
        elif r < 0.75:
            queries.append(_mutate_spelling(rng, rng.choice(wordlist)))
        else:
            queries.append(_rand_word(rng, alpha, 1, 5))
    return (wordlist, queries)


def _big_spellchecker():
    rng = random.Random(6204)
    alpha = "bBcCdDaAeEiIoOuU"
    wordlist = [_rand_word(rng, alpha, 1, 6) for _ in range(2000)]
    queries = []
    for _ in range(2000):
        r = rng.random()
        if r < 0.2:
            queries.append(rng.choice(wordlist))
        elif r < 0.7:
            queries.append(_mutate_spelling(rng, rng.choice(wordlist)))
        else:
            queries.append(_rand_word(rng, alpha, 1, 6))
    return (wordlist, queries)


P(
    "Vowel Spellchecker",
    difficulty="medium",
    tags=["Array", "Hash Table", "String"],
    companies=["Google", "Grammarly"],
    description="""You are given a list of known words wordlist and a list of queries. Each query is corrected to a word of wordlist using the first rule below that applies:

1. If the query appears in wordlist exactly (same letters, same case), the answer is the query itself.
2. Otherwise, if some words of wordlist equal the query when upper and lower case are ignored, the answer is the earliest such word in wordlist.
3. Otherwise, if some words of wordlist equal the query when case is ignored and, in addition, every vowel ('a', 'e', 'i', 'o', 'u') may stand for any other vowel, the answer is the earliest such word in wordlist. Consonants must still match (ignoring case), and the lengths must be equal.
4. Otherwise the answer is "-".

Return an array with the answer for every query, in query order.

Constraints:
- 1 <= wordlist.length, queries.length <= 2000
- 1 <= wordlist[i].length, queries[i].length <= 7
- All words contain only English letters (upper or lower case).""",
    fn="spellchecker",
    params=[("wordlist", "str[]"), ("queries", "str[]")],
    returns="str[]",
    examples=[
        (["Bread", "bread", "Cake"], ["bread", "BREAD", "briad", "cuke", "cook", "bred"]),
        (["tea", "TEA"], ["Tea", "tee", "tEa"]),
    ],
    example_notes=[
        "\"BREAD\" matches \"Bread\" first ignoring case; \"briad\" and \"cuke\" need the vowel rule; \"cook\" and \"bred\" have no match.",
    ],
    cases=[
        (["a"], ["a"]), (["a"], ["E"]), (["b"], ["c"]), (["yellow"], ["YellOw", "yollow", "yeellow", "yllw"]),
        (["KiTe", "kite", "kute"], ["kite", "Kite", "KOTE", "kat"]), (["ae", "AE", "ea"], ["uu", "Ae", "aE", "ae"]),
        _big_spellchecker(),
    ],
    gen=_rand_spellchecker,
    hints=[
        "Each rule is an equality test on a normalized form of the word: as is, lower-cased, and lower-cased with every vowel replaced by a placeholder.",
        "Build three lookups from wordlist: a set of exact words, and two maps from normalized form to the first word that has that form.",
        "When filling the maps, never overwrite an existing key, so that the earliest word is kept.",
    ],
    approach={
        "title": "Three Normalized Lookups",
        "pattern": "Hash maps keyed by canonical forms.",
        "intuition": "Rule 2 compares lower-cased words; rule 3 compares lower-cased words with vowels erased to a wildcard. If we precompute those keys for every known word, each query is just three lookups in priority order.",
        "algorithm": "Put every word into an exact set. For each word in order, map lower(w) -> w and devowel(lower(w)) -> w if the key is not present yet. For a query q: if q is in the set return q; else if lower(q) is a key return its word; else if devowel(lower(q)) is a key return its word; else return \"-\".",
        "complexity": "Time O((W + Q) * L), space O(W * L), where L <= 7 is the word length.",
        "time": "O((W + Q) * L)",
        "space": "O(W * L)",
    },
    edge_cases="Several words with the same lower-case form (take the earliest); a query matching only by vowel substitution; a query of a different length.",
    pitfalls="Overwriting map entries so the last word wins instead of the first; applying the vowel rule before the case-only rule; treating 'y' as a vowel.",
    solutions={
        "python": '''
def spellchecker(wordlist: List[str], queries: List[str]) -> List[str]:
    def devowel(w):
        return "".join("*" if c in "aeiou" else c for c in w)

    exact = set(wordlist)
    by_lower, by_vowel = {}, {}
    for w in wordlist:
        lw = w.lower()
        by_lower.setdefault(lw, w)
        by_vowel.setdefault(devowel(lw), w)
    out = []
    for q in queries:
        if q in exact:
            out.append(q)
            continue
        lq = q.lower()
        if lq in by_lower:
            out.append(by_lower[lq])
        else:
            out.append(by_vowel.get(devowel(lq), "-"))
    return out
''',
        "javascript": '''
function spellchecker(wordlist, queries) {
    const devowel = (w) => w.replace(/[aeiou]/g, "*");
    const exact = new Set(wordlist);
    const byLower = new Map(), byVowel = new Map();
    for (const w of wordlist) {
        const lw = w.toLowerCase();
        if (!byLower.has(lw)) byLower.set(lw, w);
        const dv = devowel(lw);
        if (!byVowel.has(dv)) byVowel.set(dv, w);
    }
    return queries.map((q) => {
        if (exact.has(q)) return q;
        const lq = q.toLowerCase();
        if (byLower.has(lq)) return byLower.get(lq);
        const dv = devowel(lq);
        return byVowel.has(dv) ? byVowel.get(dv) : "-";
    });
}
''',
        "java": '''
class Solution {
    private static String devowel(String w) {
        StringBuilder sb = new StringBuilder(w.length());
        for (char c : w.toCharArray()) sb.append("aeiou".indexOf(c) >= 0 ? '*' : c);
        return sb.toString();
    }

    public String[] spellchecker(String[] wordlist, String[] queries) {
        Set<String> exact = new HashSet<>(Arrays.asList(wordlist));
        Map<String, String> byLower = new HashMap<>(), byVowel = new HashMap<>();
        for (String w : wordlist) {
            String lw = w.toLowerCase(Locale.ROOT);
            byLower.putIfAbsent(lw, w);
            byVowel.putIfAbsent(devowel(lw), w);
        }
        String[] out = new String[queries.length];
        for (int i = 0; i < queries.length; i++) {
            String q = queries[i];
            if (exact.contains(q)) { out[i] = q; continue; }
            String lq = q.toLowerCase(Locale.ROOT);
            if (byLower.containsKey(lq)) out[i] = byLower.get(lq);
            else out[i] = byVowel.getOrDefault(devowel(lq), "-");
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
    static string lowerOf(const string& w) {
        string t(w);
        for (char& c : t) c = (char) tolower((unsigned char) c);
        return t;
    }
    static string devowel(string w) {
        for (char& c : w) if (string("aeiou").find(c) != string::npos) c = '*';
        return w;
    }

public:
    vector<string> spellchecker(vector<string>& wordlist, vector<string>& queries) {
        unordered_set<string> exact(wordlist.begin(), wordlist.end());
        unordered_map<string, string> byLower, byVowel;
        for (const string& w : wordlist) {
            string lw = lowerOf(w);
            byLower.emplace(lw, w);  // emplace keeps the first word for a key
            byVowel.emplace(devowel(lw), w);
        }
        vector<string> out;
        out.reserve(queries.size());
        for (const string& q : queries) {
            if (exact.count(q)) { out.push_back(q); continue; }
            string lq = lowerOf(q);
            auto it = byLower.find(lq);
            if (it != byLower.end()) { out.push_back(it->second); continue; }
            auto jt = byVowel.find(devowel(lq));
            out.push_back(jt != byVowel.end() ? jt->second : "-");
        }
        return out;
    }
};
''',
        "c": '''
typedef struct { char* key; int idx; } SpellEntry;

static int cmpSpell(const void* a, const void* b) {
    const SpellEntry* x = a;
    const SpellEntry* y = b;
    int c = strcmp(x->key, y->key);
    return c ? c : (x->idx > y->idx) - (x->idx < y->idx);
}

/* Index of the earliest word with this key, or -1 (entries are sorted by key, then index). */
static int findFirst(const SpellEntry* arr, int n, const char* key) {
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (strcmp(arr[mid].key, key) < 0) lo = mid + 1; else hi = mid;
    }
    return (lo < n && strcmp(arr[lo].key, key) == 0) ? arr[lo].idx : -1;
}

static char* normalized(const char* s, bool maskVowels) {
    int n = (int) strlen(s);
    char* t = malloc(n + 1);
    for (int i = 0; i < n; i++) {
        char c = (char) tolower((unsigned char) s[i]);
        if (maskVowels && strchr("aeiou", c)) c = '*';
        t[i] = c;
    }
    t[n] = 0;
    return t;
}

char** spellchecker(char** wordlist, int wordlistSize, char** queries, int queriesSize, int* returnSize) {
    int n = wordlistSize;
    SpellEntry* exact = malloc(sizeof(SpellEntry) * n);
    SpellEntry* low = malloc(sizeof(SpellEntry) * n);
    SpellEntry* vow = malloc(sizeof(SpellEntry) * n);
    for (int i = 0; i < n; i++) {
        exact[i].key = wordlist[i];
        exact[i].idx = i;
        low[i].key = normalized(wordlist[i], false);
        low[i].idx = i;
        vow[i].key = normalized(wordlist[i], true);
        vow[i].idx = i;
    }
    qsort(exact, n, sizeof(SpellEntry), cmpSpell);
    qsort(low, n, sizeof(SpellEntry), cmpSpell);
    qsort(vow, n, sizeof(SpellEntry), cmpSpell);
    char** out = malloc(sizeof(char*) * (queriesSize > 0 ? queriesSize : 1));
    for (int q = 0; q < queriesSize; q++) {
        const char* ans;
        if (findFirst(exact, n, queries[q]) >= 0) {
            ans = queries[q];
        } else {
            char* lq = normalized(queries[q], false);
            int k = findFirst(low, n, lq);
            if (k < 0) {
                char* vq = normalized(queries[q], true);
                k = findFirst(vow, n, vq);
                free(vq);
            }
            free(lq);
            ans = k >= 0 ? wordlist[k] : "-";
        }
        out[q] = malloc(strlen(ans) + 1);
        strcpy(out[q], ans);
    }
    for (int i = 0; i < n; i++) {
        free(low[i].key);
        free(vow[i].key);
    }
    free(exact);
    free(low);
    free(vow);
    *returnSize = queriesSize;
    return out;
}
''',
        "go": '''
import "strings"

func spellchecker(wordlist []string, queries []string) []string {
    devowel := func(w string) string {
        b := []byte(w)
        for i, c := range b {
            if strings.IndexByte("aeiou", c) >= 0 {
                b[i] = '*'
            }
        }
        return string(b)
    }
    exact := map[string]bool{}
    byLower := map[string]string{}
    byVowel := map[string]string{}
    for _, w := range wordlist {
        exact[w] = true
        lw := strings.ToLower(w)
        if _, ok := byLower[lw]; !ok {
            byLower[lw] = w
        }
        dv := devowel(lw)
        if _, ok := byVowel[dv]; !ok {
            byVowel[dv] = w
        }
    }
    out := make([]string, len(queries))
    for i, q := range queries {
        if exact[q] {
            out[i] = q
            continue
        }
        lq := strings.ToLower(q)
        if w, ok := byLower[lq]; ok {
            out[i] = w
        } else if w, ok := byVowel[devowel(lq)]; ok {
            out[i] = w
        } else {
            out[i] = "-"
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    private static string Devowel(string w) {
        char[] b = w.ToCharArray();
        for (int i = 0; i < b.Length; i++) if ("aeiou".IndexOf(b[i]) >= 0) b[i] = '*';
        return new string(b);
    }

    public string[] spellchecker(string[] wordlist, string[] queries) {
        var exact = new HashSet<string>(wordlist);
        var byLower = new Dictionary<string, string>();
        var byVowel = new Dictionary<string, string>();
        foreach (string w in wordlist) {
            string lw = w.ToLowerInvariant();
            if (!byLower.ContainsKey(lw)) byLower[lw] = w;
            string dv = Devowel(lw);
            if (!byVowel.ContainsKey(dv)) byVowel[dv] = w;
        }
        string[] result = new string[queries.Length];
        for (int i = 0; i < queries.Length; i++) {
            string q = queries[i];
            if (exact.Contains(q)) { result[i] = q; continue; }
            string lq = q.ToLowerInvariant();
            if (byLower.TryGetValue(lq, out string a)) result[i] = a;
            else if (byVowel.TryGetValue(Devowel(lq), out string b)) result[i] = b;
            else result[i] = "-";
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Masking Personal Information
# ---------------------------------------------------------------------------------------------

def _rand_letters(rng, lo, hi):
    return "".join(rng.choice("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ") for _ in range(rng.randint(lo, hi)))


def _rand_email(rng):
    return _rand_letters(rng, 2, 12) + "@" + _rand_letters(rng, 2, 10) + "." + _rand_letters(rng, 2, 4)


def _rand_phone(rng):
    digits = [rng.choice("0123456789") for _ in range(rng.randint(10, 13))]
    parts = []
    if rng.random() < 0.4:
        parts.append(rng.choice(["+", "(", "+("]))
    for i, d in enumerate(digits):
        if i > 0 and rng.random() < 0.3:
            parts.append(rng.choice(["-", " ", "(", ")", ") ", " - ", "-("]))
        parts.append(d)
    if rng.random() < 0.15:
        parts.append(rng.choice([")", "-"]))
    return "".join(parts)


def _rand_mask(rng):
    return (_rand_email(rng) if rng.random() < 0.5 else _rand_phone(rng),)


P(
    "Masking Personal Information",
    difficulty="medium",
    tags=["String"],
    companies=["Twitter", "Amazon"],
    description="""You are given a string s that holds either an email address or a phone number. Return it in masked form.

Email address: s looks like name@domain.tld, where name, domain and tld consist of English letters only (name has at least 2 letters). To mask it:
- convert every letter to lower case;
- replace the middle of name (everything except its first and last letter) by exactly five asterisks "*****", whatever its actual length.

Phone number: s contains 10 to 13 digits plus any number of the characters '+', '-', '(', ')' and ' ' (space). The last 10 digits are the local number and the digits before them (0 to 3 of them) are the country code. To mask it, drop every non-digit character and build:
- "***-***-XXXX" when there is no country code,
- "+*-***-***-XXXX", "+**-***-***-XXXX" or "+***-***-***-XXXX" for a country code of 1, 2 or 3 digits,
where XXXX are the last four digits of the number.

Constraints:
- s is a valid email address of length 8 to 40, or a valid phone number as described with length 10 to 40.
- s never starts or ends with a space.""",
    fn="maskPII",
    params=[("s", "str")],
    returns="str",
    examples=[("PixelFox@Orbit.io",), ("+44 (20) 7946-0018",), ("555 012 3456",)],
    example_notes=[
        "The name \"pixelfox\" keeps only 'p' and 'x', with five asterisks between them.",
        "There are 12 digits, so the country code has 2 digits.",
    ],
    cases=[
        ("ab@cd.ef",), ("ZZ@QQ.COM",), ("0123456789",), ("1234567890123",), ("+1(234)567-8901",),
        ("(987) 654 3210",), ("+999 000-111-2222",), ("AbCdEfGhIjKl@Example.org",), ("1-2-3-4-5-6-7-8-9-0-1",),
    ],
    gen=_rand_mask,
    hints=[
        "Decide which kind of input you have by looking for '@'.",
        "For an email, only the first and last letters of the name survive; the number of asterisks is always five.",
        "For a phone, collect the digits first. The count beyond 10 tells you how many asterisks the country code gets.",
    ],
    approach={
        "title": "Branch on the Input Kind",
        "pattern": "String parsing and formatting.",
        "intuition": "Both formats are fully determined by a few pieces of the input: the first and last letters of the name plus the lower-cased domain for an email, or the digit count and the last four digits for a phone.",
        "algorithm": "If s contains '@', lower-case it, split at '@', and return name[0] + \"*****\" + name[-1] + \"@\" + domain. Otherwise keep only the digits; let local = \"***-***-\" + last four digits; if there are exactly 10 digits return local, else return \"+\" + (digits - 10) asterisks + \"-\" + local.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A two-letter name; a phone number with 13 digits; separators right next to each other; upper-case letters in the domain.",
    pitfalls="Keeping as many asterisks as hidden letters; forgetting to lower-case the domain; counting '+' or brackets as digits.",
    solutions={
        "python": '''
def maskPII(s: str) -> str:
    if "@" in s:
        name, domain = s.lower().split("@")
        return name[0] + "*****" + name[-1] + "@" + domain
    digits = [c for c in s if c.isdigit()]
    local = "***-***-" + "".join(digits[-4:])
    extra = len(digits) - 10
    return local if extra == 0 else "+" + "*" * extra + "-" + local
''',
        "javascript": '''
function maskPII(s) {
    const at = s.indexOf("@");
    if (at >= 0) {
        const t = s.toLowerCase();
        return t[0] + "*****" + t[at - 1] + t.slice(at);
    }
    const digits = s.replace(/[^0-9]/g, "");
    const local = "***-***-" + digits.slice(-4);
    const extra = digits.length - 10;
    return extra === 0 ? local : "+" + "*".repeat(extra) + "-" + local;
}
''',
        "java": '''
class Solution {
    public String maskPII(String s) {
        int at = s.indexOf('@');
        if (at >= 0) {
            String t = s.toLowerCase(Locale.ROOT);
            return t.charAt(0) + "*****" + t.charAt(at - 1) + t.substring(at);
        }
        StringBuilder digits = new StringBuilder();
        for (char c : s.toCharArray()) if (Character.isDigit(c)) digits.append(c);
        String local = "***-***-" + digits.substring(digits.length() - 4);
        int extra = digits.length() - 10;
        return extra == 0 ? local : "+" + "*".repeat(extra) + "-" + local;
    }
}
''',
        "cpp": '''
class Solution {
public:
    string maskPII(string s) {
        size_t at = s.find('@');
        if (at != string::npos) {
            for (char& c : s) c = (char) tolower((unsigned char) c);
            return string(1, s[0]) + "*****" + s[at - 1] + s.substr(at);
        }
        string digits;
        for (char c : s) if (isdigit((unsigned char) c)) digits += c;
        string local = "***-***-" + digits.substr(digits.size() - 4);
        int extra = (int) digits.size() - 10;
        return extra == 0 ? local : "+" + string(extra, '*') + "-" + local;
    }
};
''',
        "c": '''
char* maskPII(char* s) {
    char* out = malloc(strlen(s) + 32);
    char* at = strchr(s, '@');
    int k = 0;
    if (at) {
        int nameLen = (int) (at - s);
        out[k++] = (char) tolower((unsigned char) s[0]);
        memcpy(out + k, "*****", 5);
        k += 5;
        out[k++] = (char) tolower((unsigned char) s[nameLen - 1]);
        for (const char* p = at; *p; p++) out[k++] = (char) tolower((unsigned char) *p);
        out[k] = 0;
        return out;
    }
    char digits[64];
    int n = 0;
    for (const char* p = s; *p; p++) if (isdigit((unsigned char) *p)) digits[n++] = *p;
    if (n > 10) {
        out[k++] = '+';
        for (int i = 0; i < n - 10; i++) out[k++] = '*';
        out[k++] = '-';
    }
    memcpy(out + k, "***-***-", 8);
    k += 8;
    memcpy(out + k, digits + n - 4, 4);
    k += 4;
    out[k] = 0;
    return out;
}
''',
        "go": '''
import "strings"

func maskPII(s string) string {
    if at := strings.IndexByte(s, '@'); at >= 0 {
        t := strings.ToLower(s)
        return t[:1] + "*****" + t[at-1:]
    }
    digits := make([]byte, 0, len(s))
    for i := 0; i < len(s); i++ {
        if s[i] >= '0' && s[i] <= '9' {
            digits = append(digits, s[i])
        }
    }
    local := "***-***-" + string(digits[len(digits)-4:])
    extra := len(digits) - 10
    if extra == 0 {
        return local
    }
    return "+" + strings.Repeat("*", extra) + "-" + local
}
''',
        "csharp": '''
public class Solution {
    public string maskPII(string s) {
        int at = s.IndexOf('@');
        if (at >= 0) {
            string t = s.ToLowerInvariant();
            return t[0] + "*****" + t.Substring(at - 1);
        }
        var digits = new System.Text.StringBuilder();
        foreach (char c in s) if (c >= '0' && c <= '9') digits.Append(c);
        string local = "***-***-" + digits.ToString(digits.Length - 4, 4);
        int extra = digits.Length - 10;
        return extra == 0 ? local : "+" + new string('*', extra) + "-" + local;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Unique Characters of All Substrings of a Given String
# ---------------------------------------------------------------------------------------------

def _rand_unique_chars(rng):
    alpha = rng.choice(["AB", "ABC", "XYZW", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"])
    return (_rand_word(rng, alpha, 1, 80),)


P(
    "Count Unique Characters of All Substrings of a Given String",
    difficulty="hard",
    tags=["Hash Table", "String", "Dynamic Programming"],
    companies=["Amazon", "Microsoft"],
    description="""For a string t, let solo(t) be the number of characters that occur exactly once in t. For example, solo("BANANA") = 1 (only 'B'), and solo("CODE") = 4.

You are given a string s of upper-case letters. Consider every substring of s, that is every contiguous non-empty piece s[i..j] with i <= j. Substrings at different positions are counted separately even when they are equal as text. Return the sum of solo over all of these substrings.

Constraints:
- 1 <= s.length <= 10^4
- s contains only upper-case English letters.
- The answer is returned as a 64-bit integer.""",
    fn="uniqueLetterString",
    params=[("s", "str")],
    returns="long",
    examples=[("XYZ",), ("BOB",), ("LEVELED",)],
    example_notes=[
        "Every substring has only distinct letters: 1+1+1+2+2+3 = 10.",
        "Substrings: B, O, B, BO, OB, BOB with solo 1, 1, 1, 2, 2, 1, total 8.",
    ],
    cases=[
        ("A",), ("AA",), ("AAAAAAAAAA",), ("ABCDEFGHIJKLMNOPQRSTUVWXYZ",), ("ABABABAB",),
        ("ZYXWVUTSRQPONMLKJIHGFEDCBAZYX",),
        ("".join(random.Random(6206).choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") for _ in range(10000)),),
        ("".join(random.Random(6207).choice("QR") for _ in range(5000)),),
    ],
    gen=_rand_unique_chars,
    hints=[
        "Instead of looking at each substring, ask for each position i: in how many substrings is s[i] the only copy of its letter?",
        "Let p be the previous position with the same letter (or -1) and q the next one (or n). The substring must start in (p, i] and end in [i, q).",
        "So position i contributes (i - p) * (q - i). Track the last two positions of every letter while scanning.",
    ],
    approach={
        "title": "Contribution of Each Position",
        "pattern": "Counting by contribution (previous / next occurrence).",
        "intuition": "The total equals the number of (substring, position) pairs where the letter at that position is unique inside the substring. For a fixed position, the valid substrings are exactly those that stay strictly between the neighbouring copies of the same letter.",
        "algorithm": "For each letter keep the last two positions where it appeared (start with -1, -1). When the letter appears again at i, the older of the two copies, say at p1 with previous copy p2, is now complete: add (p1 - p2) * (i - p1). Then shift: p2 = p1, p1 = i. At the end, finish every letter with the next position n.",
        "complexity": "Time O(n), space O(1) for the 26 letters.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All letters equal (each letter is unique only in single-character substrings and its neighbours); all 26 letters different; very long strings (the sum needs 64 bits to be safe).",
    pitfalls="Enumerating all substrings (O(n^2) or worse); off-by-one in the boundaries, which must be exclusive of the neighbouring copies.",
    solutions={
        "python": '''
def uniqueLetterString(s: str) -> int:
    last = [[-1, -1] for _ in range(26)]  # [previous copy, latest copy] of each letter
    total = 0
    for i, ch in enumerate(s):
        c = ord(ch) - 65
        p2, p1 = last[c]
        total += (p1 - p2) * (i - p1)
        last[c] = [p1, i]
    n = len(s)
    for p2, p1 in last:
        total += (p1 - p2) * (n - p1)
    return total
''',
        "javascript": '''
function uniqueLetterString(s) {
    const prev = new Array(26).fill(-1), latest = new Array(26).fill(-1);
    let total = 0;
    for (let i = 0; i < s.length; i++) {
        const c = s.charCodeAt(i) - 65;
        total += (latest[c] - prev[c]) * (i - latest[c]);
        prev[c] = latest[c];
        latest[c] = i;
    }
    for (let c = 0; c < 26; c++) total += (latest[c] - prev[c]) * (s.length - latest[c]);
    return total;
}
''',
        "java": '''
class Solution {
    public long uniqueLetterString(String s) {
        int[] prev = new int[26], latest = new int[26];
        Arrays.fill(prev, -1);
        Arrays.fill(latest, -1);
        long total = 0;
        for (int i = 0; i < s.length(); i++) {
            int c = s.charAt(i) - 'A';
            total += (long) (latest[c] - prev[c]) * (i - latest[c]);
            prev[c] = latest[c];
            latest[c] = i;
        }
        int n = s.length();
        for (int c = 0; c < 26; c++) total += (long) (latest[c] - prev[c]) * (n - latest[c]);
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long uniqueLetterString(string s) {
        vector<int> prev(26, -1), latest(26, -1);
        long long total = 0;
        int n = (int) s.size();
        for (int i = 0; i < n; i++) {
            int c = s[i] - 'A';
            total += (long long) (latest[c] - prev[c]) * (i - latest[c]);
            prev[c] = latest[c];
            latest[c] = i;
        }
        for (int c = 0; c < 26; c++) total += (long long) (latest[c] - prev[c]) * (n - latest[c]);
        return total;
    }
};
''',
        "c": '''
long long uniqueLetterString(char* s) {
    int prev[26], latest[26];
    for (int c = 0; c < 26; c++) prev[c] = latest[c] = -1;
    long long total = 0;
    int n = (int) strlen(s);
    for (int i = 0; i < n; i++) {
        int c = s[i] - 'A';
        total += (long long) (latest[c] - prev[c]) * (i - latest[c]);
        prev[c] = latest[c];
        latest[c] = i;
    }
    for (int c = 0; c < 26; c++) total += (long long) (latest[c] - prev[c]) * (n - latest[c]);
    return total;
}
''',
        "go": '''
func uniqueLetterString(s string) int {
    var prev, latest [26]int
    for c := 0; c < 26; c++ {
        prev[c], latest[c] = -1, -1
    }
    total := 0
    for i := 0; i < len(s); i++ {
        c := s[i] - 'A'
        total += (latest[c] - prev[c]) * (i - latest[c])
        prev[c], latest[c] = latest[c], i
    }
    for c := 0; c < 26; c++ {
        total += (latest[c] - prev[c]) * (len(s) - latest[c])
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public long uniqueLetterString(string s) {
        int[] prev = new int[26], latest = new int[26];
        Array.Fill(prev, -1);
        Array.Fill(latest, -1);
        long total = 0;
        int n = s.Length;
        for (int i = 0; i < n; i++) {
            int c = s[i] - 'A';
            total += (long) (latest[c] - prev[c]) * (i - latest[c]);
            prev[c] = latest[c];
            latest[c] = i;
        }
        for (int c = 0; c < 26; c++) total += (long) (latest[c] - prev[c]) * (n - latest[c]);
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Beauty of All Substrings
# ---------------------------------------------------------------------------------------------

def _rand_beauty(rng):
    alpha = rng.choice(["ab", "abc", "aab", "xyzw", "abcdefghijklmnopqrstuvwxyz"])
    return (_rand_word(rng, alpha, 1, 60),)


P(
    "Sum of Beauty of All Substrings",
    difficulty="medium",
    tags=["Hash Table", "String", "Counting"],
    companies=["Google", "Amazon"],
    description="""The beauty of a string is the count of its most frequent letter minus the count of its least frequent letter, where only letters that actually occur in the string are considered. For example, "rotor" has counts r:2, o:2, t:1, so its beauty is 2 - 1 = 1; any string with a single distinct letter has beauty 0.

Given a lowercase string s, return the sum of the beauties of all its substrings (every contiguous non-empty piece, counted once per position).

Constraints:
- 1 <= s.length <= 500
- s contains only lowercase English letters.""",
    fn="beautySum",
    params=[("s", "str")],
    returns="int",
    examples=[("abbc",), ("mississippi",), ("zz",)],
    example_notes=[
        "Only \"abb\" (2 - 1), \"bbc\" (2 - 1) and \"abbc\" (2 - 1) have non-zero beauty, for a total of 3.",
    ],
    cases=[
        ("a",), ("ab",), ("aaaa",), ("abcdefghijklmnopqrstuvwxyz",), ("aabbccdd",), ("aaab",), ("baaaab",),
        ("".join(random.Random(6208).choice("abcde") for _ in range(500)),),
        ("".join(random.Random(6209).choice("ab") for _ in range(500)),),
    ],
    gen=_rand_beauty,
    hints=[
        "Fix the start of the substring and extend the end one letter at a time; the letter counts change by one each step.",
        "The maximum count is easy to update. For the minimum, also keep how many letters have each count.",
        "When a letter goes from count f to f + 1, the minimum can only change if f was the minimum and no other letter still has count f (then it becomes f + 1), or if f was 0 (then it becomes 1).",
    ],
    approach={
        "title": "Extend Substrings With Incremental Max and Min",
        "pattern": "Enumerate substrings by start; maintain counts and count-of-counts.",
        "intuition": "There are O(n^2) substrings, and moving the end by one letter changes exactly one count by one. Keeping how many letters have each count lets both the maximum and the minimum count be updated in O(1).",
        "algorithm": "For each start i: reset cnt[26], freq[] (how many letters have each count), mx = mn = 0. For each end j: let f = cnt[c]; increase it; move one letter from freq[f] to freq[f + 1]; mx = max(mx, f + 1); if f == 0 then mn = 1, else if f == mn and freq[f] == 0 then mn = f + 1. Add mx - mn to the total.",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="Strings of one repeated letter (every beauty is 0); all letters distinct (every beauty is 0); length 1.",
    pitfalls="Counting letters with count 0 as the minimum; recomputing max/min over 26 letters is fine but slower; forgetting that a new letter resets the minimum to 1.",
    solutions={
        "python": '''
def beautySum(s: str) -> int:
    n = len(s)
    total = 0
    for i in range(n):
        cnt = [0] * 26
        freq = [0] * (n - i + 2)  # freq[f] = how many letters occur exactly f times
        mx = mn = 0
        for j in range(i, n):
            c = ord(s[j]) - 97
            f = cnt[c]
            cnt[c] = f + 1
            if f:
                freq[f] -= 1
            freq[f + 1] += 1
            if f + 1 > mx:
                mx = f + 1
            if f == 0:
                mn = 1
            elif f == mn and freq[f] == 0:
                mn = f + 1
            total += mx - mn
    return total
''',
        "javascript": '''
function beautySum(s) {
    const n = s.length;
    let total = 0;
    for (let i = 0; i < n; i++) {
        const cnt = new Array(26).fill(0);
        const freq = new Array(n - i + 2).fill(0);
        let mx = 0, mn = 0;
        for (let j = i; j < n; j++) {
            const c = s.charCodeAt(j) - 97;
            const f = cnt[c]++;
            if (f) freq[f]--;
            freq[f + 1]++;
            if (f + 1 > mx) mx = f + 1;
            if (f === 0) mn = 1;
            else if (f === mn && freq[f] === 0) mn = f + 1;
            total += mx - mn;
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int beautySum(String s) {
        int n = s.length(), total = 0;
        int[] freq = new int[n + 2];
        for (int i = 0; i < n; i++) {
            int[] cnt = new int[26];
            Arrays.fill(freq, 0);
            int mx = 0, mn = 0;
            for (int j = i; j < n; j++) {
                int c = s.charAt(j) - 'a';
                int f = cnt[c]++;
                if (f > 0) freq[f]--;
                freq[f + 1]++;
                if (f + 1 > mx) mx = f + 1;
                if (f == 0) mn = 1;
                else if (f == mn && freq[f] == 0) mn = f + 1;
                total += mx - mn;
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int beautySum(string s) {
        int n = (int) s.size(), total = 0;
        vector<int> freq(n + 2);
        for (int i = 0; i < n; i++) {
            int cnt[26] = {0};
            fill(freq.begin(), freq.end(), 0);
            int mx = 0, mn = 0;
            for (int j = i; j < n; j++) {
                int c = s[j] - 'a';
                int f = cnt[c]++;
                if (f > 0) freq[f]--;
                freq[f + 1]++;
                if (f + 1 > mx) mx = f + 1;
                if (f == 0) mn = 1;
                else if (f == mn && freq[f] == 0) mn = f + 1;
                total += mx - mn;
            }
        }
        return total;
    }
};
''',
        "c": '''
int beautySum(char* s) {
    int n = (int) strlen(s), total = 0;
    int* freq = malloc(sizeof(int) * (n + 2));
    for (int i = 0; i < n; i++) {
        int cnt[26] = {0};
        memset(freq, 0, sizeof(int) * (n + 2));
        int mx = 0, mn = 0;
        for (int j = i; j < n; j++) {
            int c = s[j] - 'a';
            int f = cnt[c]++;
            if (f > 0) freq[f]--;
            freq[f + 1]++;
            if (f + 1 > mx) mx = f + 1;
            if (f == 0) mn = 1;
            else if (f == mn && freq[f] == 0) mn = f + 1;
            total += mx - mn;
        }
    }
    free(freq);
    return total;
}
''',
        "go": '''
func beautySum(s string) int {
    n, total := len(s), 0
    freq := make([]int, n+2)
    for i := 0; i < n; i++ {
        var cnt [26]int
        for k := range freq {
            freq[k] = 0
        }
        mx, mn := 0, 0
        for j := i; j < n; j++ {
            c := s[j] - 'a'
            f := cnt[c]
            cnt[c]++
            if f > 0 {
                freq[f]--
            }
            freq[f+1]++
            if f+1 > mx {
                mx = f + 1
            }
            if f == 0 {
                mn = 1
            } else if f == mn && freq[f] == 0 {
                mn = f + 1
            }
            total += mx - mn
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int beautySum(string s) {
        int n = s.Length, total = 0;
        int[] freq = new int[n + 2];
        for (int i = 0; i < n; i++) {
            int[] cnt = new int[26];
            Array.Clear(freq, 0, freq.Length);
            int mx = 0, mn = 0;
            for (int j = i; j < n; j++) {
                int c = s[j] - 'a';
                int f = cnt[c]++;
                if (f > 0) freq[f]--;
                freq[f + 1]++;
                if (f + 1 > mx) mx = f + 1;
                if (f == 0) mn = 1;
                else if (f == mn && freq[f] == 0) mn = f + 1;
                total += mx - mn;
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Append Characters to String to Make Subsequence
# ---------------------------------------------------------------------------------------------

def _rand_append_chars(rng):
    alpha = rng.choice(["ab", "abc", "abcdef", "xyz"])
    s = _rand_word(rng, alpha, 1, 40)
    if rng.random() < 0.4:
        # t starts with a subsequence of s, then continues with random letters
        picked = [c for c in s if rng.random() < 0.4]
        t = "".join(picked) + _rand_word(rng, alpha, 0, 10)
        if not t:
            t = rng.choice(alpha)
    else:
        t = _rand_word(rng, alpha, 1, 40)
    return (s, t)


P(
    "Append Characters to String to Make Subsequence",
    difficulty="medium",
    tags=["Two Pointers", "String", "Greedy"],
    companies=["Amazon", "Google"],
    description="""You are given two lowercase strings s and t. You may append letters to the end of s (and nothing else). Return the smallest number of letters you must append so that t becomes a subsequence of the new s.

A subsequence is obtained by deleting zero or more letters without changing the order of the rest.

Constraints:
- 1 <= s.length, t.length <= 2 * 10^4
- s and t contain only lowercase English letters.""",
    fn="appendCharacters",
    params=[("s", "str"), ("t", "str")],
    returns="int",
    examples=[("planet", "plum"), ("abcde", "ace"), ("q", "rst")],
    example_notes=[
        "\"pl\" is already a subsequence of s, but no 'u' follows, so \"um\" must be appended.",
        "t is already a subsequence of s.",
    ],
    cases=[
        ("a", "a"), ("a", "b"), ("aaaa", "aaaaa"), ("abc", "cba"), ("zzz", "z"), ("ba", "ab"),
        ("".join(random.Random(6210).choice("abc") for _ in range(20000)),
         "".join(random.Random(6211).choice("abc") for _ in range(20000))),
    ],
    gen=_rand_append_chars,
    hints=[
        "Whatever you append can supply any letters you want, so only the longest prefix of t that is already a subsequence of s matters.",
        "Match t's letters against s greedily from left to right: take each letter of t at the earliest possible place.",
    ],
    approach={
        "title": "Greedy Two Pointers",
        "pattern": "Two pointers for subsequence matching.",
        "intuition": "Matching each letter of t as early as possible in s leaves the most room for the following letters, so the greedy scan finds the longest prefix of t that is a subsequence of s. The rest of t must be appended.",
        "algorithm": "Set j = 0. For each letter of s, if j < len(t) and it equals t[j], increase j. Return len(t) - j.",
        "complexity": "Time O(|s| + |t|), space O(1).",
        "time": "O(|s| + |t|)",
        "space": "O(1)",
    },
    edge_cases="t already a subsequence (answer 0); no letter of t matches (answer |t|); t longer than s.",
    pitfalls="Looking for t as a contiguous substring; trying to match t's suffix instead of its prefix.",
    solutions={
        "python": '''
def appendCharacters(s: str, t: str) -> int:
    j = 0
    for c in s:
        if j < len(t) and c == t[j]:
            j += 1
    return len(t) - j
''',
        "javascript": '''
function appendCharacters(s, t) {
    let j = 0;
    for (let i = 0; i < s.length && j < t.length; i++) {
        if (s[i] === t[j]) j++;
    }
    return t.length - j;
}
''',
        "java": '''
class Solution {
    public int appendCharacters(String s, String t) {
        int j = 0;
        for (int i = 0; i < s.length() && j < t.length(); i++) {
            if (s.charAt(i) == t.charAt(j)) j++;
        }
        return t.length() - j;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int appendCharacters(string s, string t) {
        size_t j = 0;
        for (size_t i = 0; i < s.size() && j < t.size(); i++) {
            if (s[i] == t[j]) j++;
        }
        return (int) (t.size() - j);
    }
};
''',
        "c": '''
int appendCharacters(char* s, char* t) {
    int j = 0;
    for (int i = 0; s[i] && t[j]; i++) {
        if (s[i] == t[j]) j++;
    }
    return (int) strlen(t) - j;
}
''',
        "go": '''
func appendCharacters(s string, t string) int {
    j := 0
    for i := 0; i < len(s) && j < len(t); i++ {
        if s[i] == t[j] {
            j++
        }
    }
    return len(t) - j
}
''',
        "csharp": '''
public class Solution {
    public int appendCharacters(string s, string t) {
        int j = 0;
        for (int i = 0; i < s.Length && j < t.Length; i++) {
            if (s[i] == t[j]) j++;
        }
        return t.Length - j;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Smallest String With A Given Numeric Value
# ---------------------------------------------------------------------------------------------

def _rand_smallest_value(rng):
    n = rng.randint(1, 60)
    return (n, rng.randint(n, 26 * n))


P(
    "Smallest String With A Given Numeric Value",
    difficulty="medium",
    tags=["String", "Greedy"],
    companies=["Amazon", "Microsoft"],
    description="""Give each lowercase letter a weight equal to its position in the alphabet: 'a' weighs 1, 'b' weighs 2, ..., 'z' weighs 26. The weight of a string is the sum of the weights of its letters; for example "dog" weighs 4 + 15 + 7 = 26.

Given two integers n and k, return the lexicographically smallest string of exactly n lowercase letters whose weight is exactly k. Such a string always exists for the given limits.

Constraints:
- 1 <= n <= 10^4
- n <= k <= 26 * n""",
    fn="getSmallestString",
    params=[("n", "int"), ("k", "int")],
    returns="str",
    examples=[(4, 30), (2, 3), (3, 78)],
    example_notes=[
        "\"aabz\" weighs 1 + 1 + 2 + 26 = 30, and no smaller 4-letter string has that weight.",
    ],
    cases=[(1, 1), (1, 26), (1, 13), (5, 5), (5, 130), (2, 27), (10, 100), (10000, 130000), (10000, 60000), (9999, 10024)],
    gen=_rand_smallest_value,
    hints=[
        "To be lexicographically small, early letters should be as small as possible, which pushes the weight towards the end.",
        "Fill the string from the right: each position takes the largest weight it can (at most 26) while leaving at least 1 for every position still to its left.",
    ],
    approach={
        "title": "Greedy From the Right",
        "pattern": "Greedy construction.",
        "intuition": "The smallest string keeps a long run of 'a's at the front. Equivalently, every position from the right takes as much weight as possible, because any weight left over must be placed further left and would make the string larger.",
        "algorithm": "For positions i = n - 1 down to 0: the i positions to the left need at least i in total, so put v = min(26, k - i) here, write letter v, and subtract v from k.",
        "complexity": "Time O(n), space O(n) for the answer.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="k = n (all 'a'); k = 26n (all 'z'); n = 1.",
    pitfalls="Filling from the left with the largest possible letter, which gives the largest string; forgetting to reserve 1 for each remaining position.",
    solutions={
        "python": '''
def getSmallestString(n: int, k: int) -> str:
    res = [""] * n
    for i in range(n - 1, -1, -1):
        v = min(26, k - i)  # the i letters to the left need at least i
        res[i] = chr(96 + v)
        k -= v
    return "".join(res)
''',
        "javascript": '''
function getSmallestString(n, k) {
    const res = new Array(n);
    for (let i = n - 1; i >= 0; i--) {
        const v = Math.min(26, k - i);
        res[i] = String.fromCharCode(96 + v);
        k -= v;
    }
    return res.join("");
}
''',
        "java": '''
class Solution {
    public String getSmallestString(int n, int k) {
        char[] res = new char[n];
        for (int i = n - 1; i >= 0; i--) {
            int v = Math.min(26, k - i);
            res[i] = (char) (96 + v);
            k -= v;
        }
        return new String(res);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string getSmallestString(int n, int k) {
        string res(n, 'a');
        for (int i = n - 1; i >= 0; i--) {
            int v = min(26, k - i);
            res[i] = (char) (96 + v);
            k -= v;
        }
        return res;
    }
};
''',
        "c": '''
char* getSmallestString(int n, int k) {
    char* res = malloc(n + 1);
    for (int i = n - 1; i >= 0; i--) {
        int v = k - i < 26 ? k - i : 26;
        res[i] = (char) (96 + v);
        k -= v;
    }
    res[n] = 0;
    return res;
}
''',
        "go": '''
func getSmallestString(n int, k int) string {
    res := make([]byte, n)
    for i := n - 1; i >= 0; i-- {
        v := k - i
        if v > 26 {
            v = 26
        }
        res[i] = byte(96 + v)
        k -= v
    }
    return string(res)
}
''',
        "csharp": '''
public class Solution {
    public string getSmallestString(int n, int k) {
        char[] res = new char[n];
        for (int i = n - 1; i >= 0; i--) {
            int v = Math.Min(26, k - i);
            res[i] = (char) (96 + v);
            k -= v;
        }
        return new string(res);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Lexicographically Smallest String After Applying Operations
# ---------------------------------------------------------------------------------------------

def _rand_lex_ops(rng):
    n = rng.randint(1, 15) * 2
    s = "".join(rng.choice("0123456789") for _ in range(n))
    return (s, rng.randint(1, 9), rng.randint(1, n - 1))


P(
    "Lexicographically Smallest String After Applying Operations",
    difficulty="medium",
    tags=["String", "Breadth-First Search", "Enumeration"],
    companies=["Google", "Amazon"],
    description="""You are given a string s of decimal digits with even length, and two integers a and b. You may apply the following two operations any number of times, in any order:

- Add: add a to every digit at an odd index of s (indices start at 0), wrapping around modulo 10. For example, with a = 7 the string "2846" becomes "2543".
- Rotate: move the last b characters to the front. For example, with b = 1 the string "2846" becomes "6284".

Return the lexicographically smallest string that can be obtained.

Constraints:
- 2 <= s.length <= 100, and s.length is even
- s contains only digits '0' to '9'
- 1 <= a <= 9
- 1 <= b <= s.length - 1""",
    fn="findLexSmallestString",
    params=[("s", "str"), ("a", "int"), ("b", "int")],
    returns="str",
    examples=[("7381", 4, 1), ("4096", 5, 2), ("11", 9, 1)],
    example_notes=[
        "With b = 1 the string can be rotated to any shift, and both even and odd positions can be changed.",
        "With b = 2 the digits at even indices never move to odd indices, so they can never be changed.",
    ],
    cases=[
        ("00", 1, 1), ("99", 5, 1), ("5525", 9, 2), ("43987654", 7, 3), ("0011", 4, 2), ("8888888888", 2, 4),
        ("".join(random.Random(6212).choice("0123456789") for _ in range(100)), 3, 7),
        ("".join(random.Random(6213).choice("0123456789") for _ in range(100)), 6, 50),
        ("".join(random.Random(6214).choice("0123456789") for _ in range(98)), 5, 35),
    ],
    gen=_rand_lex_ops,
    hints=[
        "Rotating by b repeatedly reaches exactly the rotations by multiples of gcd(b, n).",
        "Adding is applied to all odd positions at once, so only the number of additions modulo 10 matters. If b is odd, a rotation swaps parities, so the even positions can be shifted independently as well.",
        "For a fixed rotation, pick the shift for the even positions that makes the first digit smallest, then the shift for the odd positions that makes the second digit smallest.",
    ],
    approach={
        "title": "Enumerate Rotations, Choose Shifts Greedily",
        "pattern": "Enumeration of the reachable state space (BFS over all states also works).",
        "intuition": "Every reachable string is some rotation by a multiple of g = gcd(b, n), with the odd positions shifted by one common amount and, when b is odd, the even positions shifted by another common amount. Each shift changes all digits of its parity together, so the smallest choice is decided by the first digit of that parity.",
        "algorithm": "For start = 0, g, 2g, ...: let t be s rotated to begin at start. Choose ev (0..9) minimizing (t[0] + ev * a) % 10 if b is odd, else ev = 0; choose od minimizing (t[1] + od * a) % 10. Build the candidate and keep the smallest.",
        "complexity": "Time O(n^2 / g + 10n / g), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="b even (even positions are fixed); a = 5 (only two values per digit); every digit the same.",
    pitfalls="Assuming every rotation is reachable; assuming even positions can be changed when b is even; simulating operations without bounding the search.",
    solutions={
        "python": '''
def findLexSmallestString(s: str, a: int, b: int) -> str:
    n = len(s)
    g = gcd(b, n)

    def best_shift(d):
        return min(range(10), key=lambda m: (d + m * a) % 10)

    best = s
    for start in range(0, n, g):
        t = [int(c) for c in s[start:] + s[:start]]
        ev = best_shift(t[0]) if b % 2 else 0
        od = best_shift(t[1])
        cand = "".join(str((x + (od if i % 2 else ev) * a) % 10) for i, x in enumerate(t))
        if cand < best:
            best = cand
    return best
''',
        "javascript": '''
function findLexSmallestString(s, a, b) {
    const n = s.length;
    const gcdOf = (x, y) => (y === 0 ? x : gcdOf(y, x % y));
    const g = gcdOf(b, n);
    const bestShift = (d) => {
        let bm = 0;
        for (let m = 1; m < 10; m++) if ((d + m * a) % 10 < (d + bm * a) % 10) bm = m;
        return bm;
    };
    let best = s;
    for (let start = 0; start < n; start += g) {
        const t = s.slice(start) + s.slice(0, start);
        const ev = b % 2 ? bestShift(+t[0]) : 0;
        const od = bestShift(+t[1]);
        let cand = "";
        for (let i = 0; i < n; i++) cand += String((+t[i] + (i % 2 ? od : ev) * a) % 10);
        if (cand < best) best = cand;
    }
    return best;
}
''',
        "java": '''
class Solution {
    private int bestShift(int d, int a) {
        int bm = 0;
        for (int m = 1; m < 10; m++) if ((d + m * a) % 10 < (d + bm * a) % 10) bm = m;
        return bm;
    }

    public String findLexSmallestString(String s, int a, int b) {
        int n = s.length();
        int g = gcdOf(b, n);
        String best = s;
        char[] cand = new char[n];
        for (int start = 0; start < n; start += g) {
            String t = s.substring(start) + s.substring(0, start);
            int ev = b % 2 == 1 ? bestShift(t.charAt(0) - '0', a) : 0;
            int od = bestShift(t.charAt(1) - '0', a);
            for (int i = 0; i < n; i++) cand[i] = (char) ('0' + (t.charAt(i) - '0' + (i % 2 == 1 ? od : ev) * a) % 10);
            String c = new String(cand);
            if (c.compareTo(best) < 0) best = c;
        }
        return best;
    }

    private int gcdOf(int x, int y) {
        return y == 0 ? x : gcdOf(y, x % y);
    }
}
''',
        "cpp": '''
class Solution {
    static int bestShift(int d, int a) {
        int bm = 0;
        for (int m = 1; m < 10; m++) if ((d + m * a) % 10 < (d + bm * a) % 10) bm = m;
        return bm;
    }

public:
    string findLexSmallestString(string s, int a, int b) {
        int n = (int) s.size();
        int g = __gcd(b, n);
        string best = s;
        for (int start = 0; start < n; start += g) {
            string t = s.substr(start) + s.substr(0, start);
            int ev = b % 2 ? bestShift(t[0] - '0', a) : 0;
            int od = bestShift(t[1] - '0', a);
            for (int i = 0; i < n; i++) t[i] = (char) ('0' + (t[i] - '0' + (i % 2 ? od : ev) * a) % 10);
            if (t < best) best = t;
        }
        return best;
    }
};
''',
        "c": '''
static int bestShift(int d, int a) {
    int bm = 0;
    for (int m = 1; m < 10; m++) if ((d + m * a) % 10 < (d + bm * a) % 10) bm = m;
    return bm;
}

char* findLexSmallestString(char* s, int a, int b) {
    int n = (int) strlen(s);
    int g = b, y = n;
    while (y) { int r = g % y; g = y; y = r; }
    char* best = malloc(n + 1);
    char* t = malloc(n + 1);
    strcpy(best, s);
    for (int start = 0; start < n; start += g) {
        for (int i = 0; i < n; i++) t[i] = s[(start + i) % n];
        t[n] = 0;
        int ev = b % 2 ? bestShift(t[0] - '0', a) : 0;
        int od = bestShift(t[1] - '0', a);
        for (int i = 0; i < n; i++) t[i] = (char) ('0' + (t[i] - '0' + (i % 2 ? od : ev) * a) % 10);
        if (strcmp(t, best) < 0) strcpy(best, t);
    }
    free(t);
    return best;
}
''',
        "go": '''
func findLexSmallestString(s string, a int, b int) string {
    n := len(s)
    g, y := b, n
    for y != 0 {
        g, y = y, g%y
    }
    bestShift := func(d int) int {
        bm := 0
        for m := 1; m < 10; m++ {
            if (d+m*a)%10 < (d+bm*a)%10 {
                bm = m
            }
        }
        return bm
    }
    best := s
    t := make([]byte, n)
    for start := 0; start < n; start += g {
        for i := 0; i < n; i++ {
            t[i] = s[(start+i)%n]
        }
        ev := 0
        if b%2 == 1 {
            ev = bestShift(int(t[0] - '0'))
        }
        od := bestShift(int(t[1] - '0'))
        for i := 0; i < n; i++ {
            add := ev
            if i%2 == 1 {
                add = od
            }
            t[i] = byte('0' + (int(t[i]-'0')+add*a)%10)
        }
        if cand := string(t); cand < best {
            best = cand
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private static int BestShift(int d, int a) {
        int bm = 0;
        for (int m = 1; m < 10; m++) if ((d + m * a) % 10 < (d + bm * a) % 10) bm = m;
        return bm;
    }

    public string findLexSmallestString(string s, int a, int b) {
        int n = s.Length;
        int g = b, y = n;
        while (y != 0) { int r = g % y; g = y; y = r; }
        string best = s;
        char[] t = new char[n];
        for (int start = 0; start < n; start += g) {
            for (int i = 0; i < n; i++) t[i] = s[(start + i) % n];
            int ev = b % 2 == 1 ? BestShift(t[0] - '0', a) : 0;
            int od = BestShift(t[1] - '0', a);
            for (int i = 0; i < n; i++) t[i] = (char) ('0' + (t[i] - '0' + (i % 2 == 1 ? od : ev) * a) % 10);
            string cand = new string(t);
            if (string.CompareOrdinal(cand, best) < 0) best = cand;
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Construct K Palindrome Strings
# ---------------------------------------------------------------------------------------------

def _rand_k_palindromes(rng):
    alpha = rng.choice(["ab", "abc", "abcdefgh", "abcdefghijklmnopqrstuvwxyz"])
    s = _rand_word(rng, alpha, 1, 40)
    odd = sum(1 for c in set(s) if s.count(c) % 2)
    k = rng.choice([rng.randint(1, len(s) + 3), max(1, odd), max(1, odd - 1), odd + 1, len(s), len(s) + 1])
    return (s, max(1, k))


P(
    "Construct K Palindrome Strings",
    difficulty="medium",
    tags=["Hash Table", "String", "Greedy", "Counting"],
    companies=["Uber", "Amazon"],
    description="""You are given a lowercase string s and an integer k. Decide whether all the letters of s can be split into exactly k non-empty palindromes: every letter of s must be used exactly once, the letters may be rearranged freely, and each of the k strings must read the same forwards and backwards.

Return true if this is possible, otherwise false.

Constraints:
- 1 <= s.length <= 10^4
- s contains only lowercase English letters.
- 1 <= k <= 10^5""",
    fn="canConstruct",
    params=[("s", "str"), ("k", "int")],
    returns="bool",
    examples=[("racecar", 3), ("abc", 2), ("ab", 5)],
    example_notes=[
        "One possible split is \"rar\", \"cec\" and \"a\".",
        "Each of 'a', 'b', 'c' occurs an odd number of times, and a palindrome can hold at most one odd-count letter in its middle.",
        "Five non-empty strings need at least five letters.",
    ],
    cases=[("a", 1), ("a", 2), ("aa", 1), ("aa", 2), ("abcd", 4), ("abcd", 3), ("zzzzzz", 6), ("aabbccd", 1), ("aabbccde", 1),
           ("".join(random.Random(6215).choice("abcdefghijklmnopqrstuvwxyz") for _ in range(10000)), 20),
           ("".join(random.Random(6216).choice("abcdefghijklmnopqrstuvwxyz") for _ in range(10000)), 100000)],
    gen=_rand_k_palindromes,
    hints=[
        "A palindrome can contain at most one letter that appears an odd number of times in it.",
        "So you need at least as many palindromes as there are letters with an odd count in s, and you cannot have more palindromes than letters.",
        "Show that any k between those two bounds works.",
    ],
    approach={
        "title": "Count Odd Letters",
        "pattern": "Counting / parity argument.",
        "intuition": "Each letter with an odd count needs the middle of its own palindrome, so at least odd palindromes are needed. Conversely, starting from odd palindromes (each built around one odd letter, with the pairs spread around), you can split off pairs or single letters to create more palindromes until every letter stands alone.",
        "algorithm": "Count how many letters appear an odd number of times. Return odd <= k <= len(s).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k larger than the length; every letter with an even count (any k from 1 to n works); k equal to the length.",
    pitfalls="Forgetting the upper bound k <= len(s); thinking that k must equal the number of odd letters.",
    solutions={
        "python": '''
def canConstruct(s: str, k: int) -> bool:
    odd = sum(1 for c in Counter(s).values() if c % 2)
    return odd <= k <= len(s)
''',
        "javascript": '''
function canConstruct(s, k) {
    const cnt = new Array(26).fill(0);
    for (let i = 0; i < s.length; i++) cnt[s.charCodeAt(i) - 97]++;
    const odd = cnt.filter((c) => c % 2 === 1).length;
    return odd <= k && k <= s.length;
}
''',
        "java": '''
class Solution {
    public boolean canConstruct(String s, int k) {
        int[] cnt = new int[26];
        for (char c : s.toCharArray()) cnt[c - 'a']++;
        int odd = 0;
        for (int c : cnt) odd += c % 2;
        return odd <= k && k <= s.length();
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool canConstruct(string s, int k) {
        int cnt[26] = {0};
        for (char c : s) cnt[c - 'a']++;
        int odd = 0;
        for (int c : cnt) odd += c % 2;
        return odd <= k && k <= (int) s.size();
    }
};
''',
        "c": '''
bool canConstruct(char* s, int k) {
    int cnt[26] = {0};
    int n = 0;
    for (; s[n]; n++) cnt[s[n] - 'a']++;
    int odd = 0;
    for (int c = 0; c < 26; c++) odd += cnt[c] % 2;
    return odd <= k && k <= n;
}
''',
        "go": '''
func canConstruct(s string, k int) bool {
    var cnt [26]int
    for i := 0; i < len(s); i++ {
        cnt[s[i]-'a']++
    }
    odd := 0
    for _, c := range cnt {
        odd += c % 2
    }
    return odd <= k && k <= len(s)
}
''',
        "csharp": '''
public class Solution {
    public bool canConstruct(string s, int k) {
        int[] cnt = new int[26];
        foreach (char c in s) cnt[c - 'a']++;
        int odd = 0;
        foreach (int c in cnt) odd += c % 2;
        return odd <= k && k <= s.Length;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Palindrome Pairs
# ---------------------------------------------------------------------------------------------

def _rand_pal_pairs(rng):
    alpha = rng.choice(["ab", "abc", "xyz"])
    words = set()
    target = rng.randint(1, 25)
    while len(words) < target:
        w = _rand_word(rng, alpha, 1, 5)
        words.add(w)
        if rng.random() < 0.3:
            words.add(w[::-1])
    words = sorted(words)
    rng.shuffle(words)
    return (words,)


def _big_pal_pairs():
    rng = random.Random(6217)
    words = set()
    while len(words) < 1000:
        w = _rand_word(rng, "abc", 1, 8)
        words.add(w)
        if rng.random() < 0.2:
            words.add(w[::-1])
    words = sorted(words)
    rng.shuffle(words)
    return (words,)


P(
    "Palindrome Pairs",
    difficulty="hard",
    tags=["Array", "Hash Table", "String", "Trie"],
    companies=["Airbnb", "Google", "Amazon"],
    description="""You are given an array words of distinct, non-empty lowercase words (0-indexed). Find every ordered pair of indices (i, j) with i != j such that the concatenation words[i] + words[j] is a palindrome (it reads the same forwards and backwards).

Return all such pairs as rows [i, j]. The order of the rows does not matter, but inside a row i comes first. If there is no such pair, return an empty list.

Constraints:
- 1 <= words.length <= 1000
- 1 <= words[i].length <= 12
- words[i] contains only lowercase English letters, and all words are distinct.""",
    fn="palindromePairs",
    params=[("words", "str[]")],
    returns="int[][]",
    canon="rows",
    examples=[(["bat", "tab", "cat"],), (["race", "car", "ecar", "a"],), (["xy", "z"],)],
    example_notes=[
        "\"battab\" and \"tabbat\" are palindromes.",
        "\"race\" + \"car\" gives \"racecar\"; \"race\" and \"ecar\" work in both orders.",
    ],
    cases=[
        (["a"],), (["a", "b"],), (["a", "aa", "aaa"],), (["ab", "ba", "aba", "b"],), (["abc", "cba", "c", "ab"],),
        (["lls", "s", "sssll", "abcd", "dcba"],), (["xyz", "zyx", "yx", "x", "zz"],),
        _big_pal_pairs(),
    ],
    gen=_rand_pal_pairs,
    hints=[
        "Checking all pairs costs O(n^2 * L). Instead, for each word, ask which partner words could complete it.",
        "Split a word w into a prefix and a suffix. If the prefix is a palindrome, then reverse(suffix) + w is a palindrome. If the suffix is a palindrome, then w + reverse(prefix) is a palindrome.",
        "Store every word's index in a hash map, and look up reverse(suffix) and reverse(prefix) for each of the L + 1 split points. Take care not to report the same pair twice.",
    ],
    approach={
        "title": "Split Each Word and Look Up the Reversed Part",
        "pattern": "Hash map of words + palindrome checks on prefixes and suffixes (a trie of reversed words also works).",
        "intuition": "In a palindrome A + B with |A| >= |B|, A starts with reverse(B) and the rest of A is a palindrome; symmetrically when B is the longer one. So every valid pair is found by cutting one of the two words into a palindromic piece and a piece whose reverse is the other word.",
        "algorithm": "Map each word to its index. For each word w at index i and each cut j from 0 to len(w): let pre = w[:j], suf = w[j:]. If pre is a palindrome and reverse(suf) is a word k != i, add [k, i]. If j < len(w) and suf is a palindrome and reverse(pre) is a word k != i, add [i, k]. The j < len(w) condition prevents counting a pair of mutually reversed words twice.",
        "complexity": "Time O(n * L^2), space O(n * L).",
        "time": "O(n * L^2)",
        "space": "O(n * L)",
    },
    edge_cases="Two words that are reverses of each other (both orders count); one-letter words; a palindromic word with a one-letter word equal to its first letter; no pairs at all.",
    pitfalls="Reporting [i, i]; reporting the same pair twice when the two words have equal length; reversing the wrong half.",
    solutions={
        "python": '''
def palindromePairs(words: List[str]) -> List[List[int]]:
    index = {w: i for i, w in enumerate(words)}
    out = []
    for i, w in enumerate(words):
        for j in range(len(w) + 1):
            pre, suf = w[:j], w[j:]
            if pre == pre[::-1]:
                k = index.get(suf[::-1])
                if k is not None and k != i:
                    out.append([k, i])
            if j < len(w) and suf == suf[::-1]:
                k = index.get(pre[::-1])
                if k is not None and k != i:
                    out.append([i, k])
    return out
''',
        "javascript": '''
function palindromePairs(words) {
    const index = new Map(words.map((w, i) => [w, i]));
    const isPal = (s, lo, hi) => {
        for (hi--; lo < hi; lo++, hi--) if (s[lo] !== s[hi]) return false;
        return true;
    };
    const rev = (s) => s.split("").reverse().join("");
    const out = [];
    words.forEach((w, i) => {
        const n = w.length;
        for (let j = 0; j <= n; j++) {
            if (isPal(w, 0, j)) {
                const k = index.get(rev(w.slice(j)));
                if (k !== undefined && k !== i) out.push([k, i]);
            }
            if (j < n && isPal(w, j, n)) {
                const k = index.get(rev(w.slice(0, j)));
                if (k !== undefined && k !== i) out.push([i, k]);
            }
        }
    });
    return out;
}
''',
        "java": '''
class Solution {
    private static boolean isPal(String s, int lo, int hi) {
        for (hi--; lo < hi; lo++, hi--) if (s.charAt(lo) != s.charAt(hi)) return false;
        return true;
    }

    public int[][] palindromePairs(String[] words) {
        Map<String, Integer> index = new HashMap<>();
        for (int i = 0; i < words.length; i++) index.put(words[i], i);
        List<int[]> out = new ArrayList<>();
        for (int i = 0; i < words.length; i++) {
            String w = words[i];
            int n = w.length();
            for (int j = 0; j <= n; j++) {
                if (isPal(w, 0, j)) {
                    Integer k = index.get(new StringBuilder(w.substring(j)).reverse().toString());
                    if (k != null && k != i) out.add(new int[]{k, i});
                }
                if (j < n && isPal(w, j, n)) {
                    Integer k = index.get(new StringBuilder(w.substring(0, j)).reverse().toString());
                    if (k != null && k != i) out.add(new int[]{i, k});
                }
            }
        }
        return out.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
    static bool isPal(const string& s, int lo, int hi) {
        for (hi--; lo < hi; lo++, hi--) if (s[lo] != s[hi]) return false;
        return true;
    }

public:
    vector<vector<int>> palindromePairs(vector<string>& words) {
        unordered_map<string, int> index;
        for (int i = 0; i < (int) words.size(); i++) index[words[i]] = i;
        vector<vector<int>> out;
        for (int i = 0; i < (int) words.size(); i++) {
            const string& w = words[i];
            int n = (int) w.size();
            for (int j = 0; j <= n; j++) {
                if (isPal(w, 0, j)) {
                    string r(w.rbegin(), w.rend() - j);  // reverse of w[j:]
                    auto it = index.find(r);
                    if (it != index.end() && it->second != i) out.push_back({it->second, i});
                }
                if (j < n && isPal(w, j, n)) {
                    string r(w.rend() - j, w.rend());  // reverse of w[:j]
                    auto it = index.find(r);
                    if (it != index.end() && it->second != i) out.push_back({i, it->second});
                }
            }
        }
        return out;
    }
};
''',
        "c": '''
typedef struct { char* key; int idx; } PairEntry;

static int cmpPairEntry(const void* a, const void* b) {
    return strcmp(((const PairEntry*) a)->key, ((const PairEntry*) b)->key);
}

static int lookupWord(const PairEntry* arr, int n, const char* key) {
    int lo = 0, hi = n - 1;
    while (lo <= hi) {
        int mid = (lo + hi) / 2;
        int c = strcmp(arr[mid].key, key);
        if (c == 0) return arr[mid].idx;
        if (c < 0) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}

static bool isPal(const char* s, int lo, int hi) {
    for (hi--; lo < hi; lo++, hi--) if (s[lo] != s[hi]) return false;
    return true;
}

/* Reverse of s[lo..hi) into buf. */
static void reversedPart(const char* s, int lo, int hi, char* buf) {
    int k = 0;
    for (int p = hi - 1; p >= lo; p--) buf[k++] = s[p];
    buf[k] = 0;
}

static int** g_rows;
static int g_count, g_cap;

static void addPair(int x, int y) {
    if (g_count == g_cap) {
        g_cap *= 2;
        g_rows = realloc(g_rows, sizeof(int*) * g_cap);
    }
    int* row = malloc(sizeof(int) * 2);
    row[0] = x;
    row[1] = y;
    g_rows[g_count++] = row;
}

int** palindromePairs(char** words, int wordsSize, int* returnSize, int** returnColumnSizes) {
    PairEntry* arr = malloc(sizeof(PairEntry) * wordsSize);
    for (int i = 0; i < wordsSize; i++) {
        arr[i].key = words[i];
        arr[i].idx = i;
    }
    qsort(arr, wordsSize, sizeof(PairEntry), cmpPairEntry);
    g_cap = 16;
    g_count = 0;
    g_rows = malloc(sizeof(int*) * g_cap);
    char buf[64];
    for (int i = 0; i < wordsSize; i++) {
        const char* w = words[i];
        int n = (int) strlen(w);
        for (int j = 0; j <= n; j++) {
            if (isPal(w, 0, j)) {
                reversedPart(w, j, n, buf);
                int k = lookupWord(arr, wordsSize, buf);
                if (k >= 0 && k != i) addPair(k, i);
            }
            if (j < n && isPal(w, j, n)) {
                reversedPart(w, 0, j, buf);
                int k = lookupWord(arr, wordsSize, buf);
                if (k >= 0 && k != i) addPair(i, k);
            }
        }
    }
    free(arr);
    int* cols = malloc(sizeof(int) * (g_count > 0 ? g_count : 1));
    for (int i = 0; i < g_count; i++) cols[i] = 2;
    *returnSize = g_count;
    *returnColumnSizes = cols;
    return g_rows;
}
''',
        "go": '''
func palindromePairs(words []string) [][]int {
    index := make(map[string]int, len(words))
    for i, w := range words {
        index[w] = i
    }
    isPal := func(s string, lo, hi int) bool {
        for hi--; lo < hi; lo, hi = lo+1, hi-1 {
            if s[lo] != s[hi] {
                return false
            }
        }
        return true
    }
    rev := func(s string) string {
        b := []byte(s)
        for l, r := 0, len(b)-1; l < r; l, r = l+1, r-1 {
            b[l], b[r] = b[r], b[l]
        }
        return string(b)
    }
    out := [][]int{}
    for i, w := range words {
        n := len(w)
        for j := 0; j <= n; j++ {
            if isPal(w, 0, j) {
                if k, ok := index[rev(w[j:])]; ok && k != i {
                    out = append(out, []int{k, i})
                }
            }
            if j < n && isPal(w, j, n) {
                if k, ok := index[rev(w[:j])]; ok && k != i {
                    out = append(out, []int{i, k})
                }
            }
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    private static bool IsPal(string s, int lo, int hi) {
        for (hi--; lo < hi; lo++, hi--) if (s[lo] != s[hi]) return false;
        return true;
    }

    private static string Rev(string s) {
        char[] b = s.ToCharArray();
        Array.Reverse(b);
        return new string(b);
    }

    public int[][] palindromePairs(string[] words) {
        var index = new Dictionary<string, int>();
        for (int i = 0; i < words.Length; i++) index[words[i]] = i;
        var result = new List<int[]>();
        for (int i = 0; i < words.Length; i++) {
            string w = words[i];
            int n = w.Length;
            for (int j = 0; j <= n; j++) {
                if (IsPal(w, 0, j) && index.TryGetValue(Rev(w.Substring(j)), out int k) && k != i) {
                    result.Add(new[] { k, i });
                }
                if (j < n && IsPal(w, j, n) && index.TryGetValue(Rev(w.Substring(0, j)), out int m) && m != i) {
                    result.Add(new[] { i, m });
                }
            }
        }
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sentence Similarity III
# ---------------------------------------------------------------------------------------------

_SIM_VOCAB = ["Go", "go", "now", "Now", "we", "run", "far", "a", "A", "the", "sun"]


def _rand_similarity(rng):
    base = [rng.choice(_SIM_VOCAB) for _ in range(rng.randint(1, 8))]
    r = rng.random()
    if r < 0.5:
        # Insert a block of words at a random gap: always similar.
        pos = rng.randint(0, len(base))
        other = base[:pos] + [rng.choice(_SIM_VOCAB) for _ in range(rng.randint(1, 5))] + base[pos:]
    elif r < 0.8:
        other = list(base)
        other[rng.randrange(len(other))] = rng.choice(_SIM_VOCAB)
        if rng.random() < 0.5:
            other.insert(rng.randint(0, len(other)), rng.choice(_SIM_VOCAB))
    else:
        other = [rng.choice(_SIM_VOCAB) for _ in range(rng.randint(1, 8))]
    pair = [" ".join(base), " ".join(other)]
    rng.shuffle(pair)
    return tuple(pair)


def _big_similarity():
    rng = random.Random(6218)
    base = [rng.choice(_SIM_VOCAB) for _ in range(3000)]
    other = base[:1700] + ["Extra"] * 500 + base[1700:]
    return (" ".join(base), " ".join(other))


P(
    "Sentence Similarity III",
    difficulty="medium",
    tags=["Array", "Two Pointers", "String"],
    companies=["Google", "Amazon"],
    description="""A sentence is a list of words separated by single spaces, with no leading or trailing spaces; each word consists of English letters only (case matters).

Two sentences are called similar if one of them can be turned into the other by inserting one (possibly empty) block of consecutive words at a single place: at the start, at the end, or between two of its words. Inserted words must be separated from their neighbours by spaces, so a word can never be extended letter by letter.

Given sentence1 and sentence2, return true if they are similar, otherwise false.

Constraints:
- 1 <= sentence1.length, sentence2.length <= 2 * 10^4
- Both sentences follow the format above.""",
    fn="areSentencesSimilar",
    params=[("sentence1", "str"), ("sentence2", "str")],
    returns="bool",
    examples=[("I really like green tea", "I like tea"), ("Good night", "night Good"), ("Bye", "Bye now")],
    example_notes=[
        "Inserting a single block cannot fix two gaps: \"I like tea\" would need words inserted before \"like\" and before \"tea\".",
        "Both orderings of the same words are not similar: insertion cannot reorder words.",
        "Insert \"now\" at the end.",
    ],
    cases=[
        ("A", "A"), ("A", "a"), ("A", "A B"), ("B", "A B"), ("A B", "A C B"), ("A B", "A C D B"), ("A B", "B A"),
        ("Hel", "Hel lo"), ("Hello", "Hel lo"), ("a a a", "a"), ("x y z", "x z y"), ("of the", "of of the the"),
        _big_similarity(),
    ],
    gen=_rand_similarity,
    hints=[
        "Let the shorter sentence be A and the longer one B. A must be split into a part that is a prefix of B and a part that is a suffix of B.",
        "Count how many words match from the front, then how many of the remaining words of A match from the back.",
        "They are similar exactly when these two counts together cover all of A.",
    ],
    approach={
        "title": "Match Prefix and Suffix Words",
        "pattern": "Two pointers on word arrays.",
        "intuition": "Inserting one block into the shorter sentence keeps its words in two pieces: the front piece stays a prefix of the longer sentence and the back piece stays a suffix. Taking the longest matching prefix first can never hurt, since whatever it does not cover must be matched by the suffix anyway.",
        "algorithm": "Split both sentences into words; let a be the shorter list and b the longer. Advance i while a[i] == b[i]. Then advance j while j < len(a) - i and a[len(a)-1-j] == b[len(b)-1-j]. Return i + j == len(a).",
        "complexity": "Time O(n + m), space O(n + m) for the word lists.",
        "time": "O(n + m)",
        "space": "O(n + m)",
    },
    edge_cases="Equal sentences; a one-word sentence matching the first or the last word; repeated words where prefix and suffix matches could overlap.",
    pitfalls="Comparing characters instead of whole words (\"Hel\" is not a prefix word of \"Hello\"); letting the prefix and suffix matches overlap and count words twice.",
    solutions={
        "python": '''
def areSentencesSimilar(sentence1: str, sentence2: str) -> bool:
    a, b = sentence1.split(" "), sentence2.split(" ")
    if len(a) > len(b):
        a, b = b, a
    i = 0
    while i < len(a) and a[i] == b[i]:
        i += 1
    j = 0
    while j < len(a) - i and a[-1 - j] == b[-1 - j]:
        j += 1
    return i + j == len(a)
''',
        "javascript": '''
function areSentencesSimilar(sentence1, sentence2) {
    let a = sentence1.split(" "), b = sentence2.split(" ");
    if (a.length > b.length) [a, b] = [b, a];
    let i = 0;
    while (i < a.length && a[i] === b[i]) i++;
    let j = 0;
    while (j < a.length - i && a[a.length - 1 - j] === b[b.length - 1 - j]) j++;
    return i + j === a.length;
}
''',
        "java": '''
class Solution {
    public boolean areSentencesSimilar(String sentence1, String sentence2) {
        String[] a = sentence1.split(" "), b = sentence2.split(" ");
        if (a.length > b.length) { String[] t = a; a = b; b = t; }
        int i = 0;
        while (i < a.length && a[i].equals(b[i])) i++;
        int j = 0;
        while (j < a.length - i && a[a.length - 1 - j].equals(b[b.length - 1 - j])) j++;
        return i + j == a.length;
    }
}
''',
        "cpp": '''
class Solution {
    static vector<string> splitWords(const string& s) {
        vector<string> out;
        stringstream ss(s);
        string w;
        while (ss >> w) out.push_back(w);
        return out;
    }

public:
    bool areSentencesSimilar(string sentence1, string sentence2) {
        vector<string> a = splitWords(sentence1), b = splitWords(sentence2);
        if (a.size() > b.size()) swap(a, b);
        size_t i = 0;
        while (i < a.size() && a[i] == b[i]) i++;
        size_t j = 0;
        while (j < a.size() - i && a[a.size() - 1 - j] == b[b.size() - 1 - j]) j++;
        return i + j == a.size();
    }
};
''',
        "c": '''
/* Copies s and splits the copy in place; *count receives the number of words. */
static char** splitWords(const char* s, int* count, char** storage) {
    int n = (int) strlen(s);
    char* copy = malloc(n + 1);
    strcpy(copy, s);
    char** words = malloc(sizeof(char*) * (n / 2 + 2));
    int k = 0;
    words[k++] = copy;
    for (int i = 0; i < n; i++) {
        if (copy[i] == ' ') {
            copy[i] = 0;
            words[k++] = copy + i + 1;
        }
    }
    *count = k;
    *storage = copy;
    return words;
}

bool areSentencesSimilar(char* sentence1, char* sentence2) {
    int na, nb;
    char *sa, *sb;
    char** a = splitWords(sentence1, &na, &sa);
    char** b = splitWords(sentence2, &nb, &sb);
    char** x = a;
    char** y = b;
    int nx = na, ny = nb;
    if (nx > ny) { x = b; y = a; nx = nb; ny = na; }
    int i = 0;
    while (i < nx && strcmp(x[i], y[i]) == 0) i++;
    int j = 0;
    while (j < nx - i && strcmp(x[nx - 1 - j], y[ny - 1 - j]) == 0) j++;
    bool ok = i + j == nx;
    free(a);
    free(b);
    free(sa);
    free(sb);
    return ok;
}
''',
        "go": '''
import "strings"

func areSentencesSimilar(sentence1 string, sentence2 string) bool {
    a, b := strings.Split(sentence1, " "), strings.Split(sentence2, " ")
    if len(a) > len(b) {
        a, b = b, a
    }
    i := 0
    for i < len(a) && a[i] == b[i] {
        i++
    }
    j := 0
    for j < len(a)-i && a[len(a)-1-j] == b[len(b)-1-j] {
        j++
    }
    return i+j == len(a)
}
''',
        "csharp": '''
public class Solution {
    public bool areSentencesSimilar(string sentence1, string sentence2) {
        string[] a = sentence1.Split(' '), b = sentence2.Split(' ');
        if (a.Length > b.Length) { var t = a; a = b; b = t; }
        int i = 0;
        while (i < a.Length && a[i] == b[i]) i++;
        int j = 0;
        while (j < a.Length - i && a[a.Length - 1 - j] == b[b.Length - 1 - j]) j++;
        return i + j == a.Length;
    }
}
''',
    },
)
