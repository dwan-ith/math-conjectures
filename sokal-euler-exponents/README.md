# Sokal's Euler-product exponent conjecture (Conjecture 1.4)

**Status, 8 December 2026:** complete proposed computer-assisted proof, pending independent mathematical review. No accepted-resolution or priority claim is made. Lean formalizes arithmetic obligations, not the full conjecture.

This is a distinct conjecture from Sokal's coefficient log-convexity conjecture (1.6). It concerns the integers c_n in

    A(q) = product_{n>=1} (1-q^n)^(-c_n),

where A is the leading-root series of the partial theta function. The exponents begin

    1, 1, 2, 4, 10, 23, 61, 157, 426, 1163, ... .

The [original conjecture](https://arxiv.org/pdf/1106.1003), posed in 2011 and published in *Advances in Mathematics* in 2012, asserts positivity, weak monotonicity, strict convexity, and nonnegativity of the third and fourth forward differences for every index.

## Result and files

[The proposed proof](proof.md) establishes all five signs for n >= 4000 by explicit analytic inequalities. Exact computations check the finite complement. The only equalities in differences of orders one through four are Delta c_1=0, Delta^3 c_1=0, and Delta^4 c_2=0.

- [verify.py](verify.py): Arb interval certificates and exact finite verification through n=4000.
- [independent_verify.py](independent_verify.py): separate standard-library-only analytic certificate, plus an independent finite prefix through n=765.
- [Arithmetic.lean](Arithmetic.lean): the universal geometric tail bound and algebraic margins.
- [analytic_certificate.json](analytic_certificate.json) and [finite_certificate.json](finite_certificate.json): outputs of the main checker.

Run `python verify.py` and `python independent_verify.py` from this folder without `-O`. The main checker uses the local python-flint installation and root-series utilities in the sibling `sokal-log-convexity` folder. The independent checker uses only Python's standard library and shared exact interval helpers. It does not read the main checker's saved results.

The central new step is to express q A'/A as an analytic term plus an analytic factor divided by sqrt(1-q/rho). Explicit coefficient bounds survive Möbius inversion and place c_n close enough to a growing model sequence to force all four differences to be positive.

## Literature and scope audit

- [Sokal (2011/2012), Conjecture 1.4](https://arxiv.org/abs/1106.1003): original statement. This is not a new conjecture suggested by the present computation.
- [Prellberg, September 2026 revision](https://arxiv.org/html/1210.0095v2): proves positivity and weak monotonicity of these exponents through a Lyndon-word interpretation. Section 7 still discusses the conjectural finite-difference properties. Those already proved parts are not claimed as new here.
- [Kostov (2016), Proposition 3 and its proof](https://arxiv.org/pdf/1605.05469): the published root-separation input for the analytic certificate.

Targeted searches on 8 December 2026 for the exact conjecture number, Euler-product exponents, convexity, and finite differences located no full resolution. This records the search performed; it does not guarantee priority. The current argument requires expert review and a renewed literature audit before any publication claim.

The proof reuses analytic root-isolation machinery from the separate Conjecture 1.6 investigation. It does not assume that conjecture or its proposed conclusion. The new result is the complete Euler-exponent statement, not a renamed version of coefficient log-convexity.
