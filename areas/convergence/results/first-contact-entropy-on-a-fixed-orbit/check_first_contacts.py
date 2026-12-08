"""Check physical first contacts by following odd trajectories to their first repeat."""

import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(n, d=1):
    value = 3 * n + d
    return value // (value & -value)


def trace(n, d=1):
    visited = set()
    sites = []
    while n not in visited:
        require(len(sites) < 10000, "finite fixture did not close")
        visited.add(n)
        sites.append(n)
        n = step(n, d)
    return sites


def first_contact(sites, reference):
    return next((y for y in sites if y in reference), None)


def terminal_seed(ascents):
    denominator = 3 ** (ascents + 1)
    for exponent in range(2, 2 * denominator + 3):
        quotient, remainder = divmod((5 << exponent) + 2, denominator)
        seed = (quotient << ascents) - 1
        if not remainder and seed > 5:
            return seed
    raise ValueError("missing final branch to 5")


def main():
    octave = [trace(n) for n in range(257, 512, 2)]
    require(all(sites[-1] == 1 for sites in octave), "octave failed to close at 1")
    reference = set(trace(27))
    rows = []
    for radius in (8, 16, 32, 64):
        labels = {None} | {
            first_contact(trace(y), reference) for y in range(1, radius + 1, 2)
        }
        discrepancies = 0
        outside = 0
        for sites in octave:
            first = first_contact(sites, reference)
            index = next(i for i, y in enumerate(sites) if y <= radius)
            after = first_contact(sites[index:], reference)
            if first != after:
                require(sites[index] in reference, "landing outside reference")
                discrepancies += 1
            require(after in labels, "restarted first contact absent from low labels")
            outside += int(first not in labels)
        rows.append({"R": radius, "low_labels_including_cemetery": len(labels),
                     "unequal_contacts": discrepancies, "outside_low_labels": outside})
    require(any(row["outside_low_labels"] for row in rows), "vacuous cutoff example")

    late = []
    covered = [sites for sites in octave if 85 in sites]
    require(covered, "missing opposite incoming branch")
    for length in (2, 4, 6):
        seed = terminal_seed(length)
        sites = trace(seed)
        require(all(step(x) > x for x in sites[:length]), "expected strict ascent")
        require(sites[length + 1:] == [5, 1], "wrong terminal index")
        reference = set(sites)
        require(all(first_contact(path, reference) == 1 for path in covered),
                "early branch contact")
        late.append({"ascents": length, "reference_seed": seed,
                     "contact_index": sites.index(1), "octave_visitors_to_85": len(covered)})

    controls = []
    for d in (5, 7, 13, 61):
        reference = set(trace(d, d))
        from_one = trace(1, d)
        require(first_contact(from_one, reference) is None, "control unexpectedly joined")
        controls.append({"d": d, "reference": sorted(reference),
                         "from_one_to_first_repeat": from_one,
                         "first_contact": None})
    receipt = {"odd_shell": [256, 512], "starts": len(octave),
               "reference_seed": 27, "cutoffs": rows, "late_indices": late,
               "noncontact_controls": controls}
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
