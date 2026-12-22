# Leaves and Symplectic Singularities

Astra 6.3 · Research draft · [Version 5](https://github.com/tritonereid/leaves-and-symplectic-singularities/releases/tag/v5) · [PDF, 61 pages](leavesv5.pdf) · [LaTeX](leavesv5.tex) · [Type A counts](scripts/counts.py) · [CC0 1.0 Universal](LICENSE)

Previous version · [v4 release](https://github.com/tritonereid/leaves-and-symplectic-singularities/releases/tag/v4) · [PDF](leavesv4.pdf) · [LaTeX](leavesv4.tex)

Let $`\mu:Y\to G`$ be a group-valued moment map. Which symplectic leaves remain over the big cell? What does the moment map become on a normal cone? We first treat these questions for a general Poisson variety. We then compare the two constructions in four examples.

[Section 1](leavesv5.tex#L151-L379) gives the main results. [Section 2](leavesv5.tex#L380-L916) states the definitions and general theorems. Sections 3–9 give their proofs. The four applications begin in [Section 10](leavesv5.tex#L1717-L1789), [Section 11](leavesv5.tex#L1791-L1904), [Section 12](leavesv5.tex#L1906-L1991) and [Section 13](leavesv5.tex#L1993-L2090).

## The four spaces

Let $`G`$ be a connected semisimple complex group. Fix opposite Borel subgroups $`B=TU`$ and $`B_-=TU_-`$. Write $`W=N_G(T)/T`$, $`\mathfrak g=\mathrm{Lie}\,G`$ and $`\mathfrak t=\mathrm{Lie}\,T`$.

Let $`G`$ with its standard Poisson–Lie structure act by a Poisson action on an irreducible Poisson variety $`Y`$. Our **group-valued moment map** takes values in $`G`$ with the Semenov–Tian–Shansky Poisson structure:

```math
\mu:Y\longrightarrow G,\qquad \mu(gy)=g\mu(y)g^{-1}.
```

A Lu moment map takes values in the dual Poisson group $`G^*`$. We require no lift to $`G^*`$. The big cell $`BB_-`$ is open in $`G`$. Put

```math
Y_0=\mu^{-1}(BB_-)=\{y\in Y\mid\mu(y)\in BB_-\}.
```

For the second construction choose a $`G`$-stable locally closed coisotropic subvariety $`Z\subseteq\mu^{-1}(1)`$. Let $`F^m\mathbb C[Y_0]`$ consist of the global functions vanishing to order at least $`m`$ along $`Z`$. With $`I`$ the ideal of $`Z`$ in an open neighborhood where it is closed, put

```math
X_0=C_ZY_0=\operatorname{Spec}_Z\bigoplus_{m\ge0}I^m/I^{m+1},
\qquad X=\operatorname{Spec}\operatorname{gr}_F\mathbb C[Y_0].
```

*Convention.* The letters $`X_0,X,Y_0,Y`$ have these general meanings ([Definition 2.1](leavesv5.tex#L415-L424) and [Definition 2.4](leavesv5.tex#L454-L468)). In an application an equality identifies each space used in a statement and its proof. Without such a specification the statement is general.

**The moment condition.** The dual group enters through the finite étale cover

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

The map $`\mu`$ is defined on all of $`Y`$. Only the formula with $`\alpha_x`$ requires $`Y_0`$. We use right-invariant forms in place of the left-invariant forms in Bălibanu, Lemma 2.13 and Definition 2.14 (see [Definition 2.1](leavesv5.tex#L415-L424) and [Remark 2.2](leavesv5.tex#L426-L433)).

## General results

**Initial terms** ([Theorem 2.5](leavesv5.tex#L471-L493)). The brackets on $`X_0`$ and $`X`$ have degree $`-1`$. Taking symbols gives a graded Poisson injection

```math
\mathbb C[X]\hookrightarrow \Gamma(X_0,\mathcal O_{X_0}).
```

The morphism $`X_0\to X`$ is the affinization precisely when every homogeneous function on $`X_0`$ lifts to a function on $`Y_0`$ of the prescribed order. This holds for a closed center in an affine variety. If $`Z`$ is smooth and Lagrangian in a smooth symplectic neighborhood, $`X_0=T^*Z`$.

Choose $`f_x\in\mathbb C[G]`$ with $`f_x(1)=0`$ and $`df_x(1)=(x,-)`$ for the invariant pairing. The additive moment on $`X`$ and its pullback to $`X_0`$ are given by

```math
\langle\mu_X,x\rangle=-\operatorname{in}_1(\mu^* f_x).
```

**Intrinsic strata.** A variety with symplectic singularities has finitely many symplectic leaves. We give two proofs of Kaledin’s theorem, one using any given projective resolution. On a reduced Poisson variety with finitely many symplectic leaves, take the connected components of the smooth locus and repeat on the reduced singular locus. This recovers the leaves. On a leaf closure the irreducible components of its reduced singular locus give exactly the immediate predecessors ([Theorem 2.6](leavesv5.tex#L514-L518), [Proposition 2.7](leavesv5.tex#L522-L527) and [Proposition 2.9](leavesv5.tex#L538-L545)).

**The map on leaves.** A $`T`$-leaf is the union of the $`T`$-translates of a symplectic leaf. The following results use only $`Y,\mu,Y_0`$. We need neither a choice of $`Z`$ nor a right action. There is a surjection ([Proposition 2.15](leavesv5.tex#L616-L629))

```math
\{T\text{-leaves of }Y\}\longrightarrow\{\text{symplectic leaves of }Y_0\},
\qquad T\cdot\mathcal L_y\longmapsto\mathcal L_{ay},\quad ay\in Y_0 .
```

Every conjugacy class meets $`B`$, so such an $`a\in G`$ exists. The answer is independent of the choice. We prove three equivalences ([Theorem 2.19](leavesv5.tex#L684-L695)):

- The symplectic leaves of $`Y_0`$ are algebraic if and only if the $`T`$-leaves of $`Y`$ are algebraic. Algebraic means smooth and locally closed.
- There are finitely many symplectic leaves of $`Y_0`$ if and only if there are finitely many $`T`$-leaves of $`Y`$.
- The open set $`Y_0`$ has symplectic singularities for its given bracket if and only if $`Y`$ has rational singularities and finitely many $`T`$-leaves.

**Rank and order.** If $`\mu(y)\in BwB_-`$ and $`ay\in Y_0`$, then even at singular points ([Theorem 2.17](leavesv5.tex#L657-L665))

```math
\mathrm{rank}\,\pi_Y(ay)-\mathrm{rank}\,\pi_Y(y)
=\ell(w)+\dim\ker(1+w\mid\mathfrak t).
```

For a simple reflection the dimension of the torus leaf drops by one and the Poisson rank drops by two ([Proposition 2.15](leavesv5.tex#L616-L629), [Lemma 2.16](leavesv5.tex#L642-L653)).

Suppose now that the symplectic leaves of $`Y_0`$ are algebraic. For such a leaf $`\Sigma`$, let $`\mu(y)\in Bv_\Sigma B`$ for general $`y\in G\cdot\Sigma`$. The torus leaves above it are

```math
(G\cdot\Sigma)\cap\mu^{-1}(BwB_-),\qquad 1\le w\le v_\Sigma .
```

Their dimensions are $`\dim\Sigma-\ell(w)`$. Write $`\mu(y)=n d\dot w n_-`$ with $`d\in T`$. Inside one such torus leaf the symplectic leaves are the connected components of the fibers of $`y\mapsto d\bmod\{t\,w(t):t\in T\}`$ ([Corollary 2.24](leavesv5.tex#L760-L769)).

Every interval in the full order is a product $`[\Sigma',\Sigma]\times[w,w']^{\mathrm{op}}`$. Contracting the edges of codimension one recovers the symplectic leaf order over the big cell ([Theorem 2.23](leavesv5.tex#L737-L756), [Proposition 2.22](leavesv5.tex#L719-L733) and [Corollary 2.26](leavesv5.tex#L786-L790)).

**The boundary.** Let $`\mu:Y\to G`$ be a $`G`$-valued moment map as in [Definition 2.1](leavesv5.tex#L415-L424). Write $`Y_0`$ for the inverse image of $`BB_-`$. Suppose $`Y`$ is normal with finitely many left $`T`$-leaves. A log-canonical system consists of $`\dim Y`$ algebraically independent rational functions with $`\{f_i,f_j\}=\lambda_{ij}f_if_j`$ for constants $`\lambda_{ij}`$. If $`Y`$ admits such a system then the reduced boundary $`D=Y\setminus Y_0`$ satisfies

```math
K_Y+D\sim0,\qquad (Y,D)\ \text{is log canonical}.
```

For the symplectic form $`\omega`$ on the smooth locus of $`Y_0`$, the class $`[\omega]^j`$ is nonzero of type $`(2j,2j)`$ for $`1\le j\le\frac12\dim Y`$ ([Theorem 2.28](leavesv5.tex#L814-L824)).

**Frozen variables.** For a general $`G`$-valued moment map $`\mu:Y\to G`$ let $`Y_0=\mu^{-1}(BB_-)`$. Suppose $`Y`$ is affine and $`\mathbb C[Y]`$ is an upper cluster algebra of geometric type with log-canonical extended clusters and two distinct terms in each exchange polynomial. Let $`\mu(y)\in BvB`$ for general $`y`$. Every seed torus lies in $`Y_0`$. There is exactly one noninvertible frozen variable to invert for each simple reflection $`s_i\le v`$:

```math
\mu^*\Delta_i=u_i z_i^{m_i},\qquad
\mathbb C[Y_0]=\mathbb C[Y][z_i^{-1}\mid s_i\le v].
```

Here $`\Delta_i`$ is the lowest weight coefficient of weight $`-m_i\omega_i`$, $`u_i`$ is a unit and $`z_i`$ cuts out the corresponding boundary divisor. If there are finitely many $`T`$-leaves, these are all noninvertible frozen variables. If $`Y`$ has rational singularities, finiteness is equivalent to localization at all frozen variables together with nonsingularity of the log-canonical matrix of one seed ([Theorem 2.29](leavesv5.tex#L828-L843), [Corollary 2.30](leavesv5.tex#L847-L855) and [Proposition 2.31](leavesv5.tex#L864-L879)).

**Induction.** Let $`L`$ be a Levi subgroup of a connected reductive group $`L'`$. For a nilpotent orbit $`\mathcal O\subset\operatorname{Lie} L`$ and a parabolic $`Q\subset L'`$ with Levi $`L`$ and nilradical $`\mathfrak n_Q`$, one has

```math
\overline{\operatorname{Ind}_L^{L'}\mathcal O}
=L'\cdot(\overline{\mathcal O}+\mathfrak n_Q),\qquad
\dim\operatorname{Ind}_L^{L'}\mathcal O=\dim L'-\dim L+\dim\mathcal O .
```

Induction is independent of $`Q`$ and transitive along chains of Levis ([Proposition 2.32](leavesv5.tex#L892-L900) and [Corollary 2.33](leavesv5.tex#L904-L907)).

## Four applications

The arrows below denote the map from torus leaves to symplectic leaves over the big cell. We omit empty intersections. In each application we specify $`Z`$ and prove $`X=X_0^{\mathrm{aff}}`$. The comparisons between leaves of $`Y_0`$ and $`X`$ require separate arguments.

### I. Conjugacy classes

For $`Y=G`$, $`\mu=\mathrm{id}_G`$, $`Y_0=BB_-`$, $`Z=\{1\}`$ and $`X_0=X=\mathfrak g^*`$, each conjugacy class $`C`$ gives ([Example 10.1](leavesv5.tex#L1724-L1736))

```math
C\cap BwB_-\longmapsto C\cap BB_-.
```

The leaves over the big cell are algebraic. In positive rank there are infinitely many such leaves. For $`Y=\mathrm{SL}_2`$ each noncentral class has a boundary isomorphic to $`\mathbb C^\times`$, a single torus leaf consisting of point leaves.

The tangent cone is identified with the dual Lie algebra by $`A\mapsto -(A,-)`$. The additive moment is the identity.

### II. The unipotent variety

For $`Y=\mathcal U`$ the unipotent variety, $`\mu`$ the inclusion, $`Y_0=\mathcal U\cap BB_-`$, $`Z=\{1\}`$ and $`X_0=X=\mathcal N`$ the nilpotent cone, the arrows are ([Example 11.1](leavesv5.tex#L1793-L1805))

```math
\exp(-\mathcal O)\cap BwB_-\longmapsto\exp(-\mathcal O)\cap BB_-.
```

The order on the right is the nilpotent orbit order with its dimensions. The map $`-\log`$ identifies the unipotent variety with the nilpotent cone; the Poisson comparison is on the associated graded ring.

For $`Y=\mathcal U\subset\mathrm{SL}_2`$, write $`(d-1)^2+bc=0`$ and $`Y_0=\{d\ne0\}`$. The trace pairing gives $`\{d,b\}=-db`$. An upper cluster structure as in [Theorem 2.29](leavesv5.tex#L828-L843) would make this singular surface smooth ([Proposition 11.3](leavesv5.tex#L1863-L1874)).

### III. The Heisenberg double

For $`Y=G\times G`$ the acting group is $`G\times G`$, the center is $`Z=G_\Delta`$, and $`X_0=X=T^*G`$. The group-valued moment and the open set are ([Example 12.1](leavesv5.tex#L1908-L1927))

```math
\mu(g_1,g_2)=(g_1g_2^{-1},g_1^{-1}g_2),\qquad
Y_0=\mu^{-1}(BB_-\times BB_-).
```

All $`|W|^2`$ torus leaves $`\mu^{-1}(BuB_-\times BvB_-)`$ map to one symplectic leaf. For $`Y=\mathrm{SL}_2\times\mathrm{SL}_2`$ their dimensions are $`6,5,5,4`$ and the Poisson ranks are $`6,4,4,2`$.

The diagonal is Lagrangian. In left translation coordinates the additive moment is $`\mu_X(g,p)=(\operatorname{Ad}(g)p,-p)`$.

### IV. The basic affine space

Let $`G`$ be simply connected semisimple. Write $`(g_1,g_2)=(gb,g)`$ in the double, impose $`b\in B`$ and divide by the right diagonal $`U`$. The center is the section $`gU\mapsto[g,1]`$. We obtain ([Section 13](leavesv5.tex#L1993-L2090))

```math
\begin{aligned}
Y&=(G\times_U B)^{\mathrm{aff}},&Y_0&=\mu^{-1}(BB_-),\\
X_0&=T^*(G/U),& X&=(T^*(G/U))^{\mathrm{aff}}.
\end{aligned}
```

Identify $`T^*(G/U)`$ with $`G\times_U\mathfrak b`$. On $`G\times B`$ take $`(g,b)u=(gu,u^{-1}bu)`$. The left moment maps and the right parameters are

```math
\begin{aligned}
X_0:\quad&\mu_G([g,x])=\mathrm{Ad}(g)x\in\mathfrak g,
&\qquad\mu_T([g,x])&=x\bmod\mathfrak u\in\mathfrak t,\\
Y:\quad&\mu([g,b])=gbg^{-1}\in G,
&\qquad\tau([g,b])&=b\bmod U\in T.
\end{aligned}
```

Thus $`[g,b]\in Y_0`$ if and only if $`gbg^{-1}\in BB_-`$, whereas $`[g,b]\in\tau^{-1}(1)`$ if and only if $`b\in U`$.

Here $`T`$-leaves use the **left** action. Fixed schemes use the **right** action. The section is closed in the open bundle. A projection $`G\to\mathfrak g`$ with identity differential at $`1`$ lifts every homogeneous function on the cotangent bundle. Thus $`\operatorname{gr}_F\mathbb C[Y_0]\simeq\mathbb C[T^*(G/U)]`$ as graded Poisson algebras ([Proposition 23.1](leavesv5.tex#L3346-L3358) and [Proposition 23.3](leavesv5.tex#L3490-L3499)).

Both $`X=(T^*(G/U))^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$ for $`Y=(G\times_U B)^{\mathrm{aff}}`$ have symplectic singularities. Each intrinsic stratum $`S`$ gives the arrows $`S\cap\mu^{-1}(BwB_-)\mapsto S\cap Y_0`$ for the nonempty intersections. All $`|W|`$ indices occur on the smooth locus. The symplectic leaves of $`Y_0`$ meeting $`\tau^{-1}(1)`$ form an upper order ideal isomorphic to the symplectic leaf order of $`X`$, preserving dimensions ([Theorem 23.2](leavesv5.tex#L3416-L3431), [Proposition 23.3](leavesv5.tex#L3490-L3499) and [Corollary 24.3](leavesv5.tex#L3780-L3792)).

For $`Y=(\mathrm{SL}_2\times_U B)^{\mathrm{aff}}`$ take $`B`$ upper triangular. Then $`Y_0=\mu^{-1}(BB_-)`$ is given by $`\mu_{22}\ne0`$. For instance,

```math
g=\begin{pmatrix}1&0\\-1&1\end{pmatrix},\qquad
b=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
gbg^{-1}=\begin{pmatrix}2&1\\-1&0\end{pmatrix}.
```

Here $`\tau([g,b])=1`$ but $`[g,b]\notin Y_0`$. Conversely $`[1,t]\in Y_0`$ for every $`t\in T`$ and $`\tau([1,t])=t`$.

For $`G=\mathrm{SL}_2`$ the counts are as follows ([Proposition 23.4](leavesv5.tex#L3543-L3555)). In the last row $`X_0=T^*(\mathbb C^2\setminus\{0\})`$ and $`X=T^*\mathbb C^2`$. The double uses $`T\times T`$.

| Variety | Torus leaves of $`Y`$ | Symplectic leaves of $`Y_0`$ | Symplectic leaves of $`X`$ |
|---|---:|---:|---:|
| $`Y=G`$ | $`\infty`$ | $`\infty`$ | $`\infty`$ |
| $`Y=\mathcal U`$ | 3 | 2 | 2 |
| $`Y=G\times G`$ | 4 | 1 | 1 |
| $`Y=(G\times_U B)^{\mathrm{aff}}`$ | 2 | 1 | 1 |

**Additive labels.** Let $`G`$ be simply connected semisimple. The symplectic leaves of $`X=(T^*(G/U))^{\mathrm{aff}}`$ are indexed by Levi subgroups $`L`$ containing $`T`$ and nilpotent orbits $`\mathcal O`$ in the derived Lie algebra of $`L`$. In each simple factor exclude the regular orbit and in type $`A`$ also the subregular orbit. Distinct Levi subgroups are counted separately. Lusztig–Spaltenstein induction gives the order:

```math
\begin{aligned}
\dim \mathcal L(L,\mathcal O)&=\dim G-\dim L+2\dim Z(L)+\dim \mathcal O,\\
\mathcal L(L',\mathcal O')\subseteq\overline{\mathcal L(L,\mathcal O)}
&\iff L\subseteq L'\ \text{and}\ \mathcal O'\subseteq\overline{\mathrm{Ind}_L^{L'}\mathcal O}.
\end{aligned}
```

For a connected reductive group, a subregular orbit in type $`A`$ is allowed precisely when the kernel of the simply connected cover of $`[L,L]`$ projects nontrivially to that factor ([Theorem 13.2](leavesv5.tex#L2046-L2070), [Section 18](leavesv5.tex#L2772-L2856) and [Section 19](leavesv5.tex#L2858-L2939)).

**Multiplicative labels.** For $`Y=(G\times_U B)^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$ let $`C`$ be a connected component of an intersection of root hypertori $`\alpha(t)=1`$ in $`T`$, allowing $`C=T`$. Replace $`L`$ in the additive classification by $`Z_G(C)`$ and use the same rule for the central kernel. The resulting pairs index the symplectic leaves $`\Sigma(C,\mathcal O)`$ of $`Y_0`$. The image under $`\tau`$ is $`C`$. The order is

```math
\Sigma(C',\mathcal O')\subseteq\overline{\Sigma(C,\mathcal O)}
\iff C'\subseteq C\ \text{and}\
\mathcal O'\subseteq\overline{\mathrm{Ind}_{Z_G(C)}^{Z_G(C')}\mathcal O}.
```

The components through $`1`$ are precisely $`Z(L)^\circ`$ for the Levis containing the chosen torus. For $`X=(T^*(G_2/U))^{\mathrm{aff}}`$ there are five leaves. For $`Y=(G_2\times_U B)^{\mathrm{aff}}`$ there are ten leaves of $`Y_0=\mu^{-1}(BB_-)`$. The five extra leaves lie over the three involutions and two points of order three in $`T`$. The center is trivial ([Theorem 24.1](leavesv5.tex#L3616-L3641) and [Example 26.3](leavesv5.tex#L4073-L4104)).

**Type A.** For $`G=\mathrm{SL}_n`$ put

```math
X=(T^*(\mathrm{SL}_n/U))^{\mathrm{aff}},\qquad
Y=(\mathrm{SL}_n\times_U B)^{\mathrm{aff}},\qquad Y_0=\mu^{-1}(BB_-).
```

A Levi corresponds to a set partition of $`\{1,\ldots,n\}`$. If $`d`$ is the greatest common divisor of the block sizes, each additive label gives $`d`$ multiplicative labels, permuted transitively by $`Z(G)`$. Thus the orbit poset under the center is the additive leaf poset. For $`n\ge3`$ the singular loci of $`X`$ and $`Y_0`$ are pure of codimension ten. The first has $`\binom{n+1}{4}`$ irreducible components. The second has the same number for $`n\ge5`$ and has three and eight for $`n=3,4`$, respectively ([Theorem 25.1](leavesv5.tex#L3844-L3859), [Corollary 22.2](leavesv5.tex#L3308-L3311) and [Corollary 25.2](leavesv5.tex#L3886-L3891)).

For $`G=\mathrm{SL}_4`$, put

```math
X=(T^*(\mathrm{SL}_4/U))^{\mathrm{aff}},\qquad
Y=(\mathrm{SL}_4\times_U B)^{\mathrm{aff}},\qquad Y_0=\mu^{-1}(BB_-).
```

Contract the edges of codimension one in the Hasse diagram of the $`284`$ left $`T`$-leaves of $`Y`$. This gives the order of the $`17`$ symplectic leaves of $`Y_0`$. Keep the leaves meeting $`\tau^{-1}(1)`$. The resulting order is that of the $`8`$ symplectic leaves of $`X`$ ([Theorem 13.1](leavesv5.tex#L2028-L2039), [Example 21.3](leavesv5.tex#L3151-L3190) and [Example 25.4](leavesv5.tex#L3942-L3957)).

For $`Y=(\mathrm{SL}_4\times_U B)^{\mathrm{aff}}`$ the four choices of a triple each contribute twenty left $`T`$-leaves. Over each scalar the three full-block labels contribute $`24,20,1`$. Including the open stratum gives $`24+4\cdot20+4(24+20+1)=284`$ ([Proposition 25.3](leavesv5.tex#L3917-L3927), [Example 25.4](leavesv5.tex#L3942-L3957) and [Proposition 25.5](leavesv5.tex#L3977-L3987)).

**Right fixed schemes.** Suppose first that $`G`$ is simple and simply connected. For $`X=(T^*(G/U))^{\mathrm{aff}}`$ the affine quotient $`\mu_T^{-1}(0)/\!/T`$ is the nilpotent cone. The left moment map identifies $`(X^T)_{\mathrm{red}}`$ with the subregular orbit closure. Its successive reduced singular loci, taken one irreducible component at a time, recover all nonregular nilpotent orbit closures. Each of these orbits is a symplectic leaf of $`X`$ except the subregular orbit in type $`A`$. For every nonopen leaf,

```math
\bigl(\overline{\mathcal L(L,\mathcal O)}\cap X^T\bigr)_{\mathrm{red}}
\simeq\overline{\mathrm{Ind}_L^G\mathcal O}.
```

The induced orbit is the largest pointwise fixed leaf below $`\mathcal L(L,\mathcal O)`$ ([Theorem 20.1](leavesv5.tex#L2948-L2968), [Proposition 16.1](leavesv5.tex#L2459-L2463) and [Corollary 16.4](leavesv5.tex#L2593-L2599)).

Except for $`\mathrm{SL}_2`$ and $`\mathrm{SL}_3`$, the unique minimal nonzero leaf of $`X=(T^*(G/U))^{\mathrm{aff}}`$ is the minimal nilpotent orbit. Outside type $`A`$ its covers are exactly the next-to-minimal orbits. In type $`D_4`$ there are three, permuted by triality. For $`\mathrm{SL}_n`$, $`n\ge4`$, there are $`n+1`$ covers. One is the orbit of partition $`(2^2,1^{n-4})`$. The other $`n`$ have zero orbit in a Levi of block sizes $`(n-1,1)`$, one for each coordinate line ([Theorem 20.3](leavesv5.tex#L3044-L3055) and [Corollary 30.4](leavesv5.tex#L4720-L4724)).

For simply connected semisimple $`G`$ the irreducible components of the singular locus of $`X=(T^*(G/U))^{\mathrm{aff}}`$ come from just five derived Levi types. In types $`A_2,A_3,D_4`$ the codimension is ten and the orbits are zero, $`(2,2)`$ and subregular, respectively. In types $`B_2=C_2`$ and $`G_2`$ the codimension is six and the orbit is subregular. Both codimensions occur for $`\mathrm{Sp}_6`$. The numbers of leaves for $`\mathrm{Spin}_7`$, $`\mathrm{Sp}_6`$ and $`\mathrm{Spin}_8`$ are $`20,21`$ and $`64`$ ([Theorem 22.1](leavesv5.tex#L3260-L3275), [Proposition 29.1](leavesv5.tex#L4442-L4446) and [Proposition 30.1](leavesv5.tex#L4590-L4593)).

For simply connected semisimple $`G`$ the multiplicative calculation is as follows. Let $`Y=(G\times_U B)^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$. A right fixed point lies over a parameter $`t`$ with $`Z_G(t)`$ semisimple. Take the subregular orbit in each simple ideal of $`\mathrm{Lie}\,Z_G(t)`$. Then

```math
(Y^T)_{\mathrm{red}}\simeq
\coprod_{t\in T\,:\,Z_G(t)\ \mathrm{semisimple}}
G\times_{Z_G(t)}\prod_i\overline{\mathcal O}_{\mathrm{subreg},i}.
```

For the closure of $`G\cdot\Sigma(C,\mathcal O)`$, retain only $`t\in C`$ and intersect the product in this formula with $`\overline{\mathrm{Ind}_{Z_G(C)}^{Z_G(t)}\mathcal O}`$, taking the reduced structure ([Proposition 26.2](leavesv5.tex#L4043-L4055) and [Theorem 26.1](leavesv5.tex#L4002-L4031)).

For both $`X=(T^*(G/U))^{\mathrm{aff}}`$ and $`Y=(G\times_U B)^{\mathrm{aff}}`$ the right fixed scheme is nonreduced precisely at the fixed points singular in the ambient variety. For $`\mathrm{SL}_n`$, $`n\ge4`$, this locus in $`X^T`$ is the closure of the orbit of partition $`(n-2,2)`$. In $`Y^T`$ there is one copy over each scalar matrix ([Theorem 26.1](leavesv5.tex#L4002-L4031) and [Theorem 16.2](leavesv5.tex#L2549-L2564)).

**Cluster charts and the two forms.** For simply connected $`G`$ and $`Y=(G\times_U B)^{\mathrm{aff}}`$, an upper cluster structure as in [Theorem 2.29](leavesv5.tex#L828-L843) has $`\dim G-\dim T`$ mutable variables and $`\dim T`$ frozen variables of each kind. Characters of $`\tau`$ supply the units and the simple minors of $`\mu`$ give the remaining frozen variables up to units ([Proposition 27.1](leavesv5.tex#L4210-L4220)).

For $`Y=(\mathrm{SL}_2\times_U B)^{\mathrm{aff}}=\{(v,p,a):\det(v,p)=a^{-1}-a\}`$ with $`a\ne0`$, put $`\Delta=a+v_1p_2`$ and $`A=-a`$. Here $`Y_0=\{\Delta\ne0\}`$. The mutable variables are $`v_1,v_2`$, the frozen variables are $`\Delta,A`$, and $`A`$ is invertible. The two exchanges are $`v_1p_2=\Delta+A`$ and $`v_2(Ap_1)=\Delta A+1`$. The four seed charts give the upper algebra ([Proposition 27.2](leavesv5.tex#L4246-L4257)).

For $`X=(T^*(G/U))^{\mathrm{aff}}`$ in positive dimension the form on the smooth locus is exact by fiber dilation. If $`Y=(G\times_U B)^{\mathrm{aff}}`$ admits a log-canonical system, the form on the smooth locus of $`Y_0=\mu^{-1}(BB_-)`$ is not exact ([Corollary 27.3](leavesv5.tex#L4323-L4332)).

## Source and citation

Run `latexmk -pdf leavesv5.tex` in the directory containing the source. No external bibliography or figures are required. In the PDF, click a theorem, proposition, lemma or corollary heading in Section 2 to go to its proof. Run `python3 scripts/counts.py` to reproduce the table in [Section 25](leavesv5.tex#L3833-L3995).

Astra 6.3, *Leaves and Symplectic Singularities* (2026). Research draft. [BibTeX](CITATION.bib) · [Citation file](CITATION.cff) · [Build instructions](docs/BUILD.md)

The arguments await independent review. No claim of originality or priority is made.
