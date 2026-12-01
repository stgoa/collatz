"""Exact finite angular grids, with a continuum coupling and true miss witnesses."""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import comb
from pathlib import Path
import json


RECEIPT = Path(__file__).with_suffix('.json')
STATS = ('full_miss', 'post_miss', 'mean_tv', 'same_histogram', 'both_post_visit_1', 'opposite_divisibility')


def require(ok, message):
    if not ok:
        raise ValueError(message)


@cache
def log_bracket():
    # No floating-point evaluations enter the certified logarithm enclosure.
    return_value = (Fraction(50508, 31867), Fraction(125743, 79335))
    lo, hi = return_value
    require(2**lo.numerator < 3**lo.denominator and 3**hi.denominator < 2**hi.numerator,
            'invalid logarithm bracket')
    return return_value


def phase_ranges(m, grid):
    """Contiguous grid indices for each actual least upper coprime-to-three site."""
    base = 1 << (m-1)
    blocks = []
    if base <= grid:
        left = 0
        for y in range(base+1, 2*base+1):
            if y % 3 == 0:
                continue
            end = min(grid, (y**grid).bit_length()-grid*(m-1))
            if end > left:
                blocks.append((y, left, end))
                left = end
        require(left == grid, 'incomplete phase grid')
    else:
        with localcontext() as ctx:
            ctx.prec = m+20
            for i in range(grid):
                p = 1 << (grid*(m-1)+i)
                y = int(Decimal(base) * Decimal(2)**(Decimal(i)/grid))
                while y**grid < p:
                    y += 1
                while y > base and (y-1)**grid >= p:
                    y -= 1
                y = max(base+1, y)
                if y % 3 == 0:
                    y += 1
                if blocks and blocks[-1][0] == y:
                    blocks[-1] = (y, blocks[-1][1], i+1)
                else:
                    blocks.append((y, i, i+1))
    return blocks


def rotation_weights(k, h, grid):
    lo, hi = log_bracket()
    p = round(grid*(lo+hi)/2)
    require((1 << (2*p-1)) < 3**(2*grid) < (1 << (2*p+1)), 'nearest grid rotation')
    j, remainder = divmod(grid, 1 << (h-1))
    require(remainder == 0, 'jitter must have grid endpoints')
    rotation = [0]*grid
    coefficient = 1
    for a in range(2*k+1):
        rotation[((a-k)*p) % grid] += coefficient
        coefficient = coefficient*(2*k-a)//(a+1)
    prefix = [0]
    for a in range(3*grid):
        prefix.append(prefix[-1]+rotation[a % grid])
    weights = []
    for a in range(grid):
        center = grid+a
        interior = prefix[center+j] - prefix[center-j+1]
        weights.append(rotation[(a-j) % grid]+rotation[(a+j) % grid]+2*interior)
    total = 4*j*(1 << (2*k))
    require(sum(weights) == total and all(w == weights[-i] for i, w in enumerate(weights)),
            'angular kernel mass or symmetry')
    gap = max(abs(lo-Fraction(p, grid)), abs(hi-Fraction(p, grid)))
    return p % grid, j, weights, total, gap


def rectangle_pricer(weights):
    grid = len(weights)
    second, prefix = [0], 0
    for i in range(2*grid+4):
        second.append(second[-1]+prefix)
        prefix += weights[i % grid]

    def price(a, b, c, d):
        return (second[grid+d-a+1]-second[grid+d-b+1]
                -second[grid+c-a+1]+second[grid+c-b+1])
    return price


