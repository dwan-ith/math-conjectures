# Wang-Jahanbani Conjecture 1

Work completed on 6 December 2026 on Wang–Jahanbani Conjecture 1, concerning the maximum ratio of signless Laplacian spectral radius to degree-ratio Sombor index among trees. The source PDF is already publicly accessible and assigned to a 2027 journal issue. An explicit 15-vertex counterexample is certified here with rational arithmetic.

The proof and computations were developed in this session. A targeted literature search found the source statement and no earlier resolution of this exact conjecture. Priority has not been independently established.

## A counterexample to Wang–Jahanbani

For a tree $T$, write $q(T)$ for the largest eigenvalue of $Q(T)=D(T)+A(T)$ and put

$$
\operatorname{DRSO}(T)=\sum_{uv\in E(T)}
\sqrt{(d_u/d_v)^2+(d_v/d_u)^2}.
$$

Their Conjecture 1 says that, at each order, the maximum of $q/\operatorname{DRSO}$ occurs among the path and balanced spiders. We use the strongest natural interpretation of its displayed maximum, allowing every center degree $2\leq k\leq n-1$. The path is the case $k=2$. [Source, pp. 395–396, Conjecture 1](https://match.pmf.kg.ac.rs/electronic_versions/Match98/n1/match98n1_379-396.pdf)

Let $T$ have vertex set $\{0,\ldots,14\}$ and edge set

$$
\{01,12,14,06,09,0\,11,0\,13,23,45,67,78,9\,10,11\,12,13\,14\}.
$$

For unambiguous machine-readable pairs, see [ratio_certificate.json](ratio_certificate.json). Vertex 0 has degree 5 and vertex 1 has degree 3. At vertex 0, in addition to the edge to vertex 1, attach paths of lengths 3, 2, 2, 2. At vertex 1 attach two further paths, both of length 2. This is a connected tree on 15 vertices.

The exact checker proves

$$
\frac{q(T)}{\operatorname{DRSO}(T)}>0.21828,
\qquad
\frac{q(\operatorname{Sp}_{15}(k))}
{\operatorname{DRSO}(\operatorname{Sp}_{15}(k))}
<0.21824
\quad (2\leq k\leq14).
$$

Thus $T$ strictly exceeds every proposed extremizer, disproving the conjecture. For orientation, numerical values are approximately $0.2182903838$ for $T$ and $0.2182307533$ for the best balanced spider. The strict rational inequalities above provide the certificate.

## Why the certificate proves the comparison

All stored vectors have integer entries. For the candidate, an integer vector $w$ gives

$$
q(T)\geq
\frac{w^{\mathsf T}Q(T)w}{w^{\mathsf T}w}
=\frac{\sum_{uv\in E(T)}(w_u+w_v)^2}{\sum_v w_v^2}.
$$

For each balanced spider, a strictly positive integer vector $z$ gives

$$
q\leq\max_v\frac{d_vz_v+\sum_{u\sim v}z_u}{z_v}.
$$

Indeed, conjugating $Q$ by the diagonal matrix with entries $z_v$ gives a nonnegative matrix whose maximum row sum bounds its spectral radius.

For a nonnegative rational $r$, the checker computes

$$
a=\left\lfloor\sqrt{\left\lfloor10^{24}r\right\rfloor}\right\rfloor,
\qquad
\frac a{10^{12}}\leq\sqrt r<\frac{a+1}{10^{12}}.
$$

It sums these rational intervals for DRSO. The candidate's Rayleigh lower bound is divided by its DRSO upper bound, and each spider's spectral upper bound is divided by its DRSO lower bound. Every final comparison is exact. The checker also checks simplicity, connectivity, and the number of edges.

Run the following with standard-library Python.

~~~powershell
python verify_ratio.py
~~~

Expected output is

~~~text
Candidate ratio > 0.21828 (exact rational verification)
All 13 balanced spiders, including the path, have ratio < 0.21824.
Wang-Jahanbani Conjecture 1 is false.
~~~

The discovery search checked all nonisomorphic trees of orders 7 through 14 without finding a violation and found this example at order 15. Minimality is not asserted by the exact certificate.


## Lean status

`Certificate.lean` contains exact natural-number inequalities for the radical enclosures, positive vectors, row bounds and strict ratio gaps. The extraction from the graph data and the general spectral comparison are still justified by the Python checker and written argument. This is a partial formalization, and does not yet prove the full graph conjecture false inside Lean.

Use Lean 4.35.0 with the pinned Mathlib dependency, then run `lake env lean Certificate.lean`.

## Verification on 7 December 2026

`Certificate.lean` compiled successfully with Lean 4.35.0 and the pinned Mathlib checkout. The reported theorem dependencies are the standard `propext`, `Classical.choice`, and `Quot.sound` axioms. The Python verifier also passed after moving the files. This confirms the stated partial scope only.
