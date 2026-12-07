# Proof of Ding–Zuo–Jahanbani Conjecture 3

For a finite simple graph $G$, let $\mathcal T(G)$ be the collection of three-element vertex sets inducing a connected graph. Define

$$
\operatorname{TSO}(G)=
\sum_{\{u,v,w\}\in\mathcal T(G)}\sqrt{d_u^2+d_v^2+d_w^2}.
$$

In a tree every such set is a path of length two and has a unique middle vertex. Consequently we may sum over unordered pairs of neighbors at each middle vertex.

For $3\leq\Delta\leq n-3$, let $F_{n,\Delta}$ be the spider with $\Delta-1$ legs of length one and one leg of length $n-\Delta$. Write $F_n=F_{n,3}$.

**Theorem.** If $T$ is a tree of order $n\geq6$ and maximum degree $\Delta$, where $3\leq\Delta\leq n-3$, then

$$
\operatorname{TSO}(T)\geq\operatorname{TSO}(F_{n,\Delta}),
$$

with equality precisely when $T\cong F_{n,\Delta}$. Furthermore, every nonpath tree of order $n\geq6$ satisfies

$$
\operatorname{TSO}(T)\geq\operatorname{TSO}(F_n),
$$

with equality precisely when $T\cong F_n$.

These conclusions establish both assertions in Conjecture 3 and strengthen the prescribed-degree assertion with uniqueness. [Ding, Zuo and Jahanbani, source statement on p. 476](https://match.pmf.kg.ac.rs/electronic_versions/Match98/n1/match98n1_457-476.pdf)

## 1. Joining two pendant paths lowers TSO

Suppose a vertex $v$ of degree $d\geq3$ supports two pendant paths of lengths $a\geq b\geq1$. Their interiors have degree two and their endpoints are leaves. Let $u$ be the endpoint of the first path and $w$ the first vertex of the second. Delete $vw$ and add $uw$, obtaining a new tree of the same order.

Only $v$ and $u$ change degree, from $d$ to $d-1$ and from 1 to 2 respectively. We show that this operation strictly lowers TSO.

**Case $a=1$.** Then $b=1$, so $u$ and $w$ were both leaves adjacent to $v$. From the sum at middle vertex $v$, exactly $d-1$ contributions are removed, namely those using $w$. The one on $\{u,v,w\}$ has old weight $\sqrt{d^2+2}$. This same three-set now has middle vertex $u$ and weight $\sqrt{(d-1)^2+5}$, which is strictly smaller because

$$
(d-1)^2+5-(d^2+2)=4-2d<0.
$$

For any surviving triple with middle vertex $v$ that uses $u$, the change in the sum of squared degrees is also $4-2d<0$. Every other surviving triple affected by a changed degree has its weight decreased. The removed triples and the single new triple therefore give a strict decrease overall.

**Case $a\geq2$.** The predecessor $p$ of $u$ has degree two. Again $d-1$ triples disappear at middle vertex $v$, each with weight at least $\sqrt{d^2+2}$. There is one new triple at middle vertex $u$, whose weight is at most $\sqrt{12}$, because $d_p=d_u'=2$ and $d_w\leq2$.

The only surviving triple whose weight might increase has middle vertex $p$ and uses $u$. If $a=2$, this triple also contains $v$, and its squared weight changes by $4-2d<0$. If $a\geq3$, its weight increases from 3 to $\sqrt{12}$. If $b\geq2$, the triple with middle vertex $w$ replaces its neighbor $v$ of old degree $d$ by $u$ of new degree two, so its weight decreases. All other changed surviving triples have decreased weights.

The total possible increase is therefore at most $2\sqrt{12}-3$, whereas the removed weight is at least

$$
(d-1)\sqrt{d^2+2}\geq2\sqrt{11}>6>2\sqrt{12}-3.
$$

This proves strict decrease in every case. The discussion accounts for all triples because their middle vertices can change their neighbor sets only at $v,u,w$, and a changed degree can affect other triples only when it occurs at an endpoint.

## 2. Reduction to a spider with prescribed center degree

Fix a vertex $r$ of maximum degree $\Delta\geq3$, and root the tree there. If a vertex other than $r$ has degree at least three, choose one farthest from $r$. It has at least two children, and all its descendants have degree at most two. Hence at least two of its child branches are pendant paths.

Apply the operation in Section 1 to those paths. The degree of $r$ stays $\Delta$, every degree stays at most $\Delta$, and TSO strictly decreases. The integer

$$
\sum_{v\ne r}\max(d_v-2,0)
$$

decreases by one. Repetition terminates with a spider centered at $r$, of degree $\Delta$. It follows that any minimizer at prescribed maximum degree must itself be such a spider.

## 3. Minimizing among spiders

Fix $\Delta\geq3$ and write

$$
A=\sqrt{\Delta^2+2},\quad
B=\sqrt{\Delta^2+5},\quad
C=\sqrt{\Delta^2+8},\quad R=\sqrt{12}.
$$

Let $x,y,z$ count legs of lengths one, two, and at least three, respectively, and put $N=n-1$. Then $x+y+z=\Delta$. Directly summing by middle vertex gives

$$
\operatorname{TSO}
=\binom{x}{2}A+x(y+z)B+\binom{y+z}{2}C
+yB+z(C+3)+(N-x-2y-3z)R. \tag{1}
$$

The first three terms come from triples centered at the spider center. A length-two leg contributes $B$. A leg of length $\ell\geq3$ contributes $C+3+(\ell-3)R$ at its degree-two vertices.

Suppose there is a leg of length at least three and another leg of length $\ell\geq2$. Shorten the latter to length one and add its other $\ell-1$ edges to the former. This preserves both order and center degree.

Put $h=y+z$. The contribution at the center drops by

$$
x(B-A)+(h-1)(C-B)>0,
$$

because $h\geq2$. The contributions away from the center drop by $B-R>0$ if $\ell=2$, and by $C+3-2R>0$ if $\ell\geq3$. For the latter inequality, $C\geq\sqrt{17}>4$ and $2R=4\sqrt3<7$.

Thus, while a long leg exists, every additional nontrivial leg can be shortened strictly profitably until only one nontrivial leg remains.

If initially every leg has length one or two, the condition $n\geq\Delta+3$ forces at least two length-two legs. Replace two of them by legs of lengths one and three. The center contribution drops by the same positive expression above, and the contribution away from the center drops by

$$
2B-C-3>0.
$$

To verify this last inequality uniformly, the function

$$
f(t)=2\sqrt{t+5}-\sqrt{t+8}-3
$$

is strictly increasing for $t\geq9$, since

$$
f'(t)=\frac1{\sqrt{t+5}}-\frac1{2\sqrt{t+8}}>0.
$$

Moreover, $f(9)>0$, because

$$
(2\sqrt{14})^2-(\sqrt{17}+3)^2
=30-6\sqrt{17}>0.
$$

This creates a long leg, and the previous argument applies. The unique minimal spider therefore has $\Delta-1$ legs of length one and one leg of length $n-\Delta$, as claimed.

Formula (1) gives its value

$$
\operatorname{TSO}(F_{n,\Delta})
=\binom{\Delta-1}{2}\sqrt{\Delta^2+2}
+(\Delta-1)\sqrt{\Delta^2+5}
+\sqrt{\Delta^2+8}+3+2\sqrt3(n-\Delta-3).
$$

## 4. The second-smallest value among all trees

Take any nonpath tree of order $n\geq6$. Section 2 reduces it to a spider with center degree $\Delta\geq3$, strictly decreasing TSO unless it was already such a spider.

If $\Delta>3$, apply the operation of Section 1 to two of its legs. Their concatenation is a new pendant path, and the graph is still a spider, with center degree $\Delta-1$. Each step strictly decreases TSO. Continue until the center degree is three.

Section 3 now applies with $\Delta=3$, since $n\geq6$, and reduces this spider to $F_n$. Every nontrivial reduction is strict. Thus equality throughout occurs exactly when the original tree was $F_n$. Its value is

$$
\operatorname{TSO}(F_n)=
\sqrt{11}+2\sqrt{14}+\sqrt{17}+3+2\sqrt3(n-6).
$$

This completes the proof of both parts of Conjecture 3.

## Verification scope

This is a proof for arbitrary order. As a check on formulas and equality cases, a separate direct calculation of all connected triples agreed with the theorem on all 5,430 nonpath trees of orders 6 through 14. A further check verified strict decrease for 2,531 pendant-path operations in trees of orders 6 through 11. Both checks used certified integer intervals for the radical sums and can be replayed with the accompanying script. These finite calculations support the audit of the argument and are unnecessary for the proof itself. External review and a proof-assistant formalization remain outstanding.
