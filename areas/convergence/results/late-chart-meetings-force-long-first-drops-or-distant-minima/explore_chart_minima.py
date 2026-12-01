"""Reproduce complete chart populations using a guarded C++17 scan and literal Python checks."""
from collections import Counter
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
RANKS = (20, 24, 26, 28)
ADDENDS = (1, 5, 7, 13, 61)
NAMES = ('on_time', 'different_cycles', 'late_entry', 'long_descent', 'different_minima')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def orbit(seed, d):
    clocks = {}
    sites = []
    x = seed
    while x not in clocks:
        clocks[x] = len(sites)
        sites.append(x)
        x = (3 * x + d) // 2 if x % 2 else x // 2
    return sites, clocks, frozenset(sites[clocks[x]:])


def category(left, right, rank):
    sites, clocks, cycle = left
    other_sites, other_clocks, other_cycle = right
    common = clocks.keys() & other_clocks.keys()
    require(bool(common) == (cycle == other_cycle), 'cycle and full intersection disagree')
    if not common:
        return True, 1
    meeting = min(max(clocks[x], other_clocks[x]) for x in common)
    if meeting <= 12 * rank:
        return meeting > rank, 0
    entries = [next((t for t, x in enumerate(path) if x <= rank**4), None)
               for path in (sites, other_sites)]
    if any(t is None or t > 6 * rank for t in entries):
        return True, 2
    if any(path.index(min(path)) - t > 2 * rank for path, t in zip((sites, other_sites), entries)):
        return True, 3
    require(min(sites) != min(other_sites), 'late edge has the same timely minimum')
    return True, 4


def literal(start, rank, d):
    paths = [orbit(start + i, d) for i in range(3)]
    left, right = (category(paths[i], paths[i + 1], rank) for i in range(2))
    return left[0] and right[0], (5 * left[1] + right[1] if left[1] and right[1] else 0)


def parse_row(raw, rank, d):
    k, addend, total, early, late, *cells = raw.split()
    require((int(k), int(addend), int(total)) == (rank, d, 1 << (rank - 7)), 'coverage')
    counts = {}
    records = []
    for cell in cells:
        code, count, start = map(int, cell.split('/'))
        require(start % 128 == 88 and start >> rank == 1, 'witness outside chart')
        require(code not in counts and count > 0 and literal(start, rank, d) == (True, code),
                'category or witness disagrees')
        counts[code] = count
        left, right = divmod(code, 5)
        records.append([NAMES[left], NAMES[right], count, start])
    require(sum(counts.values()) == int(late) <= int(early) <= int(total), 'partition')
    if rank == RANKS[0]:
        actual = Counter()
        survivors = 0
        for start in range((1 << rank) + 88, 1 << (rank + 1), 128):
            survives, code = literal(start, rank, d)
            survivors += survives
            if code:
                actual[code] += 1
        require(survivors == int(early) and actual == counts, 'complete literal replay disagrees')
    return {'rank': rank, 'd': d, 'starts': int(total), 'early_double': int(early),
            'late_double': int(late), 'late_cells': records}


def main():
    rows = []
    with tempfile.TemporaryDirectory() as directory:
        binary = Path(directory) / 'chart_minima'
        subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++17',
                        str(HERE / 'explore_chart_minima.cpp'), '-o', str(binary)], check=True)
        for rank in RANKS:
            for d in ADDENDS:
                raw = subprocess.check_output([str(binary), str(rank), str(d)], text=True)
                row = parse_row(raw, rank, d)
                rows.append(row)
                print(rank, d, row['early_double'], row['late_double'], flush=True)
    report = {'cutoff': 'rank**4', 'late_cell_columns': ['left', 'right', 'count', 'first_start'],
              'complete_literal_replay_rank': RANKS[0], 'rows': rows}
    (HERE / 'explore_chart_minima.json').write_text(json.dumps(report, separators=(',', ':')) + '\n')


if __name__ == '__main__':
    main()
