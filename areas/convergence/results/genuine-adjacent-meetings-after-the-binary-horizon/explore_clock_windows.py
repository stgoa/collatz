"""Replay the deterministic lower bounds on three complete positive shells."""
from collections import defaultdict
from functools import lru_cache
import json
import math
from pathlib import Path
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent


@lru_cache(None)
def successors(height, offset):
    outcomes = []
    for x in (0, 1):
        y = 3**height * x + offset
        odd_x, odd_y = x % 2, y % 2
        next_x = (3*x + 1)//2 if odd_x else x//2
        next_y = (3*y + 1)//2 if odd_y else y//2
        gap = height + odd_y - odd_x
        if gap < 0:
            next_x, next_y = next_y, next_x
            gap = -gap
        new_offset = next_y - 3**gap * next_x
        outcomes.append((gap, abs(new_offset) if gap == 0 else new_offset))
    return tuple(outcomes)


def census(rank, free_bits, extra, height_cut, offset_cut, state_limit, executable):
    live = {(0, 1): 1}
    absorbed = 0
    for clock in range(rank):
        if clock == rank - free_bits:
            entrance = live
        following = defaultdict(int)
        absorbed *= 2
        for state, count in live.items():
            for height, offset in successors(*state):
                if (height, offset) == (0, 0):
                    absorbed += count
                elif height <= height_cut and abs(offset) <= offset_cut:
                    following[height, offset] += count
        live = following
    survivor_upper = 2**rank - absorbed
    selected = dict(sorted(entrance.items(), key=lambda item: (-item[1], item[0]))[:state_limit])
    request = "".join(f"{h} {d}\n" for h, d in selected)
    output = subprocess.run([executable, str(free_bits), str(extra), str(rank)],
                            input=request, text=True, capture_output=True, check=True)
    floors = {}
    for row in output.stdout.splitlines():
        h, d, minimum = map(int, row.split())
        floors[h, d] = minimum
    if floors.keys() != selected.keys():
        raise ValueError("Missing terminal states")
    numerator = sum(count * floors[state] for state, count in selected.items())
    odd_limit = 0
    while 3**(odd_limit + 1) <= 2**(extra + 1):
        odd_limit += 1
    low_height_charge = sum(math.comb(rank, i) for i in range(odd_limit + 1))
    numerator = max(0, numerator - low_height_charge)
    if not 0 < numerator <= survivor_upper <= 2**rank:
        raise ValueError("Inconsistent certified counts")
    return {"rank": rank, "extra_clocks": extra, "free_bits": free_bits,
            "height_cut": height_cut, "offset_cut": offset_cut, "state_limit": state_limit,
            "number_of_terminal_states": len(selected), "low_height_charge": low_height_charge,
            "rescue_numerator_lower": numerator, "survivor_denominator_upper": survivor_upper,
            "shell_size": 2**rank}


def main():
    with tempfile.TemporaryDirectory() as folder:
        executable = Path(folder) / "clock_windows"
        subprocess.run(["c++", "-std=c++17", "-O3", str(HERE / "explore_clock_windows.cpp"),
                        "-o", str(executable)], check=True)
        rows = [census(rank, *parameters, executable) for rank in (64, 128, 256)
                for parameters in ((10, 1, 11, 1500, 240), (11, 5, 14, 8000, 260))]
        small = census(16, 10, 1, 8, 200, 200, executable)
        if small["rescue_numerator_lower"] > 317 or small["survivor_denominator_upper"] < 40295:
            raise ValueError("Comparison to literal certificate failed")
    receipt = {"map": "positive 3x+1 shortcut", "large_shells": rows, "small_shell_bound": small}
    (HERE / "explore_clock_windows.json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
