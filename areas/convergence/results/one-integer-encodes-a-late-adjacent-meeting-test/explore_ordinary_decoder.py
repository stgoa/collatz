"""Census of positive shortcut meetings for the fixed unary decoder. Python 3.10+.

Run from any directory. Requires a C++17 compiler with unsigned __int128.
Default complete ranks 12,16,18,19..32 and a deterministic stratified sample
at ranks 32..96. Python independently checks whole rank 12, several samples
and every published example with literal value/time dictionaries.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SAMPLED = (32, 40, 48, 56, 64, 72, 80, 96)
# Endpoints of three previously exhibited late adjacent pairs in the notebook's
# subdiffusive-windows-for-adjacent-meeting-deadlines/check_large_shell_meetings.json.
# Only the source integer is reused; every decoded contact below is recalculated.
TARGETED = ((80, 1324724683433224858355483), (88, 396820894391699599730262015),
            (96, 90919001926183897632407027711))
MASK = (1 << 64) - 1
COUNTS = ('misses', 'hit5_xor_all', 'hit5_xor_among_misses',
          'equal_first_low_among_misses', 'identical', 'any_depth_over_deadline')
HISTOGRAMS = ('tested_gap', 'miss_gap', 'miss_gap_xor', 'low_by_deadline',
              'root_by_deadline', 'low_clock_upper', 'low_clock_lower', 'low_pair', 'excess')
EXAMPLE = ('late_low_mask', 'upper', 'companion', 'gap', 'upper_low', 'upper_low_time',
           'companion_low', 'companion_low_time', 'common', 'upper_common_time',
           'companion_common_time', 'upper_depth_to_2', 'companion_depth_to_2',
           'upper_saw_5', 'companion_saw_5')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def modulus(j):
    b = j.bit_length()
    return 1 << (max(1, 4*j // (b*b.bit_length())).bit_length()-1)


def mix(x):
    x = (x + 0x9e3779b97f4a7c15) & MASK
    x = ((x ^ (x >> 30)) * 0xbf58476d1ce4e5b9) & MASK
    x = ((x ^ (x >> 27)) * 0x94d049bb133111eb) & MASK
    return x ^ (x >> 31)


def seed(j, bits, i):
    key = j << 48 ^ i ^ 0xd17c6a24b903ef58
    noise = (mix(key) << 64) | mix(key ^ 0x68e31da4eedd8277)
    width = 1 << (j-bits)
    return (1 << j) + i*width + noise % width


def parse(lines):
    rows = []
    for line in lines.splitlines():
        tag, *args = line.split()
        if tag == 'run':
            j, b, q, deadline = map(int, args)
            require(q == modulus(j) and deadline == max(12*j, j*j//j.bit_length()**4),
                    f'decoder or deadline differs at rank {j}')
            row = dict(rank=j, starts=2**b, modulus=q, deadline=deadline, examples=[])
        elif tag == 'example':
            require(len(args) == len(EXAMPLE), 'incomplete witness')
            row['examples'].append(dict(zip(EXAMPLE, map(int, args))))
        elif tag == 'counts':
            require(len(args) == len(COUNTS), 'incomplete counters')
            row.update(zip(COUNTS, map(int, args)))
        elif tag in HISTOGRAMS:
            row[tag] = dict(tuple(map(int, item.split('='))) for item in args)
        elif tag == 'end':
            require(sum(row['tested_gap'].values()) == row['starts'], 'wrong count of starts')
            require(sum(row['miss_gap_xor'].values()) == row['hit5_xor_among_misses'], 'missing XOR')
            for key in ('miss_gap', 'low_by_deadline', 'root_by_deadline', 'low_clock_upper',
                        'low_clock_lower', 'low_pair', 'excess'):
                require(sum(row[key].values()) == row['misses'], 'inconsistent '+key)
            require(0 not in row['root_by_deadline'], 'both paths reached 2 in a missed pair')
            rows.append(row)
        else:
            raise ValueError('unknown kernel output '+tag)
    return rows


def path(x):
    trace = {}
    while x not in trace:
        trace[x] = len(trace)
        x = (3*x+1)//2 if x % 2 else x//2
    require(1 in trace and 2 in trace, 'independent replay did not reach (1,2)')
    return trace


def literal(u, j):
    gap = u % modulus(j)
    y = (u-1)//3**gap + 1
    left, right = path(u), path(y)
    common = min(left.keys() & right.keys(), key=lambda x: (max(left[x], right[x]),
                                                            left[x]+right[x]))
    v = next(x for x in left if x <= j)
    z = next(x for x in right if x <= j)
    deadline = max(12*j, j*j//j.bit_length()**4)
    lowmask = int(left[v] > deadline) + 2*(right[z] > deadline)
    fields = (lowmask, u, y, gap, v, left[v], z, right[z], common, left[common],
              right[common], left[2], right[2], int(5 in left), int(5 in right))
    return dict(zip(EXAMPLE, fields))


def python_check(row):
    counts = dict.fromkeys(COUNTS, 0)
    hist = {key: {} for key in HISTOGRAMS}
    examples = []

    def add(key, index):
        hist[key][index] = hist[key].get(index, 0) + 1

    j = row['rank']
    for i in range(row['starts']):
        w = literal(seed(j, row['starts'].bit_length()-1, i), j)
        g = w['gap']
        add('tested_gap', g)
        counts['identical'] += w['upper'] == w['companion']
        opposite = w['upper_saw_5'] != w['companion_saw_5']
        counts['hit5_xor_all'] += opposite
        # The fast kernel skips identical pairs before consulting the depth table.
        rootmask = int(w['upper_depth_to_2'] > row['deadline']) + 2*(w['companion_depth_to_2'] > row['deadline'])
        counts['any_depth_over_deadline'] += bool(rootmask) and w['upper'] != w['companion']
        excess = max(w['upper_common_time'], w['companion_common_time']) - row['deadline']
        if excess <= 0:
            continue
        counts['misses'] += 1
        counts['hit5_xor_among_misses'] += opposite
        counts['equal_first_low_among_misses'] += w['upper_low'] == w['companion_low']
        if not hist['low_by_deadline'].get(w['late_low_mask']):
            examples.append(w)
        add('miss_gap', g)
        if opposite:
            add('miss_gap_xor', g)
        add('low_by_deadline', w['late_low_mask'])
        add('root_by_deadline', rootmask)
        add('low_clock_upper', w['upper_low_time'])
        add('low_clock_lower', w['companion_low_time'])
        add('low_pair', w['upper_low']*(j+1)+w['companion_low'])
        add('excess', excess)
    for key, value in {**counts, **hist, 'examples': examples}.items():
        require(value == row[key], f'rank {j}: independent replay differs for {key}')


def summarize(row):
    row = dict(row)
    pairs = row.pop('low_pair')
    row['most_frequent_low_pairs_among_misses'] = [
        dict(upper=key//(row['rank']+1), companion=key%(row['rank']+1), count=pairs[key])
        for key in sorted(pairs, key=lambda key: (-pairs[key], key))[:5]]
    row['distinct_low_pairs_among_misses'] = len(pairs)
    for key in ('low_clock_upper', 'low_clock_lower', 'excess'):
        hist = row.pop(key)
        if not hist:
            row[key + '_among_misses'] = None
            continue
        quantiles = {}
        for name, p in (('min', 0), ('p50', 50), ('p90', 90), ('p99', 99), ('max', 100)):
            cutoff = max(1, (p*row['misses']+99)//100)
            seen = 0
            for value in sorted(hist):
                seen += hist[value]
                if seen >= cutoff:
                    quantiles[name] = value
                    break
        row[key + '_among_misses'] = quantiles
    for example in row['examples']:
        for key in ('upper', 'companion', 'common'):
            example[key] = str(example[key])
    return row


def kernel(binary, table_bits, cases):
    args = [str(binary), str(table_bits)] + [f'{j}:{b}' for j, b in cases]
    return parse(subprocess.check_output(args, text=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-full', type=int, default=32, choices=range(18,33))
    parser.add_argument('--sample-bits', type=int, default=20, choices=range(7,25))
    parser.add_argument('--table-bits', type=int, default=25, choices=range(10,28))
    parser.add_argument('--output', type=Path, default=Path(__file__).with_suffix('.json'))
    args = parser.parse_args()
    full = [12, 16, *range(18,args.max_full+1)]
    cases = [(j,j) for j in full] + [(j,args.sample_bits) for j in SAMPLED]
    validation = [(12,12)] + [(j,8) for j in (18,26,40,72,96)]
    with tempfile.TemporaryDirectory() as build:
        exe = Path(build)/'ordinary_decoder'
        subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++17',
                        str(Path(__file__).with_suffix('.cpp')), '-o', str(exe)], check=True)
        rows = kernel(exe, args.table_bits, cases)
        checks = kernel(exe, 12, validation)
    for row in checks:
        python_check(row)
    for row in rows:
        for witness in row['examples']:
            require(literal(witness['upper'], row['rank']) == witness, 'witness replay differs')
    selected = []
    for j,u in TARGETED:
        w = literal(u,j)
        deadline = max(12*j, j*j//j.bit_length()**4)
        require(max(w['upper_common_time'],w['companion_common_time']) > deadline, 'targeted witness merged in time')
        item = dict(rank=j, deadline=deadline, **w)
        for key in ('upper','companion','common'):
            item[key] = str(item[key])
        selected.append(item)
    output = dict(
        definition='Positive shortcut. M is minimum max(i,l) among all coincidences, including clock zero. Miss means M>deadline.',
        design='Whole indicated shells; sampled rows use one deterministic SplitMix-based integer in each equal stratum. Sample rows are not complete-shell rates.',
        low_threshold='The first site <= rank, including clock zero. Mask 0 both on time, 1 only upper late, 2 only companion late, 3 both late.',
        root_depth='Number of shortcut steps to first 2. any_depth_over_deadline counts distinct pairs with at least one depth beyond the deadline. All misses reach 2.',
        hit5='The orbit visits 5 before first reaching 2. XOR means exactly one visit-bearing arm. This is distinct from failure to meet.',
        quantiles='Nearest-rank order statistics restricted to misses. Excess is M minus the tested deadline.',
        validation=dict(literal_cases=[dict(rank=j, starts=2**b) for j,b in validation],
                        example_checks=sum(len(r['examples']) for r in rows)),
        complete=[summarize(r) for r in rows[:len(full)]],
        stratified=[summarize(r) for r in rows[len(full):]],
        targeted_design='Three selected endpoints of previously known late adjacent pairs; excluded from every prevalence denominator.',
        targeted_misses=selected)
    args.output.write_text(json.dumps(output, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()
