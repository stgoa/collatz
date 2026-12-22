"""Record what Principia's public Collatz Lean project contained when this source was inspected.

Exploration, not a certificate. The project is live and has no commit identifier, so the pin is the
server's file listing: one SHA-256 per file. This script reads the listing and the files this node
quotes, and writes or compares `explore_snapshot.json`.

    python3 sources/principia-2026-collatz-lean-ledger/explore_snapshot.py            # fetch, report drift
    python3 sources/principia-2026-collatz-lean-ledger/explore_snapshot.py --write    # fetch, rewrite receipt
    python3 sources/principia-2026-collatz-lean-ledger/explore_snapshot.py --cache DIR --write

With `--cache DIR` the responses are read from DIR instead of the network: the listing as
`_files.json`, and a file `a/b.lean` as `a__b.lean`. The receipt holds no dates; the date of the
inspection is in the README.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import time
import urllib.parse
import urllib.request

API = "https://principia-math.com/api/collatz"
RECEIPT = Path(__file__).with_suffix(".json")
USER_AGENT = "explore_snapshot.py (python-urllib; reads the public Collatz file listing)"

# The files whose statements the README quotes, and the project's build and audit files.
PINNED = [
    "lean-toolchain",
    "lakefile.toml",
    "comparator.json",
    "Challenge.lean",
    "Solution.lean",
    "Collatz.lean",
    "LEDGER.md",
    "MazurDependencyAudit.lean",
    "Collatz/Basic.lean",
    "Collatz/Reduction.lean",
    "Collatz/OpenSteps.lean",
    "Collatz/Ledger.lean",
    "Collatz/Ledger/CycleFormula.lean",
    "Collatz/Ledger/CycleBridge.lean",
    "Collatz/Ledger/CycleRealization.lean",
    "Collatz/Ledger/BasinDensityBridge.lean",
    "Collatz/Ledger/MazurPredecessorDensity.lean",
    "Collatz/Ledger/MazurConsequences.lean",
    "Collatz/Ledger/EvenTriplingReduction.lean",
    "Collatz/Ledger/WeightedTriplingClosure.lean",
    "Collatz/Ledger/TriplingJointRank.lean",
    "Collatz/Ledger/ATGFixedCopy.lean",
    "Collatz/Ledger/ATGSeries.lean",
    "Collatz/Community/Ledger/ATGHankel.lean",
    "Collatz/Community/Ledger/ATGCriteriaConverse.lean",
    "Erdos1135/Basic.lean",
    "Erdos1135/ND/PositiveDensity/GeneralTargetPositiveDensity.lean",
]

TOKENS = ["sorry", "admit", "native_decide", "axiom", "unsafe", "implemented_by", "extern", "opaque"]


def read(path, cache):
    """Bytes of the listing (path None) or of one project file."""
    if cache is not None:
        name = "_files.json" if path is None else path.replace("/", "__")
        return (cache / name).read_bytes()
    if path is None:
        url = f"{API}/files"
    else:
        url = f"{API}/file?path={urllib.parse.quote(path, safe='')}&raw=1"
    # The server refuses Python's default client name, so the script names itself.
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=240) as response:
        data = response.read()
    time.sleep(0.4)
    return data


def lean_code(text):
    """The text with `--` comments and nested `/- -/` comments removed."""
    out, i, depth, n = [], 0, 0, len(text)
    while i < n:
        two = text[i:i + 2]
        if two == "/-":
            depth += 1
            i += 2
        elif two == "-/" and depth:
            depth -= 1
            i += 2
        elif depth:
            i += 1
        elif two == "--":
            j = text.find("\n", i)
            i = n if j < 0 else j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def folder(path):
    parts = path.split("/")
    if len(parts) == 1:
        return "(root)"
    return "/".join(parts[:2]) if parts[0] == "Collatz" and len(parts) > 2 else parts[0]


def summarise_listing(files):
    digest = hashlib.sha256()
    for entry in sorted(files, key=lambda e: e["path"]):
        digest.update(f"{entry['sha']}  {entry['path']}\n".encode())
    folders = {}
    for entry in files:
        folders[folder(entry["path"])] = folders.get(folder(entry["path"]), 0) + 1
    with_sorry = {e["path"]: e["sorries"] for e in files if e.get("sorries")}
    ledger = [e for e in files if e["path"].startswith("Collatz/Ledger/")]
    community = [e for e in files if e["path"].startswith("Collatz/Community/")]
    return {
        "files": len(files),
        "tree_digest": digest.hexdigest(),
        "files_by_folder": folders,
        "listed_sorries": sum(with_sorry.values()),
        "listed_sorries_by_file": with_sorry,
        "ledger_folder_files": len(ledger),
        "ledger_folder_listed_sorries": sum(e.get("sorries", 0) for e in ledger),
        "files_not_lean": sorted(e["path"] for e in files if not e["path"].endswith(".lean")),
        "atg_files": sum(1 for e in files if "ATG" in e["path"]),
        "community_folder_files_with_author": sum(1 for e in community if e.get("author")),
        "other_files_with_author": sum(1 for e in files if e.get("author")) - sum(1 for e in community if e.get("author")),
    }


def route_table(ledger):
    """Count the rows of the table under the heading "Open route steps" of LEDGER.md."""
    lines = ledger.split("\n")
    start = next((i for i, line in enumerate(lines) if line.startswith("## Open route steps")), None)
    if start is None:
        return None
    rows = []
    for line in lines[start + 1:]:
        if line.startswith("#"):
            break
        if line.startswith("|"):
            rows.append(line)
    rows = rows[2:]  # the header line and the separator line
    return {"rows": len(rows), "rows_naming_a_lean_declaration": sum(1 for row in rows if row.startswith("| `"))}


def snapshot(cache):
    files = json.loads(read(None, cache).decode("utf-8"))["files"]
    listed = {entry["path"]: entry["sha"] for entry in files}
    pinned = {}
    for path in PINNED:
        data = read(path, cache)
        sha = hashlib.sha256(data).hexdigest()
        record = {"bytes": len(data), "sha256": sha, "equals_listed_sha": listed.get(path) == sha}
        if path.endswith(".lean"):
            code = lean_code(data.decode("utf-8"))
            counts = {t: len(re.findall(rf"(?<![\w.]){t}(?!\w)", code)) for t in TOKENS}
            record["code_tokens"] = {t: c for t, c in counts.items() if c}
        if path == "Collatz/Ledger.lean":
            imports = re.findall(r"^import (\S+)", data.decode("utf-8"), re.M)
            record["imports"] = len(imports)
            record["imports_from_ledger_folder"] = sum(1 for m in imports if m.startswith("Collatz.Ledger."))
        if path == "LEDGER.md":
            record["open_route_steps"] = route_table(data.decode("utf-8"))
        pinned[path] = record
    return {"api": API, "listing": summarise_listing(files), "pinned": pinned}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cache", type=Path, help="read saved responses from this folder instead of the network")
    parser.add_argument("--write", action="store_true", help="rewrite the receipt instead of comparing with it")
    args = parser.parse_args()

    current = snapshot(args.cache)
    text = json.dumps(current, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    mismatched = [p for p, r in current["pinned"].items() if not r["equals_listed_sha"]]
    if mismatched:
        print("fetched bytes differ from the listed SHA-256:", ", ".join(mismatched))
        return 1
    if args.write:
        RECEIPT.write_text(text, encoding="utf-8")
        print(f"wrote {RECEIPT.name}: {current['listing']['files']} files listed, {len(PINNED)} pinned")
        return 0
    recorded = json.loads(RECEIPT.read_text(encoding="utf-8"))
    if recorded == current:
        print("no drift: the project matches the receipt")
        return 0
    moved = [p for p in PINNED if recorded["pinned"].get(p, {}).get("sha256") != current["pinned"][p]["sha256"]]
    print("drift since the receipt was written")
    print("  listing digest changed:", recorded["listing"]["tree_digest"] != current["listing"]["tree_digest"])
    print("  files listed:", recorded["listing"]["files"], "->", current["listing"]["files"])
    print("  pinned files changed:", ", ".join(moved) if moved else "none")
    return 1


if __name__ == "__main__":
    sys.exit(main())
