"""Replay the two native deadlines and the first common site on complete slices."""
import json
from collections import Counter
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(n, d=1):
    return (3 * n + d) // 2 if n % 2 else n // 2


def trace(n, length, d=1):
    path = [n]
    for _ in range(length):
        path.append(step(path[-1], d))
    return path


def tag(path):
    # Reaching 1 settles the negative answer because 1 and 2 then cycle.
    if 5 in path:
        return True
    n = path[-1]
    for _ in range(4096):
        if n == 1:
            return False
        if n == 5:
            return True
        n = step(n)
    raise ValueError("Unresolved visit-to-five tag")


def firsts(path):
    seen = {}
    for clock, value in enumerate(path):
        seen.setdefault(value, clock)
    return seen


def deadline(first, second):
    common = first.keys() & second.keys()
    return min((max(first[x], second[x]) for x in common), default=None)


def positive(k):
    counts = Counter()
    for u in range(1 << (k - 7), 1 << (k - 6)):
        w = 128 * u + 88
        paths = [trace(w + offset, 12 * k) for offset in range(3)]
        require([p[7] for p in paths] == [27*u+20, 27*u+19, 27*u+20],
                "Incorrect reduced branch")
        require(paths[0][4:] == paths[2][4:], "Outer clocks differ")
        first = [firsts(p) for p in paths]
        left = deadline(first[0], first[1])
        right = deadline(first[1], first[2])
        early = all(m is None or m > k for m in (left, right))
        counts["starts"] += 1
        counts["early_double_survivors"] += early
        counts["all_double_misses_at_12k"] += left is None and right is None
        if tag(paths[0]) == tag(paths[1]):
            continue
        counts["opposite_tags"] += 1
        counts["opposite_tags_on_early_survivors"] += early
        require(left == right, "Opposite tags gave distinct native deadlines")
        if left is None:
            counts["opposite_tags_still_missing_at_12k"] += 1
            continue
        for arm, side in ((0, left), (2, right)):
            require(8 in first[arm] and 8 in first[1], "Missing first 8")
            i, j = first[arm][8], first[1][8]
            require(max(i, j) == side and {paths[arm][i-1], paths[1][j-1]} == {5, 16},
                    "Meeting did not start on the two branches into 8")
        counts["opposite_tags_meeting_at_8_by_k" if left <= k
               else "opposite_tags_meeting_at_8_between_k_and_12k"] += 1
    fields = ("starts", "early_double_survivors", "opposite_tags",
              "opposite_tags_on_early_survivors", "opposite_tags_meeting_at_8_by_k",
              "opposite_tags_meeting_at_8_between_k_and_12k",
              "opposite_tags_still_missing_at_12k", "all_double_misses_at_12k")
    return {"rank": k, **{field: counts[field] for field in fields}}


def control(d, k=16):
    # A middle seed divisible by d stays divisible; either neighbor stays outside.
    witnesses = 0
    for u in range(1 << (k-7), 1 << (k-6)):
        w = 128*u + 88
        if (w+1) % d:
            continue
        paths = [trace(w + i, 12*k, d) for i in range(3)]
        require(all(x % d == 0 for x in paths[1]), "Divisibility lost")
        require(all(x % d for i in (0, 2) for x in paths[i]), "Unexpected divisibility")
        witnesses += 5*d in paths[1]
    return {"rank": k, "d": d, "opposite_scaled_target_tags_permanent_by_divisibility": witnesses}


def delayed_example():
    k, u = 24, 141809
    w = 128 * u + 88
    paths = [trace(w + i, 13*k) for i in range(3)]
    first = [firsts(path) for path in paths]
    tags = [tag(path) for path in paths]
    times = [row[8] for row in first]
    deadlines = [deadline(first[i], first[i+1]) for i in (0, 1)]
    parents = [path[t-1] for path, t in zip(paths, times)]
    require(times == [308, 107, 308] and deadlines == [308, 308],
            "Incorrect late first-8 clocks")
    require(tags == [False, True, False] and parents == [16, 5, 16],
            "Incorrect late first-8 histories")
    return {"rank": k, "start": w, "u": u, "first_8_clocks": times,
            "predecessors": parents, "meeting_deadlines": deadlines, "deadline_test": 12*k}


def main():
    receipt = {"positive": [positive(k) for k in (16, 18, 20)],
               "controls": [control(d) for d in (5, 7, 13, 61)],
               "selected_late_example": delayed_example()}
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()
