"""Replay the four Lau v2 statements in a fresh checkout of the external project."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess


COMMIT = "c2e1f71e5ac8f54292d633cda70d23853c4e2c42"
CHALLENGE_SHA256 = "426365111798051010bddded03d2868f2aaa3f7ab04379eb5f45726bc2c07924"
AUDIT_SHA256 = "94b82556c0a0c8b0cd9e6d93fa831a17ee2c9b3e3d722503c45069e654b5acd4"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def checked_output(directory, *command):
    return subprocess.check_output(command, cwd=directory, text=True).strip()


def confirm_checkout(directory, expected_revision):
    if checked_output(directory, "git", "rev-parse", "HEAD") != expected_revision:
        raise ValueError(f"Unexpected revision in {directory.name}")
    if checked_output(directory, "git", "status", "--porcelain", "--untracked-files=no"):
        raise ValueError(f"Tracked files differ from the pin in {directory.name}")


def audit_text(project):
    challenge = (project / "Challenge/Basic.lean").read_bytes()
    if hashlib.sha256(challenge).hexdigest() != CHALLENGE_SHA256:
        raise ValueError("Human challenge digest differs")
    names = json.loads((project / "Comparator/comparator.json").read_text())["theorem_names"]
    source = challenge.decode()
    if re.findall(r"^theorem (\w+)", source, re.M) != names or len(names) != 4:
        raise ValueError("Unexpected challenge declarations")
    source = source.replace("public import Mathlib.Analysis.SpecialFunctions.Pow.Real",
                            "public import Solution.Basic")
    source = source.replace("open Finset", "namespace CheckedChallenge\n\nopen Finset", 1)
    if source.count("  sorry") != 4:
        raise ValueError("Unexpected challenge format")
    for name, args in zip(names, ["N", "N", "ht N", "ht N"]):
        source = source.replace("  sorry", f"  _root_.{name} {args}", 1)
    source += "\nend CheckedChallenge\n\n"
    for prefix in ["_root_.", "CheckedChallenge."]:
        for name in names:
            source += f"#print axioms {prefix}{name}\n"
    if hashlib.sha256(source.encode()).hexdigest() != AUDIT_SHA256:
        raise ValueError("Generated audit module differs from the recorded check")
    return source, names


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="pinned external checkout with dependencies installed")
    project = parser.parse_args().project.resolve()
    confirm_checkout(project, COMMIT)
    manifest = json.loads((project / "lake-manifest.json").read_text())
    for package in manifest["packages"]:
        confirm_checkout(project / ".lake/packages" / package["name"], package["rev"])
    build = project / ".lake/build"
    if any(build.rglob("*.olean")):
        raise ValueError("Use a fresh checkout with an empty project proof build")
    source, names = audit_text(project)
    audit = project / "AuditRoots.lean"
    if audit.exists() and audit.read_text() != source:
        raise ValueError("A different AuditRoots.lean already exists in the external checkout")
    audit.write_text(source)
    subprocess.run(["lake", "--no-cache", "build", "Solution"], cwd=project, check=True)
    compiled = ".lake/build/lib/lean/AuditRoots.olean"
    axioms = checked_output(project, "lake", "env", "lean", "-o", compiled, "AuditRoots.lean")
    print(axioms, flush=True)
    reports = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]+)\]", axioms)
    expected = set(names) | {"CheckedChallenge." + name for name in names}
    if len(reports) != 8 or {name for name, _ in reports} != expected:
        raise ValueError("Missing or unexpected audited declarations")
    for name, values in reports:
        if {value.strip() for value in values.split(",")} != ALLOWED:
            raise ValueError(f"Unexpected axiom dependencies for {name}")
    subprocess.run(["lake", "env", "leanchecker", "--fresh", "--verbose", "AuditRoots"],
                   cwd=project, check=True)
    confirm_checkout(project, COMMIT)
    print("All four solution statements, four independent wrappers and kernel replay passed.")


if __name__ == "__main__":
    main()
