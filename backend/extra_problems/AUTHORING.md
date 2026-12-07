# Writing a batch of problems

Each `batch_NN_<theme>.py` in this folder registers problems with `P(...)` from `extra_problems/__init__.py`.
One spec gives the problem page, test cases, hints, Solution tab and the judge drivers for Python,
JavaScript/TypeScript, Java, C++, C, Go and C#. Read `__init__.py` (types and formats in its docstring) and
copy the style of `batch_00_pilot.py` exactly.

## Rules

1. **Original wording.** Write every statement, example and hint in your own words, with your own example
   values. Do not copy text from LeetCode or any other site. Titles are fine as given.
2. **One correct output per input.** If the classic problem accepts several answers, either use
   `canon="sort"` / `canon="rows"` (+ `sort_inner=True`), or define a unique answer in the statement
   (e.g. "return the smallest index", "lexicographically smallest order", "choose the lower middle").
   Problems that modify the input in place return the result instead (say so in the statement).
3. **Types only from the list:** `int, long, bool, str, int[], str[], int[][], TreeNode, ListNode` for
   parameters, plus `double` for returns. A character grid is a `str[]` of row strings. Strings are one
   line, non-empty, with no leading/trailing spaces; `str[]` words contain no spaces. If the classic
   problem uses an empty string or a list of string lists, change the I/O in the statement (e.g. return
   "-" for "nothing", or join a partition into one string with "|" and return `str[]`).
   Values must fit the types: `int` is 32-bit in every language; use `long` when sums/products can exceed it.
4. **Signature.** `fn` is lowerCamelCase and is the same name in every language. Parameter names are
   lowerCamelCase, descriptive (`nums`, `target`, `root`, `grid`, `words`).
5. **Solutions in all 7 languages** (`python, javascript, java, cpp, c, go, csharp`) in exactly the
   generated signature — look at the pilot:
   - Python: top-level `def fn(...)` with type hints (`List`, `Optional`, `TreeNode`, `ListNode` are provided).
   - JavaScript: top-level `function fn(...)`.
   - Java: `class Solution { public <ret> fn(...) }`; `java.util.*` and `java.util.stream.*` are imported.
     Arrays: `int[]`, `String[]`, `int[][]` (not Lists). `TreeNode`/`ListNode` fields: `val, left, right, next`.
   - C++: `class Solution { public: ... }`; all std headers + `using namespace std` provided. Array params are
     `vector<int>&`, `vector<string>&`, `vector<vector<int>>&`; returns are values.
   - C: plain function. `int[]` param -> `int* nums, int numsSize`; `str[]` -> `char** words, int wordsSize`;
     `int[][]` -> `int** grid, int gridSize, int* gridColSize`; `str` -> `char*`. Returning `int[]`/`str[]`
     adds `int* returnSize`; `int[][]` adds `int* returnSize, int** returnColumnSizes`. Return malloc'd memory.
     `struct TreeNode { int val; struct TreeNode *left, *right; }`, `struct ListNode { int val; struct ListNode *next; }`.
     stdio, stdlib, string, stdbool, stdint, limits and ctype are included; put any other `#include`
     (e.g. `<math.h>`) at the top of the solution. Mark helper functions `static`.
   - Go: `func fn(...)`; `long` is `int`. You may start the solution with `import "sort"` etc.
     `TreeNode{Val, Left, Right}`, `ListNode{Val, Next}`.
   - C#: `public class Solution { public <ret> fn(...) }` (lowerCamelCase method name, same as `fn`).
     `TreeNode`/`ListNode` fields are lowercase `val, left, right, next`. `System`, `System.Linq` and
     `System.Collections.Generic` are imported; put other `using` lines at the top of the solution.
   Write clean, idiomatic, efficient (optimal-approach) code with short comments only where useful.
6. **Tests.** 2-3 `examples` (visible, small, different), several hand-picked `cases` (edge cases: minimum
   size, all equal, negatives, maximum values, ...) and a `gen(rng)` that produces varied random inputs
   (use only `rng`, never the global `random`). There must be at least 20 distinct hidden cases, so the
   input space has to be big enough; include at least one larger case (hundreds to a few thousand elements)
   but keep every input under 60,000 characters and every reference run fast.
   Expected outputs are computed from the Python solution, so it must be correct: double-check it.
7. **Statement content:** what is given, what to return, the I/O rules from rule 3 if any, and a
   `Constraints:` list that matches what `gen` produces. Do not write the examples into the description —
   they are generated from `examples` (use `example_notes` for a short explanation when helpful).
8. **Hints** (2-3, progressive, no code) and **approach** dict: `title, pattern, intuition, algorithm,
   complexity, time, space`; plus `edge_cases` and `pitfalls` strings.
9. Fill `difficulty`, `tags` (Title Case, e.g. "Array", "Hash Table", "Two Pointers", "Dynamic Programming")
   and 1-3 `companies`.

## Verify

From `backend/`:

    /Users/manideep.laxmishetty/.pyenv/versions/3.11.9/bin/python3 scripts/verify_extra_problems.py --module batch_NN_<theme>

It builds the test cases, then runs every language's solution on every case inside the real judge
containers (at most two containers at a time across all processes; just wait). Use
`--titles "A,B" --langs go,c` to rerun a subset. Fix until it prints `N/N problems pass`. If a problem
cannot be made to work, delete it from the batch and say why.
