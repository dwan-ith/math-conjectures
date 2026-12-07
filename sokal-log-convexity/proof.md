# A proposed proof of Sokal's leading-root log-convexity conjecture

7 December 2026. **Complete proposed computer-assisted argument, pending independent mathematical review.** The interval and integer certificates have executable checkers. The complex-analytic argument is not formalized in Lean. The accompanying Lean file proves specified arithmetic obligations only. No priority claim is made.

Let

\[
\Theta(x,q)=\sum_{j\ge0}x^jq^{j(j-1)/2},\qquad
\Theta(-A(q),q)=0,\qquad A(0)=1,
\]

and write \(A(q)=\sum_{n\ge0}a_nq^n\).

**Proposed theorem.** For every integer \(n\ge1\),

\[
a_{n-1}a_{n+1}\ge a_n^2,
\]

with equality precisely when \(n=2\).

The original target is [Sokal, Conjecture 1.6](https://arxiv.org/pdf/1106.1003). The proof below uses a published zero-separation result, elementary complex analysis, exact formal-series calculations, and explicit bounds. It does not infer the inequality from an asymptotic equivalent or from a finite search.

## 1. Isolate the first two roots by symmetric functions

We use the boundary exclusion established in the proof of Proposition 3 of [Kostov, *The closest to 0 spectral number of the partial theta function* (2016)](https://arxiv.org/pdf/1605.05469): for \(0<|q|\le1/3\), the function

\[
\theta(q,z)=\sum_{j\ge0}q^{j(j+1)/2}z^j
\]

has no zero on \(|z|=|q|^{-5/2}\). Exactly two zeros, counted with multiplicity, lie inside that circle. The count is two for small nonzero q and remains constant by the argument principle and boundary exclusion as q varies in the punctured disk.

Put

\[
\Phi(X,q)=q-X\Theta(-X,q)
         =q-X+X^2-qX^3+q^3X^4-\cdots.
\]

The identity \(\Theta(x,q)=1+x\Theta(qx,q)\) gives, for nonzero q,

\[
\Phi(X,q)=q\Theta(-X/q,q)=q\theta(q,-X/q^2).
\]

Consequently exactly two zeros of \(\Phi(\cdot,q)\) lie inside \(|X|=|q|^{-1/2}\). Near q=0 they are \(qA(q)\) and \(C(q)\), where

\[
C(0)=1,\qquad C(q)\Theta(-C(q),q)=q.
\]

Let S and P be their sum and product, and let \(D=S^2-4P\). These functions are holomorphic in \(|q|<1/3\), including at collisions: locally one can use contour integrals of \(\Phi_X/\Phi\) around the pair to obtain the symmetric functions. At q=0 the two roots 0 and 1 are simple, so there is no singularity there either. The boundary exclusion also permits local continuation at \(|q|=1/3\).

At that boundary each root has modulus less than \(\sqrt3\). Hence

\[
|S(q)|<4,\qquad |D(q)|<12\quad (|q|=1/3).
\]

Writing \(S=\sum s_jq^j\), \(D=\sum d_jq^j\), Cauchy's estimate yields

\[
|s_j|\le4\,3^j,\qquad |d_j|\le12\,3^j. \tag{1}
\]

The coefficients used in the certificate are calculated exactly from

\[
S=qA+C,\qquad D=(qA+C)^2-4qAC. \tag{2}
\]

Both formal root equations have derivative -1 with respect to their unknown series at constant coefficient 1. Thus their coefficients are uniquely determined, degree by degree, over the integers.

## 2. A finite certificate for the analytic factor

Set

\[
R=8/25,\qquad r=31/32.
\]

The checkers establish the following facts:

1. D has exactly one zero, counted with multiplicity, in \(|q|<R\).
2. That zero is real and lies in
   \[
   0.3092493386000<\rho<0.3092493386002<31/100.
   \]
3. If
   \[
   G(q)=\sqrt{D(q)/(1-q/\rho)},\qquad G(0)=1,
   \qquad G(\rho z)=\sum_{j\ge0}h_jz^j,
   \]
   then
   \[
   \sum_{j\ge0}|h_j|<2,\qquad
   \sum_{j\ge0}j|h_j|<2,\qquad
   G(\rho)>7/5. \tag{3}
   \]

Here is the mathematical content of those finite checks. Use the exact coefficients \(d_0,\ldots,d_{512}\) and write \(D_{512}\) for their polynomial. From (1), with \(t=3R=24/25\),

\[
|D-D_{512}|\le\frac{12t^{513}}{1-t},
\]

and the derivative of the discarded tail is bounded by

\[
36t^{512}\left(\frac{513}{1-t}+\frac{t}{(1-t)^2}\right).
\]

Adding the absolute coefficient bound for the polynomial derivative gives \(|D'|<8\) throughout \(|q|\le R\).

For a check using rational arithmetic alone, use the degree-20 polynomial \(D_{20}\) and bound its error by

\[
E=\sum_{j=21}^{512}|d_j|R^j+\frac{12t^{513}}{1-t}.
\]

Sample each quadrant of the circle at the 256 rational points

\[
q_j=R\frac{1-u_j^2+2iu_j}{1+u_j^2},\qquad u_j=j/256,
\]

rotated through the four quadrants. Consecutive points have intervening arc length at most \(2R/256\). At every sample the checker verifies exactly

\[
|D_{20}(q_j)|>E+8(2R/256).
\]

The image of each intervening arc under D, and the line segment joining its sampled polynomial values, lie in one disk avoiding zero. They are homotopic there. The polygon has winding number one, computed by exact signed ray crossings. The argument principle therefore gives the zero count for D. Opposite real signs of D at the two stated endpoints, using (1) for the tail, bracket its unique zero. Its multiplicity is one.

It follows that \(D/(1-q/\rho)\) is holomorphic and nonvanishing on \(|q|<R\), so G is holomorphic there. On \(|q|=R\),

\[
|G(q)|^2\le\frac{12}{R/\rho-1}<372<400.
\]

Thus, if \(G(q)=\sum g_jq^j\),

\[
|g_j|\le20R^{-j},\qquad |h_j|=|g_j\rho^j|\le20r^j. \tag{4}
\]

The first 513 h coefficients are enclosed by rational interval arithmetic, using

\[
h_0=1,\qquad
2h_n=\sum_{k=0}^nd_k\rho^k-\sum_{j=1}^{n-1}h_jh_{n-j}.
\]

For the remaining coefficients, (4) gives the respective absolute tail bounds

\[
\frac{20r^{513}}{1-r},\qquad
20r^{513}\left(\frac{513}{1-r}+\frac{r}{(1-r)^2}\right).
\]

These prove (3). One checker uses Arb enclosures. A separate checker recomputes the integer coefficients by triangular recurrences and uses outward-rounded dyadic intervals with 2048 fractional bits. It uses no floating-point arithmetic, FLINT, Arb, or saved coefficient certificate.

## 3. Normalize by the square-root coefficients

Near q=0 the smaller root of \(X^2-SX+P=0\) is qA. Therefore

\[
A(q)=\frac{S(q)-G(q)\sqrt{1-q/\rho}}{2q}. \tag{5}
\]

For integers \(k\ge1\), let

\[
w_k=-[z^k]\sqrt{1-z}
    =\frac{\binom{2k}{k}}{4^k(2k-1)}.
\]

We will use

\[
\frac1{4k^2}\le w_k\le\frac12,
\qquad
\frac{w_{m-1}w_{m+1}}{w_m^2}
=1+\frac{3/2}{(m-3/2)(m+1)}
\ge1+\frac1{m^2}. \tag{6}
\]

The lower bound follows because the central binomial coefficient is the largest of the \(2k+1\) binomial coefficients whose sum is \(4^k\). The other statements follow directly from the displayed formula for w.

Define

\[
b_k=\frac{2\rho^k a_{k-1}}{w_k}.
\]

Extracting coefficients in (5) gives

\[
b_k=\sum_{j=0}^{k-1}h_j\frac{w_{k-j}}{w_k}
    +\frac{\rho^k(s_k-g_k)}{w_k}. \tag{7}
\]

Fix an integer \(m\ge4000\), and set \(J=\lfloor(m-2)/2\rfloor\). For real \(x\in[m-1,m+1]\), define

\[
R_j(x)=\prod_{v=0}^{j-1}\frac{x-v}{x-v-3/2},\qquad
B(x)=\sum_{j=0}^Jh_jR_j(x).
\]

The empty product is one. At integer k in this interval, \(R_j(k)=w_{k-j}/w_k\). From (1), (4), (6), and (7),

\[
|b_k-B(k)|\le\varepsilon_m
:=1376(m+1)^2r^{\lfloor m/2\rfloor},
\quad k=m-1,m,m+1. \tag{8}
\]

Indeed, the discarded convolution tail is at most
\(40k^2r^{J+1}/(1-r)=1280k^2r^{J+1}\).
The final term in (7) is at most \(96k^2r^k\), because \(3\rho<\rho/R<r\). Use \(k\le m+1\), \(k\ge J+1\), and \(J+1=\lfloor m/2\rfloor\).

For every \(m\ge4000\),

\[
\varepsilon_m\le\frac1{100m^2}. \tag{9}
\]

To verify this uniformly, check exactly the integer inequalities

\[
137600m^2(m+1)^2 31^{\lfloor m/2\rfloor}
<32^{\lfloor m/2\rfloor}
\quad(m=4000,4001).
\]

The left-to-right ratio decreases under \(m\mapsto m+2\), since

\[
31(m+2)^2(m+3)^2\le32m^2(m+1)^2.
\]

Writing \(m=4000+u\), the difference of the right and left sides is

\[
u^4+15754u^3+93046885u^2+244183078140u+240238152558884,
\]

which is positive for \(u\ge0\). This establishes (9) on both parities.

## 4. Uniform derivative bounds

All denominators below are positive. For \(j\le J\) and \(x\in[m-1,m+1]\),

\[
1\le R_j(x)<4,\qquad
0\le R_j(x)-1\le13j/m, \tag{10}
\]

\[
|R_j'(x)|\le28j/m^2,\qquad
|R_j''(x)|\le202j/m^3. \tag{11}
\]

For completeness, put \(L_j=\log R_j\). Since \(\log(1+v)\le v\) for nonnegative v and the summand below is increasing in t,

\[
L_j(x)\le\frac32\sum_{v=0}^{j-1}\frac1{x-v-3/2}
\le\frac32\log\frac{x-3/2}{x-j-3/2}.
\]

The last ratio is less than \(5/2\); its three-halves power is less than 4. Also

\[
x-j-1/2\ge m/2-1/2\ge49m/100.
\]

Direct differentiation then gives

\[
|L_j'|\le7j/m^2,\qquad 0\le L_j''\le26j/m^3.
\]

The first follows by bounding each difference of reciprocals by
\((3/2)/(49m/100)^2\); the second by bounding each difference of inverse squares by \(3/(49m/100)^3\). Now use
\(R_j'=R_jL_j'\), \(R_j''=R_j((L_j')^2+L_j'')\), and \(j\le m/2\). Finally,

\[
R_j-1\le R_jL_j
\le4\frac{(3/2)j}{49m/100}<13j/m.
\]

Equations (3), (4), and (10) imply, throughout this interval,

\[
1\le B(x)\le3. \tag{12}
\]

For the lower bound, use

\[
B(x)\ge7/5-640r^{J+1}-26/m>1.
\]

The geometric term is below 1/10 by (9), and \(m\ge4000\). For the upper bound use \(B(x)\le2+26/m<3\). Equations (3) and (11) also give

\[
|B'(x)|\le56/m^2,\qquad B''(x)\ge-404/m^3. \tag{13}
\]

## 5. The Turán difference is positive in the entire tail

Write \(B_-=B(m-1)\), \(B_0=B(m)\), \(B_+=B(m+1)\). Integrating (13),

\[
|B_\pm-B_0|\le56/m^2,
\qquad B_-+B_+-2B_0\ge-404/m^3.
\]

The identity

\[
B_-B_+-B_0^2
=B_0(B_-+B_+-2B_0)+(B_--B_0)(B_+-B_0)
\]

and (12) yield

\[
B_-B_+-B_0^2\ge-1212/m^3-3136/m^4. \tag{14}
\]

By (8), replacing the three B values by b values changes this expression by at most \(12\varepsilon_m+2\varepsilon_m^2\le14\varepsilon_m\). Furthermore,

\[
b_{m-1}b_{m+1}\ge(1-\varepsilon_m)^2\ge9/10.
\]

Combining (6), (9), and (14),

\[
\begin{aligned}
\frac{w_{m-1}w_{m+1}}{w_m^2}b_{m-1}b_{m+1}-b_m^2
&\ge\frac{19}{25m^2}-\frac{1212}{m^3}-\frac{3136}{m^4}\\
&=\frac{19m^2-30300m-78400}{25m^4}>0.
\end{aligned}
\]

The last numerator, with \(m=4000+u\), is

\[
19u^2+121700u+182721600>0.
\]

Multiplying by \(w_m^2/(4\rho^{2m})>0\) proves

\[
a_{n-1}a_{n+1}>a_n^2\qquad(n=m-1\ge3999). \tag{15}
\]

## 6. The finite range and the scope of verification

The exact checker computes A through degree 4001 over the integers, checks its defining equation modulo \(q^{4002}\), and verifies the inequalities for \(1\le n\le4000\). The only equality is at \(n=2\). Because the equation uniquely determines each coefficient from previous coefficients, this verifies the actual leading-root coefficients, rather than a fitted sequence. These finite checks and (15) cover every index.

Reproduction:

```text
python -m pip install --target .research-deps python-flint==0.9.0
python analytic_certificate.py
python independent_certificate.py
```

The independent analytic checker has no third-party dependency. It recomputes the degree-512 root and discriminant coefficients, the winding certificate, the root bracket, both absolute-moment bounds, the positive value bound, and the two tail bases. The main checker additionally verifies the finite range through n=4000. It cross-checks its first 129 coefficients against the independent triangular recurrence. Python must run without `-O`, which would disable assertions; both checkers reject that mode.

`Arithmetic.lean` verifies the polynomial tail-step inequality, the final positive margin, the derivative constants, the two large-integer tail bases, and the resulting integer tail bound for every m >= 4000 by induction. It compiles without unproved placeholders and uses only the standard Lean axioms. It does **not** verify Kostov's theorem, analytic continuation, contour winding, Cauchy estimates, the derivative argument, or the original all-index statement. Those remain part of the written proof and its review obligations. Passing the programs is not independent expert review of that mathematical bridge.
