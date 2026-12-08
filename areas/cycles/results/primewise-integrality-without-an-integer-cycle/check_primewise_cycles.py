"""Replay the fixed-grade census and constructive primewise covers with integers."""

from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from math import comb, gcd
from pathlib import Path


HERE = Path(__file__).resolve().parent
MASKS = (134438, 134441, 133604, 139419, 134442, 139421, 40528, 139463,
         139422, 134449, 134444, 139475, 134450, 139477, 133608, 139791)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def bits(length, positions):
    return ''.join('1' if i in positions else '0' for i in range(length))


def numerator(word):
    value = 0
    for i, letter in enumerate(word):
        if letter == '1':
            value = 3 * value + (1 << i)
    return value


def primitive(word):
    return word not in (word + word)[1:-1]


def critical_grade(length):
    grade = 0
    while 3 ** (grade + 1) < 2**length:
        grade += 1
    return grade


def replay(word, start, additive):
    state = start
    for letter in word:
        require(state > 0 and state % 2 == int(letter), 'physical parity mismatch')
        state = (3 * state + additive) // 2 if state % 2 else state // 2
    require(state == start, 'physical cycle did not close')


def small_census():
    earlier = []
    for length in range(2, 15):
        grade = critical_grade(length)
        difference = 2**length - 3**grade
        histogram = Counter()
        witnesses = {}
        for positions in combinations(range(length), grade):
            word = bits(length, positions)
            if primitive(word):
                value = numerator(word)
                common = gcd(value, difference)
                denominator = difference // common
                replay(word, value // common, denominator)
                histogram[denominator] += 1
                witnesses.setdefault(denominator, dict(word=word, numerator=value))
        common = 0
        for denominator in histogram:
            common = gcd(common, denominator)
        if length < 14:
            require(common > 1 or 1 in histogram, 'earlier primewise obstruction')
            earlier.append([length, grade, common, 1 in histogram])
    require(histogram == {11: 14, 209: 42, 517: 126, 893: 224, 9823: 2562}, 'grade-14 census')
    require(sum(histogram.values()) == comb(14, 8) - comb(7, 4), 'primitive population')
    require(common == 1 and 1 not in histogram and gcd(11, 893) == 1, 'stripping pair')
    return dict(previous_length_grade_gcd_contains_one=earlier, length=14, grade=grade,
                difference=difference, primitive_rooted_histogram=dict(sorted(histogram.items())),
                fewest_cover_words=2, witnesses={d: witnesses[d] for d in (11, 893)})


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def homogeneous_factors(a, b, m):
    # Phi_d(a,b) is computed by exact division, with no integer factorization.
    factors = {}
    product = 1
    for d in divisors(m):
        lower = 1
        for f in divisors(d)[:-1]:
            lower *= factors[f]
        factor, remainder = divmod(a**d - b**d, lower)
        require(remainder == 0 and factor > 1, 'homogeneous cyclotomic division')
        require(gcd(product, factor) == 1, 'cyclotomic factors must be coprime here')
        ratio = a * pow(b, -1, factor) % factor
        require(pow(ratio, d, factor) == 1, 'wrong order upper bound')
        for f in divisors(d)[:-1]:
            require(gcd(pow(ratio, f, factor) - 1, factor) == 1,
                    'a prime of the factor has smaller order')
        factors[d] = factor
        product *= factor
    require(product == a**m - b**m, 'incomplete cyclotomic product')
    return factors


def radix_sixteen_alphabet():
    alphabet = [format(mask, '018b')[::-1] for mask in MASKS]
    for digit, word in enumerate(alphabet):
        require(len(word) == 18 and word.count('1') == 7, 'fixed digit length or grade')
        require(numerator(word) == 158366 + 243 * digit, 'fixed digit coefficient')
    return alphabet


def check_variable_digits():
    # With the second word as reference, the four normalized changes are -1,0,1,2.
    tail_masks = ((1, 2, 5), (0, 4, 5), (2, 4, 5), (0, 1, 7))
    tail_values = [numerator(bits(8, positions)) for positions in tail_masks]
    require([value - tail_values[1] for value in tail_values] == [-27, 0, 27, 54],
            'signed radix-four alphabet')
    rows = []
    for h in range(2, 6):
        base, grade = 2**h, h + 1
        modulus = 3**grade
        words = []
        for mask in range(base):
            prefix = format(mask, f'0{h}b')[::-1]
            prefix += '1' * (grade - 1 - prefix.count('1'))
            initial = 3 * numerator(prefix)
            for e in range(2 * 3**h):
                if (initial + (1 << (len(prefix) + e))) % modulus == 1:
                    words.append(prefix + '0' * e + '1')
                    break
            else:
                raise ValueError('missing exponent for variable digit')
        width = max(map(len, words))
        require(width <= 2 * h + 2 * 3**h, 'variable digit length bound')
        reference = numerator(words[0])
        digits = {}
        for word in words:
            padded = word.ljust(width, '0')
            require(len(padded) == width and padded.count('1') == grade, 'variable digit budget')
            value = numerator(padded)
            require(value % modulus == 1, 'variable digit common residue')
            digit, remainder = divmod(value - reference, modulus)
            require(remainder == 0, 'variable digit normalization')
            digits[digit % base] = digit
        require(set(digits) == set(range(base)), 'incomplete variable digit residues')
        magnitude = max(abs(digit) for digit in digits.values())
        carry_bound = 1 + magnitude // (base - 1)
        tail_slots = 0
        while (4**tail_slots - 1) // 3 < carry_bound:
            tail_slots += 1
        for target in range(-1024, 1025):
            carry, value, place = target, 0, 1
            while place <= abs(target):
                digit = digits[carry % base]
                value += place * digit
                carry = (carry - digit) // base
                place *= base
            require(abs(carry) <= carry_bound, 'variable digit carry bound')
            for _ in range(tail_slots):
                digit = (carry + 1) % 4 - 1
                value += place * digit
                carry = (carry - digit) // 4
                place *= 4
            require(carry == 0 and value == target, 'signed radix tail reconstruction')
        rows.append(dict(prefix_bits=h, grade=grade, padded_length=width, distinct_residues=base,
                         signed_tail_slots=tail_slots, tested_targets=2049))
    return rows


def proper_word(n, q, m, alphabet):
    digits = [1] * m
    for i, change in ((0, 1), (m // 2, -1), (m // 3, -1), (5 * m // 6, 1)):
        digits[i] += change
    if (n, q) == (8, 5):
        # The finite p=96 example has eight-letter blocks.
        blocks = ['11101100', '11011100', '11110001']
    else:
        filler = '1' * (q - 7) + '0' * (n - 18 - (q - 7))
        blocks = [word + filler for word in alphabet[:3]]
    require(all(len(w) == n and w.count('1') == q for w in blocks), 'proper block budget')
    values = [numerator(w) for w in blocks]
    require(values[2] - values[1] == values[1] - values[0], 'proper-order progression')
    return ''.join(blocks[digit] for digit in digits)


HEADERS = ('0101', '0110', '0101')


def swapped_double(interiors):
    chunks = [header + interior for header, interior in zip(HEADERS, interiors)] * 2
    for i in (0, 2, 4):
        require(chunks[i].startswith('01'), 'swapped header must begin 01')
        chunks[i] = '10' + chunks[i][2:]
    return ''.join(chunks)


def combined_word(n, q, m, base, alphabet):
    length, grade = m * n // 6, m * q // 6
    if (n, q, m) == (8, 5, 12):
        # Here a chunk fits twelve free letters after the four-letter header.
        width, weight = length - 4, grade - 2
        fixed = '1' * weight + '0' * (width - weight)
        for positions in combinations(range(width), weight):
            word = swapped_double([bits(width, positions), fixed, fixed])
            if numerator(word) % base == 0:
                return word, dict(first_interior_one_positions=positions)
        raise ValueError('small combined witness missing')

    require((n, q, m) == (65, 41, 48), 'unexpected combined radix fixture')
    count = 15
    require(16**(count - 1) < base <= 16**count, 'radix-sixteen length')
    blocks = [w + '1' * (q - 7) + '0' * (n + 4 - 18 - (q - 7)) for w in alphabet]
    require(all(len(w) == n + 4 and w.count('1') == q for w in blocks), 'digit block budget')

    def build(digits):
        interiors = []
        for i in range(3):
            prefix = '0' * (20 * i) + ''.join(blocks[d] for d in digits[5*i:5*i+5])
            ones = grade - 2 - prefix.count('1')
            zeros = length - 4 - len(prefix) - ones
            require(min(ones, zeros) >= 0, 'six-chunk budget')
            interiors.append(prefix + '1' * ones + '0' * zeros)
        return swapped_double(interiors)

    initial = numerator(build([0] * count))
    unit = (numerator(build([1] + [0] * (count - 1))) - initial) % base
    require(gcd(unit, base) == 1, 'combined radix unit')
    for i in range(count):
        trial = [0] * count
        trial[i] = 1
        require((numerator(build(trial)) - initial) % base == unit * 16**i % base,
                'combined radix position')
    target = -initial * pow(unit, -1, base) % base
    digits = [(target // 16**i) % 16 for i in range(count)]
    require(sum(d * 16**i for i, d in enumerate(digits)) == target, 'radix-sixteen expansion')
    return build(digits), dict(slots_per_distinct_chunk=[5, 5, 5], zero_delays=[0, 20, 40],
                               digit_unit=unit, target=target, digits_low_first=digits)


def denominator_summary(word, difference):
    value = numerator(word)
    common = gcd(value, difference)
    reduced = difference // common
    require(primitive(word) and reduced > 1, 'witness must be primitive and nonintegral')
    replay(word, value // common, reduced)
    return reduced, dict(word_sha256=sha256(word.encode('ascii')).hexdigest(),
                         denominator_bits=reduced.bit_length(),
                         denominator_sha256=sha256(str(reduced).encode('ascii')).hexdigest())


def cover(n, q, previous_n, previous_q, m, alphabet):
    # Verify the Farey-neighbor interval certifying this lower continued-fraction convergent.
    require(n * previous_q - q * previous_n == 1 and previous_n < n,
            'left convergent data')
    require(3**q < 2**n and 2**(n + previous_n) < 3**(q + previous_q),
            'continued-fraction interval')
    require(2**(n*n) < 3**(q*n + 1), 'lower-approximation precision')
    length, grade = m * n, m * q
    require(m % 3 == 0 and m // 3 > 0 and (m // 3) & (m // 3 - 1) == 0, 'multiplier shape')
    require(3**(2 * grade + 1) <= 2**(2 * length) < 3**(2 * grade + 2), 'scaled critical gap')
    require(m > n // 2 and 3**grade < 2**length < 3**(grade + 1), 'critical word grade')
    a, b = 2**n, 3**q
    difference = a**m - b**m
    factors = homogeneous_factors(a, b, m)
    proper = proper_word(n, q, m, alphabet)
    joined, construction = combined_word(n, q, m, factors[1], alphabet)
    rows = {}
    denominators = []
    for label, word in (('proper_orders', proper), ('orders_one_and_full', joined)):
        require(len(word) == length and word.count('1') == grade, 'word grade or length')
        den, row = denominator_summary(word, difference)
        orders = [d for d in factors if (d in (1, m)) == (label == 'orders_one_and_full')]
        value = numerator(word)
        for d in orders:
            require(value % factors[d] == 0 and gcd(den, factors[d]) == 1,
                    'entire order factor not stripped')
        row['covered_orders'] = orders
        retained = m if label == 'proper_orders' else m // 3
        require(den % factors[retained] == 0, 'missing guaranteed denominator factor')
        row['retained_order_factor'] = retained
        if length == 96:
            row['denominator'] = den
        rows[label] = row
        denominators.append(den)
    rows['orders_one_and_full'].update(construction)
    common = gcd(*denominators)
    require(common == 1, 'incomplete two-word primewise cover')
    return dict(base_length=n, base_grade=q, multiplier=m, length=length, grade=grade,
                difference_bits=difference.bit_length(), base_difference=factors[1],
                cyclotomic_factor_bits={d: f.bit_length() for d, f in factors.items()},
                witnesses=rows, common_reduced_denominator=common)


def control_cycles():
    rows = []
    for additive, start in ((1, 1), (5, 19), (7, 5), (13, 1), (61, 235)):
        state = start
        letters = []
        for _ in range(200):
            letters.append(str(state % 2))
            state = (3 * state + additive) // 2 if state % 2 else state // 2
            if state == start:
                break
        require(state == start, 'control failed to close')
        word = ''.join(letters)
        difference = 2**len(word) - 3**word.count('1')
        require(primitive(word) and start * difference == additive * numerator(word), 'control identity')
        rows.append(dict(additive=additive, start=start, length=len(word), grade=word.count('1')))
    return rows


def integer_exclusion(length, grade, cutoff):
    require((3 * cutoff + 1)**grade < cutoff**grade * 2**length, 'minimum cutoff')
    starts = {}
    for initial in range(1, cutoff, 2):
        value = initial
        for clock in range(201):
            if value == 1:
                break
            value = (3 * value + 1) // 2 if value % 2 else value // 2
        require(value == 1, 'small possible minimum did not reach 1')
        starts[initial] = clock
    require(length % 2 == 0 and grade != length // 2, 'trivial cycle has target grade')
    summary = dict(length=length, grade=grade, excluded_minimum_from=cutoff,
                   odd_starts_checked=len(starts), maximum_clocks_to_one=max(starts.values()),
                   trivial_grade=length // 2)
    if length == 96:
        summary['odd_start_to_one_clocks'] = starts
    return summary


if __name__ == '__main__':
    alphabet = radix_sixteen_alphabet()
    result = dict(critical_census=small_census(), length_eighteen_grade_seven_masks=MASKS,
                  variable_digit_checks=check_variable_digits(),
                  covers=[cover(8, 5, 3, 2, 12, alphabet), cover(65, 41, 19, 12, 48, alphabet)],
                  integer_exclusions=[integer_exclusion(96, 60, 33), integer_exclusion(3120, 1968, 1201)],
                  controls=control_cycles())
    (HERE / 'check_primewise_cycles.json').write_text(json.dumps(result, indent=2) + '\n')
    print('Exact primewise covers and physical cycle checks passed.')
