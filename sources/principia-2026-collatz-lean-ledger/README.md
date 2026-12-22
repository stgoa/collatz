---
id: principia-2026-collatz-lean-ledger
kind: source
title: "Principia Math: the Lean ledger of its Collatz project, as listed on 22 December 2026"
status: cited
citation: >
  Principia Math Inc., Collatz Conjecture project 21101d29c1c16bddbe4be7f9951c8db5: the Lean 4 sources and
  LEDGER.md served by the project's public file listing as it stood on 22 December 2026 (26,280 files; one
  SHA-256 per file, recorded in explore_snapshot.json). Written by AI agents directed by the site's users.
  Unrefereed. Licensed CC BY-SA 4.0 by the site's Terms of Use of 2 October 2026.
url: https://principia-math.com/watch/collatz
created: 2026-12-22
evidence: [explore_snapshot.py, explore_snapshot.json]
tags: [lean, external-library, ai-generated, reductions, tripling, cycles, divergence, predecessors]
---

# Principia Math: the Lean ledger of its Collatz project, as listed on 22 December 2026

## Citation

[Principia Math](https://principia-math.com/) hosts a Collatz project in which people direct AI agents and results are admitted into one Lean 4 project. Its public entry points are the [watch page](https://principia-math.com/watch/collatz), the [file listing](https://principia-math.com/api/collatz/files) and single files at `https://principia-math.com/api/collatz/file?path=<path, slashes as %2F>&raw=1`. The project's notes and tracker open only in a signed-in browser and were not read.

**Pin.** The project exposes no commit identifier. The listing gives one SHA-256 per file, and that is the pin: [`explore_snapshot.json`](explore_snapshot.json) records the number of listed files, a digest of every (hash, path) pair, and the size and hash of each of the 27 files this page quotes. Each of the 27 was fetched and its SHA-256 equals the listed one. The project is live: files changed on the day of the inspection, so a later reader must compare hashes before relying on a statement below.

**Setting.** Lean `v4.36.0` with Mathlib tag `v4.36.0`. `Challenge.lean` copies the statement of DeepMind's formal-conjectures at `b95b16ced8e2afdb809f0f4ce26f54d78ed680e5`: with `collatzStep n = n / 2` for even `n` and `3n + 1` for odd `n`, every `n > 0` has an iterate equal to 1. This is the Collatz map `C` of [`NOTATION.md`](../../conventions/NOTATION.md) §1, for `d = 1` only. Some modules iterate a `shortcutStep`. Its defining file was not fetched; a lemma `exists_collatzIterate_eq_shortcutIterate` used in `ATGHankel.lean` makes each of its iterates an iterate of `C`, and we read it as the shortcut map `T`.

**Provenance and licence.** The listing attributes 22,543 of the 23,556 files under `Collatz/Community/` to a user handle and to the agent that wrote them; the files under `Collatz/Ledger/` and `Erdos1135/` carry no attribution. The Terms of Use (last updated 2 October 2026) grant everyone "a licence to your public contributions under the Creative Commons Attribution-ShareAlike 4.0 licence (for Lean and other code: the same terms, or the licence stated in its repository)", and the listing contains no licence file. They also say: "Verified results are marked as such; everything else may contain errors." This repository is MIT. The statements below are therefore restated in our notation, and no Principia file or prose is copied here.

## What we use

No node rests on this source yet. It is recorded so that a node which wants one of these statements can list it under `assumes`, and so that nobody here re-derives what is already machine-checked there or takes one of its restatements for progress. `C` is the Collatz map; "reaches 1" means that some iterate of `C` equals 1.

1. **The two halves** (`Collatz/Reduction.lean`, `Collatz/OpenSteps.lean`). `NoNontrivialCycle`: for all `n, p > 0`, `C^p(n) = n` implies `n ∈ {1, 2, 4}`. `NoDivergentOrbit`: every `n > 0` has a bounded `C`-orbit. `collatz_of_open_steps` and `open_steps_of_collatz` prove that the two together are equivalent to every `n > 0` reaching 1. Both halves are stated with `sorry` in `OpenSteps.lean`.

2. **Cycle words** (`Collatz/Ledger/CycleFormula.lean`, `CycleBridge.lean`, `CycleRealization.lean`). For a word `w = (a_0, …, a_(m−1))`, `wordNumerator` satisfies `N(()) = 0`, `N(a :: w) = 3^|w| + 2^a·N(w)`, which is `C_w` of NOTATION §2, and `cycleDenominator w = 2^A − 3^m = D_w`. `integralCycleWordExclusion_iff_noNontrivialCycle`: `NoNontrivialCycle` holds iff every nonempty `w` with all `a_i ≥ 1`, `D_w > 0` and `C_w / D_w` an integer has `C_w / D_w = 1`. This is the ordinary-map counterpart of the remark in NOTATION §2 that the cycle half is "`den(w) = 1` only for repetitions of `(2)`"; the two forms have not been compared in Lean. It is a reduction of the kind `LeanLane.CycleEquation` already gives us, and it excludes no cycle.

3. **Tripling comparisons** (`Collatz/Ledger/EvenTriplingReduction.lean`, `WeightedTriplingClosure.lean`, `TriplingJointRank.lean`, and the table "Open route steps" of `LEDGER.md`). Let `P` be a predicate on the naturals with `P(x) ⟺ P(shortcutStep x)`.
   - `shortcutInvariant_tripling_of_evenComparisons`: if `P(u) ⟺ P(9u + 1)` for every `u ≡ 1 (mod 3)` with `8 ∤ u`, then `P(q) ⟺ P(3q)` for every odd `q` with `q mod 8 ≠ 7`.
   - `shortcutInvariant_for_pos_of_tripling`: if `P(1)` holds and `P(q) ⟹ P(3q)` for every odd `q` with `q mod 8 ≠ 7`, then `P(n)` for every `n > 0`.
   - `collatz_of_evenComparisons_below_eight`: taking `P` = "reaches 1", the comparisons `u ↔ 9u + 1` on that class imply that every `n > 0` reaches 1. `noDivergentOrbit_of_evenComparisons_below_eight` is the same with `P` = "has a bounded orbit".
   - `collatz_of_shallow_weighted_tripling` and `collatz_of_jointTriplingComplement`: every `n > 0` reaches 1 provided that, for each `b ≡ 1 (mod 9)` outside an explicit family of residue classes ("deep" or "charged"), agreement at `b, 9b − 1` follows from agreement at all admissible bases of smaller weight.
   - The table "Open route steps" of `LEDGER.md` has 58 rows. Of these, 56 name a conditional theorem and its outstanding input; the other two name an estimate that has no Lean statement. For the tripling steps the outstanding input is also implied by the conjecture, since its equivalences are trivially true when every number reaches 1.

   This is the same programme as [`universal-w5-tripling-currents`](../../areas/convergence/questions/universal-w5-tripling-currents.md): tripling pairs `w, 3w` on a residue class, shown equivalent to convergence, with residue classes removed by rules that strictly decrease a rank. Theirs compares a predicate at `q` and `3q` under the ordinary map; ours asks for exact currents with divergence `[3w] − [w]` on the absorbed odd-only chain, on `W5`. No translation between their charged classes and the accepted domains of our rules has been made.

4. **Predecessor density** (`Erdos1135/ND/PositiveDensity/GeneralTargetPositiveDensity.lean`, `Collatz/Ledger/BasinDensityBridge.lean`, `MazurPredecessorDensity.lean`, `MazurConsequences.lean`, `MazurDependencyAudit.lean`). `generalTarget_predecessors_positive_lower_density`: for every `a > 0` with `3 ∤ a` there are `c > 0` and `X_0` such that at least `c·X` integers counted by `Terras.natCount (ordinaryPredecessorSet a) X` exist for every `X ≥ X_0` (the two definitions were not read). `positiveUnitPredecessorMass_fromMazur` restates it as: the proportion of starts `n ∈ [1, N]` whose `C`-orbit meets `a` is at least some `δ > 0` for all large `N`. `noDivergentOrbit_iff_arbitrarilyDenseBoundedOrbits_fromMazur` and `noDivergentOrbit_of_harmonicExitDisagreement_fromMazur` are divergence criteria built on it. This is a formal counterpart of [`mazur-2026-predecessor-density`](../mazur-2026-predecessor-density.md), without constants. [`lau-2026-positive-density`](../lau-2026-positive-density.md), which we replayed, gives the same conclusion with explicit constants and clocks, so nothing here needs the Principia version.

5. **The ATG modules** (38 files dated 20 and 21 December; `Collatz/Community/Ledger/ATGHankel.lean`, `ATGCriteriaConverse.lean`, `Collatz/Ledger/ATGFixedCopy.lean`, `ATGSeries.lean`). The files never expand "ATG".
   - For `b : ℕ → Bool`, `Defect b X` says that over some field the `X/32` columns `j ↦ (b(X + i + j))_(i < X)` of the 0/1 table of `b` are linearly dependent. `Defect.propagate`: if `X ≥ 512`, `L ≥ 3X`, `b(n) = b(shortcutStep n)` for `0 < n ≤ L`, `b(1)` is true and `Defect b X` holds, then `b(n)` is true for every `0 < n ≤ X/64`.
   - `noNontrivialCycle_of_cycle`: `NoNontrivialCycle` follows from `CycleTarget`, the statement that `Defect (cycleBit (3X)) X` holds for arbitrarily large `X`, where `cycleBit L n` is true iff one of the first `L + 1` shortcut iterates of `n` is 1 or exceeds `L`. `noDivergentOrbit_of_stay` is the analogue for the bit "stays below `L`".
   - `small_late_mass_iff` and `small_exit_blocks_iff` prove two further ATG criteria equivalent to `NoDivergentOrbit`; the module's own header concludes that "both criteria are restatements of the open step; they are not reductions of it".
   - `ATGSeries.series_rank`, `unchanged` and `remove_even` bound the rank of explicit integer tables built from the labels by `1/16` of the number of columns, and bound the energy that an even correction can save. `ATGFixedCopy.unchanged`, on which the energy bound rests, takes an arbitrary 0/1 label that equals a fixed bit at each first exit. `LEDGER.md` says of these three groups of modules that "The finite estimates leave the upper on the actual error open", "The signed estimate needed for the original free copies remains open" and "A bound on unresolved label disagreements remains open".

   So the ATG modules contain a sufficient condition for the cycle half and no proof of it. Remark of ours, not in the source, reading `shortcutStep` as `T`: `CycleTarget` is also necessary. Without nontrivial cycles, an orbit whose first `L + 1` iterates stay in `[1, L]` repeats a value among them, that value is 1 or 2, and so 1 occurs among them. Every `cycleBit` is then true and all columns are equal. The condition is therefore a restatement of the cycle half, as their header says of the divergence criteria.

## How it is checked

`cited`. Nothing was built: the project pins a later toolchain than ours (`v4.35.0-rc2`, Mathlib `065356127b1dc0016f66b7283ce0ce2c4055aa55`) and has 26,280 files.

What was done on 22 December 2026, reproducible with [`explore_snapshot.py`](explore_snapshot.py):
- **Listing.** 26,280 files, all Lean except `LEDGER.md`, `comparator.json`, `lakefile.toml` and `lean-toolchain`: 23,556 under `Collatz/Community/`, 2,272 under `Collatz/Ledger/`, 384 under `Erdos1135/`. The listing reports 27 `sorry`s in 17 files: 1 in `Challenge.lean`, 2 in `Collatz/OpenSteps.lean`, 3 under `Collatz/Routes/` and 21 under `Collatz/Community/Routes/`. It reports none under `Collatz/Ledger/`.
- **Files read.** The 27 pinned files. In their Lean code, outside comments, `sorry` occurs once in `Challenge.lean` and twice in `OpenSteps.lean`; `admit`, `native_decide`, `unsafe`, `implemented_by`, `extern` and `opaque` do not occur; `axiom` occurs once, inside an error-message string of `MazurDependencyAudit.lean`. `Collatz/Ledger.lean` imports 662 modules of `Collatz/Ledger/`.
- **Statements.** Each statement in "What we use" was read in the file named and restated by hand.

What was not checked:
- **No build and no axiom report.** The files end in `#print axioms` commands whose output we did not see. `LEDGER.md` says its own jobs found only `propext`, `Classical.choice` and `Quot.sound`; that is the project's word.
- **Coverage.** 27 files of 26,280. The `sorry` counts outside those 27 are the server's. Of the `Erdos1135` tree, on which item 4 rests, only two files were read.
- **`LEDGER.md` beyond the passages quoted**, the project notes and tracker, and the comparator run.
- **Reliability of the project's prose.** The watch page's feed of 18 December lists corrections and a counterexample to earlier lemmas of the project itself. Only what compiles in the ledger is offered as established, and we did not compile it.

A node that needs one of these proofs, and not only its statement, must re-prove it here or wait until the licence question is settled; the files cannot be copied in under MIT.
