"""Check the regular-level middle-parity witness used by the strict-sector proof."""

import json
from pathlib import Path


STEPS = 8
MODULUS = 1 << STEPS
# A witness in this subset also witnesses the assertion on all residues modulo 256.
ROOTS = range(24)
RECEIPT = Path(__file__).with_suffix(".json")


def parity_word(seed):
    word = 0
    for time in range(STEPS):
        odd = seed % 2
        word |= odd << time
        seed = (3 * seed + 1) // 2 if odd else seed // 2
    return word


def regular_slopes():
    powers = set()
    slope = 1
    while slope not in powers:
        powers.add(slope)
        slope = 3 * slope % MODULUS
    return sorted(slope for slope in powers if (slope - 1) % 128)


def main():
    words = [parity_word(root) for root in range(MODULUS)]
    maps = [(a, d) for a in regular_slopes() for d in range(MODULUS)]
    # Feature (root, time) holds for a map if its path and the middle path
    # have different parities there. Store the set of maps having each feature.
    size = (len(maps) + 7) // 8
    columns = [bytearray(size) for _ in range(len(ROOTS) * STEPS)]
    features_by_map = []
    for index, (slope, offset) in enumerate(maps):
        features = []
        for root in ROOTS:
            different = words[root] ^ words[(slope * root + offset) % MODULUS]
            for time in range(STEPS):
                if different & (1 << time):
                    feature = root * STEPS + time
                    columns[feature][index // 8] |= 1 << (index % 8)
                    features.append(feature)
        features_by_map.append(features)

    match_sets = [int.from_bytes(column, "little") for column in columns]
    all_maps = (1 << len(maps)) - 1
    for index, features in enumerate(features_by_map):
        covered = 0
        for feature in features:
            covered |= match_sets[feature]
            if covered == all_maps:
                break
        if covered != all_maps:
            missing = all_maps ^ covered
            partner = (missing & -missing).bit_length() - 1
            raise SystemExit(f"No common witness for {maps[index]} and {maps[partner]}")

    result = {
        "modulus": MODULUS,
        "steps": STEPS,
        "witness_root_candidates": list(ROOTS),
        "regular_slopes": len(regular_slopes()),
        "affine_maps": len(maps),
        "unordered_pairs_including_repetitions": len(maps) * (len(maps) + 1) // 2,
        "all_pairs_admit_middle_singleton": True,
    }
    payload = json.dumps(result, indent=2) + "\n"
    RECEIPT.write_text(payload, encoding="utf-8")
    print(payload, end="")


if __name__ == "__main__":
    main()
