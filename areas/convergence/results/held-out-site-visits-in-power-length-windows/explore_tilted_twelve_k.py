"""Find full 12k ordinary pair misses with a balance-weighted mixture, beta=1/2."""
from collections import Counter
import json
import math
from pathlib import Path
from random import Random

from explore_window_site_profiles import common, trace

TILTS = (8, 10, 12, 14, 15)  # Odd probabilities in sixteenths.
DRAWS_PER_TILT = 16384
SEED = 15716312


def biased_residue(rng, rank, tilt):
    """Recover the unique ordinary residue having the sampled shortcut parities."""
    residue, state, slope = 0, 0, 1
    for clock in range(rank):
        odd = rng.getrandbits(4) < tilt
        if (state & 1) != odd:
            residue += 1 << clock
            state += slope
        if odd:
            state = (3 * state + 1) // 2
            slope *= 3
        else:
            state //= 2
    return residue


def odd_count(start, rank):
    count = 0
    for _ in range(rank):
        odd = start & 1
        count += odd
        start = (3 * start + 1) // 2 if odd else start // 2
    return count


def run(rank):
    rng = Random(SEED + rank)
    shell_width = 1 << rank
    deadline = 12 * rank
    # One arm's likelihood over the fair law has common denominator 8**rank.
    summed_numerators = [
        sum(t**a * (16 - t)**(rank - a) for t in TILTS) for a in range(rank + 1)
    ]
    examples, tier_stats = [], {}
    for tilt in TILTS:
        weights, misses = [], []
        for _ in range(DRAWS_PER_TILT):
            offsets = [rng.getrandbits(rank // 2) for _ in range(2)]
            tilted_arm = rng.getrandbits(1)
            residue = biased_residue(rng, rank, tilt)
            anchor = shell_width + (residue - offsets[tilted_arm]) % shell_width
            starts = [anchor + offset for offset in offsets]
            counts = [odd_count(x, rank) for x in starts]
            weight = 2 * len(TILTS) * 8**rank / sum(summed_numerators[a] for a in counts)
            weights.append(weight)

            paths = [trace(x, rank) for x in starts]
            depth, site = common(*paths)
            root_clocks = [len(path) - 1 for path in paths]
            meeting_clock = max(root_clocks) - depth
            if meeting_clock <= deadline:
                continue
            misses.append((meeting_clock - deadline, max(0, min(root_clocks) - deadline),
                           max(root_clocks) - deadline, weight))
            if len(examples) < 10:
                examples.append(dict(tier16=tilt, anchor=anchor, offsets=offsets, counts=counts,
                                     first1=root_clocks, M=meeting_clock, common=site, weight=weight))

        tier_stats[tilt] = dict(
            n=DRAWS_PER_TILT, miss_draws=len(misses), weight_sum=math.fsum(weights),
            weight_squared_sum=math.fsum(w*w for w in weights),
            miss_weight_sum=math.fsum(row[3] for row in misses),
            miss_weight_squared_sum=math.fsum(row[3]**2 for row in misses),
            positive_fast_excess_draws=sum(row[1] > 0 for row in misses),
            miss_excesses=sorted(Counter(row[0] for row in misses).items()),
            weighted_excesses=[math.fsum(row[i]*row[3] for row in misses) for i in range(3)]
        )
        print(rank, tilt, len(misses), flush=True)

    n_draws = DRAWS_PER_TILT * len(TILTS)
    estimate = math.fsum(row["miss_weight_sum"] for row in tier_stats.values()) / n_draws
    variance = math.fsum(
        (row["miss_weight_squared_sum"] - row["miss_weight_sum"]**2 / DRAWS_PER_TILT)
        / ((DRAWS_PER_TILT - 1) * DRAWS_PER_TILT) for row in tier_stats.values()
    ) / len(TILTS)**2
    mean_weight = math.fsum(row["weight_sum"] for row in tier_stats.values()) / n_draws
    return dict(k=rank, estimate=estimate, estimated_standard_error=math.sqrt(max(0.0, variance)),
                overall_weight_mean=mean_weight, tiers=tier_stats, examples=examples)


if __name__ == "__main__":
    output = Path(__file__).resolve().with_suffix(".json")
    ranks = [run(k) for k in (64, 128)]
    receipt = dict(seed=SEED, probabilities_over_16=TILTS, ranks=ranks)
    output.write_text(json.dumps(receipt, separators=(",", ":")) + "\n")
