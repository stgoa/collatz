"""Check finite unfolded shortcut paths and actual positive cone membership."""

import json
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(value):
    return (3 * value + 1) // 2 if value % 2 else value // 2


def transition(value, letter):
    if letter == "T":
        return step(value), Fraction(3 if value % 2 else 1, 2)
    if letter == "I0":
        return 2 * value, Fraction(2)
    if value % 3 == 2:
        return (2 * value - 1) // 3, Fraction(2, 3)
    return None, None


def hit_time(value, target, budget):
    for clock in range(budget + 1):
        if value == target:
            return clock
        value = step(value)
    return None


def example(base, depth, modulus, target):
    old = base
    parities = []
    for _ in range(depth):
        parities.append(old % 2)
        old = step(old)
    require(old % 3 != 0, "forward anchor should be a 3-adic unit")
    for multiplier in range(1, 101):
        new = old + multiplier * 2 * modulus * 3 ** (4 * depth)
        arrival = hit_time(new, target, 1000)
        if arrival is not None:
            break
    else:
        raise ValueError("no finite cone witness")

    lifted = new
    for bit in reversed(parities):
        lifted, _ = transition(lifted, "I1" if bit else "I0")
        require(lifted is not None, "the lifted inverse word became illegal")
    require((lifted - base) * 3 ** sum(parities) == 2 ** depth * (new - old),
            "inverse-word affine identity failed")
    require(hit_time(lifted, new, depth) is not None, "wrong forward anchor")
    first_hit = hit_time(lifted, target, depth + arrival)
    require(first_hit is not None, "lifted root fails to visit target")

    layer = [(base, lifted, Fraction(1))]
    counts = []
    for level in range(depth + 1):
        divisor = modulus * 2 ** (depth + 1 - level) * 3 ** (3 * depth - level)
        for left, right, slope in layer:
            require(right - left == slope * (lifted - base), "affine coordinates differ")
            require((right - left) % divisor == 0, "mixed-path congruence failed")
            require((right % 2, right % 3) == (left % 2, left % 3), "parity or residue")
        summary = {"depth": level, "legal_words": len(layer),
                   "distinct_base_sites": len({v[0] for v in layer}),
                   "distinct_lifted_sites": len({v[1] for v in layer})}
        counts.append(summary)
        if level == depth:
            break
        children = []
        illegal = 0
        for left, right, slope in layer:
            for letter in ("T", "I0", "I1"):
                child_left, multiplier_left = transition(left, letter)
                child_right, multiplier_right = transition(right, letter)
                require((child_left is None) == (child_right is None), "legality mismatch")
                if child_left is None:
                    illegal += 1
                else:
                    require(multiplier_left == multiplier_right, "branch mismatch")
                    children.append((child_left, child_right, slope * multiplier_left))
        summary["illegal_one_letter_extensions"] = illegal
        layer = children
    result = {"base": base, "lifted_root": lifted, "forward_anchor": old,
              "lifted_forward_anchor": new, "target": target, "first_hit": first_hit,
              "extra_modulus": modulus, "layers": counts}
    if base == 1:
        require(step(step(base)) == base and step(step(lifted)) != lifted,
                "cyclic base was not unfolded on the lifted path")
        result["empty_word_and_TT"] = [[base, step(step(base))],
                                      [lifted, step(step(lifted))]]
    return result


def main():
    rows = [example(1, 4, 5, 1), example(3, 4, 7, 1), example(6, 5, 5, 5)]
    path = Path(__file__).resolve().with_suffix(".json")
    path.write_text(json.dumps({"examples": rows}, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {sum(row['legal_words'] for case in rows for row in case['layers'])} "
          "legal path prefixes across three lifted roots.")


if __name__ == "__main__":
    main()
