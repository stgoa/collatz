"""Exact uniform octave histograms of bounded ordinary 3n+d traces."""

from collections import Counter
import json
from pathlib import Path


def check(test, message):
    if not test:
        raise ValueError(message)


def step(n, d):
    return 3 * n + d if n % 2 else n // 2


def stopped(n, d, deadline):
    seen = set()
    for clock in range(deadline + 1):
        if n in seen:
            return seen, "repeat", clock
        seen.add(n)
        if n == 1:
            return seen, "one", clock
        if clock == deadline:
            return seen, "deadline", clock
        n = step(n, d)


def full_path(n, d, deadline):
    """Independently expand odd-to-odd blocks, without stopping on a cycle."""
    path = [n]
    while len(path) <= deadline:
        if n % 2:
            n = 3 * n + d
            path.append(n)
        while n % 2 == 0 and len(path) <= deadline:
            n //= 2
            path.append(n)
    return path


def winner(counts):
    # Label zero denotes the repeat symbol. Use the smallest maximizing label.
    label = max(counts, key=lambda k: (counts[k], -k))
    return [label, counts[label]]


def census(x, d):
    gate = (x.bit_length() - 1) // 2
    full, censored = Counter({0: 0}), Counter({0: 0})
    stops = Counter()
    saved = 0
    for n in range(x, 2 * x):
        deadline = 8 * (n - 1).bit_length()
        sites, reason, clock = stopped(n, d, deadline)
        path = full_path(n, d, deadline)
        check(len(path) == deadline + 1, "ordinary horizon")
        until_one = path[:path.index(1) + 1] if 1 in path else path
        repeated = len(until_one) != len(set(until_one))
        expected_reason = "one" if 1 in path else "repeat" if repeated else "deadline"
        check(sites == set(until_one) and reason == expected_reason, "independent trace")
        labels = {v for v in sites if v >= gate}
        if repeated:
            labels.add(0)
        full.update(labels)
        stops[reason] += 1
        if reason == "one":
            check(any(gate <= v < 2 * gate for v in sites), "missing shell crossing")
        else:
            censored.update(labels)

        # d -> 4d -> 2d -> d, and no multiple of d ever visits 1 when d>1.
        if d > 1 and d in path and path.index(d) + gate <= deadline:
            check(n % d == 0 and reason == "repeat" and clock <= path.index(d) + 3,
                  "short cycle did not provide a repeat witness")
            saved += 1

    check(sum(stops.values()) == x, "uniform denominator")
    check(full[0] == censored[0] == stops["repeat"], "repeat symbol")
    check(all(value <= full[key] for key, value in censored.items()), "censorship")
    shell_peak = max(full[v] for v in range(gate, 2 * gate))
    check(gate * shell_peak >= stops["one"], "shell pigeonhole")
    if d > 1:
        check(0 < saved <= censored[0], "control cycle was missed")
    return [x, d, gate, stops["one"], full[0], stops["deadline"],
            winner(full), winner(censored), shell_peak, saved]


def fixtures():
    # A repeat occurs before the nominal witness at 19 + three steps.
    # The trajectory already passed the common site 98 in its very first lap.
    raw = full_path(81, 5, 14)
    sites, reason, clock = stopped(81, 5, 14)
    at_target = raw.index(19)
    common = max(raw[at_target:at_target + 4])
    nominal = at_target + raw[at_target:at_target + 4].index(common)
    check((reason, clock, raw.index(common), nominal, common) == ("repeat", 11, 5, 13, 98)
          and common in sites, "early repeat witness")

    # In the +7 control, the unabsorbed forward orbit of 1 enters a different cycle.
    p = full_path(64, 7, 10)
    check(p[6:9] == [1, 10, 5] and stopped(64, 7, 10)[1] == "one", "+7 first-1")
    cycle = full_path(5, 7, 6)
    check(cycle[0] == cycle[-1] == 5 and len(set(cycle)) == 6 and 1 not in cycle,
          "+7 nonreturn to one")
    return {"early_repeat_plus_5": {"start": 81, "target_19_clock": at_target,
                                     "first_98_clock": raw.index(common),
                                     "stop_clock": clock, "nominal_98_clock": nominal},
            "plus_7_after_first_1": {"start": 64, "one_clock": 6, "five_clock": 8,
                                     "cycle_from_five": cycle}}


def main():
    result = {
        "population": "All integers in [X,2X), with original denominator X for both histograms.",
        "columns": ["X", "d", "gate", "one", "repeat", "deadline", "full_winner",
                    "censored_winner", "maximum_shell_count", "short_cycle_witnesses"],
        "winner_format": "[smallest maximizing label, exact count]; 0 denotes repeat",
        "rows": [census(x, d) for x in (64, 256, 4096) for d in (1, 5, 7, 13, 61)],
        "fixtures": fixtures(),
    }
    # Keep the fifteen short numeric rows readable on a single line each.
    fields = []
    for key, value in result.items():
        if key == "rows":
            encoded = "[\n    " + ",\n    ".join(map(json.dumps, value)) + "\n  ]"
        else:
            encoded = json.dumps(value)
        fields.append("  " + json.dumps(key) + ": " + encoded)
    Path(__file__).with_suffix(".json").write_text("{\n" + ",\n".join(fields) + "\n}\n",
                                                 encoding="utf-8")


if __name__ == "__main__":
    main()
