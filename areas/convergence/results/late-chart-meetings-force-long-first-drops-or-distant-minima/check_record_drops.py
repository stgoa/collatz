"""Verify first-drop records and finite low-pair screens on literal shortcut paths."""
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(site, d):
    return (3 * site + d) // 2 if site % 2 else site // 2


def orbit(seed, d):
    """Stop upon a witnessed cycle; the fixed examples all close below this guard."""
    sites = []
    seen = set()
    value = seed
    while value not in seen:
        require(len(sites) < 2000, 'missing cycle certificate')
        sites.append(value)
        seen.add(value)
        value = step(value, d)
    return sites, sites.index(value)


def contact(left, right):
    right_clock = {site: time for time, site in enumerate(right)}
    return min((max(time, right_clock[site]), site, time, right_clock[site])
               for time, site in enumerate(left) if site in right_clock)


def records(path, cutoff, rank):
    first = next(time for time, site in enumerate(path) if site <= cutoff)
    require(first <= 6 * rank, 'cutoff reached too late')
    times = [first]
    for time in range(first + 1, len(path)):
        if path[time] < path[times[-1]]:
            times.append(time)
    segments = []
    for left, right in zip(times, times[1:]):
        seed = path[left]
        require(all(site > seed for site in path[:left]), 'not the original first entrance')
        require(min(path[left:right]) == seed and path[right] < seed, 'not the first drop')
        segments.append((right - left, seed, max(path[left:right])))
    require(sum(item[0] for item in segments) == times[-1] - first, 'clock decomposition')
    require(path[times[-1]] == min(path) == 1, 'missing terminal minimum')
    return {'entry_clock_and_site': [first, path[first]], 'first_one_clock': times[-1],
            'number_of_strict_drops': len(segments),
            'longest_drop_clock_start_peak': max(segments)}


def genuine_double_miss():
    rank = 22
    start = 7906648
    require(start >> rank == 1 and start % 128 == 88, 'wrong progression')
    paths = [orbit(start + offset, 1)[0] for offset in range(3)]
    meetings = [contact(paths[i], paths[i + 1]) for i in range(2)]
    require([row[:2] for row in meetings] == [(285, 20), (285, 20)], 'two-clock contacts')
    require(all(row[0] > 12 * rank for row in meetings), 'not a double miss')
    cutoff = max(min(path[:6 * rank + 1]) for path in paths[:2])
    recorded = [records(path, cutoff, rank) for path in paths[:2]]
    require(cutoff == 26471 and [r['entry_clock_and_site'][0] for r in recorded] == [18, 116],
            'low landing')
    require(recorded[1]['longest_drop_clock_start_peak'] == (72, 26471, 5501708),
            'middle-arm strict record')
    return {'rank': rank, 'start': start, 'cutoff': cutoff, 'arms': recorded,
            'contacts_deadline_site_left_clock_right_clock': meetings}


def finite_screen(rank, cutoff, expected):
    length = 2 * rank // cutoff
    candidates = []
    eligible_paths = []
    for seed in range(1, cutoff + 1):
        path, cycle_start = orbit(seed, 1)
        repeat_time = len(path)
        if seed > 1 and repeat_time > length and min(path[:length + 1]) == seed:
            candidates.append(seed)
        if min(path[:4 * rank + 1]) == seed:
            eligible_paths.append((seed, set(path[:4 * rank + 1]), repeat_time <= 4 * rank))
        require(step(path[-1], 1) == path[cycle_start], 'incorrect cycle closure')
    upper_cut = 6 * rank
    high_excursions = []
    for seed in range(1, cutoff + 1):
        value = seed
        seen = set()
        while seed <= value <= upper_cut and value not in seen:
            seen.add(value)
            value = step(value, 1)
        if value > upper_cut:
            high_excursions.append(seed)
    edges = []
    for i, (x, trace, closed) in enumerate(eligible_paths):
        for y, other, other_closed in eligible_paths[i + 1:]:
            if trace.isdisjoint(other) and not (closed and other_closed):
                edges.append([x, y])
    require(candidates == expected and not edges and not high_excursions, 'finite screens')
    return {'rank': rank, 'cutoff': cutoff, 'strict_record_candidates': candidates,
            'low_pair_edges': edges, 'upper_cut': upper_cut,
            'pre_drop_upper_exits': high_excursions}


def control(d, x, y, deadline):
    left, _ = orbit(x, d)
    right, _ = orbit(y, d)
    meeting = contact(left, right)
    require(x != y and min(left) == x and min(right) == y, 'control minima')
    require(meeting[0] == deadline, 'control meeting')
    return {'d': d, 'forward_minima': [x, y],
            'contact_deadline_site_left_clock_right_clock': meeting}


def main():
    data = {'positive_chart': genuine_double_miss(),
            'positive_screens': [finite_screen(1024, 64, [27, 31, 47, 63]),
                                 finite_screen(16384, 256, [])],
            'same_component_controls': [control(*row) for row in
                                        [(5, 3, 19, 5), (7, 1, 5, 1),
                                         (13, 51, 115, 8), (61, 175, 235, 3)]]}
    Path(__file__).with_suffix('.json').write_text(json.dumps(data, indent=2) + '\n')
    print('Verified the rank-22 double miss, both finite screens and four control pairs.')


if __name__ == '__main__':
    main()
