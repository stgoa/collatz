"""Reproduce the fixed progression's exact clock and finite meeting tests."""
from collections import Counter
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(value, d):
    return (3 * value + d) // 2 if value % 2 else value // 2


def affine_step(form, d):
    slope, intercept, count = form
    require(slope % 2 == 0, "need another known low binary digit")
    odd = intercept % 2
    factor = 3 if odd else 1
    return factor * slope // 2, (factor * intercept + odd * d) // 2, count + odd


def affine_trace(slope, intercept, length):
    forms = [(slope, intercept, 0)]
    for _ in range(length):
        forms.append(affine_step(forms[-1], 1))
    return forms


def history(seed, clocks, d):
    result = [seed]
    for _ in range(clocks):
        result.append(step(result[-1], d))
    return result


def disjoint(paths, start, end):
    sites = [set(path[start:end + 1]) for path in paths]
    return (sites[0].isdisjoint(sites[1]), sites[1].isdisjoint(sites[2]))


def shell(rank, d):
    counts = Counter()
    for u in range(1 << (rank - 7), 1 << (rank - 6)):
        w = 128 * u + 88
        paths = [history(w + i, 12 * rank, d) for i in range(3)]
        early = disjoint(paths, 0, rank)
        late = disjoint(paths, 0, 12 * rank)
        counts["starts"] += 1
        counts["early_double"] += int(all(early))
        counts["late_left"] += int(late[0])
        counts["late_right"] += int(late[1])
        counts["late_double"] += int(all(late))
        if (w + 1) % d == 0 and d != 1:
            require(all(late), "control divisibility")
            counts["divisible_middle"] += 1
        if d == 1:
            require(paths[0][4:] == paths[2][4:], "outer suffix clock")
            require([p[7] for p in paths] == [27*u + 20, 27*u + 19, 27*u + 20],
                    "wrong residual affine pair")
            stopped = disjoint(paths, 7, 12*rank)[0]
            counts["seven_step_suffix_miss"] += int(stopped)
            counts["full_vs_suffix_differences"] += int(stopped != all(late))
    return {"rank": rank, "d": d, **dict(sorted(counts.items()))}


def first_contact(left, right):
    left_clock = {}
    for clock, site in enumerate(left):
        left_clock.setdefault(site, clock)
    return min((max(left_clock[site], clock), site, left_clock[site], clock)
               for clock, site in enumerate(right) if site in left_clock)


def selected_witness():
    rank = 39
    w = 942237069144
    require(w % 128 == 88 and w.bit_length() == rank + 1, "witness chart")
    paths = [history(w + i, 24 * rank, 1) for i in range(3)]
    low = [next((clock, site) for clock, site in enumerate(path) if site <= rank**2)
           for path in paths]
    contacts = [first_contact(paths[i], paths[i+1]) for i in (0, 1)]
    first_two = [path.index(2) for path in paths]
    require(low == [(440, 1246), (458, 842), (440, 1246)], "low records")
    require(first_two == [524, 486, 524], "root visits")
    require([value[0] for value in contacts] == [519, 519], "true deadlines")
    require(all(disjoint(paths, 0, 12 * rank)), "original double miss")
    require(all(disjoint(paths, 7, 12 * rank)), "seven-step double miss")
    return {"rank": rank, "left_start": w, "first_at_most_rank_squared": low,
            "remaining_at_low": [12 * rank - time for time, _ in low],
            "first_at_2": first_two,
            "contacts_deadline_site_left_clock_right_clock": contacts}


def main():
    forms = [affine_trace(128, 88 + i, 7) for i in range(3)]
    require(forms[0][4] == forms[2][4], "four-step outer identity")
    require([f[7] for f in forms] == [(27, 20, 3), (27, 19, 3), (27, 20, 3)],
            "seven-step triple")
    word = [affine_trace(256, 88 + i, 8)[-1] for i in range(2)]
    require(word == [(27, 10, 3), (81, 29, 4)], "controller word")
    rows = [shell(k, 1) for k in (14, 18, 20)]
    rows.extend(shell(15, d) for d in (5, 7, 13, 61))
    result = {"selected_late_witness": selected_witness(),
              "four_step_affine": [f[4] for f in forms],
              "seven_step_affine": [f[7] for f in forms],
              "eight_step_selected_pair": word, "complete_progression_slices": rows}
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    for row in rows:
        print(row["rank"], row["d"], row["starts"], row["early_double"],
              row["late_double"])


if __name__ == "__main__":
    main()
