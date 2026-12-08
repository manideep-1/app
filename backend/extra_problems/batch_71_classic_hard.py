"""Batch 71: classic hard problems (number theory, geometry, union-find, greedy counting)."""
import random

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Reaching Points
# ---------------------------------------------------------------------------------------------

def _rand_reach(rng):
    lim = rng.choice([50, 1000, 10**6])
    sx, sy = rng.randint(1, lim), rng.randint(1, lim)
    x, y = sx, sy
    for _ in range(rng.randint(0, 30)):
        times = rng.choice([1, 1, 2, 3, rng.randint(1, 10**5)])
        if rng.random() < 0.5:
            nx, ny = x, y + times * x
        else:
            nx, ny = x + times * y, y
        if max(nx, ny) > 10**9:
            break
        x, y = nx, ny
    mode = rng.random()
    if mode < 0.5:
        return (sx, sy, x, y)
    if mode < 0.8:
        dx, dy = rng.choice([(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1)])
        return (sx, sy, max(1, min(10**9, x + dx)), max(1, min(10**9, y + dy)))
    return (sx, sy, rng.randint(1, 10**9), rng.randint(1, 10**9))


P(
    "Reaching Points",
    difficulty="hard",
    tags=["Math"],
    companies=["Google", "Amazon", "Coinbase"],
    description="""A point (x, y) with positive integer coordinates may be changed by one move into either (x, x + y) or (x + y, y): one coordinate is replaced by the sum of both.

Given a start point (sx, sy) and a target point (tx, ty), return true if some sequence of zero or more moves turns the start point into the target point, and false otherwise.

Constraints:
- 1 <= sx, sy, tx, ty <= 10^9""",
    fn="reachingPoints",
    params=[("sx", "int"), ("sy", "int"), ("tx", "int"), ("ty", "int")],
    returns="bool",
    examples=[(2, 3, 7, 5), (1, 2, 4, 4), (6, 6, 6, 6)],
    example_notes=[
        "(2, 3) -> (2, 5) -> (7, 5).",
        "Both coordinates only grow and a move never makes them equal again, so (4, 4) cannot be produced.",
        "Zero moves are allowed.",
    ],
    cases=[
        (1, 1, 1, 1), (1, 1, 10**9, 1), (1, 1, 1, 10**9), (1, 1, 10**9, 10**9), (3, 7, 3, 999999997),
        (3, 7, 3, 999999998), (9, 5, 12, 8), (1, 1, 2, 2), (5, 2, 1000000000, 2), (35, 13, 455955547, 420098884),
        (1, 1, 999999937, 999999929), (10**9, 10**9, 10**9, 10**9), (2, 1, 1, 2),
    ],
    gen=_rand_reach,
    hints=[
        "Going forward branches twice per move. Going backwards does not: from (tx, ty) with tx > ty, the previous point must have been (tx - ty, ty).",
        "Subtracting the smaller coordinate one step at a time is too slow when one coordinate is much larger. Many subtractions in a row are a single modulo.",
        "Stop reducing a coordinate as soon as the other one has already reached its start value: then only check that the difference is a multiple of it.",
    ],
    approach={
        "title": "Work Backwards with Modulo",
        "pattern": "Reverse simulation: each point has a unique predecessor, so walk from the target down to the start.",
        "intuition": "If tx > ty the last move must have added ty to the x coordinate, so the predecessor is (tx - ty, ty). Repeating that while tx stays larger is tx % ty. When one coordinate already equals its start value, the other must shrink to its start by subtracting that fixed value, so a divisibility test finishes the job.",
        "algorithm": "While tx >= sx, ty >= sy and tx != ty: if tx > ty, then if ty > sy set tx %= ty, otherwise return (tx - sx) % ty == 0; symmetric when ty > tx. After the loop return tx == sx and ty == sy.",
        "complexity": "Each modulo step at least halves the larger coordinate, like Euclid's algorithm.",
        "time": "O(log(max(tx, ty)))",
        "space": "O(1)",
    },
    edge_cases="Start equals target; target with equal coordinates (only reachable with zero moves); one coordinate already matching the start; very lopsided targets such as (10^9, 1).",
    pitfalls="Subtracting one step at a time (time limit on lopsided inputs); taking the modulo when the smaller coordinate already equals its start value, which overshoots below the start.",
    solutions={
        "python": '''
def reachingPoints(sx: int, sy: int, tx: int, ty: int) -> bool:
    while tx >= sx and ty >= sy and tx != ty:
        if tx > ty:
            if ty > sy:
                tx %= ty
            else:
                return (tx - sx) % ty == 0
        else:
            if tx > sx:
                ty %= tx
            else:
                return (ty - sy) % tx == 0
    return tx == sx and ty == sy
''',
        "javascript": '''
function reachingPoints(sx, sy, tx, ty) {
    while (tx >= sx && ty >= sy && tx !== ty) {
        if (tx > ty) {
            if (ty > sy) tx %= ty;
            else return (tx - sx) % ty === 0;
        } else {
            if (tx > sx) ty %= tx;
            else return (ty - sy) % tx === 0;
        }
    }
    return tx === sx && ty === sy;
}
''',
        "java": '''
class Solution {
    public boolean reachingPoints(int sx, int sy, int tx, int ty) {
        while (tx >= sx && ty >= sy && tx != ty) {
            if (tx > ty) {
                if (ty > sy) tx %= ty;
                else return (tx - sx) % ty == 0;
            } else {
                if (tx > sx) ty %= tx;
                else return (ty - sy) % tx == 0;
            }
        }
        return tx == sx && ty == sy;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool reachingPoints(int sx, int sy, int tx, int ty) {
        while (tx >= sx && ty >= sy && tx != ty) {
            if (tx > ty) {
                if (ty > sy) tx %= ty;
                else return (tx - sx) % ty == 0;
            } else {
                if (tx > sx) ty %= tx;
                else return (ty - sy) % tx == 0;
            }
        }
        return tx == sx && ty == sy;
    }
};
''',
        "c": '''
bool reachingPoints(int sx, int sy, int tx, int ty) {
    while (tx >= sx && ty >= sy && tx != ty) {
        if (tx > ty) {
            if (ty > sy) tx %= ty;
            else return (tx - sx) % ty == 0;
        } else {
            if (tx > sx) ty %= tx;
            else return (ty - sy) % tx == 0;
        }
    }
    return tx == sx && ty == sy;
}
''',
        "go": '''
func reachingPoints(sx int, sy int, tx int, ty int) bool {
    for tx >= sx && ty >= sy && tx != ty {
        if tx > ty {
            if ty > sy {
                tx %= ty
            } else {
                return (tx-sx)%ty == 0
            }
        } else {
            if tx > sx {
                ty %= tx
            } else {
                return (ty-sy)%tx == 0
            }
        }
    }
    return tx == sx && ty == sy
}
''',
        "csharp": '''
public class Solution {
    public bool reachingPoints(int sx, int sy, int tx, int ty) {
        while (tx >= sx && ty >= sy && tx != ty) {
            if (tx > ty) {
                if (ty > sy) tx %= ty;
                else return (tx - sx) % ty == 0;
            } else {
                if (tx > sx) ty %= tx;
                else return (ty - sy) % tx == 0;
            }
        }
        return tx == sx && ty == sy;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Self Crossing
# ---------------------------------------------------------------------------------------------

def _spiral_path(rng, n, mode):
    """mode 0: random short steps, 1: growing spiral, 2: shrinking spiral, 3: grow then shrink."""
    if mode == 0:
        return [rng.randint(1, rng.choice([3, 10, 100])) for _ in range(n)]
    if mode == 1:
        d = [rng.randint(1, 5), rng.randint(1, 5)]
        while len(d) < n:
            d.append(min(10**5, d[-2] + rng.randint(1, 40)))
        return d[:n]
    if mode == 2:
        d = [10**5 - rng.randint(0, 50), 10**5 - rng.randint(0, 50)]
        while len(d) < n and d[-2] > 1:
            d.append(max(1, d[-2] - rng.randint(1, max(1, d[-2] // 3))))
        return d[:n]
    grow = rng.randint(2, max(2, n - 2))
    d = [rng.randint(1, 5), rng.randint(1, 5)]
    while len(d) < grow:
        d.append(d[-2] + rng.randint(1, 20))
    while len(d) < n and d[-2] > 1:
        d.append(max(1, d[-2] - rng.randint(0, max(1, d[-2] // 2))))
    return [min(10**5, v) for v in d[:n]]


def _rand_cross(rng):
    n = rng.randint(1, 40)
    d = _spiral_path(rng, n, rng.randrange(4))
    if d and rng.random() < 0.3:
        i = rng.randrange(len(d))
        d[i] = max(1, min(10**5, d[i] + rng.choice([-1, 1])))
    return (d,)


_R71 = random.Random(7101)
_BIG_CROSS = [
    (_spiral_path(_R71, 2000, 1),),
    (_spiral_path(_R71, 2000, 3),),
    (_spiral_path(_R71, 1500, 1) + [1, 1],),
    (_spiral_path(_R71, 2000, 1)[:1999] + [10**5],),
]

P(
    "Self Crossing",
    difficulty="hard",
    tags=["Array", "Math", "Geometry"],
    companies=["Google", "Amazon"],
    description="""A robot starts at the origin of the plane and walks a sequence of straight segments. The i-th segment has length distance[i]; the directions cycle north, west, south, east, north, west, ... so the robot always turns left by 90 degrees between segments.

Return true if the path ever meets itself: some point of a segment touches or lies on an earlier part of the path (other than the shared corner of two consecutive segments). Return false if the path never meets itself.

Constraints:
- 1 <= distance.length <= 2000
- 1 <= distance[i] <= 10^5""",
    fn="isSelfCrossing",
    params=[("distance", "int[]")],
    returns="bool",
    examples=[([3, 1, 2, 2],), ([1, 2, 3, 4, 5],), ([2, 2, 3, 3, 2, 1, 1],)],
    example_notes=[
        "The path goes to (0,3), (-1,3), (-1,1) and then east to (1,1), crossing the first segment at (0,1).",
        "The segments keep growing, so the path spirals outwards and never meets itself.",
        "",
    ],
    cases=[
        ([1],), ([4, 4],), ([2, 1, 1],), ([1, 1, 1, 1],), ([1, 1, 2, 1, 1],), ([3, 3, 4, 2, 2],),
        ([1, 1, 2, 2, 3, 3, 4, 4, 10, 4, 4, 3, 3, 2, 2, 1, 1],), ([3, 3, 3, 2, 1, 1],), ([1, 2, 2, 3, 1, 1],),
        ([10, 10, 9, 9, 8, 8, 7, 7],), ([2, 3, 4, 5, 3, 3],), ([5, 6, 7, 8, 6, 4, 6],),
    ] + _BIG_CROSS,
    gen=_rand_cross,
    hints=[
        "Comparing every segment with every earlier one is O(n^2). Because the robot always turns left, a new segment can only reach a few of the most recent segments.",
        "A crossing involving segment i always has a version where segment i meets segment i-3, i-4 or i-5. Write the condition for each of the three cases.",
        "Case i-3: d[i] >= d[i-2] and d[i-1] <= d[i-3]. Case i-4: d[i-1] == d[i-3] and d[i] + d[i-4] >= d[i-2]. Work out case i-5 by drawing a spiral that grows and then shrinks.",
    ],
    approach={
        "title": "Local Case Analysis",
        "pattern": "Geometry on a turning path: only a constant number of recent segments can be hit.",
        "intuition": "With left turns only, the path is either an outward spiral, an inward spiral, or an outward spiral that turns inward once. A new segment that meets the path first meets one of the last five segments, so three local tests cover every crossing.",
        "algorithm": "For i from 3: return true if (a) d[i] >= d[i-2] and d[i-1] <= d[i-3] (meets segment i-3); or (b) i >= 4, d[i-1] == d[i-3] and d[i] + d[i-4] >= d[i-2] (touches segment i-4 head-on); or (c) i >= 5, d[i-2] >= d[i-4], d[i] + d[i-4] >= d[i-2], d[i-1] <= d[i-3] and d[i-1] + d[i-5] >= d[i-3] (meets segment i-5). Return false after the loop.",
        "complexity": "One pass with constant work per segment.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Fewer than four segments (never crosses); paths that only touch at a single point; a long outward spiral followed by one short segment.",
    pitfalls="Forgetting the touching cases (>= rather than >); missing the i-5 case where an inward turn after a growing spiral hits an older segment.",
    solutions={
        "python": '''
def isSelfCrossing(distance: List[int]) -> bool:
    d = distance
    for i in range(3, len(d)):
        if d[i] >= d[i - 2] and d[i - 1] <= d[i - 3]:
            return True
        if i >= 4 and d[i - 1] == d[i - 3] and d[i] + d[i - 4] >= d[i - 2]:
            return True
        if (i >= 5 and d[i - 2] >= d[i - 4] and d[i] + d[i - 4] >= d[i - 2]
                and d[i - 1] <= d[i - 3] and d[i - 1] + d[i - 5] >= d[i - 3]):
            return True
    return False
''',
        "javascript": '''
function isSelfCrossing(distance) {
    const d = distance;
    for (let i = 3; i < d.length; i++) {
        if (d[i] >= d[i - 2] && d[i - 1] <= d[i - 3]) return true;
        if (i >= 4 && d[i - 1] === d[i - 3] && d[i] + d[i - 4] >= d[i - 2]) return true;
        if (i >= 5 && d[i - 2] >= d[i - 4] && d[i] + d[i - 4] >= d[i - 2]
            && d[i - 1] <= d[i - 3] && d[i - 1] + d[i - 5] >= d[i - 3]) return true;
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean isSelfCrossing(int[] distance) {
        int[] d = distance;
        for (int i = 3; i < d.length; i++) {
            if (d[i] >= d[i - 2] && d[i - 1] <= d[i - 3]) return true;
            if (i >= 4 && d[i - 1] == d[i - 3] && d[i] + d[i - 4] >= d[i - 2]) return true;
            if (i >= 5 && d[i - 2] >= d[i - 4] && d[i] + d[i - 4] >= d[i - 2]
                && d[i - 1] <= d[i - 3] && d[i - 1] + d[i - 5] >= d[i - 3]) return true;
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isSelfCrossing(vector<int>& distance) {
        const vector<int>& d = distance;
        for (size_t i = 3; i < d.size(); i++) {
            if (d[i] >= d[i - 2] && d[i - 1] <= d[i - 3]) return true;
            if (i >= 4 && d[i - 1] == d[i - 3] && d[i] + d[i - 4] >= d[i - 2]) return true;
            if (i >= 5 && d[i - 2] >= d[i - 4] && d[i] + d[i - 4] >= d[i - 2]
                && d[i - 1] <= d[i - 3] && d[i - 1] + d[i - 5] >= d[i - 3]) return true;
        }
        return false;
    }
};
''',
        "c": '''
bool isSelfCrossing(int* distance, int distanceSize) {
    int* d = distance;
    for (int i = 3; i < distanceSize; i++) {
        if (d[i] >= d[i - 2] && d[i - 1] <= d[i - 3]) return true;
        if (i >= 4 && d[i - 1] == d[i - 3] && d[i] + d[i - 4] >= d[i - 2]) return true;
        if (i >= 5 && d[i - 2] >= d[i - 4] && d[i] + d[i - 4] >= d[i - 2]
            && d[i - 1] <= d[i - 3] && d[i - 1] + d[i - 5] >= d[i - 3]) return true;
    }
    return false;
}
''',
        "go": '''
func isSelfCrossing(distance []int) bool {
    d := distance
    for i := 3; i < len(d); i++ {
        if d[i] >= d[i-2] && d[i-1] <= d[i-3] {
            return true
        }
        if i >= 4 && d[i-1] == d[i-3] && d[i]+d[i-4] >= d[i-2] {
            return true
        }
        if i >= 5 && d[i-2] >= d[i-4] && d[i]+d[i-4] >= d[i-2] &&
            d[i-1] <= d[i-3] && d[i-1]+d[i-5] >= d[i-3] {
            return true
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool isSelfCrossing(int[] distance) {
        int[] d = distance;
        for (int i = 3; i < d.Length; i++) {
            if (d[i] >= d[i - 2] && d[i - 1] <= d[i - 3]) return true;
            if (i >= 4 && d[i - 1] == d[i - 3] && d[i] + d[i - 4] >= d[i - 2]) return true;
            if (i >= 5 && d[i - 2] >= d[i - 4] && d[i] + d[i - 4] >= d[i - 2]
                && d[i - 1] <= d[i - 3] && d[i - 1] + d[i - 5] >= d[i - 3]) return true;
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Perfect Rectangle
# ---------------------------------------------------------------------------------------------

def _tiling(rng, pieces, w, h):
    x0 = rng.randint(-10**5, 10**5 - w)
    y0 = rng.randint(-10**5, 10**5 - h)
    rects = [[x0, y0, x0 + w, y0 + h]]
    tries = 0
    while len(rects) < pieces and tries < pieces * 20:
        tries += 1
        i = rng.randrange(len(rects))
        x1, y1, x2, y2 = rects[i]
        can_v, can_h = x2 - x1 >= 2, y2 - y1 >= 2
        if not can_v and not can_h:
            continue
        if can_v and (not can_h or rng.random() < 0.5):
            c = rng.randint(x1 + 1, x2 - 1)
            rects[i] = [x1, y1, c, y2]
            rects.append([c, y1, x2, y2])
        else:
            c = rng.randint(y1 + 1, y2 - 1)
            rects[i] = [x1, y1, x2, c]
            rects.append([x1, c, x2, y2])
    rng.shuffle(rects)
    return rects


def _spoil(rng, rects):
    rects = [r[:] for r in rects]
    kind = rng.randrange(5)
    i = rng.randrange(len(rects))
    if kind == 0 and len(rects) > 1:
        rects.pop(i)
    elif kind == 1:
        rects.append(rects[i][:])
    elif kind == 2:
        x1, y1, x2, y2 = rects[i]
        if x2 - x1 >= 2:
            rects[i] = [x1, y1, x2 - 1, y2]
        else:
            rects[i] = [x1, y1, x2 + 1, y2]
    elif kind == 3:
        d = rng.choice([-1, 1])
        x1, y1, x2, y2 = rects[i]
        rects[i] = [x1 + d, y1, x2 + d, y2]
    else:
        x1, y1, x2, y2 = rects[i]
        rects.append([x1, y1, x1 + 1, y1 + 1])
    return rects


def _rand_rect(rng):
    pieces = rng.randint(1, 30)
    w, h = rng.randint(1, rng.choice([6, 50, 1000])), rng.randint(1, rng.choice([6, 50, 1000]))
    rects = _tiling(rng, pieces, w, h)
    if rng.random() < 0.5:
        rects = _spoil(rng, rects)
    return (rects,)


_BIG_RECT = [
    (_tiling(_R71, 1200, 200000, 200000),),
    (_spoil(_R71, _tiling(_R71, 1200, 150000, 90000)),),
    (_spoil(_R71, _tiling(_R71, 1000, 3000, 2000)),),
]

P(
    "Perfect Rectangle",
    difficulty="hard",
    tags=["Array", "Math", "Geometry", "Sorting"],
    companies=["Google", "Amazon"],
    description="""You are given axis-aligned rectangles, where rectangles[i] = [x1, y1, x2, y2] has bottom-left corner (x1, y1) and top-right corner (x2, y2).

Return true if the rectangles together form one exact rectangle: every point of that rectangle is covered, no area is covered twice, and nothing lies outside it. Rectangles may share edges and corners. Return false otherwise.

Constraints:
- 1 <= rectangles.length <= 1200
- rectangles[i].length == 4
- -10^5 <= x1 < x2 <= 10^5
- -10^5 <= y1 < y2 <= 10^5""",
    fn="isRectangleCover",
    params=[("rectangles", "int[][]")],
    returns="bool",
    examples=[
        ([[0, 0, 2, 1], [2, 0, 3, 2], [0, 1, 2, 2]],),
        ([[0, 0, 2, 2], [1, 1, 3, 3], [2, 0, 3, 1], [0, 2, 1, 3]],),
        ([[0, 0, 1, 1], [2, 0, 3, 1]],),
    ],
    example_notes=[
        "The three pieces tile the 3 x 2 rectangle from (0,0) to (3,2).",
        "The first two rectangles overlap on the square from (1,1) to (2,2).",
        "There is a gap between x = 1 and x = 2.",
    ],
    cases=[
        ([[5, 5, 6, 6]],), ([[0, 0, 1, 1], [0, 0, 1, 1]],), ([[0, 0, 1, 1], [1, 0, 2, 1], [0, 1, 1, 2], [1, 1, 2, 2]],),
        ([[0, 0, 1, 1], [0, 1, 1, 2], [0, 0, 1, 2], [1, 0, 2, 2]],),
        ([[0, 0, 3, 1], [0, 1, 1, 3], [1, 2, 3, 3], [2, 1, 3, 2], [1, 1, 2, 2]],),
        ([[0, 0, 3, 1], [0, 1, 1, 3], [1, 2, 3, 3], [2, 1, 3, 2]],),
        ([[-100000, -100000, 100000, 100000]],), ([[-100000, -100000, 0, 100000], [0, -100000, 100000, 100000]],),
        ([[0, 0, 2, 1], [0, 1, 1, 2], [1, 1, 2, 2], [0, 0, 1, 1], [1, 0, 2, 1]],),
    ] + _BIG_RECT,
    gen=_rand_rect,
    hints=[
        "An exact cover needs the total area of the pieces to equal the area of their bounding box. Is that enough? (Think of one overlap balancing one gap.)",
        "Look at corner points. Inside a perfect tiling every corner point is shared by 2 or 4 pieces; only the four corners of the bounding box appear an odd number of times.",
        "Area check plus 'the points that occur an odd number of times are exactly the four outer corners' decides the answer. Counting can be done by sorting encoded points.",
    ],
    approach={
        "title": "Area and Corner Parity",
        "pattern": "Invariant counting: an exact tiling has the right total area and cancels every inner corner in pairs.",
        "intuition": "Overlaps add area and gaps remove it, so they can hide each other in the area sum, but not in the corners: any defect leaves some inner point that is a corner of an odd number of pieces.",
        "algorithm": "Compute the bounding box and the sum of the areas (64-bit). If the sum differs from the box area return false. Encode the four corners of every piece as one 64-bit number, sort them and collect the values that occur an odd number of times. Return true exactly when they are the four corners of the bounding box.",
        "complexity": "Sorting the 4n corner keys dominates.",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="A single rectangle; two identical rectangles (overlap with the right corners); a gap balanced by an overlap of the same area; coordinates at +-10^5.",
    pitfalls="Summing areas in 32-bit integers; checking only the area; checking that the four outer corners appear once but not that every other point appears an even number of times.",
    solutions={
        "python": '''
def isRectangleCover(rectangles: List[List[int]]) -> bool:
    OFF, W = 100000, 200001

    def key(x, y):
        return (x + OFF) * W + (y + OFF)

    minx = min(r[0] for r in rectangles)
    miny = min(r[1] for r in rectangles)
    maxx = max(r[2] for r in rectangles)
    maxy = max(r[3] for r in rectangles)
    area = 0
    keys = []
    for x1, y1, x2, y2 in rectangles:
        area += (x2 - x1) * (y2 - y1)
        keys += [key(x1, y1), key(x1, y2), key(x2, y1), key(x2, y2)]
    if area != (maxx - minx) * (maxy - miny):
        return False
    keys.sort()
    odd = []
    i = 0
    while i < len(keys):
        j = i
        while j < len(keys) and keys[j] == keys[i]:
            j += 1
        if (j - i) % 2 == 1:
            odd.append(keys[i])
        i = j
    corners = sorted([key(minx, miny), key(minx, maxy), key(maxx, miny), key(maxx, maxy)])
    return odd == corners
''',
        "javascript": '''
function isRectangleCover(rectangles) {
    const OFF = 100000, W = 200001;
    const key = (x, y) => (x + OFF) * W + (y + OFF);
    let minx = Infinity, miny = Infinity, maxx = -Infinity, maxy = -Infinity, area = 0;
    const keys = [];
    for (const [x1, y1, x2, y2] of rectangles) {
        minx = Math.min(minx, x1); miny = Math.min(miny, y1);
        maxx = Math.max(maxx, x2); maxy = Math.max(maxy, y2);
        area += (x2 - x1) * (y2 - y1);
        keys.push(key(x1, y1), key(x1, y2), key(x2, y1), key(x2, y2));
    }
    if (area !== (maxx - minx) * (maxy - miny)) return false;
    keys.sort((a, b) => a - b);
    const odd = [];
    for (let i = 0; i < keys.length;) {
        let j = i;
        while (j < keys.length && keys[j] === keys[i]) j++;
        if ((j - i) % 2 === 1) odd.push(keys[i]);
        i = j;
    }
    const corners = [key(minx, miny), key(minx, maxy), key(maxx, miny), key(maxx, maxy)].sort((a, b) => a - b);
    return odd.length === 4 && odd.every((v, i) => v === corners[i]);
}
''',
        "java": '''
class Solution {
    private static final long OFF = 100000, W = 200001;

    private long key(long x, long y) {
        return (x + OFF) * W + (y + OFF);
    }

    public boolean isRectangleCover(int[][] rectangles) {
        int minx = Integer.MAX_VALUE, miny = Integer.MAX_VALUE, maxx = Integer.MIN_VALUE, maxy = Integer.MIN_VALUE;
        long area = 0;
        long[] keys = new long[rectangles.length * 4];
        int k = 0;
        for (int[] r : rectangles) {
            minx = Math.min(minx, r[0]); miny = Math.min(miny, r[1]);
            maxx = Math.max(maxx, r[2]); maxy = Math.max(maxy, r[3]);
            area += (long) (r[2] - r[0]) * (r[3] - r[1]);
            keys[k++] = key(r[0], r[1]); keys[k++] = key(r[0], r[3]);
            keys[k++] = key(r[2], r[1]); keys[k++] = key(r[2], r[3]);
        }
        if (area != (long) (maxx - minx) * (maxy - miny)) return false;
        Arrays.sort(keys);
        List<Long> odd = new ArrayList<>();
        for (int i = 0; i < keys.length;) {
            int j = i;
            while (j < keys.length && keys[j] == keys[i]) j++;
            if ((j - i) % 2 == 1) odd.add(keys[i]);
            i = j;
        }
        long[] corners = {key(minx, miny), key(minx, maxy), key(maxx, miny), key(maxx, maxy)};
        Arrays.sort(corners);
        if (odd.size() != 4) return false;
        for (int i = 0; i < 4; i++) if (odd.get(i) != corners[i]) return false;
        return true;
    }
}
''',
        "cpp": '''
class Solution {
    static long long key(long long x, long long y) {
        return (x + 100000) * 200001LL + (y + 100000);
    }
public:
    bool isRectangleCover(vector<vector<int>>& rectangles) {
        int minx = INT_MAX, miny = INT_MAX, maxx = INT_MIN, maxy = INT_MIN;
        long long area = 0;
        vector<long long> keys;
        keys.reserve(rectangles.size() * 4);
        for (auto& r : rectangles) {
            minx = min(minx, r[0]); miny = min(miny, r[1]);
            maxx = max(maxx, r[2]); maxy = max(maxy, r[3]);
            area += (long long)(r[2] - r[0]) * (r[3] - r[1]);
            keys.push_back(key(r[0], r[1])); keys.push_back(key(r[0], r[3]));
            keys.push_back(key(r[2], r[1])); keys.push_back(key(r[2], r[3]));
        }
        if (area != (long long)(maxx - minx) * (maxy - miny)) return false;
        sort(keys.begin(), keys.end());
        vector<long long> odd;
        for (size_t i = 0; i < keys.size();) {
            size_t j = i;
            while (j < keys.size() && keys[j] == keys[i]) j++;
            if ((j - i) % 2 == 1) odd.push_back(keys[i]);
            i = j;
        }
        vector<long long> corners = {key(minx, miny), key(minx, maxy), key(maxx, miny), key(maxx, maxy)};
        sort(corners.begin(), corners.end());
        return odd == corners;
    }
};
''',
        "c": '''
static long long rectKey(long long x, long long y) {
    return (x + 100000) * 200001LL + (y + 100000);
}

static int cmpLongLong(const void* a, const void* b) {
    long long x = *(const long long*) a, y = *(const long long*) b;
    return (x > y) - (x < y);
}

bool isRectangleCover(int** rectangles, int rectanglesSize, int* rectanglesColSize) {
    int minx = INT_MAX, miny = INT_MAX, maxx = INT_MIN, maxy = INT_MIN;
    long long area = 0;
    int total = rectanglesSize * 4;
    long long* keys = malloc(sizeof(long long) * total);
    int k = 0;
    for (int i = 0; i < rectanglesSize; i++) {
        int* r = rectangles[i];
        if (r[0] < minx) minx = r[0];
        if (r[1] < miny) miny = r[1];
        if (r[2] > maxx) maxx = r[2];
        if (r[3] > maxy) maxy = r[3];
        area += (long long)(r[2] - r[0]) * (r[3] - r[1]);
        keys[k++] = rectKey(r[0], r[1]); keys[k++] = rectKey(r[0], r[3]);
        keys[k++] = rectKey(r[2], r[1]); keys[k++] = rectKey(r[2], r[3]);
    }
    if (area != (long long)(maxx - minx) * (maxy - miny)) { free(keys); return false; }
    qsort(keys, total, sizeof(long long), cmpLongLong);
    long long corners[4] = {rectKey(minx, miny), rectKey(minx, maxy), rectKey(maxx, miny), rectKey(maxx, maxy)};
    qsort(corners, 4, sizeof(long long), cmpLongLong);
    int oddCount = 0;
    bool ok = true;
    for (int i = 0; i < total && ok;) {
        int j = i;
        while (j < total && keys[j] == keys[i]) j++;
        if ((j - i) % 2 == 1) {
            if (oddCount >= 4 || keys[i] != corners[oddCount]) ok = false;
            oddCount++;
        }
        i = j;
    }
    free(keys);
    return ok && oddCount == 4;
}
''',
        "go": '''
import "sort"

func isRectangleCover(rectangles [][]int) bool {
    key := func(x, y int) int { return (x+100000)*200001 + (y + 100000) }
    minx, miny := rectangles[0][0], rectangles[0][1]
    maxx, maxy := rectangles[0][2], rectangles[0][3]
    area := 0
    keys := make([]int, 0, len(rectangles)*4)
    for _, r := range rectangles {
        if r[0] < minx {
            minx = r[0]
        }
        if r[1] < miny {
            miny = r[1]
        }
        if r[2] > maxx {
            maxx = r[2]
        }
        if r[3] > maxy {
            maxy = r[3]
        }
        area += (r[2] - r[0]) * (r[3] - r[1])
        keys = append(keys, key(r[0], r[1]), key(r[0], r[3]), key(r[2], r[1]), key(r[2], r[3]))
    }
    if area != (maxx-minx)*(maxy-miny) {
        return false
    }
    sort.Ints(keys)
    odd := []int{}
    for i := 0; i < len(keys); {
        j := i
        for j < len(keys) && keys[j] == keys[i] {
            j++
        }
        if (j-i)%2 == 1 {
            odd = append(odd, keys[i])
        }
        i = j
    }
    corners := []int{key(minx, miny), key(minx, maxy), key(maxx, miny), key(maxx, maxy)}
    sort.Ints(corners)
    if len(odd) != 4 {
        return false
    }
    for i := 0; i < 4; i++ {
        if odd[i] != corners[i] {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    private static long Key(long x, long y) {
        return (x + 100000) * 200001L + (y + 100000);
    }

    public bool isRectangleCover(int[][] rectangles) {
        int minx = int.MaxValue, miny = int.MaxValue, maxx = int.MinValue, maxy = int.MinValue;
        long area = 0;
        long[] keys = new long[rectangles.Length * 4];
        int k = 0;
        foreach (int[] r in rectangles) {
            minx = Math.Min(minx, r[0]); miny = Math.Min(miny, r[1]);
            maxx = Math.Max(maxx, r[2]); maxy = Math.Max(maxy, r[3]);
            area += (long)(r[2] - r[0]) * (r[3] - r[1]);
            keys[k++] = Key(r[0], r[1]); keys[k++] = Key(r[0], r[3]);
            keys[k++] = Key(r[2], r[1]); keys[k++] = Key(r[2], r[3]);
        }
        if (area != (long)(maxx - minx) * (maxy - miny)) return false;
        Array.Sort(keys);
        var odd = new List<long>();
        for (int i = 0; i < keys.Length;) {
            int j = i;
            while (j < keys.Length && keys[j] == keys[i]) j++;
            if ((j - i) % 2 == 1) odd.Add(keys[i]);
            i = j;
        }
        long[] corners = { Key(minx, miny), Key(minx, maxy), Key(maxx, miny), Key(maxx, maxy) };
        Array.Sort(corners);
        return odd.Count == 4 && odd.SequenceEqual(corners);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Smallest Good Base
# ---------------------------------------------------------------------------------------------

def _repunit(k, m):
    return sum(k ** i for i in range(m + 1))


def _rand_good_base(rng):
    mode = rng.random()
    if mode < 0.35:
        return (str(rng.randint(3, 10 ** rng.randint(1, 18))),)
    m = rng.randint(2, 59)
    lo, hi = 1, 10**9 + 1  # largest k with repunit(k, m) <= 10^18
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if _repunit(mid, m) <= 10**18:
            lo = mid
        else:
            hi = mid - 1
    if hi < 2:
        return (str(rng.randint(3, 10**18)),)
    k = rng.randint(2, hi)
    v = _repunit(k, m)
    if mode > 0.85:
        v += rng.choice([-1, 1])
    return (str(max(3, min(10**18, v))),)


P(
    "Smallest Good Base",
    difficulty="hard",
    tags=["Math", "Binary Search"],
    companies=["Google", "Amazon"],
    description="""Call an integer k >= 2 a good base of n if every digit of n, written in base k, is 1 (for example 13 is 111 in base 3, so 3 is a good base of 13).

You are given n as a decimal string. Return the smallest good base of n, also as a decimal string. One always exists, since n is written as 11 in base n - 1.

Constraints:
- n is the decimal form of an integer with 3 <= n <= 10^18, without leading zeros.
- Use 64-bit (or overflow-safe) arithmetic: powers of the base can exceed 10^18.""",
    fn="smallestGoodBase",
    params=[("n", "str")],
    returns="str",
    examples=[("13",), ("4681",), ("1000000000000000000",)],
    example_notes=[
        "13 = 1 + 3 + 9, which is 111 in base 3; base 2 does not work.",
        "4681 = 1 + 8 + 64 + 512 + 4096, which is 11111 in base 8.",
        "No base gives three or more ones, so the answer is n - 1.",
    ],
    cases=[
        ("3",), ("4",), ("7",), ("15",), ("31",), ("1023",), ("1000000000000000000",), ("999999999999999999",),
        ("576460752303423487",), ("288230376151711743",), ("2251799813685247",),
        ("999999000001",), ("1000002000003",), ("470988884881403701",), ("19",), ("21",),
    ],
    gen=_rand_good_base,
    hints=[
        "If n has m + 1 ones in base k, then n = 1 + k + ... + k^m. More ones means a smaller base, so try the digit count from large to small.",
        "With k >= 2 there can be at most about 60 ones. For a fixed number of ones the value grows with k, so the base can be found by binary search.",
        "Evaluate 1 + k + ... + k^m carefully: stop as soon as the partial sum would pass n, so nothing overflows 64 bits. If no length above 2 works, the answer is n - 1.",
    ],
    approach={
        "title": "Try Each Length, Binary Search the Base",
        "pattern": "Enumerate a small parameter (number of digits) and binary search a monotone one (the base).",
        "intuition": "For a fixed number of ones m + 1 the value 1 + k + ... + k^m strictly increases with k, so at most one base works and binary search finds it. The more ones, the smaller the base, so the first length that works (from the longest) gives the smallest base.",
        "algorithm": "For m from 60 down to 2: binary search k in [2, n - 1]; compare 1 + k + ... + k^m with n by adding terms and stopping early when the next term would make the sum exceed n (test cur > (n - sum) / k before multiplying). If equal, return k. If no m works, return n - 1.",
        "complexity": "About 60 lengths, about 60 binary search steps each, and at most 60 terms per check.",
        "time": "O(log^3 n)",
        "space": "O(1)",
    },
    edge_cases="n = 3 (only base 2 = '11'); n = 2^m - 1 (base 2); n with no good base other than n - 1; n near 10^18.",
    pitfalls="Overflow when computing k^m for large k; using floating-point roots that are off by one; returning the largest base instead of the smallest.",
    solutions={
        "python": '''
def smallestGoodBase(n: str) -> str:
    num = int(n)

    def compare(k: int, m: int) -> int:
        # sign of (1 + k + ... + k^m) - num, without building numbers above num
        total, cur = 1, 1
        for _ in range(m):
            if cur > (num - total) // k:
                return 1
            cur *= k
            total += cur
        return 0 if total == num else -1

    for m in range(60, 1, -1):
        lo, hi = 2, num - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            c = compare(mid, m)
            if c == 0:
                return str(mid)
            if c < 0:
                lo = mid + 1
            else:
                hi = mid - 1
    return str(num - 1)
''',
        "javascript": '''
function smallestGoodBase(n) {
    const num = BigInt(n);
    const compare = (k, m) => {
        let total = 1n, cur = 1n;
        for (let i = 0; i < m; i++) {
            if (cur > (num - total) / k) return 1;
            cur *= k;
            total += cur;
        }
        return total === num ? 0 : -1;
    };
    for (let m = 60; m >= 2; m--) {
        let lo = 2n, hi = num - 1n;
        while (lo <= hi) {
            const mid = (lo + hi) / 2n;
            const c = compare(mid, m);
            if (c === 0) return mid.toString();
            if (c < 0) lo = mid + 1n;
            else hi = mid - 1n;
        }
    }
    return (num - 1n).toString();
}
''',
        "java": '''
class Solution {
    private int compareRepunit(long k, int m, long num) {
        long total = 1, cur = 1;
        for (int i = 0; i < m; i++) {
            if (cur > (num - total) / k) return 1;
            cur *= k;
            total += cur;
        }
        return total == num ? 0 : -1;
    }

    public String smallestGoodBase(String n) {
        long num = Long.parseLong(n);
        for (int m = 60; m >= 2; m--) {
            long lo = 2, hi = num - 1;
            while (lo <= hi) {
                long mid = lo + (hi - lo) / 2;
                int c = compareRepunit(mid, m, num);
                if (c == 0) return Long.toString(mid);
                if (c < 0) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return Long.toString(num - 1);
    }
}
''',
        "cpp": '''
class Solution {
    int compareRepunit(long long k, int m, long long num) {
        long long total = 1, cur = 1;
        for (int i = 0; i < m; i++) {
            if (cur > (num - total) / k) return 1;
            cur *= k;
            total += cur;
        }
        return total == num ? 0 : -1;
    }
public:
    string smallestGoodBase(string n) {
        long long num = stoll(n);
        for (int m = 60; m >= 2; m--) {
            long long lo = 2, hi = num - 1;
            while (lo <= hi) {
                long long mid = lo + (hi - lo) / 2;
                int c = compareRepunit(mid, m, num);
                if (c == 0) return to_string(mid);
                if (c < 0) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return to_string(num - 1);
    }
};
''',
        "c": '''
static int compareRepunit(long long k, int m, long long num) {
    long long total = 1, cur = 1;
    for (int i = 0; i < m; i++) {
        if (cur > (num - total) / k) return 1;
        cur *= k;
        total += cur;
    }
    return total == num ? 0 : -1;
}

char* smallestGoodBase(char* n) {
    long long num = atoll(n);
    long long best = num - 1;
    for (int m = 60; m >= 2 && best == num - 1; m--) {
        long long lo = 2, hi = num - 1;
        while (lo <= hi) {
            long long mid = lo + (hi - lo) / 2;
            int c = compareRepunit(mid, m, num);
            if (c == 0) { best = mid; break; }
            if (c < 0) lo = mid + 1;
            else hi = mid - 1;
        }
    }
    char* res = malloc(32);
    snprintf(res, 32, "%lld", best);
    return res;
}
''',
        "go": '''
import "strconv"

func smallestGoodBase(n string) string {
    num, _ := strconv.ParseInt(n, 10, 64)
    compare := func(k int64, m int) int {
        total, cur := int64(1), int64(1)
        for i := 0; i < m; i++ {
            if cur > (num-total)/k {
                return 1
            }
            cur *= k
            total += cur
        }
        if total == num {
            return 0
        }
        return -1
    }
    for m := 60; m >= 2; m-- {
        lo, hi := int64(2), num-1
        for lo <= hi {
            mid := lo + (hi-lo)/2
            c := compare(mid, m)
            if c == 0 {
                return strconv.FormatInt(mid, 10)
            }
            if c < 0 {
                lo = mid + 1
            } else {
                hi = mid - 1
            }
        }
    }
    return strconv.FormatInt(num-1, 10)
}
''',
        "csharp": '''
public class Solution {
    private static int CompareRepunit(long k, int m, long num) {
        long total = 1, cur = 1;
        for (int i = 0; i < m; i++) {
            if (cur > (num - total) / k) return 1;
            cur *= k;
            total += cur;
        }
        return total == num ? 0 : -1;
    }

    public string smallestGoodBase(string n) {
        long num = long.Parse(n);
        for (int m = 60; m >= 2; m--) {
            long lo = 2, hi = num - 1;
            while (lo <= hi) {
                long mid = lo + (hi - lo) / 2;
                int c = CompareRepunit(mid, m, num);
                if (c == 0) return mid.ToString();
                if (c < 0) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return (num - 1).ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Strong Password Checker
# ---------------------------------------------------------------------------------------------

_PW_POOLS = ["abc", "ABC", "012", "aA1", "aaB", ".!", "xyzXYZ789.!", "a"]


def _password(rng, n):
    pool = rng.choice(_PW_POOLS[:-1]) + rng.choice(_PW_POOLS)
    out = []
    while len(out) < n:
        ch = rng.choice(pool)
        run = rng.choice([1, 1, 1, 2, 3, 4, 5, 6, 7, 8, rng.randint(1, 20)])
        out.extend(ch * run)
    return "".join(out[:n])


def _rand_password(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(5, 22), rng.randint(18, 50), rng.randint(20, 50)])
    return (_password(rng, n),)


P(
    "Strong Password Checker",
    difficulty="hard",
    tags=["String", "Greedy", "Heap (Priority Queue)"],
    companies=["Google", "Microsoft", "Amazon"],
    description="""A password counts as strong when all of these hold:
- its length is between 6 and 20 characters, inclusive;
- it contains at least one lowercase letter, at least one uppercase letter and at least one digit;
- it never has the same character three times in a row (so "xx" is fine but "xxx" is not).

In one step you may insert one character, delete one character, or replace one character with another. Given a password, return the smallest number of steps that makes it strong (0 if it already is).

Note on input: in this version the given password is never empty and contains no spaces. It may be longer than the classic limit, up to 2000 characters.

Constraints:
- 1 <= password.length <= 2000
- password consists of English letters, digits, '.' and '!'.""",
    fn="strongPasswordChecker",
    params=[("password", "str")],
    returns="int",
    examples=[("q",), ("Bx9wwwwq",), ("zzzzzzzzzzzzzzzzzzzzzzzZ1",)],
    example_notes=[
        "Five characters must be added; choosing an uppercase letter and a digit among them fixes the missing kinds too.",
        "Replacing the middle w of the four w's breaks the run of three.",
        "25 characters, so 5 deletions are forced. The run of 23 z's alone needs 7 replacements; spending 3 of the deletions on it leaves a run of 20, which needs only 6. Total 5 + 6 = 11.",
    ],
    cases=[
        ("a",), ("aA1",), ("aaa",), ("aaaaaa",), ("1Ab.!.",), ("ABABABABABABABABABAB",), ("aA1aA1aA1aA1aA1aA1aA",),
        ("aA1aA1aA1aA1aA1aA1aA1",), ("bbaaaaaaaaaaaaaaacccccc",), ("FFFFFFFFFFFFFFF11111111111111111111AAA",),
        ("...!!!...!!!...!!!...",), ("A1234567890aaabbbbccccc",), ("aaaabbbbccccddeeddeeddeedd",),
        ("1111111111",), ("aaaaAAAAAA000000123456",), ("Aa1" + "z" * 1997,),
        ("".join("abcdefghijklmnopqrstuvwxyzABCDEFGHIJ0123456789"[i % 46] * (1 + i % 7) for i in range(400))[:2000],),
    ],
    gen=_rand_password,
    hints=[
        "Count what is missing among lowercase / uppercase / digit, and find every run of three or more equal characters. A run of length L needs L // 3 replacements on its own.",
        "Short passwords only need insertions (an insertion can also add a missing kind and break a run). Passwords of length 6..20 need max(missing kinds, replacements).",
        "Too long: deletions are forced. Spend them where they save a replacement soonest: first on runs with L % 3 == 0 (one deletion saves one replacement), then L % 3 == 1 (two deletions), then three at a time.",
    ],
    approach={
        "title": "Greedy Counting by Run Length mod 3",
        "pattern": "Greedy with case analysis on length; runs grouped by their length modulo 3.",
        "intuition": "Replacements fix runs most efficiently (one per three characters) and can also add a missing kind. When the password is too long, every extra character must be deleted anyway, and a deletion inside a run can make a replacement unnecessary; the cost of that depends on the run length modulo 3.",
        "algorithm": "missing = number of absent kinds. If n < 6 return max(missing, 6 - n). Scan runs of length L >= 3: replace += L // 3, and count runs with L % 3 == 0 (ones) and L % 3 == 1 (twos). If n <= 20 return max(missing, replace). Otherwise del = n - 20; replace -= min(del, ones); replace -= min(max(del - ones, 0), 2 * twos) // 2; replace -= max(del - ones - 2 * twos, 0) // 3; return del + max(missing, replace).",
        "complexity": "One scan of the password.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Very short passwords; length exactly 6 or 20; long passwords made of one character; passwords with only symbols.",
    pitfalls="Treating deletions and replacements independently when the password is too long; forgetting that replacements and insertions can also supply a missing character kind.",
    solutions={
        "python": '''
def strongPasswordChecker(password: str) -> int:
    n = len(password)
    missing = 3 - (any(c.islower() for c in password) + any(c.isupper() for c in password)
                   + any(c.isdigit() for c in password))
    if n < 6:
        return max(missing, 6 - n)
    replace = ones = twos = 0
    i = 0
    while i < n:
        j = i
        while j < n and password[j] == password[i]:
            j += 1
        run = j - i
        if run >= 3:
            replace += run // 3
            if run % 3 == 0:
                ones += 1
            elif run % 3 == 1:
                twos += 1
        i = j
    if n <= 20:
        return max(missing, replace)
    delete = n - 20
    replace -= min(delete, ones)
    replace -= min(max(delete - ones, 0), twos * 2) // 2
    replace -= max(delete - ones - 2 * twos, 0) // 3
    return delete + max(missing, replace)
''',
        "javascript": '''
function strongPasswordChecker(password) {
    const n = password.length;
    const missing = 3 - (/[a-z]/.test(password) ? 1 : 0) - (/[A-Z]/.test(password) ? 1 : 0)
        - (/[0-9]/.test(password) ? 1 : 0);
    if (n < 6) return Math.max(missing, 6 - n);
    let replace = 0, ones = 0, twos = 0;
    for (let i = 0; i < n;) {
        let j = i;
        while (j < n && password[j] === password[i]) j++;
        const run = j - i;
        if (run >= 3) {
            replace += Math.floor(run / 3);
            if (run % 3 === 0) ones++;
            else if (run % 3 === 1) twos++;
        }
        i = j;
    }
    if (n <= 20) return Math.max(missing, replace);
    const del = n - 20;
    replace -= Math.min(del, ones);
    replace -= Math.floor(Math.min(Math.max(del - ones, 0), twos * 2) / 2);
    replace -= Math.floor(Math.max(del - ones - 2 * twos, 0) / 3);
    return del + Math.max(missing, replace);
}
''',
        "java": '''
class Solution {
    public int strongPasswordChecker(String password) {
        int n = password.length();
        boolean lower = false, upper = false, digit = false;
        for (char c : password.toCharArray()) {
            if (Character.isLowerCase(c)) lower = true;
            else if (Character.isUpperCase(c)) upper = true;
            else if (Character.isDigit(c)) digit = true;
        }
        int missing = (lower ? 0 : 1) + (upper ? 0 : 1) + (digit ? 0 : 1);
        if (n < 6) return Math.max(missing, 6 - n);
        int replace = 0, ones = 0, twos = 0;
        for (int i = 0; i < n;) {
            int j = i;
            while (j < n && password.charAt(j) == password.charAt(i)) j++;
            int run = j - i;
            if (run >= 3) {
                replace += run / 3;
                if (run % 3 == 0) ones++;
                else if (run % 3 == 1) twos++;
            }
            i = j;
        }
        if (n <= 20) return Math.max(missing, replace);
        int del = n - 20;
        replace -= Math.min(del, ones);
        replace -= Math.min(Math.max(del - ones, 0), twos * 2) / 2;
        replace -= Math.max(del - ones - 2 * twos, 0) / 3;
        return del + Math.max(missing, replace);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int strongPasswordChecker(string password) {
        int n = password.size();
        bool lower = false, upper = false, digit = false;
        for (char c : password) {
            if (islower((unsigned char) c)) lower = true;
            else if (isupper((unsigned char) c)) upper = true;
            else if (isdigit((unsigned char) c)) digit = true;
        }
        int missing = !lower + !upper + !digit;
        if (n < 6) return max(missing, 6 - n);
        int replace = 0, ones = 0, twos = 0;
        for (int i = 0; i < n;) {
            int j = i;
            while (j < n && password[j] == password[i]) j++;
            int run = j - i;
            if (run >= 3) {
                replace += run / 3;
                if (run % 3 == 0) ones++;
                else if (run % 3 == 1) twos++;
            }
            i = j;
        }
        if (n <= 20) return max(missing, replace);
        int del = n - 20;
        replace -= min(del, ones);
        replace -= min(max(del - ones, 0), twos * 2) / 2;
        replace -= max(del - ones - 2 * twos, 0) / 3;
        return del + max(missing, replace);
    }
};
''',
        "c": '''
static int maxOf(int a, int b) { return a > b ? a : b; }
static int minOf(int a, int b) { return a < b ? a : b; }

int strongPasswordChecker(char* password) {
    int n = (int) strlen(password);
    bool lower = false, upper = false, digit = false;
    for (int i = 0; i < n; i++) {
        unsigned char c = (unsigned char) password[i];
        if (islower(c)) lower = true;
        else if (isupper(c)) upper = true;
        else if (isdigit(c)) digit = true;
    }
    int missing = !lower + !upper + !digit;
    if (n < 6) return maxOf(missing, 6 - n);
    int replace = 0, ones = 0, twos = 0;
    for (int i = 0; i < n;) {
        int j = i;
        while (j < n && password[j] == password[i]) j++;
        int run = j - i;
        if (run >= 3) {
            replace += run / 3;
            if (run % 3 == 0) ones++;
            else if (run % 3 == 1) twos++;
        }
        i = j;
    }
    if (n <= 20) return maxOf(missing, replace);
    int del = n - 20;
    replace -= minOf(del, ones);
    replace -= minOf(maxOf(del - ones, 0), twos * 2) / 2;
    replace -= maxOf(del - ones - 2 * twos, 0) / 3;
    return del + maxOf(missing, replace);
}
''',
        "go": '''
func strongPasswordChecker(password string) int {
    n := len(password)
    lower, upper, digit := 1, 1, 1
    for i := 0; i < n; i++ {
        c := password[i]
        if c >= 'a' && c <= 'z' {
            lower = 0
        } else if c >= 'A' && c <= 'Z' {
            upper = 0
        } else if c >= '0' && c <= '9' {
            digit = 0
        }
    }
    missing := lower + upper + digit
    maxOf := func(a, b int) int {
        if a > b {
            return a
        }
        return b
    }
    minOf := func(a, b int) int {
        if a < b {
            return a
        }
        return b
    }
    if n < 6 {
        return maxOf(missing, 6-n)
    }
    replace, ones, twos := 0, 0, 0
    for i := 0; i < n; {
        j := i
        for j < n && password[j] == password[i] {
            j++
        }
        run := j - i
        if run >= 3 {
            replace += run / 3
            if run%3 == 0 {
                ones++
            } else if run%3 == 1 {
                twos++
            }
        }
        i = j
    }
    if n <= 20 {
        return maxOf(missing, replace)
    }
    del := n - 20
    replace -= minOf(del, ones)
    replace -= minOf(maxOf(del-ones, 0), twos*2) / 2
    replace -= maxOf(del-ones-2*twos, 0) / 3
    return del + maxOf(missing, replace)
}
''',
        "csharp": '''
public class Solution {
    public int strongPasswordChecker(string password) {
        int n = password.Length;
        bool lower = false, upper = false, digit = false;
        foreach (char c in password) {
            if (c >= 'a' && c <= 'z') lower = true;
            else if (c >= 'A' && c <= 'Z') upper = true;
            else if (c >= '0' && c <= '9') digit = true;
        }
        int missing = (lower ? 0 : 1) + (upper ? 0 : 1) + (digit ? 0 : 1);
        if (n < 6) return Math.Max(missing, 6 - n);
        int replace = 0, ones = 0, twos = 0;
        for (int i = 0; i < n;) {
            int j = i;
            while (j < n && password[j] == password[i]) j++;
            int run = j - i;
            if (run >= 3) {
                replace += run / 3;
                if (run % 3 == 0) ones++;
                else if (run % 3 == 1) twos++;
            }
            i = j;
        }
        if (n <= 20) return Math.Max(missing, replace);
        int del = n - 20;
        replace -= Math.Min(del, ones);
        replace -= Math.Min(Math.Max(del - ones, 0), twos * 2) / 2;
        replace -= Math.Max(del - ones - 2 * twos, 0) / 3;
        return del + Math.Max(missing, replace);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Poor Pigs
# ---------------------------------------------------------------------------------------------

def _rand_pigs(rng):
    die = rng.randint(1, 100)
    test = rng.randint(die, 100)
    return (rng.randint(1, 1000), die, test)


P(
    "Poor Pigs",
    difficulty="hard",
    tags=["Math", "Dynamic Programming", "Combinatorics"],
    companies=["Google", "Amazon"],
    description="""There are buckets barrels of juice and exactly one of them is spoiled. You can find it with test animals: an animal may sip from any number of barrels at the same moment (sipping takes no time), and if one of those barrels is the spoiled one, the animal faints exactly minutesToDie minutes later. Otherwise it is fine and can be used again.

You run tests in rounds: feed the animals, wait minutesToDie minutes, then see which animals fainted. You have minutesToTest minutes in total, so there is time for minutesToTest / minutesToDie rounds (rounded down).

Return the smallest number of animals that guarantees you can name the spoiled barrel when time runs out.

Constraints:
- 1 <= buckets <= 1000
- 1 <= minutesToDie <= minutesToTest <= 100""",
    fn="poorPigs",
    params=[("buckets", "int"), ("minutesToDie", "int"), ("minutesToTest", "int")],
    returns="int",
    examples=[(4, 15, 15), (1000, 15, 60), (1, 7, 30)],
    example_notes=[
        "One round: two animals give four outcomes (neither, first, second, both fainted), one per barrel.",
        "Four rounds: each animal can faint in round 1, 2, 3, 4 or never, 5 outcomes; 5^5 = 3125 >= 1000 but 5^4 = 625 is too few.",
        "With a single barrel nothing has to be tested.",
    ],
    cases=[
        (1, 1, 1), (2, 1, 1), (3, 1, 1), (5, 1, 1), (1000, 1, 1), (1000, 1, 100), (1000, 100, 100), (125, 4, 17),
        (126, 4, 17), (999, 50, 99), (8, 10, 10), (9, 10, 10), (1000, 33, 99), (101, 1, 100), (102, 1, 100),
    ],
    gen=_rand_pigs,
    hints=[
        "With one round, each animal ends up in one of two states. How many barrels can p animals tell apart?",
        "With t = minutesToTest / minutesToDie rounds, an animal can faint after round 1, 2, ..., t, or never: t + 1 states.",
        "p animals distinguish (t + 1)^p barrels. Find the smallest p with (t + 1)^p >= buckets.",
    ],
    approach={
        "title": "Counting Distinguishable Outcomes",
        "pattern": "Information counting: each animal is a digit in base (rounds + 1).",
        "intuition": "Write each barrel's index in base t + 1 with one digit per animal. In round r, every animal drinks from the barrels whose digit for that animal equals r. The round in which each animal faints (or never) spells out the spoiled barrel's digits. Conversely, p animals cannot produce more than (t + 1)^p different outcomes.",
        "algorithm": "states = minutesToTest / minutesToDie + 1. Start with p = 0 and reach = 1; while reach < buckets multiply reach by states and add 1 to p. Return p.",
        "complexity": "At most about log2(buckets) multiplications.",
        "time": "O(log buckets)",
        "space": "O(1)",
    },
    edge_cases="buckets = 1 (answer 0); minutesToTest < 2 * minutesToDie (only one round); many rounds with few barrels.",
    pitfalls="Using base 2 (binary) even when several rounds are possible; floating-point logarithms that round the wrong way on exact powers.",
    solutions={
        "python": '''
def poorPigs(buckets: int, minutesToDie: int, minutesToTest: int) -> int:
    states = minutesToTest // minutesToDie + 1
    pigs, reach = 0, 1
    while reach < buckets:
        reach *= states
        pigs += 1
    return pigs
''',
        "javascript": '''
function poorPigs(buckets, minutesToDie, minutesToTest) {
    const states = Math.floor(minutesToTest / minutesToDie) + 1;
    let pigs = 0, reach = 1;
    while (reach < buckets) {
        reach *= states;
        pigs++;
    }
    return pigs;
}
''',
        "java": '''
class Solution {
    public int poorPigs(int buckets, int minutesToDie, int minutesToTest) {
        int states = minutesToTest / minutesToDie + 1;
        int pigs = 0;
        long reach = 1;
        while (reach < buckets) {
            reach *= states;
            pigs++;
        }
        return pigs;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int poorPigs(int buckets, int minutesToDie, int minutesToTest) {
        int states = minutesToTest / minutesToDie + 1;
        int pigs = 0;
        long long reach = 1;
        while (reach < buckets) {
            reach *= states;
            pigs++;
        }
        return pigs;
    }
};
''',
        "c": '''
int poorPigs(int buckets, int minutesToDie, int minutesToTest) {
    int states = minutesToTest / minutesToDie + 1;
    int pigs = 0;
    long long reach = 1;
    while (reach < buckets) {
        reach *= states;
        pigs++;
    }
    return pigs;
}
''',
        "go": '''
func poorPigs(buckets int, minutesToDie int, minutesToTest int) int {
    states := minutesToTest/minutesToDie + 1
    pigs, reach := 0, 1
    for reach < buckets {
        reach *= states
        pigs++
    }
    return pigs
}
''',
        "csharp": '''
public class Solution {
    public int poorPigs(int buckets, int minutesToDie, int minutesToTest) {
        int states = minutesToTest / minutesToDie + 1;
        int pigs = 0;
        long reach = 1;
        while (reach < buckets) {
            reach *= states;
            pigs++;
        }
        return pigs;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Integer Replacement
# ---------------------------------------------------------------------------------------------

def _rand_int_replace(rng):
    e = rng.randint(1, 31)
    return (rng.randint(1, min(2**31 - 1, 2**e)),)


P(
    "Integer Replacement",
    difficulty="medium",
    tags=["Math", "Greedy", "Bit Manipulation"],
    companies=["Google", "Baidu"],
    description="""Start from a positive integer n and repeat until it becomes 1:
- if the current value is even, halve it;
- if it is odd, either add 1 or subtract 1 (your choice).

Return the smallest number of operations needed to reach 1.

Constraints:
- 1 <= n <= 2^31 - 1
- Intermediate values can reach 2^31, so use 64-bit arithmetic where needed.""",
    fn="integerReplacement",
    params=[("n", "int")],
    returns="int",
    examples=[(12,), (15,), (1,)],
    example_notes=[
        "12 -> 6 -> 3 -> 2 -> 1.",
        "15 -> 16 -> 8 -> 4 -> 2 -> 1; going down first (15 -> 14 -> 7 -> ...) takes 6 steps.",
        "Already 1, no operations.",
    ],
    cases=[
        (2,), (3,), (4,), (5,), (7,), (17,), (2147483647,), (2147483646,), (1073741824,), (1073741823,),
        (1431655765,), (65535,), (99999999,),
    ],
    gen=_rand_int_replace,
    hints=[
        "Even numbers have only one choice. For odd numbers, think about how many trailing zero bits n - 1 and n + 1 have.",
        "Prefer the neighbour that is divisible by 4: it lets you halve twice in a row. The one exception is 3, where going down to 2 is better.",
    ],
    approach={
        "title": "Greedy on the Last Two Bits",
        "pattern": "Bit greedy: choose the move that creates more trailing zeros.",
        "intuition": "For odd n, one of n - 1 and n + 1 is divisible by 4. Moving to that one removes at least two bits of work afterwards, and it is never worse than the other choice, except at n = 3 where 3 -> 2 -> 1 beats 3 -> 4 -> 2 -> 1.",
        "algorithm": "Use a 64-bit value x = n and a counter. While x > 1: if x is even, x /= 2; else if x == 3 or x % 4 == 1, x -= 1; else x += 1. Count every step.",
        "complexity": "Each two steps remove at least one bit.",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (0 steps); n = 3; n = 2^31 - 1, where adding 1 overflows a 32-bit integer.",
    pitfalls="Overflow on n + 1 for n = 2^31 - 1; plain BFS or recursion without memoisation on large n.",
    solutions={
        "python": '''
def integerReplacement(n: int) -> int:
    steps = 0
    while n > 1:
        if n % 2 == 0:
            n //= 2
        elif n == 3 or n % 4 == 1:
            n -= 1
        else:
            n += 1
        steps += 1
    return steps
''',
        "javascript": '''
function integerReplacement(n) {
    let x = n, steps = 0;
    while (x > 1) {
        if (x % 2 === 0) x /= 2;
        else if (x === 3 || x % 4 === 1) x -= 1;
        else x += 1;
        steps++;
    }
    return steps;
}
''',
        "java": '''
class Solution {
    public int integerReplacement(int n) {
        long x = n;
        int steps = 0;
        while (x > 1) {
            if (x % 2 == 0) x /= 2;
            else if (x == 3 || x % 4 == 1) x -= 1;
            else x += 1;
            steps++;
        }
        return steps;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int integerReplacement(int n) {
        long long x = n;
        int steps = 0;
        while (x > 1) {
            if (x % 2 == 0) x /= 2;
            else if (x == 3 || x % 4 == 1) x -= 1;
            else x += 1;
            steps++;
        }
        return steps;
    }
};
''',
        "c": '''
int integerReplacement(int n) {
    long long x = n;
    int steps = 0;
    while (x > 1) {
        if (x % 2 == 0) x /= 2;
        else if (x == 3 || x % 4 == 1) x -= 1;
        else x += 1;
        steps++;
    }
    return steps;
}
''',
        "go": '''
func integerReplacement(n int) int {
    x := int64(n)
    steps := 0
    for x > 1 {
        if x%2 == 0 {
            x /= 2
        } else if x == 3 || x%4 == 1 {
            x--
        } else {
            x++
        }
        steps++
    }
    return steps
}
''',
        "csharp": '''
public class Solution {
    public int integerReplacement(int n) {
        long x = n;
        int steps = 0;
        while (x > 1) {
            if (x % 2 == 0) x /= 2;
            else if (x == 3 || x % 4 == 1) x -= 1;
            else x += 1;
            steps++;
        }
        return steps;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Magical String
# ---------------------------------------------------------------------------------------------

P(
    "Magical String",
    difficulty="medium",
    tags=["Two Pointers", "String"],
    companies=["Google"],
    description="""Consider the infinite string s made only of the characters '1' and '2' that describes itself: if you split s into maximal blocks of equal characters and write down the block lengths in order, you get s again. It begins with '1', and the blocks alternate between 1's and 2's:

s = 1 22 11 2 1 22 1 22 11 2 11 22 ...

The block lengths are 1, 2, 2, 1, 1, 2, 1, 2, 2, 1, 2, 2, ..., which is s itself.

Given n, return how many '1' characters appear among the first n characters of s.

Constraints:
- 1 <= n <= 10^5""",
    fn="magicalString",
    params=[("n", "int")],
    returns="int",
    examples=[(7,), (1,), (12,)],
    example_notes=[
        "The first 7 characters are 1221121, which contain four 1's.",
        "",
        "The first 12 characters are 122112122122, which contain five 1's.",
    ],
    cases=[(2,), (3,), (4,), (5,), (6,), (10,), (20,), (99,), (100000,), (99999,), (54321,), (31,), (1000,)],
    gen=lambda rng: (rng.randint(1, rng.choice([30, 1000, 10**5])),),
    hints=[
        "Build the string itself. The known prefix tells you how long each next block must be.",
        "Keep a read pointer to the character that gives the next block length and a write pointer at the end; the block characters alternate 1, 2, 1, 2, ...",
    ],
    approach={
        "title": "Generate with Two Pointers",
        "pattern": "Self-describing sequence built with a slow read pointer and a fast write pointer.",
        "intuition": "Character i of s tells the length of block i, and the write position is always ahead of the read position, so the string can be extended using only characters that already exist.",
        "algorithm": "Start with s = [1, 2, 2], read = 2, next value = 1. While the length is below n: append s[read] copies of the next value, flip the next value between 1 and 2, and move read forward. Count the 1's among the first n entries.",
        "complexity": "Every character is written once.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="n = 1, 2, 3 (inside the fixed start); a block that runs past position n.",
    pitfalls="Counting characters of the last block beyond n; starting the read pointer at the wrong index.",
    solutions={
        "python": '''
def magicalString(n: int) -> int:
    s = [1, 2, 2]
    read, value = 2, 1
    while len(s) < n:
        s.extend([value] * s[read])
        value = 3 - value
        read += 1
    return s[:n].count(1)
''',
        "javascript": '''
function magicalString(n) {
    const s = [1, 2, 2];
    let read = 2, value = 1;
    while (s.length < n) {
        for (let k = 0; k < s[read]; k++) s.push(value);
        value = 3 - value;
        read++;
    }
    let ones = 0;
    for (let i = 0; i < n; i++) if (s[i] === 1) ones++;
    return ones;
}
''',
        "java": '''
class Solution {
    public int magicalString(int n) {
        int[] s = new int[Math.max(n, 3) + 3];
        s[0] = 1; s[1] = 2; s[2] = 2;
        int read = 2, len = 3, value = 1;
        while (len < n) {
            for (int k = 0; k < s[read]; k++) s[len++] = value;
            value = 3 - value;
            read++;
        }
        int ones = 0;
        for (int i = 0; i < n; i++) if (s[i] == 1) ones++;
        return ones;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int magicalString(int n) {
        vector<int> s = {1, 2, 2};
        int read = 2, value = 1;
        while ((int) s.size() < n) {
            for (int k = 0; k < s[read]; k++) s.push_back(value);
            value = 3 - value;
            read++;
        }
        int ones = 0;
        for (int i = 0; i < n; i++) if (s[i] == 1) ones++;
        return ones;
    }
};
''',
        "c": '''
int magicalString(int n) {
    int cap = (n > 3 ? n : 3) + 3;
    int* s = malloc(sizeof(int) * cap);
    s[0] = 1; s[1] = 2; s[2] = 2;
    int read = 2, len = 3, value = 1;
    while (len < n) {
        for (int k = 0; k < s[read]; k++) s[len++] = value;
        value = 3 - value;
        read++;
    }
    int ones = 0;
    for (int i = 0; i < n; i++) if (s[i] == 1) ones++;
    free(s);
    return ones;
}
''',
        "go": '''
func magicalString(n int) int {
    s := []int{1, 2, 2}
    read, value := 2, 1
    for len(s) < n {
        for k := 0; k < s[read]; k++ {
            s = append(s, value)
        }
        value = 3 - value
        read++
    }
    ones := 0
    for i := 0; i < n; i++ {
        if s[i] == 1 {
            ones++
        }
    }
    return ones
}
''',
        "csharp": '''
public class Solution {
    public int magicalString(int n) {
        var s = new List<int> { 1, 2, 2 };
        int read = 2, value = 1;
        while (s.Count < n) {
            for (int k = 0; k < s[read]; k++) s.Add(value);
            value = 3 - value;
            read++;
        }
        int ones = 0;
        for (int i = 0; i < n; i++) if (s[i] == 1) ones++;
        return ones;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Preimage Size of Factorial Zeroes Function
# ---------------------------------------------------------------------------------------------

def _fact_zeros(x):
    c = 0
    while x:
        x //= 5
        c += x
    return c


def _rand_preimage(rng):
    if rng.random() < 0.5:
        return (_fact_zeros(rng.randint(0, 4 * 10**9)),)
    return (rng.randint(0, rng.choice([100, 10**5, 10**9])),)


P(
    "Preimage Size of Factorial Zeroes Function",
    difficulty="hard",
    tags=["Math", "Binary Search"],
    companies=["Adobe", "Google"],
    description="""Let z(x) be the number of zeros at the end of x! (x factorial, with 0! = 1). For example z(4) = 0 since 4! = 24, and z(10) = 2 since 10! = 3628800.

Given k, return how many non-negative integers x satisfy z(x) = k.

Constraints:
- 0 <= k <= 10^9
- The x values involved go beyond 2^31 - 1, so use 64-bit integers for them.""",
    fn="preimageSizeFZF",
    params=[("k", "int")],
    returns="int",
    examples=[(1,), (5,), (0,)],
    example_notes=[
        "z(5) = z(6) = z(7) = z(8) = z(9) = 1.",
        "z(24) = 4 but z(25) = 6: 25 adds two factors of 5 at once, so no x has exactly 5 trailing zeros.",
        "x = 0, 1, 2, 3, 4.",
    ],
    cases=[
        (2,), (6,), (11,), (29,), (30,), (31,), (1000000000,), (999999999,), (249999998,), (250000000,),
        (124999999,), (156,), (155,),
    ],
    gen=_rand_preimage,
    hints=[
        "z(x) only changes when x passes a multiple of 5, so every value it takes is taken by exactly 5 consecutive x. The answer is 0 or 5.",
        "z(x) = x/5 + x/25 + x/125 + ... is non-decreasing. Binary search the smallest x with z(x) >= k and check whether z(x) equals k.",
        "z(5k) >= k, so the search range [0, 5k] is enough; it needs 64-bit integers.",
    ],
    approach={
        "title": "Binary Search on a Monotone Function",
        "pattern": "Binary search over the answer space of a non-decreasing function.",
        "intuition": "Trailing zeros come from factors of 5. z is constant on blocks of five consecutive numbers and jumps at multiples of 5, sometimes by more than 1 (at multiples of 25, 125, ...), skipping values. So k is hit by exactly five x or by none.",
        "algorithm": "Binary search lo = 0, hi = 5k for the smallest x with z(x) >= k, computing z(x) by repeatedly dividing by 5. Return 5 if z(x) == k, else 0.",
        "complexity": "log(5k) search steps, each with log5(x) divisions.",
        "time": "O(log^2 k)",
        "space": "O(1)",
    },
    edge_cases="k = 0 (x = 0..4); values skipped right after multiples of 25, 125, ...; k = 10^9.",
    pitfalls="Searching x in 32-bit integers; looping over x one by one; expecting answers other than 0 and 5.",
    solutions={
        "python": '''
def preimageSizeFZF(k: int) -> int:
    def zeros(x: int) -> int:
        c = 0
        while x:
            x //= 5
            c += x
        return c

    lo, hi = 0, 5 * k
    while lo < hi:
        mid = (lo + hi) // 2
        if zeros(mid) < k:
            lo = mid + 1
        else:
            hi = mid
    return 5 if zeros(lo) == k else 0
''',
        "javascript": '''
function preimageSizeFZF(k) {
    const zeros = (x) => {
        let c = 0;
        while (x > 0) {
            x = Math.floor(x / 5);
            c += x;
        }
        return c;
    };
    let lo = 0, hi = 5 * k;
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (zeros(mid) < k) lo = mid + 1;
        else hi = mid;
    }
    return zeros(lo) === k ? 5 : 0;
}
''',
        "java": '''
class Solution {
    private long zeros(long x) {
        long c = 0;
        while (x > 0) {
            x /= 5;
            c += x;
        }
        return c;
    }

    public int preimageSizeFZF(int k) {
        long lo = 0, hi = 5L * k;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (zeros(mid) < k) lo = mid + 1;
            else hi = mid;
        }
        return zeros(lo) == k ? 5 : 0;
    }
}
''',
        "cpp": '''
class Solution {
    long long zeros(long long x) {
        long long c = 0;
        while (x > 0) {
            x /= 5;
            c += x;
        }
        return c;
    }
public:
    int preimageSizeFZF(int k) {
        long long lo = 0, hi = 5LL * k;
        while (lo < hi) {
            long long mid = lo + (hi - lo) / 2;
            if (zeros(mid) < k) lo = mid + 1;
            else hi = mid;
        }
        return zeros(lo) == k ? 5 : 0;
    }
};
''',
        "c": '''
static long long trailingZeros(long long x) {
    long long c = 0;
    while (x > 0) {
        x /= 5;
        c += x;
    }
    return c;
}

int preimageSizeFZF(int k) {
    long long lo = 0, hi = 5LL * k;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (trailingZeros(mid) < k) lo = mid + 1;
        else hi = mid;
    }
    return trailingZeros(lo) == k ? 5 : 0;
}
''',
        "go": '''
func preimageSizeFZF(k int) int {
    zeros := func(x int64) int64 {
        c := int64(0)
        for x > 0 {
            x /= 5
            c += x
        }
        return c
    }
    target := int64(k)
    lo, hi := int64(0), 5*target
    for lo < hi {
        mid := lo + (hi-lo)/2
        if zeros(mid) < target {
            lo = mid + 1
        } else {
            hi = mid
        }
    }
    if zeros(lo) == target {
        return 5
    }
    return 0
}
''',
        "csharp": '''
public class Solution {
    private static long Zeros(long x) {
        long c = 0;
        while (x > 0) {
            x /= 5;
            c += x;
        }
        return c;
    }

    public int preimageSizeFZF(int k) {
        long lo = 0, hi = 5L * k;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (Zeros(mid) < k) lo = mid + 1;
            else hi = mid;
        }
        return Zeros(lo) == k ? 5 : 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Component Size by Common Factor
# ---------------------------------------------------------------------------------------------

def _component_nums(rng, n, hi):
    mode = rng.randrange(3)
    vals = set()
    if mode == 0:
        while len(vals) < n:
            vals.add(rng.randint(1, hi))
    elif mode == 1:
        # mostly primes and prime multiples of a few bases: many small components
        bases = [rng.choice([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]) for _ in range(rng.randint(1, 4))]
        primes = [p for p in range(2, min(hi, 3000) + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
        for _ in range(n * 20):
            if len(vals) >= n:
                break
            if rng.random() < 0.5:
                vals.add(rng.choice(primes))
            else:
                b = rng.choice(bases)
                vals.add(min(hi, b * rng.randint(1, max(1, hi // b))))
        while len(vals) < n:
            vals.add(rng.randint(1, hi))
    else:
        while len(vals) < n:
            vals.add(rng.choice([2, 3, 5, 7]) * rng.randint(1, max(1, hi // 7)) if rng.random() < 0.3
                     else rng.randint(1, hi))
    out = list(vals)
    rng.shuffle(out)
    return out


def _rand_component(rng):
    hi = rng.choice([20, 100, 1000, 10**5])
    n = rng.randint(1, min(40, hi))
    return (_component_nums(rng, n, hi),)


_BIG_COMPONENT = [
    (_component_nums(_R71, 6000, 10**5),),
    (_component_nums(_R71, 3000, 10**5),),
    ([p for p in range(2, 30000) if all(p % q for q in range(2, int(p ** 0.5) + 1))][:3000],),
]

P(
    "Largest Component Size by Common Factor",
    difficulty="hard",
    tags=["Array", "Hash Table", "Math", "Union Find", "Number Theory"],
    companies=["Google", "Amazon"],
    description="""You are given an array nums of distinct positive integers. Build a graph with one node per value and an edge between two values whenever they share a common factor greater than 1.

Return the number of nodes in the largest connected component of this graph.

Constraints:
- 1 <= nums.length <= 6000
- 1 <= nums[i] <= 10^5
- All values in nums are distinct.""",
    fn="largestComponentSize",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([6, 10, 35, 11],), ([9, 25, 49, 14, 7],), ([8, 15, 22, 33, 49, 1],)],
    example_notes=[
        "6-10 share 2 and 10-35 share 5, so 6, 10 and 35 are connected; 11 is alone.",
        "49, 14 and 7 share the factor 7; 9 and 25 are each alone.",
        "8-22 share 2 and 22-33 share 11, and 15-33 share 3, so 8, 22, 33 and 15 form one component.",
    ],
    cases=[
        ([1],), ([7],), ([2, 3],), ([2, 4],), ([1, 2, 3, 5, 7, 11],), ([2, 3, 6, 7, 4, 12, 21, 39],),
        ([99991, 99989, 99971],), ([100000, 99999, 99998, 99997],), ([30, 77, 143, 221, 323, 437],),
    ] + _BIG_COMPONENT,
    gen=_rand_component,
    hints=[
        "Comparing every pair with gcd is O(n^2). Instead connect each number to its prime factors.",
        "Two numbers sharing a prime p both get joined to p, so a union-find over values (numbers and primes) captures the components.",
        "Precompute the smallest prime factor of every value up to max(nums) with a sieve to factor each number quickly; then count how many numbers land in each root.",
    ],
    approach={
        "title": "Union-Find over Prime Factors",
        "pattern": "Union-find with auxiliary nodes: link items through shared attributes instead of pairwise.",
        "intuition": "Sharing a factor greater than 1 means sharing a prime. If every number is merged with each of its primes, two numbers end up in the same set exactly when a chain of shared primes connects them.",
        "algorithm": "Sieve the smallest prime factor up to M = max(nums). Make a union-find over 0..M. For each value v, repeatedly take p = spf[x], union(v, p) and divide all p's out of x. Finally count find(v) over all v and return the largest count.",
        "complexity": "Sieve O(M log log M); each number has O(log v) prime factors; near-constant union-find operations.",
        "time": "O(M log log M + n log M)",
        "space": "O(M)",
    },
    edge_cases="The value 1 (no prime factors, always alone); a single number; all primes (answer 1); values sharing only large prime factors.",
    pitfalls="Pairwise gcd checks (too slow); trial division up to v for every number without a sieve; counting the prime helper nodes as part of the component size.",
    solutions={
        "python": '''
def largestComponentSize(nums: List[int]) -> int:
    top = max(nums)
    spf = list(range(top + 1))
    i = 2
    while i * i <= top:
        if spf[i] == i:
            for j in range(i * i, top + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    parent = list(range(top + 1))

    def find_set(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for v in nums:
        x = v
        while x > 1:
            p = spf[x]
            a, b = find_set(v), find_set(p)
            if a != b:
                parent[a] = b
            while x % p == 0:
                x //= p
    count = Counter(find_set(v) for v in nums)
    return max(count.values())
''',
        "javascript": '''
function largestComponentSize(nums) {
    const top = Math.max(...nums);
    const spf = new Int32Array(top + 1);
    for (let i = 0; i <= top; i++) spf[i] = i;
    for (let i = 2; i * i <= top; i++) {
        if (spf[i] !== i) continue;
        for (let j = i * i; j <= top; j += i) if (spf[j] === j) spf[j] = i;
    }
    const parent = new Int32Array(top + 1);
    for (let i = 0; i <= top; i++) parent[i] = i;
    const findSet = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    for (const v of nums) {
        let x = v;
        while (x > 1) {
            const p = spf[x];
            const a = findSet(v), b = findSet(p);
            if (a !== b) parent[a] = b;
            while (x % p === 0) x /= p;
        }
    }
    const count = new Int32Array(top + 1);
    let best = 0;
    for (const v of nums) best = Math.max(best, ++count[findSet(v)]);
    return best;
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int findSet(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int largestComponentSize(int[] nums) {
        int top = 0;
        for (int v : nums) top = Math.max(top, v);
        int[] spf = new int[top + 1];
        for (int i = 0; i <= top; i++) spf[i] = i;
        for (int i = 2; (long) i * i <= top; i++) {
            if (spf[i] != i) continue;
            for (int j = i * i; j <= top; j += i) if (spf[j] == j) spf[j] = i;
        }
        parent = new int[top + 1];
        for (int i = 0; i <= top; i++) parent[i] = i;
        for (int v : nums) {
            int x = v;
            while (x > 1) {
                int p = spf[x];
                int a = findSet(v), b = findSet(p);
                if (a != b) parent[a] = b;
                while (x % p == 0) x /= p;
            }
        }
        int[] count = new int[top + 1];
        int best = 0;
        for (int v : nums) best = Math.max(best, ++count[findSet(v)]);
        return best;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int findSet(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }
public:
    int largestComponentSize(vector<int>& nums) {
        int top = *max_element(nums.begin(), nums.end());
        vector<int> spf(top + 1);
        for (int i = 0; i <= top; i++) spf[i] = i;
        for (int i = 2; (long long) i * i <= top; i++) {
            if (spf[i] != i) continue;
            for (int j = i * i; j <= top; j += i) if (spf[j] == j) spf[j] = i;
        }
        parent.assign(top + 1, 0);
        for (int i = 0; i <= top; i++) parent[i] = i;
        for (int v : nums) {
            int x = v;
            while (x > 1) {
                int p = spf[x];
                int a = findSet(v), b = findSet(p);
                if (a != b) parent[a] = b;
                while (x % p == 0) x /= p;
            }
        }
        vector<int> count(top + 1, 0);
        int best = 0;
        for (int v : nums) best = max(best, ++count[findSet(v)]);
        return best;
    }
};
''',
        "c": '''
static int findSet(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

int largestComponentSize(int* nums, int numsSize) {
    int top = 0;
    for (int i = 0; i < numsSize; i++) if (nums[i] > top) top = nums[i];
    int* spf = malloc(sizeof(int) * (top + 1));
    int* parent = malloc(sizeof(int) * (top + 1));
    int* count = calloc(top + 1, sizeof(int));
    for (int i = 0; i <= top; i++) { spf[i] = i; parent[i] = i; }
    for (int i = 2; (long long) i * i <= top; i++) {
        if (spf[i] != i) continue;
        for (int j = i * i; j <= top; j += i) if (spf[j] == j) spf[j] = i;
    }
    for (int i = 0; i < numsSize; i++) {
        int v = nums[i], x = v;
        while (x > 1) {
            int p = spf[x];
            int a = findSet(parent, v), b = findSet(parent, p);
            if (a != b) parent[a] = b;
            while (x % p == 0) x /= p;
        }
    }
    int best = 0;
    for (int i = 0; i < numsSize; i++) {
        int r = findSet(parent, nums[i]);
        if (++count[r] > best) best = count[r];
    }
    free(spf);
    free(parent);
    free(count);
    return best;
}
''',
        "go": '''
func largestComponentSize(nums []int) int {
    top := 0
    for _, v := range nums {
        if v > top {
            top = v
        }
    }
    spf := make([]int, top+1)
    parent := make([]int, top+1)
    for i := 0; i <= top; i++ {
        spf[i] = i
        parent[i] = i
    }
    for i := 2; i*i <= top; i++ {
        if spf[i] != i {
            continue
        }
        for j := i * i; j <= top; j += i {
            if spf[j] == j {
                spf[j] = i
            }
        }
    }
    findSet := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    for _, v := range nums {
        x := v
        for x > 1 {
            p := spf[x]
            a, b := findSet(v), findSet(p)
            if a != b {
                parent[a] = b
            }
            for x%p == 0 {
                x /= p
            }
        }
    }
    count := make([]int, top+1)
    best := 0
    for _, v := range nums {
        r := findSet(v)
        count[r]++
        if count[r] > best {
            best = count[r]
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int FindSet(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int largestComponentSize(int[] nums) {
        int top = nums.Max();
        int[] spf = new int[top + 1];
        for (int i = 0; i <= top; i++) spf[i] = i;
        for (int i = 2; (long) i * i <= top; i++) {
            if (spf[i] != i) continue;
            for (int j = i * i; j <= top; j += i) if (spf[j] == j) spf[j] = i;
        }
        parent = new int[top + 1];
        for (int i = 0; i <= top; i++) parent[i] = i;
        foreach (int v in nums) {
            int x = v;
            while (x > 1) {
                int p = spf[x];
                int a = FindSet(v), b = FindSet(p);
                if (a != b) parent[a] = b;
                while (x % p == 0) x /= p;
            }
        }
        int[] count = new int[top + 1];
        int best = 0;
        foreach (int v in nums) best = Math.Max(best, ++count[FindSet(v)]);
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Similar String Groups
# ---------------------------------------------------------------------------------------------

def _similar_words(rng, n, length, alpha):
    base = [rng.choice(alpha) for _ in range(length)]
    seeds = []
    for _ in range(rng.randint(1, max(1, n // 3))):
        w = base[:]
        rng.shuffle(w)
        seeds.append(w)
    out = []
    for _ in range(n):
        w = rng.choice(seeds)[:]
        for _ in range(rng.choice([0, 1, 1, 2, 3])):
            i, j = rng.randrange(length), rng.randrange(length)
            w[i], w[j] = w[j], w[i]
        out.append("".join(w))
    return out


def _rand_similar(rng):
    length = rng.randint(1, 10)
    alpha = rng.choice(["ab", "abc", "abcdef", "abcdefghijklmnopqrstuvwxyz"])
    return (_similar_words(rng, rng.randint(1, 25), length, alpha),)


_BIG_SIMILAR = [
    (_similar_words(_R71, 300, 20, "abcdefghijklmnopqrst"),),
    (_similar_words(_R71, 300, 12, "abcdefghijkl"),),
    (_similar_words(_R71, 250, 8, "aabbc"),),
]

P(
    "Similar String Groups",
    difficulty="hard",
    tags=["Array", "Hash Table", "String", "Depth-First Search", "Union Find"],
    companies=["Google", "Amazon"],
    description="""Two strings a and b are called similar if they are equal, or if exchanging the characters at two positions of a produces b.

You are given a list strs of lowercase words in which every word is a rearrangement of every other word (they all use exactly the same letters). Similarity links words into groups: two words belong to the same group if a chain of similar pairs connects them (similarity itself is not transitive).

Return the number of groups.

Constraints:
- 1 <= strs.length <= 300
- 1 <= strs[i].length <= 20
- All words have the same length and the same multiset of letters.
- Words may repeat; equal words are similar.""",
    fn="numSimilarGroups",
    params=[("strs", "str[]")],
    returns="int",
    examples=[(["pots", "tops", "stop", "spot", "post"],), (["abc", "bca"],), (["listen", "silent", "enlist"],)],
    example_notes=[
        "pots-tops (exchange p and t) and pots-post (exchange t and s) form one group; stop-spot (exchange t and p) form the other, so there are 2 groups.",
        "bca needs two exchanges to become abc, so each word forms its own group.",
        "",
    ],
    cases=[
        (["a"],), (["ab", "ba"],), (["aa", "aa", "aa"],), (["abcd", "badc", "abdc", "bacd"],),
        (["kayak", "kayak", "kyaak", "aykak"],), (["abcde", "edcba", "bacde", "abced", "dbcae"],),
    ] + _BIG_SIMILAR,
    gen=_rand_similar,
    hints=[
        "Treat each word as a node with an edge between similar words; the answer is the number of connected components.",
        "Because all words are anagrams, two of them are similar exactly when they differ in 0 or 2 positions.",
        "Check every pair (stop comparing a pair after 3 mismatches) and merge similar pairs with union-find or DFS.",
    ],
    approach={
        "title": "Pairwise Check + Union-Find",
        "pattern": "Connected components with union-find on an implicit graph.",
        "intuition": "Groups are connected components of the similarity graph. With anagrams, differing in exactly two positions guarantees that swapping those two positions works, so the edge test is a simple mismatch count.",
        "algorithm": "Initialise a union-find over n words with n components. For every pair i < j, count mismatching positions (break early after 2); if the count is 0 or 2 and the words are in different sets, unite them and decrease the component count. Return the count.",
        "complexity": "n^2 / 2 pairs, each compared in O(L).",
        "time": "O(n^2 * L)",
        "space": "O(n)",
    },
    edge_cases="A single word; duplicate words (always similar); words of length 1; letters repeated inside a word.",
    pitfalls="Assuming similarity is transitive and only comparing with one representative; forgetting that equal words are similar.",
    solutions={
        "python": '''
def numSimilarGroups(strs: List[str]) -> int:
    n = len(strs)
    parent = list(range(n))

    def find_set(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def similar(a, b):
        diff = 0
        for x, y in zip(a, b):
            if x != y:
                diff += 1
                if diff > 2:
                    return False
        return diff != 1

    groups = n
    for i in range(n):
        for j in range(i + 1, n):
            ri, rj = find_set(i), find_set(j)
            if ri != rj and similar(strs[i], strs[j]):
                parent[ri] = rj
                groups -= 1
    return groups
''',
        "javascript": '''
function numSimilarGroups(strs) {
    const n = strs.length;
    const parent = Array.from({ length: n }, (_, i) => i);
    const findSet = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    const similar = (a, b) => {
        let diff = 0;
        for (let k = 0; k < a.length; k++) {
            if (a[k] !== b[k] && ++diff > 2) return false;
        }
        return diff !== 1;
    };
    let groups = n;
    for (let i = 0; i < n; i++) {
        for (let j = i + 1; j < n; j++) {
            const ri = findSet(i), rj = findSet(j);
            if (ri !== rj && similar(strs[i], strs[j])) {
                parent[ri] = rj;
                groups--;
            }
        }
    }
    return groups;
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int findSet(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    private boolean similar(String a, String b) {
        int diff = 0;
        for (int k = 0; k < a.length(); k++) {
            if (a.charAt(k) != b.charAt(k) && ++diff > 2) return false;
        }
        return diff != 1;
    }

    public int numSimilarGroups(String[] strs) {
        int n = strs.length;
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int groups = n;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                int ri = findSet(i), rj = findSet(j);
                if (ri != rj && similar(strs[i], strs[j])) {
                    parent[ri] = rj;
                    groups--;
                }
            }
        }
        return groups;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int findSet(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    static bool similar(const string& a, const string& b) {
        int diff = 0;
        for (size_t k = 0; k < a.size(); k++) {
            if (a[k] != b[k] && ++diff > 2) return false;
        }
        return diff != 1;
    }
public:
    int numSimilarGroups(vector<string>& strs) {
        int n = strs.size();
        parent.resize(n);
        for (int i = 0; i < n; i++) parent[i] = i;
        int groups = n;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                int ri = findSet(i), rj = findSet(j);
                if (ri != rj && similar(strs[i], strs[j])) {
                    parent[ri] = rj;
                    groups--;
                }
            }
        }
        return groups;
    }
};
''',
        "c": '''
static int findSet(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

static bool similarWords(const char* a, const char* b) {
    int diff = 0;
    for (int k = 0; a[k]; k++) {
        if (a[k] != b[k] && ++diff > 2) return false;
    }
    return diff != 1;
}

int numSimilarGroups(char** strs, int strsSize) {
    int* parent = malloc(sizeof(int) * strsSize);
    for (int i = 0; i < strsSize; i++) parent[i] = i;
    int groups = strsSize;
    for (int i = 0; i < strsSize; i++) {
        for (int j = i + 1; j < strsSize; j++) {
            int ri = findSet(parent, i), rj = findSet(parent, j);
            if (ri != rj && similarWords(strs[i], strs[j])) {
                parent[ri] = rj;
                groups--;
            }
        }
    }
    free(parent);
    return groups;
}
''',
        "go": '''
func numSimilarGroups(strs []string) int {
    n := len(strs)
    parent := make([]int, n)
    for i := range parent {
        parent[i] = i
    }
    findSet := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    similar := func(a, b string) bool {
        diff := 0
        for k := 0; k < len(a); k++ {
            if a[k] != b[k] {
                diff++
                if diff > 2 {
                    return false
                }
            }
        }
        return diff != 1
    }
    groups := n
    for i := 0; i < n; i++ {
        for j := i + 1; j < n; j++ {
            ri, rj := findSet(i), findSet(j)
            if ri != rj && similar(strs[i], strs[j]) {
                parent[ri] = rj
                groups--
            }
        }
    }
    return groups
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int FindSet(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    private static bool Similar(string a, string b) {
        int diff = 0;
        for (int k = 0; k < a.Length; k++) {
            if (a[k] != b[k] && ++diff > 2) return false;
        }
        return diff != 1;
    }

    public int numSimilarGroups(string[] strs) {
        int n = strs.Length;
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int groups = n;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                int ri = FindSet(i), rj = FindSet(j);
                if (ri != rj && Similar(strs[i], strs[j])) {
                    parent[ri] = rj;
                    groups--;
                }
            }
        }
        return groups;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Couples Holding Hands
# ---------------------------------------------------------------------------------------------

def _couples_row(rng, pairs):
    row = list(range(2 * pairs))
    if rng.random() < 0.3:
        # only a few disturbances
        for _ in range(rng.randint(0, 3)):
            i, j = rng.randrange(2 * pairs), rng.randrange(2 * pairs)
            row[i], row[j] = row[j], row[i]
    else:
        rng.shuffle(row)
    return row


def _rand_couples(rng):
    return (_couples_row(rng, rng.randint(1, rng.choice([4, 12, 30]))),)


_BIG_COUPLES = [
    (_couples_row(random.Random(7111), 2000),),
    (_couples_row(random.Random(7112), 1500),),
    ([(i + 1) % 3000 for i in range(3000)],),
]

P(
    "Couples Holding Hands",
    difficulty="hard",
    tags=["Greedy", "Depth-First Search", "Union Find", "Graph"],
    companies=["Google", "Amazon"],
    description="""There are n couples sitting in a row of 2n seats. People are numbered 0 to 2n - 1 and the couples are (0, 1), (2, 3), ..., (2n - 2, 2n - 1). row[i] is the person sitting in seat i.

Seats 2k and 2k + 1 form a bench (for k = 0, 1, ..., n - 1). In one swap, any two people exchange seats. Return the smallest number of swaps after which every couple shares a bench.

Constraints:
- 2n == row.length
- 1 <= n <= 2000
- row is a permutation of 0, 1, ..., 2n - 1.""",
    fn="minSwapsCouples",
    params=[("row", "int[]")],
    returns="int",
    examples=[([2, 0, 1, 3],), ([1, 0, 3, 2],), ([0, 2, 4, 1, 3, 5],)],
    example_notes=[
        "Swap persons 0 and 3: the benches become (2, 3) and (0, 1).",
        "Every couple already shares a bench.",
        "Three couples are mixed in a cycle across three benches, which takes two swaps.",
    ],
    cases=[
        ([0, 1],), ([1, 0],), ([0, 2, 1, 3],), ([3, 2, 0, 1],), ([5, 4, 2, 6, 3, 1, 0, 7],),
        ([0, 3, 2, 5, 4, 7, 6, 1],), ([1, 2, 3, 4, 5, 6, 7, 0],), ([9, 2, 4, 1, 0, 7, 6, 8, 3, 5],),
    ] + _BIG_COUPLES,
    gen=_rand_couples,
    hints=[
        "Look at benches as nodes and couples as edges between the benches their two members sit on. What does the graph look like?",
        "Every bench has degree 2, so the graph is a union of cycles. A cycle through c benches needs exactly c - 1 swaps.",
        "Equivalently, greedy works: go bench by bench and, if the left person's partner is not on the right, swap the partner into the right seat. Keep a position array so each swap is O(1).",
    ],
    approach={
        "title": "Greedy Seating with a Position Index",
        "pattern": "Cycle decomposition of a permutation, implemented greedily.",
        "intuition": "Fixing a bench by bringing the left person's partner next to them never hurts: each swap completes at least one couple and splits a cycle of benches into a fixed bench and a shorter cycle. The total is (number of benches) - (number of cycles), which is optimal.",
        "algorithm": "Store pos[person] = seat. For i = 0, 2, 4, ...: partner = row[i] xor 1. If row[i + 1] != partner, let j = pos[partner]; swap row[i + 1] and row[j], update both positions, and count one swap.",
        "complexity": "One pass, O(1) per bench.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="One couple; everyone already seated correctly; a single long cycle through all benches.",
    pitfalls="Searching for the partner with a linear scan each time (O(n^2), still fine here but avoidable); forgetting to update the position array after a swap; computing the partner as x + 1 instead of x xor 1.",
    solutions={
        "python": '''
def minSwapsCouples(row: List[int]) -> int:
    row = row[:]
    pos = [0] * len(row)
    for i, p in enumerate(row):
        pos[p] = i
    swaps = 0
    for i in range(0, len(row), 2):
        partner = row[i] ^ 1
        if row[i + 1] != partner:
            j = pos[partner]
            row[i + 1], row[j] = row[j], row[i + 1]
            pos[row[j]] = j
            pos[partner] = i + 1
            swaps += 1
    return swaps
''',
        "javascript": '''
function minSwapsCouples(row) {
    const seats = row.slice();
    const pos = new Array(seats.length);
    seats.forEach((p, i) => { pos[p] = i; });
    let swaps = 0;
    for (let i = 0; i < seats.length; i += 2) {
        const partner = seats[i] ^ 1;
        if (seats[i + 1] !== partner) {
            const j = pos[partner];
            seats[j] = seats[i + 1];
            pos[seats[j]] = j;
            seats[i + 1] = partner;
            pos[partner] = i + 1;
            swaps++;
        }
    }
    return swaps;
}
''',
        "java": '''
class Solution {
    public int minSwapsCouples(int[] row) {
        int[] seats = row.clone();
        int[] pos = new int[seats.length];
        for (int i = 0; i < seats.length; i++) pos[seats[i]] = i;
        int swaps = 0;
        for (int i = 0; i < seats.length; i += 2) {
            int partner = seats[i] ^ 1;
            if (seats[i + 1] != partner) {
                int j = pos[partner];
                seats[j] = seats[i + 1];
                pos[seats[j]] = j;
                seats[i + 1] = partner;
                pos[partner] = i + 1;
                swaps++;
            }
        }
        return swaps;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minSwapsCouples(vector<int>& row) {
        vector<int> seats = row;
        vector<int> pos(seats.size());
        for (size_t i = 0; i < seats.size(); i++) pos[seats[i]] = i;
        int swaps = 0;
        for (size_t i = 0; i < seats.size(); i += 2) {
            int partner = seats[i] ^ 1;
            if (seats[i + 1] != partner) {
                int j = pos[partner];
                seats[j] = seats[i + 1];
                pos[seats[j]] = j;
                seats[i + 1] = partner;
                pos[partner] = i + 1;
                swaps++;
            }
        }
        return swaps;
    }
};
''',
        "c": '''
int minSwapsCouples(int* row, int rowSize) {
    int* seats = malloc(sizeof(int) * rowSize);
    int* pos = malloc(sizeof(int) * rowSize);
    for (int i = 0; i < rowSize; i++) {
        seats[i] = row[i];
        pos[row[i]] = i;
    }
    int swaps = 0;
    for (int i = 0; i < rowSize; i += 2) {
        int partner = seats[i] ^ 1;
        if (seats[i + 1] != partner) {
            int j = pos[partner];
            seats[j] = seats[i + 1];
            pos[seats[j]] = j;
            seats[i + 1] = partner;
            pos[partner] = i + 1;
            swaps++;
        }
    }
    free(seats);
    free(pos);
    return swaps;
}
''',
        "go": '''
func minSwapsCouples(row []int) int {
    seats := append([]int(nil), row...)
    pos := make([]int, len(seats))
    for i, p := range seats {
        pos[p] = i
    }
    swaps := 0
    for i := 0; i < len(seats); i += 2 {
        partner := seats[i] ^ 1
        if seats[i+1] != partner {
            j := pos[partner]
            seats[j] = seats[i+1]
            pos[seats[j]] = j
            seats[i+1] = partner
            pos[partner] = i + 1
            swaps++
        }
    }
    return swaps
}
''',
        "csharp": '''
public class Solution {
    public int minSwapsCouples(int[] row) {
        int[] seats = (int[]) row.Clone();
        int[] pos = new int[seats.Length];
        for (int i = 0; i < seats.Length; i++) pos[seats[i]] = i;
        int swaps = 0;
        for (int i = 0; i < seats.Length; i += 2) {
            int partner = seats[i] ^ 1;
            if (seats[i + 1] != partner) {
                int j = pos[partner];
                seats[j] = seats[i + 1];
                pos[seats[j]] = j;
                seats[i + 1] = partner;
                pos[partner] = i + 1;
                swaps++;
            }
        }
        return swaps;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Bricks Falling When Hit
# ---------------------------------------------------------------------------------------------

def _brick_case(rng, m, n, density, hits_count):
    grid = [[1 if rng.random() < density else 0 for _ in range(n)] for _ in range(m)]
    cells = [(r, c) for r in range(m) for c in range(n)]
    bricks = [rc for rc in cells if grid[rc[0]][rc[1]] == 1]
    chosen = set()
    want = min(hits_count, len(cells))
    while len(chosen) < want:
        if bricks and rng.random() < 0.8:
            chosen.add(rng.choice(bricks))
        else:
            chosen.add(rng.choice(cells))
    hits = [list(rc) for rc in chosen]
    rng.shuffle(hits)
    return (grid, hits)


def _rand_bricks(rng):
    m, n = rng.randint(1, 8), rng.randint(1, 8)
    return _brick_case(rng, m, n, rng.choice([0.5, 0.7, 0.9]), rng.randint(1, min(10, m * n)))


_BIG_BRICKS = [
    _brick_case(random.Random(7121), 100, 100, 0.75, 1500),
    _brick_case(random.Random(7122), 120, 80, 0.62, 800),
    ([[1] * 150 for _ in range(60)], [[0, c] for c in range(149, -1, -2)] + [[0, c] for c in range(0, 150, 2)]),
]

P(
    "Bricks Falling When Hit",
    difficulty="hard",
    tags=["Array", "Union Find", "Matrix"],
    companies=["Google", "Amazon"],
    description="""A wall is described by an m x n binary grid: grid[r][c] = 1 is a brick and 0 is empty space. A brick is stable if it is in the top row (r = 0), or if it shares a side with another stable brick.

You are given a list hits of distinct cells [r, c] that are struck one after another. A strike removes the brick at that cell, if there is one. Right after each strike, every brick that is no longer stable falls and disappears from the grid at once (falling bricks never land on other bricks).

Return an array whose i-th value is the number of bricks that fall because of the i-th strike. The brick removed directly by the strike is not counted, and striking an empty cell makes nothing fall.

Constraints:
- 1 <= m, n <= 150, m * n <= 10^4
- grid[r][c] is 0 or 1. Bricks that are already unstable in the initial grid are ignored: they are never counted as falling.
- 1 <= hits.length <= min(2000, m * n)
- hits[i] = [r, c] with 0 <= r < m, 0 <= c < n, and all hits are distinct.""",
    fn="hitBricks",
    params=[("grid", "int[][]"), ("hits", "int[][]")],
    returns="int[]",
    examples=[
        ([[1, 0, 0, 0], [1, 1, 1, 0]], [[1, 0]]),
        ([[1, 1, 1], [0, 1, 0], [0, 1, 1]], [[0, 1], [1, 1]]),
        ([[1, 0, 1], [1, 1, 1]], [[0, 0], [0, 2]]),
    ],
    example_notes=[
        "Removing (1,0) leaves (1,1) and (1,2) attached to nothing stable, so both fall.",
        "Striking (0,1) leaves (1,1), (2,1) and (2,2) hanging from nothing: 3 fall. The second strike hits an empty cell.",
        "After the first strike the bottom row still hangs from (0,2). The second strike removes that support, so the 3 bricks of the bottom row fall.",
    ],
    cases=[
        ([[1]], [[0, 0]]), ([[0]], [[0, 0]]), ([[1], [1], [1]], [[1, 0]]), ([[1], [1], [1]], [[2, 0], [0, 0]]),
        ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[0, 0], [0, 1], [0, 2]]),
        ([[0, 0, 0], [1, 1, 1]], [[1, 1]]),
        ([[1, 0, 1, 0, 1], [1, 1, 1, 1, 1], [0, 0, 1, 0, 0]], [[0, 2], [0, 0], [1, 2], [0, 4]]),
    ] + _BIG_BRICKS,
    gen=_rand_bricks,
    hints=[
        "Simulating each strike forward means a full search of the wall every time. Removals are hard for union-find, but additions are easy.",
        "Apply all strikes first, then put the bricks back in reverse order. Adding a brick back can only connect more bricks to the top.",
        "Use a union-find with a virtual 'roof' node joined to every top-row brick, tracking component sizes. When a brick is restored, the number of bricks that fell for that strike is the growth of the roof component minus 1 (the brick itself).",
    ],
    approach={
        "title": "Reverse Time with Union-Find",
        "pattern": "Offline deletions processed as insertions in reverse, with union-find and a virtual node.",
        "intuition": "A strike that makes bricks fall disconnects them from the roof. Running time backwards, restoring that brick reconnects exactly those bricks, so the size of the roof's component grows by the number that fell plus the restored brick.",
        "algorithm": "Copy the grid and remove every hit cell (remember which hits had a brick). Build a union-find over cells plus a roof node, uniting adjacent bricks and top-row bricks with the roof. For hits in reverse order: skip if the cell was empty; otherwise record size(roof), restore the brick, unite it with the roof if in row 0 and with neighbouring bricks, and set the answer to max(0, size(roof) - before - 1).",
        "complexity": "Each cell is united a constant number of times; union-find operations are almost O(1).",
        "time": "O((m * n + h) * alpha(m * n))",
        "space": "O(m * n)",
    },
    edge_cases="Striking an empty cell; striking a top-row brick; restoring a brick that touches only unstable bricks (answer 0); a single-row grid.",
    pitfalls="Counting the struck brick itself; counting bricks that were never stable in the first place; restoring a cell that was empty before the strike.",
    solutions={
        "python": '''
def hitBricks(grid: List[List[int]], hits: List[List[int]]) -> List[int]:
    m, n = len(grid), len(grid[0])
    g = [row[:] for row in grid]
    for r, c in hits:
        g[r][c] -= 1  # 1 -> 0 (brick removed), 0 -> -1 (was empty)
    roof = m * n
    parent = list(range(m * n + 1))
    size = [1] * (m * n + 1)

    def find_set(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def join(a, b):
        a, b = find_set(a), find_set(b)
        if a == b:
            return
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]

    for r in range(m):
        for c in range(n):
            if g[r][c] == 1:
                if r == 0:
                    join(c, roof)
                if r > 0 and g[r - 1][c] == 1:
                    join(r * n + c, (r - 1) * n + c)
                if c > 0 and g[r][c - 1] == 1:
                    join(r * n + c, r * n + c - 1)
    res = [0] * len(hits)
    for k in range(len(hits) - 1, -1, -1):
        r, c = hits[k]
        if g[r][c] == -1:
            continue
        before = size[find_set(roof)]
        g[r][c] = 1
        if r == 0:
            join(c, roof)
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and g[nr][nc] == 1:
                join(r * n + c, nr * n + nc)
        after = size[find_set(roof)]
        res[k] = max(0, after - before - 1)
    return res
''',
        "javascript": '''
function hitBricks(grid, hits) {
    const m = grid.length, n = grid[0].length;
    const g = grid.map(row => row.slice());
    for (const [r, c] of hits) g[r][c] -= 1;
    const roof = m * n;
    const parent = Array.from({ length: m * n + 1 }, (_, i) => i);
    const size = new Array(m * n + 1).fill(1);
    const findSet = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    const join = (a, b) => {
        a = findSet(a); b = findSet(b);
        if (a === b) return;
        if (size[a] < size[b]) [a, b] = [b, a];
        parent[b] = a;
        size[a] += size[b];
    };
    for (let r = 0; r < m; r++) {
        for (let c = 0; c < n; c++) {
            if (g[r][c] !== 1) continue;
            if (r === 0) join(c, roof);
            if (r > 0 && g[r - 1][c] === 1) join(r * n + c, (r - 1) * n + c);
            if (c > 0 && g[r][c - 1] === 1) join(r * n + c, r * n + c - 1);
        }
    }
    const res = new Array(hits.length).fill(0);
    const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    for (let k = hits.length - 1; k >= 0; k--) {
        const [r, c] = hits[k];
        if (g[r][c] === -1) continue;
        const before = size[findSet(roof)];
        g[r][c] = 1;
        if (r === 0) join(c, roof);
        for (const [dr, dc] of dirs) {
            const nr = r + dr, nc = c + dc;
            if (nr >= 0 && nr < m && nc >= 0 && nc < n && g[nr][nc] === 1) join(r * n + c, nr * n + nc);
        }
        const after = size[findSet(roof)];
        res[k] = Math.max(0, after - before - 1);
    }
    return res;
}
''',
        "java": '''
class Solution {
    private int[] parent, size;

    private int findSet(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    private void join(int a, int b) {
        a = findSet(a); b = findSet(b);
        if (a == b) return;
        if (size[a] < size[b]) { int t = a; a = b; b = t; }
        parent[b] = a;
        size[a] += size[b];
    }

    public int[] hitBricks(int[][] grid, int[][] hits) {
        int m = grid.length, n = grid[0].length;
        int[][] g = new int[m][];
        for (int r = 0; r < m; r++) g[r] = grid[r].clone();
        for (int[] h : hits) g[h[0]][h[1]] -= 1;
        int roof = m * n;
        parent = new int[m * n + 1];
        size = new int[m * n + 1];
        for (int i = 0; i <= m * n; i++) { parent[i] = i; size[i] = 1; }
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (g[r][c] != 1) continue;
                if (r == 0) join(c, roof);
                if (r > 0 && g[r - 1][c] == 1) join(r * n + c, (r - 1) * n + c);
                if (c > 0 && g[r][c - 1] == 1) join(r * n + c, r * n + c - 1);
            }
        }
        int[] res = new int[hits.length];
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int k = hits.length - 1; k >= 0; k--) {
            int r = hits[k][0], c = hits[k][1];
            if (g[r][c] == -1) continue;
            int before = size[findSet(roof)];
            g[r][c] = 1;
            if (r == 0) join(c, roof);
            for (int[] d : dirs) {
                int nr = r + d[0], nc = c + d[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && g[nr][nc] == 1) join(r * n + c, nr * n + nc);
            }
            int after = size[findSet(roof)];
            res[k] = Math.max(0, after - before - 1);
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent, sz;

    int findSet(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    void join(int a, int b) {
        a = findSet(a); b = findSet(b);
        if (a == b) return;
        if (sz[a] < sz[b]) swap(a, b);
        parent[b] = a;
        sz[a] += sz[b];
    }
public:
    vector<int> hitBricks(vector<vector<int>>& grid, vector<vector<int>>& hits) {
        int m = grid.size(), n = grid[0].size();
        vector<vector<int>> g = grid;
        for (auto& h : hits) g[h[0]][h[1]] -= 1;
        int roof = m * n;
        parent.resize(m * n + 1);
        sz.assign(m * n + 1, 1);
        for (int i = 0; i <= m * n; i++) parent[i] = i;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (g[r][c] != 1) continue;
                if (r == 0) join(c, roof);
                if (r > 0 && g[r - 1][c] == 1) join(r * n + c, (r - 1) * n + c);
                if (c > 0 && g[r][c - 1] == 1) join(r * n + c, r * n + c - 1);
            }
        }
        vector<int> res(hits.size(), 0);
        int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        for (int k = (int) hits.size() - 1; k >= 0; k--) {
            int r = hits[k][0], c = hits[k][1];
            if (g[r][c] == -1) continue;
            int before = sz[findSet(roof)];
            g[r][c] = 1;
            if (r == 0) join(c, roof);
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && g[nr][nc] == 1) join(r * n + c, nr * n + nc);
            }
            int after = sz[findSet(roof)];
            res[k] = max(0, after - before - 1);
        }
        return res;
    }
};
''',
        "c": '''
static int findSet(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

static void joinSets(int* parent, int* size, int a, int b) {
    a = findSet(parent, a);
    b = findSet(parent, b);
    if (a == b) return;
    if (size[a] < size[b]) { int t = a; a = b; b = t; }
    parent[b] = a;
    size[a] += size[b];
}

int* hitBricks(int** grid, int gridSize, int* gridColSize, int** hits, int hitsSize, int* hitsColSize, int* returnSize) {
    int m = gridSize, n = gridColSize[0];
    int* g = malloc(sizeof(int) * m * n);
    for (int r = 0; r < m; r++)
        for (int c = 0; c < n; c++) g[r * n + c] = grid[r][c];
    for (int k = 0; k < hitsSize; k++) g[hits[k][0] * n + hits[k][1]] -= 1;
    int roof = m * n;
    int* parent = malloc(sizeof(int) * (m * n + 1));
    int* size = malloc(sizeof(int) * (m * n + 1));
    for (int i = 0; i <= m * n; i++) { parent[i] = i; size[i] = 1; }
    for (int r = 0; r < m; r++) {
        for (int c = 0; c < n; c++) {
            if (g[r * n + c] != 1) continue;
            if (r == 0) joinSets(parent, size, c, roof);
            if (r > 0 && g[(r - 1) * n + c] == 1) joinSets(parent, size, r * n + c, (r - 1) * n + c);
            if (c > 0 && g[r * n + c - 1] == 1) joinSets(parent, size, r * n + c, r * n + c - 1);
        }
    }
    int* res = calloc(hitsSize > 0 ? hitsSize : 1, sizeof(int));
    int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    for (int k = hitsSize - 1; k >= 0; k--) {
        int r = hits[k][0], c = hits[k][1];
        if (g[r * n + c] == -1) continue;
        int before = size[findSet(parent, roof)];
        g[r * n + c] = 1;
        if (r == 0) joinSets(parent, size, c, roof);
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr >= 0 && nr < m && nc >= 0 && nc < n && g[nr * n + nc] == 1)
                joinSets(parent, size, r * n + c, nr * n + nc);
        }
        int after = size[findSet(parent, roof)];
        res[k] = after - before - 1 > 0 ? after - before - 1 : 0;
    }
    free(g);
    free(parent);
    free(size);
    *returnSize = hitsSize;
    return res;
}
''',
        "go": '''
func hitBricks(grid [][]int, hits [][]int) []int {
    m, n := len(grid), len(grid[0])
    g := make([][]int, m)
    for r := range grid {
        g[r] = append([]int(nil), grid[r]...)
    }
    for _, h := range hits {
        g[h[0]][h[1]]--
    }
    roof := m * n
    parent := make([]int, m*n+1)
    size := make([]int, m*n+1)
    for i := range parent {
        parent[i] = i
        size[i] = 1
    }
    findSet := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    join := func(a, b int) {
        a, b = findSet(a), findSet(b)
        if a == b {
            return
        }
        if size[a] < size[b] {
            a, b = b, a
        }
        parent[b] = a
        size[a] += size[b]
    }
    for r := 0; r < m; r++ {
        for c := 0; c < n; c++ {
            if g[r][c] != 1 {
                continue
            }
            if r == 0 {
                join(c, roof)
            }
            if r > 0 && g[r-1][c] == 1 {
                join(r*n+c, (r-1)*n+c)
            }
            if c > 0 && g[r][c-1] == 1 {
                join(r*n+c, r*n+c-1)
            }
        }
    }
    res := make([]int, len(hits))
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    for k := len(hits) - 1; k >= 0; k-- {
        r, c := hits[k][0], hits[k][1]
        if g[r][c] == -1 {
            continue
        }
        before := size[findSet(roof)]
        g[r][c] = 1
        if r == 0 {
            join(c, roof)
        }
        for _, d := range dirs {
            nr, nc := r+d[0], c+d[1]
            if nr >= 0 && nr < m && nc >= 0 && nc < n && g[nr][nc] == 1 {
                join(r*n+c, nr*n+nc)
            }
        }
        after := size[findSet(roof)]
        if after-before-1 > 0 {
            res[k] = after - before - 1
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    private int[] parent, size;

    private int FindSet(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    private void Join(int a, int b) {
        a = FindSet(a); b = FindSet(b);
        if (a == b) return;
        if (size[a] < size[b]) { int t = a; a = b; b = t; }
        parent[b] = a;
        size[a] += size[b];
    }

    public int[] hitBricks(int[][] grid, int[][] hits) {
        int m = grid.Length, n = grid[0].Length;
        int[][] g = new int[m][];
        for (int r = 0; r < m; r++) g[r] = (int[]) grid[r].Clone();
        foreach (int[] h in hits) g[h[0]][h[1]] -= 1;
        int roof = m * n;
        parent = new int[m * n + 1];
        size = new int[m * n + 1];
        for (int i = 0; i <= m * n; i++) { parent[i] = i; size[i] = 1; }
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (g[r][c] != 1) continue;
                if (r == 0) Join(c, roof);
                if (r > 0 && g[r - 1][c] == 1) Join(r * n + c, (r - 1) * n + c);
                if (c > 0 && g[r][c - 1] == 1) Join(r * n + c, r * n + c - 1);
            }
        }
        int[] res = new int[hits.Length];
        int[] dr = { 1, -1, 0, 0 }, dc = { 0, 0, 1, -1 };
        for (int k = hits.Length - 1; k >= 0; k--) {
            int r = hits[k][0], c = hits[k][1];
            if (g[r][c] == -1) continue;
            int before = size[FindSet(roof)];
            g[r][c] = 1;
            if (r == 0) Join(c, roof);
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && g[nr][nc] == 1) Join(r * n + c, nr * n + nc);
            }
            int after = size[FindSet(roof)];
            res[k] = Math.Max(0, after - before - 1);
        }
        return res;
    }
}
''',
    },
)
