"""Verify full squarefree products along increasing prefixes and replay the later orbit."""

from math import gcd
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def squarefree_factors(n):
    factors = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            require(n % p != 0, f"repeated prime {p}")
            factors.append(p)
        p = 3 if p == 2 else p+2
    if n > 1:
        factors.append(n)
    return factors


def odd_step(n):
    value = 3*n+1
    power = value & -value
    return value//power, power.bit_length()-1


def example(length, multiplier):
    states = [2**(length+1-i)*3**i*multiplier-1 for i in range(length+1)]
    factors = [squarefree_factors(n) for n in states]
    for x, y in zip(states, states[1:]):
        require(odd_step(x) == (y, 1), "not an exact one-division step")
        require(x < y and gcd(x, y) == 1, "incorrect ascent or shared prime")
    require(states[-1]+1 == 3**length * ((states[0]+1)//2**length), "growth identity")
    later = states[-1]
    steps = length
    while later != 1 and steps < 1000:
        later, _ = odd_step(later)
        steps += 1
    require(later == 1, "the example failed to reach 1 within its replay limit")
    return {"length": length, "multiplier": multiplier, "states": states,
            "prime_factors": factors, "odd_steps_to_one": steps}


def main():
    examples = [example(length, u) for length, u in ((4, 1), (8, 4), (12, 1), (16, 5))]
    largest = examples[-1]
    require((largest["states"][0], largest["states"][-1], largest["odd_steps_to_one"])
            == (655359, 430467209, 105), "incorrect quoted example")
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(examples, indent=2) + "\n")


if __name__ == "__main__":
    main()
