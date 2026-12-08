# A proposed proof of Sokal's Euler-exponent conjecture

8 December 2026. **Complete proposed computer-assisted argument; independent mathematical review and full Lean formalization remain outstanding.** No priority claim is made.

Let A be the formal series defined by

\[
\Theta(-A(q),q)=0,\quad A(0)=1,\qquad
\Theta(x,q)=\sum_{k\ge0}x^kq^{k(k-1)/2}.
\]

Define its Euler-product exponents by

\[
A(q)=\prod_{n\ge1}(1-q^n)^{-c_n},\qquad
(c_n)_{n\ge1}=1,1,2,4,10,23,61,157,426,\ldots.
\]

Write \(\Delta c_n=c_{n+1}-c_n\). [Sokal's Conjecture 1.4 (2011/2012)](https://arxiv.org/pdf/1106.1003) asserts

\[
c_n>0,\quad\Delta c_n\ge0,\quad\Delta^2c_n>0,
\quad\Delta^3c_n\ge0,\quad\Delta^4c_n\ge0
\qquad(n\ge1).
\]

**Proposed theorem.** All five assertions hold. The only zero differences among orders one through four are

\[
\Delta c_1=0,\qquad\Delta^3c_1=0,\qquad\Delta^4c_2=0.
\]

The proof treats every index n >= 4000 analytically and checks the finite complement exactly. It shares analytic root-isolation machinery with the separate log-convexity investigation, but does not assume the conclusion of Conjecture 1.6.

## 1. Shared root isolation and the additional bounds

Put \(\Phi(X,q)=q-X\Theta(-X,q)\). For nonzero q this equals \(q\theta(q,-X/q^2)\), where
\(\theta(q,z)=\sum_{k\ge0}q^{k(k+1)/2}z^k\).
The boundary exclusion in the proof of Proposition 3 of [Kostov (2016)](https://arxiv.org/pdf/1605.05469) separates exactly two zeros of Phi inside \(|X|=|q|^{-1/2}\) for \(0<|q|\le1/3\). Near the origin those zeros are qA and C, where \(C(0)=1\) and \(C\Theta(-C,q)=q\).

Their symmetric functions

\[
S=qA+C,\qquad P=qAC,\qquad D=S^2-4P,\qquad Q=P/q=AC
\]

are holomorphic through collisions and at q=0. Contour integrals around the isolated pair justify holomorphy; the two roots are simple at q=0. On \(|q|=1/3\), their root modulus bound gives

\[
|S|\le4,\qquad |D|\le12,\qquad |Q|\le9. \tag{1}
\]

These imply coefficient bounds \(|s_j|\le4\,3^j\), \(|d_j|\le12\,3^j\), \(|Q_j|\le9\,3^j\).

Set \(R=8/25\). The exact/rational certificates described below establish:

- D has precisely one zero in \(|q|<R\), counted with multiplicity. It is real, simple, and satisfies
  \[
  0.3092493386000<\rho<0.3092493386002.
  \]
- Throughout \(|q|\le R\),
  \[
  |S'|<3,\qquad |D'|<8,\qquad |Q'|<5,\qquad |Q-1|<3/4.
  \]
- On \(|q|=R\), \(|D(q)|>1/16\).

Consequently

\[
G(q)=\sqrt{D(q)/(1-q/\rho)},\qquad G(0)=1
\]

is holomorphic and nonzero in \(|q|\le R\). The square root exists because its argument is holomorphic and nonvanishing on the disk after removing the single simple zero. On the boundary,

\[
|G|^2\le12/(R/\rho-1)<400,
\]

and, using \(\rho>3/10\),

\[
|G|^2=\frac{|D|}{|1-q/\rho|}
>\frac{1/16}{1+R/\rho}>1/64.
\]

Thus \(1/8<|G|<20\) on the boundary; the maximum-modulus principle for G and 1/G propagates those bounds inside.

## 2. The logarithmic derivative has a controlled inverse-square-root factor

The smaller root of \(X^2-SX+P=0\), near q=0, is

\[
qA=\frac{S-G\sqrt{1-q/\rho}}2.
\]

Differentiating and rationalizing gives the identity

\[
T(q):=\frac{qA'(q)}{A(q)}
=U(q)+\frac{V(q)}{\sqrt{1-q/\rho}}, \tag{2}
\]

where the derivatives in the following formulas are with respect to q:

\[
U=-\frac12+\frac{qQ'}{2Q},\qquad
V=\frac{2S'D-SD'}{8QG}. \tag{3}
\]

Both U and V are holomorphic on the whole disk \(|q|\le R\). The origin is included because Q(0)=G(0)=1. The bounds in Section 1 give

\[
|U|<\frac12+\frac{R\cdot5}{2(1/4)}<4,
\]

\[
|V|<\frac{2\cdot3\cdot12+4\cdot8}{8(1/4)(1/8)}=416<512. \tag{4}
\]

Write

\[
V(\rho z)=\sum_{j\ge0}v_jz^j,\qquad r=31/32.
\]

Cauchy's estimate and \(\rho/R<r\) imply \(|v_j|\le512r^j\). The new coefficient certificate additionally proves

\[
\sum_{j\ge0}|v_j|<1,\qquad
\sum_{j\ge0}j|v_j|<1,\qquad
499/1000<V(\rho)<501/1000. \tag{5}
\]

These are bounds on V, not the G bounds from the earlier investigation. They are checked afresh.

### How the finite analytic certificate works

The root coefficients of A and C, and hence S,D,Q through degree 769, are exact integers. The defining equations determine them uniquely by triangular recurrences; the main checker uses exact Newton iteration and the independent checker uses the triangular recurrences directly.

For a series F with coefficient bound \(|F_j|\le M3^j\), put \(t=3R=24/25\). After degree K=769 its value and derivative tails on the disk have bounds

\[
\frac{Mt^{K+1}}{1-t},\qquad
3Mt^K\left(\frac{K+1}{1-t}+\frac{t}{(1-t)^2}\right). \tag{6}
\]

Adding these tails to the absolute coefficient sums certifies the derivative bounds and \(|Q-1|<3/4\).

The independent checker samples each quadrant of \(|q|=R\) at 512 rational points parameterized by

\[
q=R\frac{1-u^2+2iu}{1+u^2},\qquad u=j/512.
\]

It evaluates the degree-20 truncation of D exactly, and bounds the discarded coefficients 21 through 769 explicitly, followed by the tail in (6). Since consecutive sample points have intervening arc length at most \(2R/512\) and \(|D'|<8\), each image arc lies in an explicitly bounded disk about its polynomial sample. Every such disk stays outside \(|w|\le1/16\). The sample polygon has winding number one, computed by exact signed crossings. The image curve is homotopic to this polygon through the disks, so the argument principle proves the single-zero assertion. Exact opposite signs at the two displayed real endpoints bracket rho. These checks also establish the uniform lower bound on |D| needed for (4).

Next, interval arithmetic computes the coefficients of G and V through degree 768, enclosing rho in the stated rational interval. The normalized G coefficients follow from
\(G(\rho z)^2=D(\rho z)/(1-z)\); formula (3) then supplies V. The unused tails for (5) are bounded respectively by

\[
\frac{512r^{769}}{1-r},\qquad
512r^{769}\left(\frac{769}{1-r}+\frac{r}{(1-r)^2}\right).
\]

The Arb checker and the separate outward-rounded dyadic checker implement these calculations independently. The latter uses 2048 fractional bits, standard-library integers and fractions, and Newton iteration for interval polynomial reciprocals. Neither checker treats rounded decimal estimates as exact premises.

## 3. Effective estimates for the logarithmic coefficients

Let \(t_n=[q^n]T(q)\) and

\[
p_n=\frac{\binom{2n}{n}}{4^n},\qquad
\frac1{2n+1}\le p_n\le1.
\]

The lower bound follows by comparing the largest binomial coefficient with the sum of all \(2n+1\) coefficients. Extracting coefficients in (2) gives

\[
\frac{\rho^nt_n}{p_n}
=\sum_{j=0}^n v_j\frac{p_{n-j}}{p_n}
 +\frac{\rho^n[q^n]U}{p_n}. \tag{7}
\]

For \(0\le j\le\lfloor n/2\rfloor\),

\[
1\le\frac{p_{n-j}}{p_n}
=\prod_{k=0}^{j-1}\frac{n-k}{n-k-1/2}<2,
\qquad
0\le\frac{p_{n-j}}{p_n}-1\le\frac{2j}{n}. \tag{8}
\]

Indeed, the logarithm of that product is at most
\((1/2)j/(n-j+1/2)\le j/n\le1/2\). Use \(e^{1/2}<2\) and \(e^x-1\le xe^x\).

For larger j, simply use \(p_{n-j}/p_n\le2n+1\). Equations (4), (5), (7), and (8) yield

\[
\left|\frac{\rho^nt_n}{p_n}-V(\rho)\right|
\le\frac2n+33000(n+1)r^{\lfloor n/2\rfloor}. \tag{9}
\]

Here the omitted v tail and the large-j convolution tail contribute at most
\(32768(n+1)r^{\lfloor n/2\rfloor}\), and the U term at most
\(8(n+1)r^{\lfloor n/2\rfloor}\).

We use the following explicit integer inequality, valid for every n >= 4000:

\[
137600n^2(n+1)^2 31^{\lfloor n/2\rfloor}
\le32^{\lfloor n/2\rfloor}. \tag{10}
\]

Its bases n=4000 and 4001 are checked exactly. Under n -> n+2 the normalized left side decreases, because

\[
31(n+2)^2(n+3)^2\le32n^2(n+1)^2.
\]

Putting n=4000+u, the difference of the right and left sides expands to

\[
u^4+15754u^3+93046885u^2+244183078140u+240238152558884>0.
\]

Lean checks (10) for all n >= 4000 by induction. It follows that the second term on the right of (9) is at most \(1/n^2\).

## 4. Pass from logarithmic coefficients to Euler exponents

Formal logarithmic differentiation of the Euler product gives

\[
t_n=\sum_{d\mid n}d c_d,\qquad
nc_n=\sum_{d\mid n}\mu(n/d)t_d. \tag{11}
\]

We bound the proper-divisor terms without presuming positivity of c. On \(|q|=1/4\), equations (2) and (4), together with \(\rho>3/10\), imply

\[
|T(q)|<4+512\sqrt6<1300.
\]

Thus \(|t_d|\le1300\,4^d\). Every proper divisor d of n is at most n/2, and there are at most n of them. Hence

\[
\left|\frac{n\rho^n c_n}{p_n}-\frac{\rho^nt_n}{p_n}\right|
\le1300n(2n+1)(2\rho)^n
\le1300n(2n+1)r^{\lfloor n/2\rfloor}
\le\frac1{n^2} \tag{12}
\]

for n >= 4000, using (10) in the last step.

Combining (5), (9), and (12) proves

\[
\frac{49}{100}L_n\le c_n\le\frac{51}{100}L_n,
\qquad
L_n=\frac{p_n}{n\rho^n}>0,
\qquad n\ge4000. \tag{13}
\]

For clarity, the total error relative to \(V(\rho)\) is at most \(2/n+2/n^2\). At n=4000 this is less than 0.001, and it decreases thereafter, which gives ample room for (13).

## 5. All differences of orders zero through four are positive in the tail

Let \(\lambda=1/\rho>3\). The model ratio is

\[
\frac{L_{n+1}}{L_n}
=\lambda\frac{n(n+1/2)}{(n+1)^2}.
\]

For n >= 4000, the factor after lambda lies between 999/1000 and 1. Consequently, for integers 0 <= i <= 4,

\[
\frac{49}{50}\lambda^i L_n<L_{n+i}\le\lambda^iL_n,
\]

since \((999/1000)^4>49/50\). By (13),

\[
\frac{12}{25}\lambda^iL_n\le c_{n+i}\le
\frac{13}{25}\lambda^iL_n. \tag{14}
\]

For 0 <= k <= 4 split the binomial expansion of \(\Delta^kc_n\) into its positive and negative terms and use (14). The respective sums of the corresponding powers of lambda are

\[
\frac{(\lambda+1)^k+(\lambda-1)^k}{2},\qquad
\frac{(\lambda+1)^k-(\lambda-1)^k}{2}.
\]

Therefore

\[
\begin{aligned}
\Delta^kc_n
&\ge L_n\left(\frac12(\lambda-1)^k-
                  \frac1{50}(\lambda+1)^k\right)\\
&\ge\frac9{800}L_n(\lambda+1)^k>0. \tag{15}
\end{aligned}
\]

The second inequality uses \(\lambda-1\ge(\lambda+1)/2\) and \(2^k\le16\). This proves all five required signs for every n >= 4000.

## 6. The finite complement

The main checker computes A through degree 4004 by exact integer Newton iteration and checks its defining equation to that degree. It calculates T by formal differentiation and division, then obtains c by the divisor relation (11). It checks divisibility at every step and independently reconstructs all t coefficients from c.

It checks every difference of orders zero through four at 1 <= n <= 4000. The only zero differences are those stated in the theorem. Orders zero and two are strictly positive throughout. Together with (15), this covers every required index.

The standard-library checker independently recomputes the root coefficients by triangular recurrences. It obtains t by the coefficient recurrence for \(AT=qA'\), derives c by direct proper-divisor summation, and checks all five signs through the common index n=765. This corroborates the finite implementation; it is not a second verification of the entire n=4000 finite range.

## Reproduction and verification scope

Run from this folder:

```text
python verify.py
python independent_verify.py
```

The first command uses python-flint 0.9.0 installed locally under the sibling `sokal-log-convexity/.research-deps` folder. Its reports are `analytic_certificate.json` and `finite_certificate.json`. The second command has no third-party dependency. Both reject Python's `-O` mode because assertions perform the certificate checks.

The shared implementation supplies root-series utilities and the earlier root-isolation checks; the present inequality does not use the earlier log-convexity theorem as a premise. All new V bounds and Euler-exponent computations are explicit in this folder.

`Arithmetic.lean` checks the all-index geometric tail bound and the algebraic constants and polynomial sign margins. It does not formalize Kostov's theorem, the analytic representation, the contour argument, the interval programs, or the conjecture itself. The result remains a proposed computer-assisted proof pending independent mathematical review.
