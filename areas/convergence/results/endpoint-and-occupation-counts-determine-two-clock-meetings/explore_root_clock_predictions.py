"""Replay complete root-clock diagnostics and compare the independently published partitions."""
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'ordinary-power-width-pairs-test-adjacent-survival'
PARAMETERS = [(14, 1), (16, 1), (20, 1), (20, 5), (20, 7), (20, 13), (20, 61), (24, 1), (26, 1)]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def main():
    census = json.loads((BASE / 'explore_ordinary_pair_misses.json').read_text())
    reference = {(r[0], r[1]): r for r in census['rows']}
    literal = json.loads((HERE / 'check_endpoint_occupation.json').read_text())['clock_only']
    rows = []
    with tempfile.TemporaryDirectory() as directory:
        binary = Path(directory) / 'root_clocks'
        subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++17',
                        str(HERE / 'explore_root_clock_predictions.cpp'), '-o', str(binary)], check=True)
        for rank, d in PARAMETERS:
            line = subprocess.check_output([str(binary), str(rank), str(d)], text=True)
            row = list(map(int, line.split()))
            require(len(row) == 24 and row[:2] == [rank, d], 'wrong row')
            require(sum(row[8::2]) == row[3] + row[5] and sum(row[9::2]) == row[4] + row[6],
                    'root-excess bins do not partition candidates')
            if (rank, d) in reference:
                original = reference[rank, d]
                require(row[2] == original[3] and row[4] + row[6] == original[5], 'finite miss split')
            if (rank, d) == (14, 1):
                require([row[3], row[4], row[7]] == [literal['one_slow_ordered_trials'],
                        literal['true_one_slow_misses'], literal['minimum_errors_root_clocks_and_side']],
                        'complete anchor-by-anchor literal comparison')
            rows.append(row)
    header = {'columns': ['rank', 'd', 'ordered_denominator', 'one_slow', 'one_slow_misses',
              'two_slow', 'two_slow_misses', 'least_errors_using_component_two_root_clocks_and_side'],
              'remaining_columns': 'candidate and genuine miss ordered counts for each excess bin',
              'excess_bin_lower_bounds': [1, 2, 4, 8, 16, 32, 64, 128]}
    lines = [json.dumps(header)[:-1] + ', "rows": [']
    lines += [' ' + json.dumps(row) + (',' if i + 1 < len(rows) else '') for i, row in enumerate(rows)]
    lines.append(']}')
    (HERE / 'explore_root_clock_predictions.json').write_text('\n'.join(lines) + '\n')
    print(f'Validated {len(rows)} complete populations.')


if __name__ == '__main__':
    main()
