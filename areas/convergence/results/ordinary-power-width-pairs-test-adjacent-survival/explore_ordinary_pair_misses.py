"""Exact dyadic-window 3x+d census and complete, independent literal checks on small shells."""
import argparse
from itertools import accumulate
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
MAPS = (1, 5, 7, 13, 61)
RANKS = (8, 10, 12, 16, 20, 24, 26, 28)
FIELDS = ('rank', 'd', 'width', 'denominator', 'different_components', 'finite_late',
          'all_misses', 'slow_cycle_root_sites', 'same_component_candidate_pairs')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def path(seed, d, deadline):
    clocks = {}
    sites = []
    x = seed
    while x not in clocks:
        clocks[x] = len(sites)
        sites.append(x)
        x = (3 * x + d) // 2 if x % 2 else x // 2
    return set(sites[:deadline + 1]), frozenset(sites[clocks[x]:])


def check_literal(row):
    k, d, width = (row[key] for key in ('rank', 'd', 'width'))
    size = 1 << k
    stop = 2 * size + width - 1
    paths = [path(x, d, 12 * k) for x in range(size, stop)]
    # Fix the first ordered start x. For every eligible anchor, count the actual
    # choices for the second offset in [anchor, anchor+width) by prefix sums.
    different_total = finite_total = 0
    for x in range(size, stop):
        sites, cycle = paths[x - size]
        first_y = max(size, x - width + 1)
        past_y = min(stop, x + width)
        different = []
        finite = []
        for other_sites, other_cycle in paths[first_y - size:past_y - size]:
            separate = cycle != other_cycle
            missing = sites.isdisjoint(other_sites)
            require(not separate or missing, 'distinct cycles with an actual contact')
            different.append(separate)
            finite.append(missing and not separate)
        d_prefix = list(accumulate(different, initial=0))
        f_prefix = list(accumulate(finite, initial=0))
        for anchor in range(max(size, x - width + 1), min(2 * size - 1, x) + 1):
            left = anchor - first_y
            different_total += d_prefix[left + width] - d_prefix[left]
            finite_total += f_prefix[left + width] - f_prefix[left]
    require((different_total, finite_total) == (row['different_components'], row['finite_late']),
            f'literal two-clock census differs at k={k}, d={d}')


def decode(line):
    values = list(map(int, line.split()))
    require(len(values) == len(FIELDS), 'bad number of native fields')
    row = dict(zip(FIELDS, values))
    k, width = row['rank'], row['width']
    require(width == 1 << (k // 2) and row['denominator'] == (1 << k) * width * width,
            'wrong independent-offset denominator')
    require(row['all_misses'] == row['different_components'] + row['finite_late']
            and 0 <= row['all_misses'] <= row['denominator'], 'wrong miss partition')
    if k <= 12:
        check_literal(row)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true', help='run only three completely literal-checked ranks; do not write the full receipt')
    args = parser.parse_args()
    rows = []
    with tempfile.TemporaryDirectory() as directory:
        binary = Path(directory) / 'ordinary_pairs'
        subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++17',
                        str(HERE / 'explore_ordinary_pair_misses.cpp'), '-o', str(binary)], check=True)
        for rank in RANKS:
            if args.quick and rank > 12:
                break
            for d in MAPS if rank <= 24 else (1,):
                line = subprocess.check_output([str(binary), str(rank), str(d)], text=True)
                row = decode(line)
                require((row['rank'], row['d']) == (rank, d), 'native parameters differ')
                rows.append(row)
                print(rank, d, row['all_misses'], '/', row['denominator'], flush=True)
    if not args.quick:
        write_receipt(rows)


def write_receipt(rows):
    # One line per exact population keeps large integer counts readable.
    expected = [(k, d) for k in RANKS for d in (MAPS if k <= 24 else (1,))]
    require([(row['rank'], row['d']) for row in rows] == expected, 'incomplete census')
    header = {'width_rule': '2**floor(rank/2)', 'inclusive_clock': '12*rank',
              'literal_checked_ranks': [8, 10, 12], 'row_columns': FIELDS}
    lines = [json.dumps(header)[:-1] + ', "rows": [']
    lines.extend('  ' + json.dumps([row[key] for key in FIELDS]) + (',' if i + 1 < len(rows) else '')
                 for i, row in enumerate(rows))
    lines.append(']}')
    (HERE / 'explore_ordinary_pair_misses.json').write_text('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