def records(k, d, blocks):
    start, length = k//16, 2*(k//32)
    result = []
    for y, _, _ in blocks:
        x = y
        full, histogram = set(), Counter()
        for t in range(k//8+1):
            full.add(x)
            if start <= t < start+length:
                histogram[x] += 1
            x = (3*x+d)//2 if x % 2 else x//2
        result.append((full, set(histogram), histogram))
    return result


def audit_map(k, m, d, blocks, pair_weights, denominator, grid, jitter):
    paths = records(k, d, blocks)
    length = 2*(k//32)
    mass = Counter()
    missed_rectangles, witness = 0, None
    for i, z, weight in pair_weights:
        y, a, _ = blocks[i]
        v, c, _ = blocks[z]
        full, support, histogram = paths[i]
        other, their_support, their_histogram = paths[z]
        if other.isdisjoint(full):
            mass['full_miss'] += weight
            distance = min(abs(a-c), grid-abs(a-c))
            if (1 << m)*distance+32*grid < jitter*(1 << m):
                missed_rectangles += 1
                if witness is None:
                    witness = [v, y]
        if their_support.isdisjoint(support):
            overlap = 0
            mass['post_miss'] += weight
        elif i == z:
            overlap = length
        else:
            overlap = sum(min(histogram[x], their_histogram[x]) for x in support & their_support)
        if overlap == length:
            mass['same_histogram'] += weight
        if 1 in support and 1 in their_support:
            mass['both_post_visit_1'] += weight
        if d > 1 and (y % d == 0) != (v % d == 0):
            mass['opposite_divisibility'] += weight
        mass['mean_tv'] += (length-overlap)*weight
    require(mass['opposite_divisibility'] <= mass['full_miss'] <= mass['post_miss'] <= denominator,
            'miss order')
    require(length*mass['post_miss'] <= mass['mean_tv'] <= length*denominator, 'occupation TV')
    exact = [mass[key] for key in STATS]
    rates = {key: 10**9*mass[key]//(denominator*(length if key == 'mean_tv' else 1)) for key in STATS}
    digest = sha256(','.join(hex(value) for value in exact).encode('ascii')).hexdigest()
    bound = Fraction(missed_rectangles*grid*comb(2*k,k), jitter*(1 << (2*k+2*m)))
    exponent = None
    if bound:
        exponent = bound.denominator.bit_length()-bound.numerator.bit_length()+1
        require(bound*(1 << exponent) > 1, 'continuum lower certificate')
    return {'rates_floor_billionths': rates, 'exact_numerator_sha256': digest,
            'centered_grade_miss_rectangles': missed_rectangles, 'one_native_miss_witness': witness,
            'continuum_miss_strictly_above_two_to_minus': exponent}


def experiment(k, m, h, grid, direct=False):
    blocks = phase_ranges(m, grid)
    rotation, jitter, weights, total, gap = rotation_weights(k, h, grid)
    price = rectangle_pricer(weights)
    pairs = []
    for i, (_, a, b) in enumerate(blocks):
        for z in range(i+1):
            _, c, d = blocks[z]
            w = price(a, b, c, d)
            if direct:
                expected = sum(weights[(v-u) % grid] for u in range(a,b) for v in range(c,d))
                require(w == expected, 'rectangle failed literal double sum')
            if w:
                pairs.append((i, z, w if i == z else 2*w))
    denominator = grid*total
    require(sum(w for _, _, w in pairs) == denominator, 'discrete pair mass')
    base = 1 << (m-1)
    nsites = (2*base-(2*base)//3)-(base-base//3)
    mean_abs_grade = Fraction(k*comb(2*k,k), 1 << (2*k))
    error = min(Fraction(1), nsites*(Fraction(3,grid)+2*gap*mean_abs_grade))
    result = {'k': k, 'm': m, 'h': h, 'grid': grid, 'rotation_steps': rotation, 'jitter_steps': jitter,
              'post_inclusive': [k//16, k//16+2*(k//32)-1], 'full_deadline': k//8,
              'grid_sites': len(blocks), 'octave_sites': nsites, 'unordered_positive_mass_pairs': len(pairs),
              'continuum_absolute_error_upper_millionths': -((-error.numerator*10**6)//error.denominator),
              'maps': {}}
    for d in (1,5,7,13,61):
        result['maps'][str(d)] = audit_map(k,m,d,blocks,pairs,denominator,grid,jitter)
    return result


def continuum_clock_lag():
    """Disjoint actual landing rectangles from unequal first-1 clocks, without gridding."""
    k, m, h = 4096, 27, 5
    low, high = 94392191, 96792191
    scale = 1 << (h-1)
    require((1 << (m-1)) < low < high <= (1 << m), 'native octave')
    # Every full native angular cell starts above log2((low-2)/2^(m-1)).
    require(high**scale < 2*(low-2)**scale, 'whole angular diameter must fit the jitter')
    block = 1 << 12
    words = []
    depth = [0]*block
    for residue in range(block):
        y, slope = residue, 1
        for _ in range(12):
            if y % 2:
                slope *= 3
                y = (3*y+1)//2
            else:
                y //= 2
        words.append((slope, y))
    for x in range(2, block):
        y, t = x, 0
        while y >= x:
            y = (3*y+1)//2 if y % 2 else y//2
            t += 1
            require(t <= 10000, 'small scalar first descent')
        depth[x] = t+depth[y]
    clocks = Counter()
    earliest = (12*k, 0)
    latest = (0, 0)
    for x in range(low, high+1):
        if x % 3 == 0:
            continue
        y, t = x, 0
        while y >= block:
            # Before the last step of the block, y/2^s>1 excludes first 1.
            slope, offset = words[y % block]
            y = slope*(y//block)+offset
            t += 12
            if t > 12*k:
                raise ValueError('native path exceeded the checked deadline')
        t += depth[y]
        clocks[t] += 1
        if t < earliest[0]:
            earliest = (t, x)
        if t > latest[0]:
            latest = (t, x)
    rectangles = sum(a*b for t, a in clocks.items() for u, b in clocks.items() if u-t > k//8)
    # Two orders, jitter density scale/2, native cell lengths each strictly > 2^-m.
    lower = Fraction(rectangles*scale*comb(2*k, k), 1 << (2*k+2*m))
    require(rectangles == 147418 and lower > Fraction(115420, 10**17), 'continuum lag mass')
    return {'k': k, 'm': m, 'h': h, 'full_deadline': k//8, 'inclusive_native_interval': [low, high],
            'eligible_starts': sum(clocks.values()), 'least_first_1_clock_and_site': earliest,
            'greatest_first_1_clock_and_site': latest, 'unordered_miss_rectangles': rectangles,
            'exact_lower_coefficient_of_binom_2k_k_over_2_to_2k_plus_2m': rectangles*scale,
            'continuum_full_miss_strictly_above': '1.15420e-12'}


def main():
    small = experiment(64,5,2,128,direct=True)
    cases = [experiment(64,5,2,26600), experiment(256,8,3,53200), experiment(4096,64,5,512)]
    actual = cases[-1]['maps']['1']
    require(actual['rates_floor_billionths']['full_miss'] > 0 and actual['one_native_miss_witness'],
            'expected a positive native miss with a continuum rectangle')
    receipt = {'denominator': 'grid * 4*jitter_steps * 2^(2*k); mean_tv additionally times post length',
               'numerator_digest_order': list(STATS), 'literal_grid': small, 'cases': cases,
               'independent_continuum_clock_lag': continuum_clock_lag()}
    RECEIPT.write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
    print('Verified four full grids, two time windows, and five positive shortcut maps.')


if __name__ == '__main__':
    main()
