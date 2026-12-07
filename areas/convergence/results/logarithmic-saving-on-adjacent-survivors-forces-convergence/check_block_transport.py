"""Finite checks of the block dictionary and four separating control colors."""
import json
import math
from pathlib import Path


def shortcut(x, d):
    return (3*x+d)//2 if x % 2 else x//2


def block(d, s):
    size = 1 << s
    seen = set()
    central_units = set()
    carries_checked = 0
    for j in range(size):
        z = j
        translated = 3*size+j
        bits = []
        for _ in range(s):
            bits.append(z % 2)
            z = shortcut(z, d)
            translated = shortcut(translated, d)
        mask = sum(bit << i for i, bit in enumerate(bits))
        if mask in seen:
            raise ValueError("duplicate parity word")
        seen.add(mask)
        positions = [i for i, bit in enumerate(bits) if bit][::-1]
        a = len(positions)
        q = 3**a
        numerator = sum(3**i * (1 << pos) for i, pos in enumerate(positions))
        if size*z != q*j+d*numerator or translated != 3*q+z:
            raise ValueError("affine endpoint identity failed")
        if not bits[0]:
            continue
        partial_sums = [s-i for i in positions]
        gaps = [v-u for v, u in zip(partial_sums, [0]+partial_sums[:-1])]
        if min(gaps) < 1 or sum(gaps) != s:
            raise ValueError("incorrect composition")
        residue = (d*numerator*pow(size, -1, q)) % q
        if residue != z % q:
            raise ValueError("ternary residue failed")
        if d == 1 and a >= 2 and 4*residue >= q:
            if z != residue:
                raise ValueError("upper unit residue wrapped into another block")
            carries_checked += 1
        if 2*a == s and math.gcd(residue, 3) == 1:
            central_units.add(residue)
    if len(seen) != size:
        raise ValueError("incomplete parity enumeration")
    return {"width_bits": s, "parity_words": size, "central_odd_start_unit_residues": len(central_units),
            "positive_map_upper_residue_checks": carries_checked}


def main():
    result = {}
    for d in (1, 5, 7, 13, 61):
        entry = {"block_checks": [block(d, s) for s in ((6, 10, 14, 16) if d == 1 else (6, 10, 14))]}
        if d > 1:
            k = 14
            counts = 0
            for n in range(1 << k, 2 << k):
                if (n % d == 0) != (shortcut(n, d) % d == 0):
                    raise ValueError("control divisibility changed")
                counts += (n % d == 0) != ((n+1) % d == 0)
            expected = sum((2*(1 << k)-1-i)//d-((1 << k)-1-i)//d for i in (0, d-1))
            if counts != expected:
                raise ValueError("control residue count mismatch")
            entry["rank_14_crossings_of_divisibility"] = counts
        result[d] = entry
    for target, ancestor in [(5, 8), (85, 128)]:
        if shortcut(target, 1) != ancestor:
            raise ValueError("fixed branch input incorrect")
    if any(x == 5 for x in (128, 64, 32, 16, 8, 4, 2, 1)) or any(
        shortcut(x, 1) != y for x, y in zip((128, 64, 32, 16, 8, 4, 2, 1), (64, 32, 16, 8, 4, 2, 1, 2))):
        raise ValueError("85 and 5 fork failed")
    receipt = Path(__file__).with_suffix(".json")
    receipt.write_text(json.dumps(result, sort_keys=True, indent=2)+"\n")
    print("Verified binary block endpoints, the upper-residue test, and all four control colors.")


if __name__ == "__main__":
    main()
