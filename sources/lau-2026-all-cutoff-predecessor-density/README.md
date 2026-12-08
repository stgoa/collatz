---
id: lau-2026-all-cutoff-predecessor-density
kind: source
title: "Lau's all-cutoff lower bound for fast Collatz predecessors"
status: replayed
citation: >
  Kenny Lau, Explicit positive lower density for the Collatz Conjecture,
  Hexagon 2610.00249v2, 21 October 2026. AxiomMath/CollatzPositiveDensity,
  commit c2e1f71e5ac8f54292d633cda70d23853c4e2c42.
url: https://github.com/AxiomMath/CollatzPositiveDensity/tree/c2e1f71e5ac8f54292d633cda70d23853c4e2c42
created: 2026-12-08
evidence: [explore_replay.py, replay_receipt.json]
tags: [collatz, predecessors, density, lean]
---

# Lau's all-cutoff lower bound for fast Collatz predecessors

## Citation

Kenny Lau, *Explicit positive lower density for the Collatz Conjecture*, version 2, submitted October 21, 2026. Lau credits AxiomProver with the mathematical development and Lean formalization of a refinement of Lech Mazur's positive-density work. The public announcement appeared on December 8. [Version history and provenance](https://hexagonmath.org/2610.00249v2) · [Axiom announcement](https://x.com/axiommathai/status/2130339120773841199)

## What we use

Put $H=2^{2^{2^{163}}}$. For **every** natural cutoff $N$ and positive integer $t$ with $3\nmid t$, at least

$$
  \left\lfloor \frac{N}{H\,t^{25/11}}\right\rfloor
$$

distinct odd positive integers $b<N$ have both of these properties:

- In at most $\lfloor 10.46\log(b/t)\rfloor_+$ ordinary steps from $b$, the orbit visits $t$.
- In at most $\lfloor 3.4881\log(b/t)\rfloor_+$ odd-to-odd steps from $b$, the orbit visits $t/2^{v_2(t)}$.

Here the ordinary odd step is $3n+1$, the accelerated step strips all factors of two from $3n+1$, and $\lfloor u\rfloor_+=\max(0,\lfloor u\rfloor)$. The logarithm uses the real ratio $b/t$. The natural floor is taken **after** multiplication by the real density constant. The denominator normalizes by all $N$ integers below the cutoff. A counted source satisfies $b\ge t$, since a smaller source has ordinary budget zero and cannot reach $t$ within that budget. The theorem includes periodic targets and makes no assumption on their future. For $t=1$ there are also separate joint-clock and ordinary-clock declarations. [Exact four statements](https://github.com/AxiomMath/CollatzPositiveDensity/blob/c2e1f71e5ac8f54292d633cda70d23853c4e2c42/Challenge/Basic.lean#L22-L72)

## How it is checked

The pinned project uses Lean `v4.35.0-rc2` and Mathlib `065356127b1dc0016f66b7283ce0ce2c4055aa55`. `Challenge.Basic` contains the specifications with placeholder proofs. `Solution.Basic` imports the four solution declarations. The supplied comparator configuration checks their types and allows `propext`, `Quot.sound` and `Classical.choice` as axioms. The authors report running the comparator locally. The linked GitHub Actions run records a successful build of this commit. [Solution entry](https://github.com/AxiomMath/CollatzPositiveDensity/blob/c2e1f71e5ac8f54292d633cda70d23853c4e2c42/Solution/Basic.lean) · [Comparator configuration](https://github.com/AxiomMath/CollatzPositiveDensity/blob/c2e1f71e5ac8f54292d633cda70d23853c4e2c42/Comparator/comparator.json) · [Author's verification instructions](https://github.com/AxiomMath/CollatzPositiveDensity/blob/c2e1f71e5ac8f54292d633cda70d23853c4e2c42/README.md) · [Build record](https://github.com/AxiomMath/CollatzPositiveDensity/actions/runs/39955276270)

The notebook's earlier replay covers commit `3a38bfbb70379e051b51155def1423846fab3a90` of version 1. Its lower bound uses $t^{-4}$, tower exponent $87640$, and a target-dependent onset. [Version 1 source and replay](../lau-2026-positive-density.md)

On December 8, 2026 an independent Codex session rebuilt the current solution from a clean project checkout. The dependency revisions matched the manifest and their cached build artifacts were used. The solution imports 1,047 local modules. Four fresh challenge copies each accepted the corresponding public proof term. All eight transitive axiom lists were exactly `propext`, `Classical.choice`, and `Quot.sound`. A new process replayed the audit and its imports with the pinned Lean kernel and exited successfully. The two clocks also type-checked with explicit real division inside both logarithms. The certificate records the verifier and distinguishes this replay from using a separate kernel implementation. [Machine-generated verification record](replay_receipt.json)

To reproduce the three proof-checking stages, make a clean external checkout at the commit above, select its pinned Lean toolchain, and install the package revisions listed in its Lake manifest. Matching compiled dependency artifacts may be supplied. The replay driver checks the tracked source trees, requires a fresh project proof build, and reconstructs the comparison module from the human-written challenge. Run `python3 explore_replay.py PATH_TO_THE_EXTERNAL_CHECKOUT` with the driver from this node. Its arguments to Lake are `--no-cache build Solution`, then `env lean -o .lake/build/lib/lean/AuditRoots.olean AuditRoots.lean`, then `env leanchecker --fresh --verbose AuditRoots`. The last command uses the kernel shipped with the pinned Lean distribution. [Replay driver](explore_replay.py)
