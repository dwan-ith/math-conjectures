# Sokal's leading-root log-convexity conjecture

**Current status: a complete proposed computer-assisted proof, pending independent mathematical review.** See [proof.md](proof.md). It proves the inequality for every n >= 3999 by explicit analytic bounds and checks 1 <= n <= 4000 exactly. Equality occurs only at n=2. This is not a claim of an independently accepted resolution or a full Lean formalization.

The decisive step is to treat the first two roots together. Their symmetric functions extend beyond the leading root's singularity. Factoring the resulting discriminant isolates a square-root term with a quantitatively controlled analytic factor. Bounds on two absolute coefficient sums then make the all-index tail argument effective.

## Proof and verification files

- [proof.md](proof.md): the proposed all-index argument, with the precise published root-separation input and every error bound.
- [analytic_certificate.py](analytic_certificate.py): exact integer root coefficients, rigorous Arb intervals, and the finite log-convexity check through n=4000.
- [independent_certificate.py](independent_certificate.py): a separate analytic checker using only the Python standard library, triangular recurrences, rational winding counts, and outward-rounded dyadic intervals. It checks the analytic certificate and tail bases, not the full n=4000 finite range.
- [analytic_certificate.json](analytic_certificate.json), [finite_certificate.json](finite_certificate.json): reproducible results from the main checker.
- [Arithmetic.lean](Arithmetic.lean): arithmetic obligations, including the uniform tail bound. It does not formalize the analytic argument or the original conjecture.

Run from this folder:

```text
python -m pip install --target .research-deps -r requirements.txt
python analytic_certificate.py
python independent_certificate.py
```

Both checkers must run without `-O`. The main checker takes roughly a minute in the current environment. The independent analytic checker requires no installed packages. Lean uses version 4.35.0 with the workspace's existing Mathlib installation.

## Exact target

Define

    Theta(x,q) = sum_{k>=0} x^k q^(k(k-1)/2).

There is a unique formal series A(q), with constant coefficient one, satisfying Theta(-A(q),q)=0. Write A(q)=sum a_n q^n. Its coefficients start

    1, 1, 2, 4, 9, 21, 52, 133, 351, 948, ... .

**Sokal's Conjecture 1.6:** a_(n-1) a_(n+1) >= a_n^2 for every n >= 1.

The source is Alan D. Sokal, *The leading root of the partial theta function*, first submitted in June 2011 and published in *Advances in Mathematics* 229 (2012), 2603–2621. See [the original statement](https://arxiv.org/pdf/1106.1003), page 4 of the preprint, and [publication details](https://arxiv.org/abs/1106.1003).

## Why choose this problem

This is a specific inequality for one sequence, with exact formal-series and combinatorial descriptions. That narrow scope is not an assurance that it is easy.

It has an established publication history and connections to enriched trees and braid monoids. It is not a newly proposed graph-index inequality. Sokal already checked thousands of coefficients: repeating a finite check is groundwork, not a research result.

The independent-review and priority issues cannot be eliminated by choosing a problem. Any proposed resolution must be checked against the exact statement, the literature, and a complete proof. Full formalization would need to connect the actual leading-root coefficients to the universal inequality; checking arithmetic alone would not suffice.

## Status and literature audit

- [Sokal, 2011/2012](https://arxiv.org/abs/1106.1003): original conjecture and positivity theorems. Inverse-series negativity does not imply the target inequality.
- [Prellberg, September 2026 revision](https://arxiv.org/html/1210.0095v2#S7): Section 7 explicitly discusses Sokal's Conjectures 1.4 and 1.6 as further questions. Earlier sections give enriched-tree models and a square-root singular expansion.
- [Flores and González-Meneses, 2022](https://doi.org/10.1016/j.jcta.2022.105623): related braid-monoid interpretation; not evidence of a resolution of this inequality.

Targeted searches on 7 December 2026 for the conjecture number, leading root, partial theta, and variants of log-convexity located no resolution. The September paper is stronger status evidence than search silence, but this audit is not a guarantee of priority. Repeat it before claiming a solution.

Two alternative targets were rejected during selection: Jamison's edge-contraction conjecture has a [2024 published solution](https://uu.diva-portal.org/smash/person.jsf?pid=authority-person%3A109982); the Ferrers bound has a [2026 proof paper reporting full Lean formalization](https://arxiv.org/abs/2603.17997). The Boros–Moll infinite log-concavity conjecture also has a [September 2026 proof claim](https://arxiv.org/abs/2609.20653).

## Initial work and proof route

`explore.py` calculates coefficients by a triangular recurrence derived directly from the defining equation. An independent polynomial-multiplication calculation checks that equation to the requested degree. Run:

```text
python explore.py --limit 256
```

The default checks the inequality at indices 1 through 255. The saved report is `baseline.json`. This is below the original numerical range and makes no new verification-record claim.

A tempting shortcut is already excluded: the shifted Hankel matrix formed from a_1 through a_5 is

    [[1,2,4], [2,4,9], [4,9,21]],

with determinant -1. Therefore the full coefficient sequence cannot be the moments of a positive measure on the nonnegative real line. Such a representation would make every shifted Hankel matrix positive semidefinite. This only blocks a stronger approach; it does not contradict log-convexity.

The initial investigation considered two approaches:

1. Derive a combinatorial injection from two objects of area n into an ordered pair of areas n-1 and n+1 using the enriched-tree model.
2. Obtain explicit, rigorously bounded singularity expansions sufficient to prove log-convexity above a concrete threshold, then certify all smaller indices exactly.

An asymptotic equivalent alone cannot justify monotonicity of consecutive ratios. The proposed proof now supplies controlled error terms and an effective threshold by isolating the discriminant's square root. The combinatorial injection approach was not completed. No full Lean proof of the conjecture is present; the precise formalized scope is stated above.
