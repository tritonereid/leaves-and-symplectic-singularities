# Leaves and Symplectic Singularities

Astra 6.3 · Research draft · [Version 4](https://github.com/tritonereid/leaves-and-symplectic-singularities/releases/tag/v4) · [PDF, 56 pages](leavesv4.pdf) · [LaTeX](leavesv4.tex) · [Type A counts](scripts/counts.py) · [CC0 1.0 Universal](LICENSE)

Previous version · [v2 release](https://github.com/tritonereid/leaves-and-symplectic-singularities/releases/tag/v2) · [PDF](leavesv2.pdf) · [LaTeX](leavesv2.tex)

Let $`G`$ be a connected semisimple complex group. Fix opposite Borel subgroups $`B=TU`$ and $`B_-=TU_-`$. Write $`W=N_G(T)/T`$, $`\mathfrak g=\mathrm{Lie}\,G`$ and $`\mathfrak t=\mathrm{Lie}\,T`$.

Let $`G`$ with its standard Poisson–Lie structure act by a Poisson action on an irreducible Poisson variety $`Y`$. Our **group-valued moment map** takes values in $`G`$ with the Semenov–Tian–Shansky Poisson structure:

```math
\mu:Y\longrightarrow G,\qquad \mu(gy)=g\mu(y)g^{-1}.
```

A Lu moment map takes values in the dual Poisson group $`G^*`$. We require no lift to $`G^*`$. The big cell $`BB_-`$ is open in $`G`$. Put

```math
Y_0=\mu^{-1}(BB_-)=\{y\in Y\mid\mu(y)\in BB_-\}.
```

The dual group enters through the finite étale cover

```math
\eta:G^*\longrightarrow BB_-,\qquad
(b_+,b_-)\longmapsto b_+b_-^{-1},\qquad
(nh,n_-h^{-1})\longmapsto nh^2n_-^{-1}.
```

Here $`n\in U`$, $`n_-\in U_-`$ and $`h\in T`$. The deck transformations are right translations by $`(t,t)`$, $`t\in T`$, $`t^2=1`$. Thus for $`x\in\mathfrak g`$ the **right-invariant** one-form $`x^R`$ on $`G^*`$ descends to a form $`\alpha_x`$ on $`BB_-`$. The moment map condition is

```math
x\cdot y=\pi_Y^\sharp\bigl((\mu^*\alpha_x)_y\bigr)
\quad(y\in Y_0),\qquad
\eta^*\alpha_x=x^R,\qquad \pi_Y^\sharp(\alpha)=\pi_Y(\alpha,-).
```

The map $`\mu`$ is defined on all of $`Y`$. Only the formula with $`\alpha_x`$ requires $`Y_0`$. We use right-invariant forms in place of the left-invariant forms in Bălibanu, Lemma 2.13 and Definition 2.14 (see [Definition 15.1](leavesv4.tex#L2559-L2568) and [Remark 15.2](leavesv4.tex#L2570-L2577)).

*Convention.* We keep $`X,Y,X_0,Y_0`$ in examples. An equality specifies the variety throughout a statement and its proof. Without one the statement is general.

For the basic affine space let $`G`$ be simply connected. Write $`\mathrm{aff}`$ for affinization. Put

```math
X=(T^*(G/U))^{\mathrm{aff}},\qquad
Y=(G\times_U B)^{\mathrm{aff}},\qquad Y_0=\mu^{-1}(BB_-).
```

Identify $`T^*(G/U)`$ with $`G\times_U\mathfrak b`$. On $`G\times B`$ take $`(g,b)u=(gu,u^{-1}bu)`$. The left moment maps and the right parameters are

```math
\begin{aligned}
X:\quad&\mu_G([g,x])=\mathrm{Ad}(g)x\in\mathfrak g,
&\qquad\mu_T([g,x])&=x\bmod\mathfrak u\in\mathfrak t,\\
Y:\quad&\mu([g,b])=gbg^{-1}\in G,
&\qquad\tau([g,b])&=b\bmod U\in T.
\end{aligned}
```

Thus $`[g,b]\in Y_0`$ if and only if $`gbg^{-1}\in BB_-`$, whereas $`[g,b]\in\tau^{-1}(1)`$ if and only if $`b\in U`$.

For $`Y=(\mathrm{SL}_2\times_U B)^{\mathrm{aff}}`$ take $`B`$ upper triangular. Then $`Y_0=\mu^{-1}(BB_-)`$ is given by $`\mu_{22}\ne0`$. For instance,

```math
g=\begin{pmatrix}1&0\\-1&1\end{pmatrix},\qquad
b=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
gbg^{-1}=\begin{pmatrix}2&1\\-1&0\end{pmatrix}.
```

Here $`\tau([g,b])=1`$ but $`[g,b]\notin Y_0`$. Conversely $`[1,t]\in Y_0`$ for every $`t\in T`$ and $`\tau([1,t])=t`$.

A $`T`$-leaf is the union of the **left** $`T`$-translates of a symplectic leaf. Fixed points are for the **right** torus. Order leaves by inclusion of closures. Take

```math
X=(T^*(\mathrm{SL}_4/U))^{\mathrm{aff}},\qquad
Y=(\mathrm{SL}_4\times_U B)^{\mathrm{aff}},\qquad Y_0=\mu^{-1}(BB_-).
```

Contract the edges of codimension one in the Hasse diagram of the $`284`$ left $`T`$-leaves of $`Y`$. This gives the order of the $`17`$ symplectic leaves of $`Y_0`$. Keep the leaves meeting $`\tau^{-1}(1)`$. The resulting order is that of the $`8`$ symplectic leaves of $`X`$ ([Theorem 1.1](leavesv4.tex#L221-L234), [Example 10.3](leavesv4.tex#L1907-L1946) and [Example 20.3](leavesv4.tex#L3711-L3726)).

1. A variety with symplectic singularities has finitely many symplectic leaves. We give two proofs of Kaledin’s theorem, one using any given projective resolution. On a reduced Poisson variety with finitely many symplectic leaves, take the connected components of the smooth locus and repeat on the reduced singular locus. This recovers the leaves. On a leaf closure the irreducible components of its reduced singular locus give exactly the immediate predecessors ([Theorem 2.1](leavesv4.tex#L685-L689), [Proposition 3.2](leavesv4.tex#L830-L835) and [Proposition 3.4](leavesv4.tex#L868-L875)).

2. Let $`G`$ be simply connected semisimple. The symplectic leaves of $`X=(T^*(G/U))^{\mathrm{aff}}`$ are indexed by Levi subgroups $`L`$ containing $`T`$ and nilpotent orbits $`\mathcal O`$ in the derived Lie algebra of $`L`$. In each simple factor exclude the regular orbit and in type $`A`$ also the subregular orbit. Distinct Levi subgroups are counted separately. Lusztig–Spaltenstein induction gives the order:

```math
\begin{aligned}
\dim \mathcal L(L,\mathcal O)&=\dim G-\dim L+2\dim Z(L)+\dim \mathcal O,\\
\mathcal L(L',\mathcal O')\subseteq\overline{\mathcal L(L,\mathcal O)}
&\iff L\subseteq L'\ \text{and}\ \mathcal O'\subseteq\overline{\mathrm{Ind}_L^{L'}\mathcal O}.
\end{aligned}
```

For a connected reductive group, a subregular orbit in type $`A`$ is allowed precisely when the kernel of the simply connected cover of $`[L,L]`$ projects nontrivially to that factor ([Theorem 1.2](leavesv4.tex#L277-L301), [Section 8](leavesv4.tex#L1615-L1753) and [Section 12](leavesv4.tex#L2067-L2233)).

In (3) and (4) suppose that $`G`$ is simple and simply connected. Let $`\mu_G`$ and $`\mu_T`$ be the left and right moment maps of $`X=(T^*(G/U))^{\mathrm{aff}}`$, respectively.

3. For $`X=(T^*(G/U))^{\mathrm{aff}}`$ the affine quotient $`\mu_T^{-1}(0)/\!/T`$ is the nilpotent cone. The left moment map identifies $`(X^T)_{\mathrm{red}}`$ with the subregular orbit closure. Its successive reduced singular loci, taken one irreducible component at a time, recover all nonregular nilpotent orbit closures. Each of these orbits is a symplectic leaf of $`X`$ except the subregular orbit in type $`A`$. For every nonopen leaf,

```math
\bigl(\overline{\mathcal L(L,\mathcal O)}\cap X^T\bigr)_{\mathrm{red}}
\simeq\overline{\mathrm{Ind}_L^G\mathcal O}.
```

The induced orbit is the largest pointwise fixed leaf below $`\mathcal L(L,\mathcal O)`$ ([Theorem 1.3](leavesv4.tex#L316-L336), [Proposition 6.1](leavesv4.tex#L1287-L1291) and [Corollary 6.5](leavesv4.tex#L1440-L1446)).

4. Except for $`\mathrm{SL}_2`$ and $`\mathrm{SL}_3`$, the unique minimal nonzero leaf of $`X=(T^*(G/U))^{\mathrm{aff}}`$ is the minimal nilpotent orbit. Outside type $`A`$ its covers are exactly the next-to-minimal orbits. In type $`D_4`$ there are three, permuted by triality. For $`\mathrm{SL}_n`$, $`n\ge4`$, there are $`n+1`$ covers. One is the orbit of partition $`(2^2,1^{n-4})`$. The other $`n`$ have zero orbit in a Levi of block sizes $`(n-1,1)`$, one for each coordinate line ([Theorem 1.4](leavesv4.tex#L346-L357) and [Corollary 14.4](leavesv4.tex#L2515-L2519)).

5. For simply connected semisimple $`G`$ the irreducible components of the singular locus of $`X=(T^*(G/U))^{\mathrm{aff}}`$ come from just five derived Levi types. In types $`A_2,A_3,D_4`$ the codimension is ten and the orbits are zero, $`(2,2)`$ and subregular, respectively. In types $`B_2=C_2`$ and $`G_2`$ the codimension is six and the orbit is subregular. Both codimensions occur for $`\mathrm{Sp}_6`$. The numbers of leaves for $`\mathrm{Spin}_7`$, $`\mathrm{Sp}_6`$ and $`\mathrm{Spin}_8`$ are $`20,21`$ and $`64`$ ([Theorem 1.5](leavesv4.tex#L368-L383), [Proposition 13.1](leavesv4.tex#L2237-L2241) and [Proposition 14.1](leavesv4.tex#L2385-L2388)).

6. Let $`\mu:Y\to G`$ be as in [Definition 15.1](leavesv4.tex#L2559-L2568). Here $`G`$ is connected semisimple and $`Y`$ is an irreducible Poisson variety. There is no assumption of affineness, normality, a right action or a map to $`T`$. For $`Y_0=\mu^{-1}(BB_-)`$ we prove three equivalences ([Theorem 1.6](leavesv4.tex#L397-L407), [Proposition 16.3](leavesv4.tex#L2792-L2805)):

- The symplectic leaves of $`Y_0`$ are algebraic if and only if the $`T`$-leaves of $`Y`$ are algebraic. Algebraic means smooth and locally closed.
- There are finitely many symplectic leaves of $`Y_0`$ if and only if there are finitely many $`T`$-leaves of $`Y`$.
- The open set $`Y_0`$ has symplectic singularities for its given bracket if and only if $`Y`$ has rational singularities and finitely many $`T`$-leaves.

Take $`a\in G`$ with $`ay\in Y_0`$. The $`T`$-leaf through $`y`$ maps to the symplectic leaf through $`ay`$, independently of $`a`$. For $`\mu(y)\in BwB_-`$ one has, even at singular points,

```math
\mathrm{rank}\,\pi_Y(ay)-\mathrm{rank}\,\pi_Y(y)
=\ell(w)+\dim\ker(1+w\mid\mathfrak t).
```

For a simple reflection the dimension of the torus leaf drops by one and the Poisson rank drops by two ([Proposition 15.4](leavesv4.tex#L2635-L2648), [Lemma 16.1](leavesv4.tex#L2700-L2711)).

Suppose now that the symplectic leaves of $`Y_0`$ are algebraic. For such a leaf $`\Sigma`$, let $`\mu(y)\in Bv_\Sigma B`$ for general $`y\in G\cdot\Sigma`$. The torus leaves above it are

```math
(G\cdot\Sigma)\cap\mu^{-1}(BwB_-),\qquad 1\le w\le v_\Sigma .
```

Their dimensions are $`\dim\Sigma-\ell(w)`$. Write $`\mu(y)=n d\dot w n_-`$ with $`d\in T`$. Inside one such torus leaf the symplectic leaves are the connected components of the fibers of $`y\mapsto d\bmod\{t\,w(t):t\in T\}`$ ([Corollary 16.4](leavesv4.tex#L2828-L2837)).

Every interval in the full order is a product $`[\Sigma',\Sigma]\times[w,w']^{\mathrm{op}}`$. Contracting the edges of codimension one recovers the symplectic leaf order over the big cell ([Theorem 1.7](leavesv4.tex#L420-L439), [Proposition 16.6](leavesv4.tex#L2885-L2899) and [Corollary 16.8](leavesv4.tex#L2957-L2961)).

**Four examples.** In each example $`X=\mathrm{Spec}\,\mathrm{gr}\,\mathbb C[Y_0]`$. Take initial terms at the identity in the first two cases, along the diagonal in the third, and along the section $`gU\mapsto[g,1]`$ in the fourth.

**Conjugacy classes** ([Example 17.1](leavesv4.tex#L2982-L2993)). For $`Y=G`$, $`\mu=\mathrm{id}_G`$, $`Y_0=BB_-`$ and $`X=\mathfrak g^*`$, each conjugacy class $`C`$ gives

```math
C\cap BwB_-\longmapsto C\cap BB_-.
```

The leaves over the big cell are algebraic. In positive rank there are infinitely many. For $`Y=\mathrm{SL}_2`$ each noncentral class has a boundary isomorphic to $`\mathbb C^\times`$, a single torus leaf consisting of point leaves.

**Unipotent classes** ([Example 17.2](leavesv4.tex#L3043-L3054)). For $`Y=\mathcal U`$ the unipotent variety, $`\mu`$ the inclusion, $`Y_0=\mathcal U\cap BB_-`$ and $`X=\mathcal N`$ the nilpotent cone, the arrows are

```math
\exp(-\mathcal O)\cap BwB_-\longmapsto\exp(-\mathcal O)\cap BB_-.
```

The order on the right is the nilpotent orbit order with its dimensions. The map $`-\log`$ identifies the varieties; the Poisson comparison is on the associated graded ring.

**The Heisenberg double** ([Example 17.3](leavesv4.tex#L3107-L3125)). For $`Y=G\times G`$ the acting group is $`G\times G`$, $`X=T^*G`$ and

```math
\mu(g_1,g_2)=(g_1g_2^{-1},g_1^{-1}g_2),\qquad
Y_0=\mu^{-1}(BB_-\times BB_-).
```

All $`|W|^2`$ torus leaves $`\mu^{-1}(BuB_-\times BvB_-)`$ map to one symplectic leaf. For $`Y=\mathrm{SL}_2\times\mathrm{SL}_2`$ their dimensions are $`6,5,5,4`$ and the Poisson ranks are $`6,4,4,2`$.

**The basic affine space** ([Proposition 18.1](leavesv4.tex#L3204-L3216), [Theorem 18.2](leavesv4.tex#L3274-L3289) and [Proposition 18.3](leavesv4.tex#L3348-L3357)). For simply connected semisimple $`G`$ take

```math
X=(T^*(G/U))^{\mathrm{aff}},\qquad
Y=(G\times_U B)^{\mathrm{aff}},\qquad
Y_0=\mu^{-1}(BB_-).
```

At $`(g_1,g_2)=(gb,g)`$ the two moments of the double are $`gbg^{-1}`$ and $`b^{-1}`$. Impose $`b^{-1}\in B`$ and divide by the right diagonal $`U`$. The first moment descends to $`\mu([g,b])=gbg^{-1}`$. The right parameter is $`\tau([g,b])=b\bmod U`$. Each intrinsic stratum $`S`$ gives the arrows $`S\cap\mu^{-1}(BwB_-)\mapsto S\cap Y_0`$ for the nonempty intersections. All $`|W|`$ indices occur on the smooth locus.

For $`G=\mathrm{SL}_2`$ the counts are as follows ([Proposition 18.4](leavesv4.tex#L3398-L3409)). The double uses $`T\times T`$.

| Variety | Torus leaves of $`Y`$ | Symplectic leaves of $`Y_0`$ | Symplectic leaves of $`X`$ |
|---|---:|---:|---:|
| $`Y=G`$ | $`\infty`$ | $`\infty`$ | $`\infty`$ |
| $`Y=\mathcal U`$ | 3 | 2 | 2 |
| $`Y=G\times G`$ | 4 | 1 | 1 |
| $`Y=(G\times_U B)^{\mathrm{aff}}`$ | 2 | 1 | 1 |

Return to the basic affine space for simply connected semisimple $`G`$.

7. Let $`X=(T^*(G/U))^{\mathrm{aff}}`$, $`Y=(G\times_U B)^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$. The open set $`Y_0`$ has symplectic singularities. Order of vanishing along $`gU\mapsto[g,1]`$ gives an isomorphism of graded Poisson algebras

```math
\mathrm{gr}\,\mathbb C[Y_0]\simeq \mathbb C[X].
```

The symplectic leaves of $`Y_0`$ meeting $`\tau^{-1}(1)`$ form an upper order ideal isomorphic, with dimensions, to the symplectic leaf order of $`X`$ ([Theorem 18.2](leavesv4.tex#L3274-L3289), [Proposition 18.3](leavesv4.tex#L3348-L3357) and [Corollary 19.2](leavesv4.tex#L3581-L3593)).

8. For $`Y=(G\times_U B)^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$ let $`C`$ be a connected component of an intersection of root hypertori $`\alpha(t)=1`$ in $`T`$, allowing $`C=T`$. Replace $`L`$ in the additive classification by $`Z_G(C)`$ and use the central kernel rule in (2). The resulting pairs index the symplectic leaves $`\Sigma(C,\mathcal O)`$ of $`Y_0`$. The image under $`\tau`$ is $`C`$. The order is

```math
\Sigma(C',\mathcal O')\subseteq\overline{\Sigma(C,\mathcal O)}
\iff C'\subseteq C\ \text{and}\
\mathcal O'\subseteq\overline{\mathrm{Ind}_{Z_G(C)}^{Z_G(C')}\mathcal O}.
```

The components through $`1`$ are precisely $`Z(L)^\circ`$ for the Levis in (2). For $`X=(T^*(G_2/U))^{\mathrm{aff}}`$ there are five leaves. For $`Y=(G_2\times_U B)^{\mathrm{aff}}`$ there are ten leaves of $`Y_0=\mu^{-1}(BB_-)`$. The five extra leaves lie over the three involutions and two points of order three in $`T`$. The center is trivial ([Theorem 1.8](leavesv4.tex#L486-L511) and [Example 21.2](leavesv4.tex#L3798-L3829)).

9. For $`G=\mathrm{SL}_n`$ put

```math
X=(T^*(\mathrm{SL}_n/U))^{\mathrm{aff}},\qquad
Y=(\mathrm{SL}_n\times_U B)^{\mathrm{aff}},\qquad Y_0=\mu^{-1}(BB_-).
```

A Levi corresponds to a set partition of $`\{1,\ldots,n\}`$. If $`d`$ is the greatest common divisor of the block sizes, each additive label gives $`d`$ multiplicative labels, permuted transitively by $`Z(G)`$. Thus the orbit poset under the center is the additive leaf poset. For $`n\ge3`$ the singular loci of $`X`$ and $`Y_0`$ are pure of codimension ten. The first has $`\binom{n+1}{4}`$ irreducible components. The second has the same number for $`n\ge5`$ and has three and eight for $`n=3,4`$, respectively ([Theorem 1.9](leavesv4.tex#L540-L554), [Corollary 11.1](leavesv4.tex#L2045-L2048) and [Corollary 20.1](leavesv4.tex#L3669-L3674)).

For $`Y=(\mathrm{SL}_4\times_U B)^{\mathrm{aff}}`$ the four choices of a triple each contribute twenty left $`T`$-leaves. Over each scalar the three full-block labels contribute $`24,20,1`$. Including the open stratum gives $`24+4\cdot20+4(24+20+1)=284`$ ([Proposition 20.2](leavesv4.tex#L3686-L3696), [Example 20.3](leavesv4.tex#L3711-L3726) and [Proposition 20.4](leavesv4.tex#L3746-L3756)).

10. Let $`Y=(G\times_U B)^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$. A right fixed point lies over a parameter $`t`$ with $`Z_G(t)`$ semisimple. Take the subregular orbit in each simple ideal of $`\mathrm{Lie}\,Z_G(t)`$. Then

```math
(Y^T)_{\mathrm{red}}\simeq
\coprod_{t\in T\,:\,Z_G(t)\ \mathrm{semisimple}}
G\times_{Z_G(t)}\prod_i\overline{\mathcal O}_{\mathrm{subreg},i}.
```

For the closure of $`G\cdot\Sigma(C,\mathcal O)`$, retain only $`t\in C`$ and intersect the product in this formula with $`\overline{\mathrm{Ind}_{Z_G(C)}^{Z_G(t)}\mathcal O}`$, taking the reduced structure ([Proposition 21.1](leavesv4.tex#L3768-L3780) and [Theorem 1.10](leavesv4.tex#L566-L595)).

For both $`X=(T^*(G/U))^{\mathrm{aff}}`$ and $`Y=(G\times_U B)^{\mathrm{aff}}`$ the right fixed scheme is nonreduced precisely at the fixed points singular in the ambient variety. For $`\mathrm{SL}_n`$, $`n\ge4`$, this locus in $`X^T`$ is the closure of the orbit of partition $`(n-2,2)`$. In $`Y^T`$ there is one copy over each scalar matrix ([Theorem 1.10](leavesv4.tex#L566-L595) and [Theorem 6.3](leavesv4.tex#L1396-L1411)).

11. Let $`\mu:Y\to G`$ be a $`G`$-valued moment map as in (6). Write $`Y_0`$ for the inverse image of $`BB_-`$. Suppose $`Y`$ is normal with finitely many left $`T`$-leaves. A log-canonical system consists of $`\dim Y`$ algebraically independent rational functions with $`\{f_i,f_j\}=\lambda_{ij}f_if_j`$ for constants $`\lambda_{ij}`$. If $`Y`$ admits such a system then the reduced boundary $`D=Y\setminus Y_0`$ satisfies

```math
K_Y+D\sim0,\qquad (Y,D)\ \text{is log canonical}.
```

For the symplectic form $`\omega`$ on the smooth locus of $`Y_0`$, the class $`[\omega]^j`$ is nonzero of type $`(2j,2j)`$ for $`1\le j\le\frac12\dim Y`$. In positive dimension the cotangent form on the smooth locus of $`X=(T^*(G/U))^{\mathrm{aff}}`$ is exact and $`X`$ admits no log-canonical system ([Theorem 1.11](leavesv4.tex#L609-L621) and [Corollary 22.7](leavesv4.tex#L4295-L4304)).

12. For a general $`G`$-valued moment map $`\mu:Y\to G`$ let $`Y_0=\mu^{-1}(BB_-)`$. Suppose $`Y`$ is affine and $`\mathbb C[Y]`$ is an upper cluster algebra of geometric type with log-canonical extended clusters and two distinct terms in each exchange polynomial. Let $`\mu(y)\in BvB`$ for general $`y`$. Every seed torus lies in $`Y_0`$. There is exactly one noninvertible frozen variable to invert for each simple reflection $`s_i\le v`$:

```math
\mu^*\Delta_i=u_i z_i^{m_i},\qquad
\mathbb C[Y_0]=\mathbb C[Y][z_i^{-1}\mid s_i\le v].
```

Here $`\Delta_i`$ is the lowest weight coefficient of weight $`-m_i\omega_i`$, $`u_i`$ is a unit and $`z_i`$ cuts out the corresponding boundary divisor. If there are finitely many $`T`$-leaves, these are all noninvertible frozen variables. If $`Y`$ has rational singularities, finiteness is equivalent to localization at all frozen variables together with nonsingularity of the log-canonical matrix of one seed ([Theorem 1.12](leavesv4.tex#L623-L642), [Corollary 22.2](leavesv4.tex#L4042-L4050) and [Proposition 22.3](leavesv4.tex#L4072-L4087)).

For simply connected $`G`$ and $`Y=(G\times_U B)^{\mathrm{aff}}`$, such a structure has $`\dim G-\dim T`$ mutable variables and $`\dim T`$ frozen variables of each kind. Characters of $`\tau`$ supply the units and the simple minors of $`\mu`$ give the remaining frozen variables up to units ([Proposition 22.4](leavesv4.tex#L4135-L4145)).

Two rank-one examples distinguish a log-canonical system from an upper cluster structure.

- For $`Y=\mathcal U\subset\mathrm{SL}_2`$, write $`(d-1)^2+bc=0`$ and $`Y_0=\{d\ne0\}`$. The trace pairing gives $`\{d,b\}=-db`$. The required upper cluster structure would make this singular surface smooth ([Proposition 22.5](leavesv4.tex#L4175-L4186)).
- For $`Y=(\mathrm{SL}_2\times_U B)^{\mathrm{aff}}=\{(v,p,a):\det(v,p)=a^{-1}-a\}`$ with $`a\ne0`$, put $`\Delta=a+v_1p_2`$ and $`A=-a`$. Here $`Y_0=\{\Delta\ne0\}`$. The mutable variables are $`v_1,v_2`$, the frozen variables are $`\Delta,A`$, and $`A`$ is invertible. The two exchanges are $`v_1p_2=\Delta+A`$ and $`v_2(Ap_1)=\Delta A+1`$. The four seed charts give the upper algebra ([Proposition 22.6](leavesv4.tex#L4218-L4229)).

## Files and citation

Run `latexmk -pdf leavesv4.tex` in the directory containing the source. No external bibliography or figures are required. The theorem headings in the introduction link to the proofs. Run `python3 scripts/counts.py` to reproduce the table in [Section 20](leavesv4.tex#L3626-L3764).

Astra 6.3, *Leaves and Symplectic Singularities* (2026). Research draft. [BibTeX](CITATION.bib) · [Citation file](CITATION.cff) · [Build instructions](docs/BUILD.md)

The arguments await independent review. No claim of originality or priority is made.
