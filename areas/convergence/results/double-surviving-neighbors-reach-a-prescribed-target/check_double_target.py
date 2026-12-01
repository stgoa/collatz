"""Check the affine fork identity, two literal target triples, and four controls."""

import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, d):
    return (3*x+d)//2 if x % 2 else x//2


def affine_trace(row, steps):
    rows = [row]
    for _ in range(steps):
        after = []
        for slope, offset, count in row:
            require(slope % 2 == 0, 'parity varies within the cylinder')
            if offset % 2:
                after.append((3*slope//2, (3*offset+1)//2, count+1))
            else:
                after.append((slope//2, offset//2, count))
        row = after
        rows.append(row)
    return rows


def affine_rows():
    rows = affine_trace([(128, 88+i, 0) for i in range(3)], 7)
    require(rows[4] == [(24,17,1), (216,152,3), (24,17,1)], 'bad clock four')
    require(rows[7] == [(27,20,3), (27,19,3), (27,20,3)], 'bad clock seven')
    return rows


def steering():
    good = []
    for residue in range(16):
        rows = affine_trace([(16,residue,0), (48,3*residue+1,1)], 4)
        x, y = rows[-1]
        if x[0] == y[0] and x[2] == y[2] and abs(x[1]-y[1]) == 1:
            good.append(residue)
        if residue == 12:
            require((x,y) == ((9,8,2),(9,7,2)), 'wrong four-step steering word')
    require(12 in good, 'missing nonabsorbing continuation')
    return dict(base_modulus=16, four_step_equal_grade_adjacent_residues=good)


def trace(x, d, deadline):
    visits = {}
    odds = 0
    for clock in range(deadline+1):
        visits.setdefault(x, (clock, odds))
        odds += x % 2
        x = step(x, d)
    return visits


def first_contact(left, right):
    shared = left.keys() & right.keys()
    if not shared:
        return None
    t, a, b, v = min((max(left[v][0], right[v][0]), left[v][0], right[v][0], v)
                     for v in shared)
    return dict(deadline=t, left_clock=a, right_clock=b, value=v)


def positive_example(n, clocks, deadline):
    k = 20
    require(n % 128 == 88 and n.bit_length()-1 == k, 'wrong example cylinder')
    paths = [trace(n+i, 1, 12*k) for i in range(3)]
    targets = [p[1] for p in paths]
    require([t for t, _ in targets] == clocks, 'wrong first visit to 1')
    contacts = [first_contact(paths[i], paths[i+1]) for i in range(2)]
    require(all(r is not None and r['deadline'] == deadline > k for r in contacts),
            'wrong first contact or early survival')
    late = max(clocks)
    require(all((late-t) % 2 == 0 for t in clocks), 'incompatible cycle phases')
    counts = [odds+(late-t)//2 for t, odds in targets]
    require(counts[0] == counts[2] != counts[1], 'missing persistent count gap')
    return dict(left_start=n, rank=k, first_one_clocks=clocks,
                odd_counts_at_latest_first_one=counts, first_contacts=contacts)


def controls():
    out = []
    for d in (5, 7, 13, 61):
        # 128 is a unit modulo each odd d, so this solves every period in b.
        residue = (-89*pow(128, -1, d)) % d
        b = (1 << 13) + (residue-(1 << 13)) % d
        starts = [128*b+88+i for i in range(3)]
        require([n % d == 0 for n in starts] == [False, True, False],
                'wrong invariant class')
        paths = [trace(n, d, 240) for n in starts]
        require(all(first_contact(paths[i], paths[i+1]) is None for i in range(2)),
                'control labels met')
        out.append(dict(addend=d, b_residue_mod_d=residue,
                        rank_20_left_start=starts[0], residues=[n % d for n in starts]))
    return out


def main():
    result = dict(affine_rows_slope_offset_count=affine_rows(),
                  return_from_grade_one_offset_one=steering(),
                  positive=[positive_example(1049176, [82,90,82], 84),
                            positive_example(1051224, [109,117,109], 111)],
                  controls=controls())
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n',
                                                encoding='utf-8')
    print('Verified seven affine steps, two genuine first-meeting triples and four controls.')


if __name__ == '__main__':
    main()
