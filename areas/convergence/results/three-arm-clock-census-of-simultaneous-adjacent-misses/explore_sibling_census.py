"""Run or aggregate complete integer shells for the positive shortcut."""
import argparse
import csv
import json
import os
import subprocess
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
RANKS = (12, 16, *range(30, 40))
BASE = (
    'left_minus_right_M', 'max_sibling_M_minus_12k', 'outer_M', 'center_first_low_clock',
    'left_first_low_clock', 'right_first_low_clock', 'center_minus_later_outer_first_low',
    'which_arms_at_1_by_6k',
)
FORK = (
    'fourstep_center_minus_outer_low_clock', 'fourstep_center_minus_outer_postlow_tail',
    'fourstep_signed_deadline_difference', 'sevenstep_center_minus_outer_low_clock',
    'sevenstep_adjacent_reset_signed_deadline_difference', 'LR_first_join_at20_mask',
)
STAGES = (
    'deadline_12k_arm_stages_base3', 'fourstep_deadline_12k_arm_stages_base3',
    'sevenstep_deadline_12k_arm_stages_base3',
)


def shards(k):
    return 1 << max(k-28, 0)


def quantile(dist, percent):
    remaining = max(1, (sum(dist.values())*percent + 99)//100)
    for value, count in sorted(dist.items()):
        remaining -= count
        if remaining <= 0:
            return value
    raise ValueError('Empty percentile population')


def summarize(k, flags, counts):
    parents = 1 << (k-1)
    double = flags[6]+flags[7]
    later = counts['max_sibling_M_minus_12k']
    outer = counts['outer_M']
    def signed_later(tag):
        return sum(n for v,n in counts[tag].items() if v>0)
    row = {
        'rank': k, 'parents': parents, 'flags_LRC': flags, 'double_misses': double,
        'equal_sibling_deadlines': counts['left_minus_right_M'][0],
        'both_met_by_18k_24k': [sum(n for t,n in later.items() if t<=m*k) for m in (6,12)],
        'larger_sibling_excess_q0_25_50_75_90_99_100': [quantile(later,p) for p in (0,25,50,75,90,99,100)],
        'outer_first_meeting_q0_25_50_75_90_99_100': [quantile(outer,p) for p in (0,25,50,75,90,99,100)],
        'outer_met_by_4_8_16_k': [sum(n for t,n in outer.items() if t<=s) for s in (4,8,16,k)],
        'center_lands_after_both_outers': signed_later('center_minus_later_outer_first_low'),
        'first_low_after_12k_left_center_right': [
            sum(n for t,n in counts[f'{a}_first_low_clock'].items() if t>12*k)
            for a in ('left','center','right')],
        'first_1_by_6k_arm_bitmask': [counts['which_arms_at_1_by_6k'][i] for i in range(8)],
    }
    if k>=38:
        row['first_join_at_20_mask'] = [counts['LR_first_join_at20_mask'][i] for i in range(4)]
        for name, suffix in [('fourstep','fourstep_signed_deadline_difference'),
                             ('sevenstep','sevenstep_adjacent_reset_signed_deadline_difference')]:
            lag = counts[f'{name}_center_minus_outer_low_clock'].copy()
            lag.pop(-20000,None)
            inside = sum(lag.values())
            row[name] = {'count':inside,'equal_sibling_deadlines':counts[suffix][0],
                         'center_lands_later':sum(n for t,n in lag.items() if t>0),
                         'median_signed_landing_lag':quantile(lag,50)}
        tail = counts['fourstep_center_minus_outer_postlow_tail'].copy()
        tail.pop(-20000,None)
        row['fourstep']['median_center_minus_outer_landing_to_2'] = quantile(tail,50)
    if k==39:
        for name, tag in zip(('all','fourstep','sevenstep'), STAGES):
            dist = counts[tag].copy()
            dist.pop(-20000,None)
            expected = double if name=='all' else row[name]['count']
            if sum(dist.values())!=expected:
                raise ValueError('Scope of stage distribution')
            no_two = 0
            for code, count in dist.items():
                left, center, right = code%3, code//3%3, code//9
                if right>2 or center==0 and 0 in (left,right) or (name!='all' and left!=right):
                    raise ValueError('Impossible stage code')
                if min(left,center,right)>0:
                    no_two += count
            row[f'{name}_stages_at_12k'] = {'codes': dict(sorted(dist.items())), 'no_arm_at_2': no_two}
    return row


def aggregate(k, directory):
    tags = BASE + (FORK if k>=38 else ()) + (STAGES if k==39 else ())
    counts = defaultdict(Counter)
    flags = Counter()
    width = 1 << min(k-1,27)
    for shard in range(shards(k)):
        start = (1 << (k-1)) + width*shard
        with (directory/f'k{k}-{shard}.csv').open() as f:
            reader = csv.reader(f)
            header = next(reader)
            if header!=list(map(str,('meta',k,shard,start,start+width))):
                raise ValueError(f'Bad shard extent {k}/{shard}')
            local_flags = {}
            populations = Counter()
            for tag, key_text, count_text in reader:
                if tag!='flags' and tag not in tags:
                    continue
                key, count = int(key_text), int(count_text)
                if tag=='flags':
                    if key in local_flags or key not in range(8) or count<0:
                        raise ValueError('Invalid flag bucket')
                    local_flags[key] = count
                else:
                    if count<=0:
                        raise ValueError('Invalid histogram population')
                    counts[tag][key] += count
                    populations[tag] += count
            if set(local_flags)!=set(range(8)) or sum(local_flags.values())!=width:
                raise ValueError('Flag population')
            double = local_flags[6]+local_flags[7]
            if any(populations[tag]!=double for tag in tags):
                raise ValueError(f'Ancillary population mismatch {k}/{shard}')
            flags.update(local_flags)
    return summarize(k,[flags[m] for m in range(8)],counts)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ranks',type=int,nargs='+',choices=RANKS,default=RANKS)
    parser.add_argument('--jobs',type=int,choices=(1,2),default=1)
    parser.add_argument('--shard-directory',type=Path,help='Persist atomic Shard CSVs and resume missing ones')
    parser.add_argument('--aggregate-only',action='store_true',help='Require all CSV shards already present')
    parser.add_argument('--output',type=Path,default=HERE/'explore_sibling_census.json')
    args=parser.parse_args()
    if args.aggregate_only and not args.shard_directory:
        parser.error('--aggregate-only needs --shard-directory')
    ranks=sorted(set(args.ranks))
    if args.output==HERE/'explore_sibling_census.json' and tuple(ranks)!=RANKS:
        parser.error('For a partial run supply a separate --output path')
    with TemporaryDirectory() as tmp:
        directory = args.shard_directory or Path(tmp)
        directory.mkdir(exist_ok=True,parents=True)
        exe = Path(tmp)/'sibling'
        if not args.aggregate_only:
            subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',
                            str(HERE/'explore_sibling_census.cpp'),'-o',str(exe)],check=True)
        rows=[]
        for k in ranks:
            if not args.aggregate_only:
                total = shards(k)
                workers = min(total,args.jobs)
                def compute(i):
                    subprocess.run([str(exe),str(k),str(i*total//workers),str((i+1)*total//workers),
                                    str(directory)],check=True)
                with ThreadPoolExecutor(max_workers=workers) as pool:
                    list(pool.map(compute,range(workers)))
            rows.append(aggregate(k,directory))
            print(f'Complete rank {k}',flush=True)
    args.output.write_text(json.dumps({'clock':'positive 3x+1 shortcut','complete_shells':rows},
                                      indent=2,sort_keys=True)+'\n')


if __name__=='__main__':
    main()
