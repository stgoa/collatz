"""Count single-site deficits in every window; verify a small complete shell independently."""
import json
import os
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAPS = (1, 5, 7, 13, 61)
ROWS = [(k, d) for k in (8, 12, 16) for d in MAPS] + [(20, 1), (24, 1)]
FIELDS = ("rank", "d", "width", "best_deficit_sum", "site_1_deficit_sum",
          "site_8_deficit_sum", "squared_best_deficit_sum", "perfect_windows")


def direct(rank, d):
    shell, width = 1 << rank, 1 << (rank // 2)
    paths = []
    for seed in range(shell, 2 * shell + width - 1):
        sites = set()
        for _ in range(12 * rank + 1):
            if seed in sites:
                break
            sites.add(seed)
            seed = (3 * seed + d) // 2 if seed % 2 else seed // 2
        paths.append(sites)
    totals = [0] * 5
    for i in range(shell):
        counts = Counter(site for trace in paths[i:i + width] for site in trace)
        missing = width - max(counts.values())
        row = (missing, width - counts[1], width - counts[8], missing**2, int(missing == 0))
        totals = [a + b for a, b in zip(totals, row)]
    return [rank, d, width, *totals]


def main():
    receipt_rows = []
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "window_sites"
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                        str(HERE / "explore_window_sites.cpp"), "-o", str(binary)], check=True)
        for k, d in ROWS:
            output = subprocess.check_output([str(binary), str(k), str(d)], text=True)
            row = [int(v) for v in output.split()]
            if len(row) != len(FIELDS) or row[:3] != [k, d, 1 << (k // 2)]:
                raise ValueError("native census row has incorrect parameters")
            if k == 8 and row != direct(k, d):
                raise ValueError("independent full-shell count disagrees")
            receipt_rows.append(row)
            print(k, d, row[3], flush=True)
    lines = [json.dumps({"columns": FIELDS, "deadline": "12*k",
                         "deficit_denominator": "2**k*width"})[:-1] + ', "rows": [']
    lines += [" " + json.dumps(row) + ("," if i + 1 < len(receipt_rows) else "")
              for i, row in enumerate(receipt_rows)]
    (HERE / "explore_window_sites.json").write_text("\n".join([*lines, "]}"]) + "\n")


if __name__ == "__main__":
    main()
