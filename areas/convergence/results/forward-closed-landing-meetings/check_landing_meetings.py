"""Check the finite cores, the exact clock witnesses, and the positive controls."""

import json
from pathlib import Path


def iterate(x, d):
    return (3 * x + d) // 2 if x % 2 else x // 2


def path(x, d, limit):
    values = [x]
    for _ in range(limit):
        x = iterate(x, d)
        values.append(x)
    return values


def forward_closure(d, height):
    core = set()
    for seed in range(1, height + 1):
        x = seed
        while x not in core:
            if len(core) >= 100000:
                raise ValueError(f"Unverified finite closure at d={d}, H={height}")
            core.add(x)
            x = iterate(x, d)
    if not all(iterate(x, d) in core for x in core):
        raise ValueError("Core has an outgoing arrow")
    return core


def split(values, cut):
    entry = next((t for t, x in enumerate(values) if x in cut), len(values))
    return values[:entry], values[entry:]


def regions(a, b, cut):
    left_pre, left_post = split(a, cut)
    right_pre, right_post = split(b, cut)
    return {
        "pre_pre": not set(left_pre).isdisjoint(right_pre),
        "pre_post": not set(left_pre).isdisjoint(right_post),
        "post_pre": not set(left_post).isdisjoint(right_pre),
        "post_post": not set(left_post).isdisjoint(right_post),
    }


def root_path(y, core):
    result = {}
    while y not in result:
        result[y] = len(result)
        if y == 2:
            return result
        if y not in core:
            break
        y = iterate(y, 1)
    raise ValueError("Core path did not reach 2")


def ancestor(a, b, core):
    left = root_path(a, core)
    right = root_path(b, core)
    z = next(x for x in left if x in right)
    return z, left[z], right[z]


def small_clock_checks(d, core):
    clocks = (0, 1, 4, 8, 16, 32)
    checked = 0
    for n in range(2, 130):
        full_a, full_b = path(n, d, max(clocks)), path(n + 1, d, max(clocks))
        for i in clocks:
            for j in clocks:
                a, b = full_a[:i + 1], full_b[:j + 1]
                prefix_a, suffix_a = split(a, core)
                prefix_b, suffix_b = split(b, core)
                disjoint = set(a).isdisjoint(b)
                if not set(prefix_a).isdisjoint(suffix_b) or not set(prefix_b).isdisjoint(suffix_a):
                    raise ValueError("Cross-region meeting for a forward-closed core")
                if suffix_a and suffix_b:
                    predicted = set(suffix_a).isdisjoint(suffix_b)
                    if d == 1:
                        _, p, q = ancestor(suffix_a[0], suffix_b[0], core)
                        if predicted != (p >= len(suffix_a) or q >= len(suffix_b)):
                            raise ValueError("Ancestor prediction disagrees with the suffixes")
                else:
                    predicted = set(prefix_a).isdisjoint(prefix_b)
                if disjoint != predicted:
                    raise ValueError("First-entry prediction disagrees with the full paths")
                checked += 1
    return checked


def raw_cut_example():
    n, horizon = 4373448, 264
    a, b = path(n, 1, horizon), path(n + 1, 1, horizon)
    cut = set(range(1, 32))
    r = regions(a, b, cut)
    if r != {"pre_pre": False, "pre_post": False, "post_pre": True, "post_post": False}:
        raise ValueError("Expected only a post/pre meeting")
    i, j = len(split(a, cut)[0]), len(split(b, cut)[0])
    if (i, a[i], j, b[j]) != (220, 31, 146, 23) or a[227] != b[97] or a[227] != 182:
        raise ValueError("Incorrect raw-cut witness")
    return {"n": n, "horizon": horizon, "left_entry": [i, a[i]],
            "right_entry": [j, b[j]], "meeting_times": [227, 97],
            "meeting_state": a[227], "regions": r}


def distinct_budgets_example(core):
    n, horizon = 4197534, 264
    a, b = path(n, 1, horizon), path(n + 1, 1, horizon)
    prefix_a, suffix_a = split(a, core)
    prefix_b, suffix_b = split(b, core)
    z, p, q = ancestor(suffix_a[0], suffix_b[0], core)
    r, s = len(suffix_a) - 1, len(suffix_b) - 1
    if (len(prefix_a), suffix_a[0], len(prefix_b), suffix_b[0], z, p, q, r, s) != (
            226, 38, 107, 41, 20, 9, 63, 38, 157):
        raise ValueError("Unexpected unequal-budget witness")
    if not (p <= r and q <= s and max(p, q) > min(r, s)):
        raise ValueError("Equalizing the budgets did not remove this meeting")
    return {"n": n, "horizon": horizon, "left_entry": [len(prefix_a), suffix_a[0]],
            "right_entry": [len(prefix_b), suffix_b[0]], "ancestor": z,
            "required_steps": [p, q], "remaining_steps": [r, s]}


def main():
    checks = []
    for d in (1, 5, 7, 13, 61):
        core = forward_closure(d, 31)
        if d == 1:
            for x in core - {1}:
                root_path(x, core)
        checks.append({"d": d, "height": 31, "size": len(core), "maximum": max(core),
                       "independent_clock_pairs_checked": small_clock_checks(d, core)})
    receipt = {"cores": checks, "raw_interval_witness": raw_cut_example(),
               "unequal_remaining_budgets_witness": distinct_budgets_example(forward_closure(1, 31))}
    output = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
