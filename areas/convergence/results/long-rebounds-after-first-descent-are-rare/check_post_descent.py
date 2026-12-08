"""Verify the explicit first-low trajectories and elementary climb bound."""

import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(value, offset=1):
    return 3 * value + offset if value % 2 else value // 2


def first_high(landing, gate, budget, initial_odd_part):
    value = landing
    seen = set()
    for clock in range(budget + 1):
        # The initial and terminal states of the stopped trajectory both count.
        if value >= gate:
            return clock, value
        if value in seen or value == 1:
            return None
        odd_part = value // (value & -value)
        if clock and odd_part == initial_odd_part and value > landing:
            return None
        seen.add(value)
        value = step(value)
    return None


def mersenne_family(h):
    gate = 2 ** (3 * h)
    cutoff = 2 ** (2 * h)
    landing = cutoff - 1
    log2_x = 2 * gate
    halvings = log2_x - 2 * h + 1
    # n=landing*2^halvings; test the starting octave without expanding giant n.
    require(landing.bit_length() - 1 + halvings == log2_x, "start not in octave")
    require(log2_x >= 1000 and 2 * landing > cutoff >= landing, "window or entry")
    value = landing
    for index in range(2 * h):
        wanted = 3**index * 2 ** (2 * h - index) - 1
        require(value == wanted and value % 2 == 1, "odd trajectory formula")
        peak = step(value)
        value = step(peak)
    require(peak == 2 * (3 ** (2 * h) - 1) and peak > gate, "terminal peak")
    hit = first_high(landing, gate, 4 * h - 1, landing)
    require(hit is not None and halvings + hit[0] <= 8 * (log2_x + 1), "stopped trajectory")
    return {"h": h, "R": cutoff, "Y": gate, "ordinary_steps_after_entry": hit[0],
            "first_high_state": hit[1]}


def control(offset):
    cutoff, gate, budget = 16, 32, 32
    entries = hits = 0
    for start in range(64, 128):
        value = start
        seen = set()
        entered = None
        for clock in range(8 * (start - 1).bit_length() + 1):
            if entered is None and value <= cutoff:
                entered = clock
                entries += 1
            if entered is not None:
                if clock - entered > budget:
                    break
                if value >= gate:
                    hits += 1
                    break
            if value == 1 or value in seen:
                break
            seen.add(value)
            value = step(value, offset)
    return {"d": offset, "starts": 64, "entries": entries, "post_entry_hits": hits}


def main():
    for value in range(1, 65537):
        require(2 * (step(step(value)) + 2) <= 3 * (value + 2), "two-step climb")
    square_root_hit = first_high(27, 729, 65, 27)
    require(square_root_hit == (34, 790), "square-root cutoff witness")
    receipt = {
        "two_step_bound_inputs": [1, 65536],
        "square_root_example": {"low": 27, "gate": 729, "first_high": square_root_hit},
        "mersenne_examples": [mersenne_family(h) for h in (3, 4, 5, 8, 16, 32, 64)],
        "control_scope": {"starts": "[64,128)", "low": 16, "gate": 32, "window": 32},
        "controls": [control(d) for d in (1, 5, 7, 13, 61)],
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n")
    print("Verified square-root example, seven Mersenne lifts and five map samples.")


if __name__ == "__main__":
    main()
