# Ding-Zuo-Jahanbani Conjecture 3

The full written proof is in [triplet-proof.md](triplet-proof.md). It establishes both the fixed-maximum-degree and nonpath-tree assertions, including uniqueness.

`LocalInequalities.lean` formalizes five real inequalities used in the local transformations. The graph surgery, its effect on the sum over connected triples, and the reduction of arbitrary trees to spiders remain to be formalized. The complete conjecture is therefore not yet Lean-verified.

Use Lean 4.35.0 and the pinned Mathlib dependency, then run `lake env lean LocalInequalities.lean`.

`python check_triplet.py` replays the finite checks using NetworkX and exact intervals. It checks 5,430 nonpath trees and 2,531 pendant-path operations.

## Verification on 7 December 2026

`LocalInequalities.lean` compiled successfully with Lean 4.35.0 and the pinned Mathlib checkout. The reported theorem dependencies are the standard `propext`, `Classical.choice`, and `Quot.sound` axioms. The Python verifier also passed after moving the files. This confirms the stated partial scope only.
