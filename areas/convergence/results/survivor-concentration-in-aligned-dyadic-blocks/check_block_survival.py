"""Exact block moments and dyadic examples for independent-clock early survival."""
import json
from fractions import Fraction
from hashlib import shake_256
from pathlib import Path


def path(start, k, d):
    sites = {start}
    x = start
    for _ in range(k):
        x = (3*x+d)//2 if x % 2 else x//2
        if x in sites:
            break
        sites.add(x)
    return sites


def flags(first, length, k, d):
    previous = path(first, k, d)
    for x in range(first+1, first+length+1):
        current = path(x, k, d)
        yield int(previous.isdisjoint(current))
        previous = current


def fraction(numerator, denominator):
    return str(Fraction(numerator, denominator))


def moments(bits, indicators):
    width = 1 << bits
    counts = [sum(indicators[i:i+width]) for i in range(0,len(indicators),width)]
    blocks = len(counts)
    total = sum(counts)
    squares = sum(c*c for c in counts)
    # The uniform and survivor-selected block laws coincide only if this is one.
    ratio = fraction(squares*blocks, total**2)
    # Which blocks have at least 3/2 the shell-average actual survival density?
    heavy = [c for c in counts if 2*c*blocks >= 3*total]
    return dict(K=bits, blocks=blocks, survivors=total, sum_squares=squares,
                likelihood_second_moment=ratio, maximum=max(counts),
                heavy_blocks=len(heavy), survivors_in_heavy_blocks=sum(heavy))


def literal_pair(n, k, d):
    x = n
    for _ in range(k+1):
        y = n+1
        for _ in range(k+1):
            if x == y:
                return 0
            y = (3*y+d)//2 if y & 1 else y//2
        x = (3*x+d)//2 if x & 1 else x//2
    return 1


def main():
    for d in (1,5,7,13,61):
        native = list(flags(1 << 8, 1 << 8, 8, d))
        direct = [literal_pair(x,8,d) for x in range(256,512)]
        if native != direct:
            raise ValueError(f"independent-clock comparison disagrees for d={d}")

    shells = []
    for k, d in [(12,d) for d in (1,5,7,13,61)]+[(16,1),(18,1)]:
        values = list(flags(1 << k, 1 << k, k, d))
        widths = sorted({4,k//2,k-3})
        shells.append(dict(k=k,d=d,total=len(values),
                           moments=[moments(K, values) for K in widths]))

    # Compute the genuine outcomes in all blocks with these dyadic left endpoints.
    explicit = []
    for k, K, precision in ((128,8,3),(512,8,3),(256,10,2)):
        counts = []
        for a in range(1 << precision, 2 << precision):
            lower = a << (k-precision)
            counts.append(sum(flags(lower,1 << K,k,1)))
        explicit.append(dict(k=k,K=K,precision=precision,survivors_by_a=counts))

    selected = []
    for k in (128,512,2048):
        K = 4
        block_count = 128
        mask = (1 << (k-K))-1
        counts = []
        for index in range(block_count):
            key = f"survivor-blocks/v1/{k}/{K}/{index}".encode("ascii")
            random_bits = shake_256(key).digest((k-K+7)//8)
            q = (1 << (k-K))+(int.from_bytes(random_bits,"big") & mask)
            counts.append(sum(flags(q << K,1 << K,k,1)))
        histogram = [counts.count(i) for i in range((1 << K)+1)]
        selected.append(dict(k=k,K=K,sampled_blocks=block_count,
                             histogram_by_survivor_count=histogram))

    record = dict(heavy_rule="twice block density at least three times shell density",
                  shells=shells,dyadic_examples=explicit,selected_blocks=selected)
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(record,indent=2)+"\n")
    print(f"Checked {len(shells)} full shells, {sum(len(e['survivors_by_a']) for e in explicit)} high-rank blocks and five independent literal controls.")


if __name__ == "__main__":
    main()
