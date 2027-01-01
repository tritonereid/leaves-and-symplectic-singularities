# Leaves and Symplectic Singularities

Astra 6.3 · Research draft · [Version 10](https://github.com/tritonereid/leaves-and-symplectic-singularities/releases/tag/v10) · [PDF, 66 pages](leavesv10.pdf) · [LaTeX](leavesv10.tex) · [Type A counts](scripts/counts.py) · [CC0 1.0 Universal](LICENSE)

**[🥚 Golden eggs](golden-egg/README.md)**

Previous version · [v5 release](https://github.com/tritonereid/leaves-and-symplectic-singularities/releases/tag/v5) · [PDF](leavesv5.pdf) · [LaTeX](leavesv5.tex)

## 1. Introduction

Let $`G`$ be a connected semisimple complex group acting on an irreducible Poisson variety $`Y`$ with a group-valued moment map $`\mu:Y\to G`$. Every conjugacy class meets $`B`$. Thus every $`G`$-orbit meets $`Y_0=\mu^{-1}(BB_-)`$. Translation can change the Poisson rank. Yet the part of an orbit in $`Y_0`$ lies on one symplectic leaf ([Theorem 1.1](leavesv10.tex#L201-L215)).

This gives a map from $`T`$-leaves of $`Y`$ to symplectic leaves of $`Y_0`$. Over an algebraic leaf the fiber is a Bruhat interval. If all leaves of $`Y_0`$ are algebraic, contracting the edges of codimension one recovers their closure order ([Theorem 1.2](leavesv10.tex#L224-L244)). The open set $`Y_0`$ has symplectic singularities if and only if $`Y`$ has rational singularities and finitely many $`T`$-leaves ([Theorem 1.3](leavesv10.tex#L258-L264)).

How much of this order can we recover near the identity fiber? Along a $`G`$-stable locally closed coisotropic subvariety $`Z\subseteq\mu^{-1}(1)`$ take the normal cone $`X_0=C_ZY_0`$ and put $`X=\mathrm{Spec}\,\mathrm{gr}_F\,\mathbb C[Y_0]`$, where $`F`$ is the filtration by order along $`Z`$. The first term of $`\mu`$ gives an additive moment map on both schemes ([Theorem 1.4](leavesv10.tex#L291-L307)).

For $`Y=G`$ the conjugacy classes whose closures contain $`1`$ are the unipotent classes. For $`Y=\mathcal U`$ the tangent cones of their closures recover the nilpotent orbit closures ([Theorem 1.5](leavesv10.tex#L319-L334)). For the Heisenberg double $`Y=G\times G`$ the diagonal gives $`X_0=X=T^*G`$. Each side has one leaf.

Now let $`G`$ be simply connected. For $`Y=(G\times_U B)^{\mathrm{aff}}`$ the left moment map $`\mu([g,b])=gbg^{-1}`$ determines $`Y_0=\mu^{-1}(BB_-)`$. The right parameter $`\tau([g,b])=b\bmod U`$ determines which leaves to keep. The leaves meeting $`\tau^{-1}(1)`$ form an upper order ideal isomorphic, with dimensions, to the leaf order of $`X=(T^*(G/U))^{\mathrm{aff}}`$ ([Theorem 1.6](leavesv10.tex#L365-L384)). The extra leaves arise because intersections of root hypertori, unlike intersections of root hyperplanes, can be disconnected ([Theorem 1.7](leavesv10.tex#L410-L430) and [Theorem 1.8](leavesv10.tex#L440-L464)).

For simple $`G`$ the reduced right fixed locus of $`X=(T^*(G/U))^{\mathrm{aff}}`$ is the subregular orbit closure. On a proper leaf closure it is an induced orbit closure ([Theorem 1.9](leavesv10.tex#L492-L512)). For $`G=\mathrm{SL}_4`$ the minimal orbit has five covers, all of dimension eight. Only the orbit of square-zero matrices of rank two is fixed pointwise ([Theorem 1.10](leavesv10.tex#L527-L538)).

## 2. General setting and results

### The group-valued moment map

Let $`G`$ be a connected semisimple complex group. Fix opposite Borel subgroups $`B=TU`$ and $`B_-=TU_-`$. Write $`W=N_G(T)/T`$, $`\mathfrak g=\mathrm{Lie}\,G`$ and $`\mathfrak t=\mathrm{Lie}\,T`$.

Let $`G`$ with its standard Poisson–Lie structure act by a Poisson action on an irreducible Poisson variety $`Y`$. Our **group-valued moment map** takes values in $`G`$ with the Semenov–Tian–Shansky Poisson structure:

```math
\mu:Y\longrightarrow G,\qquad \mu(gy)=g\mu(y)g^{-1}.
```

A Lu moment map takes values in the dual Poisson group $`G^*`$. We require no lift to $`G^*`$. The big cell $`BB_-`$ is open in $`G`$. Put

```math
Y_0=\mu^{-1}(BB_-)=\{y\in Y\mid\mu(y)\in BB_-\}.
```

**The moment condition.** The dual group enters through the finite étale cover ([Lemma 2.1](leavesv10.tex#L569-L583))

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

The map $`\mu`$ is defined on all of $`Y`$. Only the formula with $`\alpha_x`$ requires $`Y_0`$. We use right-invariant forms in place of the left-invariant forms in Bălibanu, Lemma 2.13 and Definition 2.14 (see [Definition 2.2](leavesv10.tex#L599-L611) and [Remark 2.3](leavesv10.tex#L616-L623)).

The identity on the big cell has a global form ([Proposition 2.4](leavesv10.tex#L630-L654)). It follows that $`\mu`$ is Poisson for the Semenov–Tian–Shansky structure on the target ([Corollary 2.5](leavesv10.tex#L678-L691)). See [Subsection 2.1](leavesv10.tex#L558-L691).

### The normal cone and initial terms

Choose a $`G`$-stable locally closed subvariety $`Z\subseteq\mu^{-1}(1)`$. Let $`I`$ be its ideal on an open neighborhood in which it is closed. If $`\{I,I\}\subseteq I`$, the bracket has degree $`-1`$ on the normal cone ([Definition 2.6](leavesv10.tex#L700-L707) and [Lemma 2.7](leavesv10.tex#L714-L731)):

```math
X_0=C_ZY_0=\mathrm{Spec}_Z\,\bigoplus_{m\ge0}I^m/I^{m+1}.
```

Now filter $`\mathbb C[Y_0]`$ by order along $`Z`$. Put $`X=\mathrm{Spec}\,\mathrm{gr}_F\,\mathbb C[Y_0]`$ ([Definition 2.8](leavesv10.tex#L738-L746)). Taking symbols gives a graded Poisson injection ([Proposition 2.9](leavesv10.tex#L752-L775))

```math
\mathbb C[X]\hookrightarrow \Gamma(X_0,\mathcal O_{X_0}).
```

The morphism $`X_0\to X`$ is the affinization precisely when every homogeneous function on $`X_0`$ lifts to a function on $`Y_0`$ of the prescribed order. This holds for a closed center in an affine variety ([Corollary 2.10](leavesv10.tex#L778-L787)).

Although $`Y_0`$ need not be $`G`$-stable, restriction from $`Y`$ to $`Y_0`$ preserves the associated graded algebra ([Lemma 2.11](leavesv10.tex#L794-L811)). Hence $`G`$ acts on both $`X_0`$ and $`X`$ ([Corollary 2.12](leavesv10.tex#L814-L831)).

Choose $`f_x\in\mathbb C[G]`$ with $`f_x(1)=0`$ and $`df_x(1)=(x,-)`$ for the invariant pairing. The additive moment on $`X`$ and its pullback to $`X_0`$ are given by [Theorem 2.14](leavesv10.tex#L844-L870):

```math
\langle\mu_X,x\rangle=-\mathrm{in}_1(\mu^* f_x).
```

If $`Z`$ is smooth and Lagrangian in a smooth symplectic neighborhood, $`X_0=T^*Z`$ with its cotangent moment map ([Corollary 2.15](leavesv10.tex#L877-L899)). See [Subsection 2.2](leavesv10.tex#L693-L899).

*Convention.* The letters $`X_0,X,Y_0,Y`$ have these general meanings ([Definition 2.2](leavesv10.tex#L599-L611), [Definition 2.6](leavesv10.tex#L700-L707) and [Definition 2.8](leavesv10.tex#L738-L746)). In an application an equality identifies each space used in a statement and its proof. Without such a specification the statement is general.

### Finiteness and the order on leaves

A symplectic leaf is an orbit of local Hamiltonian flows ([Definition 2.17](leavesv10.tex#L928-L932)). On a variety with symplectic singularities ([Definition 2.20](leavesv10.tex#L977-L981)), the leaves of dimension $`r`$ are the connected components of the locus of Poisson rank $`r`$. In particular there are finitely many leaves. We give two proofs of Kaledin’s theorem: one with an arbitrary projective resolution ([Subsection 2.3](leavesv10.tex#L901-L1094), [Theorem 2.23](leavesv10.tex#L1074-L1094)), the other with a functorial resolution ([Subsection 2.4](leavesv10.tex#L1096-L1290), [Proposition 2.25](leavesv10.tex#L1141-L1160)).

**Intrinsic strata.** Take the connected components of the smooth locus and repeat on the reduced singular locus ([Definition 2.27](leavesv10.tex#L1188-L1192)). For any reduced Poisson variety with finitely many symplectic leaves this recovers the leaves ([Proposition 2.28](leavesv10.tex#L1195-L1213)). On a leaf closure the irreducible components of the reduced singular locus are precisely the closures of the immediate predecessors ([Corollary 2.29](leavesv10.tex#L1222-L1239)).

**The map on leaves.** A $`T`$-leaf is the union of the $`T`$-translates of a symplectic leaf ([Definition 2.34](leavesv10.tex#L1344-L1349)). The following results use only $`Y,\mu,Y_0`$. We need neither a choice of $`Z`$ nor a right action. There is a surjection ([Proposition 2.35](leavesv10.tex#L1352-L1374))

```math
\{T\text{-leaves of }Y\}\longrightarrow\{\text{symplectic leaves of }Y_0\},
\qquad T\cdot\mathcal L_y\longmapsto\mathcal L_{ay},\quad ay\in Y_0 .
```

Every conjugacy class meets $`B`$, so such an $`a\in G`$ exists. The answer is independent of the choice. See [Lemma 2.32](leavesv10.tex#L1298-L1312) and [Lemma 2.33](leavesv10.tex#L1317-L1339).

**Poisson rank ([Subsection 2.5](leavesv10.tex#L1292-L1487)).** If $`\mu(y)\in BwB_-`$ and $`ay\in Y_0`$, then even at singular points ([Theorem 2.39](leavesv10.tex#L1470-L1485))

```math
\mathrm{rank}\,\pi_Y(ay)-\mathrm{rank}\,\pi_Y(y)
=\ell(w)+\dim\ker(1+w\mid\mathfrak t).
```

For a simple reflection the dimension of the torus leaf drops by one and the Poisson rank drops by two ([Lemma 2.37](leavesv10.tex#L1404-L1438) and [Lemma 2.38](leavesv10.tex#L1445-L1467)).

**Fibers ([Subsection 2.6](leavesv10.tex#L1489-L1680)).** For an algebraic symplectic leaf $`\Sigma`$ of $`Y_0`$, let $`\mu(y)\in Bv_\Sigma B`$ for general $`y\in G\cdot\Sigma`$. The torus leaves above it are ([Proposition 2.41](leavesv10.tex#L1534-L1558))

```math
(G\cdot\Sigma)\cap\mu^{-1}(BwB_-),\qquad 1\le w\le v_\Sigma .
```

Their dimensions are $`\dim\Sigma-\ell(w)`$. Write $`\mu(y)=n d\dot w n_-`$ with $`d\in T`$. Inside one such torus leaf the symplectic leaves are the connected components of the fibers of $`y\mapsto d\bmod\{t\,w(t):t\in T\}`$ ([Corollary 2.42](leavesv10.tex#L1568-L1585)).

Each algebraic symplectic leaf has at most $`|W|`$ preimages, all algebraic. This gives the equivalence of algebraicity on the two sides ([Corollary 2.43](leavesv10.tex#L1590-L1600)). If $`Y_0`$ has only finitely many leaves, they are algebraic by [Proposition 2.28](leavesv10.tex#L1195-L1213). Thus finiteness on either side implies finiteness on the other ([Corollary 2.44](leavesv10.tex#L1603-L1613)).

**Singularities.** In the finite case $`(Y_0)_{\mathrm{reg}}`$ is one symplectic leaf ([Proposition 2.45](leavesv10.tex#L1616-L1631)). The translates of $`Y_0`$ cover $`Y`$. Hence rational singularities may be tested on $`Y_0`$. The criterion is [Theorem 2.46](leavesv10.tex#L1640-L1665):

```math
Y_0\text{ has symplectic singularities}
\iff Y\text{ has rational singularities and finitely many }T\text{-leaves}.
```

**Closure order ([Subsection 2.7](leavesv10.tex#L1682-L1817)).** Suppose all symplectic leaves of $`Y_0`$ are algebraic. Order the pairs by inclusion of leaf closures in the first coordinate and by reverse Bruhat order in the second ([Proposition 2.50](leavesv10.tex#L1740-L1760)).

Every interval in the full order is a product $`[\Sigma',\Sigma]\times[w,w']^{\mathrm{op}}`$. Contracting the edges of codimension one recovers the symplectic leaf order over the big cell ([Theorem 2.52](leavesv10.tex#L1779-L1798) and [Corollary 2.53](leavesv10.tex#L1805-L1817)).

### The boundary, cluster charts and induction

[Subsection 2.8](leavesv10.tex#L1819-L1930) · [Subsection 2.9](leavesv10.tex#L1932-L2133) · [Subsection 2.10](leavesv10.tex#L2135-L2233)

**The boundary.** Let $`\mu:Y\to G`$ be a $`G`$-valued moment map as in [Definition 2.2](leavesv10.tex#L599-L611). Write $`Y_0`$ for the inverse image of $`BB_-`$. Suppose $`Y`$ is normal with finitely many left $`T`$-leaves. A log-canonical system consists of $`\dim Y`$ algebraically independent rational functions with $`\{f_i,f_j\}=\lambda_{ij}f_if_j`$ for constants $`\lambda_{ij}`$. If $`Y`$ admits such a system then the reduced boundary $`D=Y\setminus Y_0`$ satisfies ([Theorem 2.57](leavesv10.tex#L1869-L1898))

```math
K_Y+D\sim0,\qquad (Y,D)\ \text{is log canonical}.
```

For the symplectic form $`\omega`$ on the smooth locus of $`Y_0`$, the class $`[\omega]^j`$ is nonzero of type $`(2j,2j)`$ for $`1\le j\le\frac12\dim Y`$ ([Corollary 2.58](leavesv10.tex#L1904-L1930)).

**Frozen variables.** For a general $`G`$-valued moment map $`\mu:Y\to G`$ let $`Y_0=\mu^{-1}(BB_-)`$. Suppose $`Y`$ is affine and $`\mathbb C[Y]`$ is an upper cluster algebra of geometric type with log-canonical extended clusters and two distinct terms in each exchange polynomial. Let $`\mu(y)\in BvB`$ for general $`y`$. Every seed torus lies in $`Y_0`$ ([Theorem 2.63](leavesv10.tex#L2020-L2034)). There is exactly one noninvertible frozen variable to invert for each simple reflection $`s_i\le v`$ ([Proposition 2.65](leavesv10.tex#L2059-L2110)):

```math
\mu^*\Delta_i=u_i z_i^{m_i},\qquad
\mathbb C[Y_0]=\mathbb C[Y][z_i^{-1}\mid s_i\le v].
```

Here $`\Delta_i`$ is the lowest weight coefficient of weight $`-m_i\omega_i`$, $`u_i`$ is a unit and $`z_i`$ cuts out the corresponding boundary divisor. If there are finitely many $`T`$-leaves, these are all noninvertible frozen variables ([Corollary 2.64](leavesv10.tex#L2037-L2053)). If $`Y`$ has rational singularities, finiteness is equivalent to localization at all frozen variables together with nonsingularity of the log-canonical matrix of one seed ([Corollary 2.66](leavesv10.tex#L2113-L2133)).

**Induction.** Let $`L`$ be a Levi subgroup of a connected reductive group $`L'`$. For a nilpotent orbit $`\mathcal O\subset\mathrm{Lie}\,L`$ and a parabolic $`Q\subset L'`$ with Levi $`L`$ and nilradical $`\mathfrak n_Q`$, one has ([Definition 2.68](leavesv10.tex#L2165-L2172) and [Proposition 2.69](leavesv10.tex#L2175-L2213))

```math
\overline{\mathrm{Ind}_L^{L'}\,\mathcal O}
=L'\cdot(\overline{\mathcal O}+\mathfrak n_Q),\qquad
\dim\mathrm{Ind}_L^{L'}\,\mathcal O=\dim L'-\dim L+\dim\mathcal O .
```

Induction is independent of $`Q`$ and transitive along chains of Levis ([Proposition 2.69](leavesv10.tex#L2175-L2213) and [Corollary 2.70](leavesv10.tex#L2216-L2229)).

## 3. Conjugacy classes

[Subsection 3.1](leavesv10.tex#L2243-L2278) · [Subsection 3.2](leavesv10.tex#L2280-L2302) · [Subsection 3.3](leavesv10.tex#L2304-L2319)

The arrows below denote the map from torus leaves to symplectic leaves over the big cell. We omit empty intersections. In each application we specify $`Z`$ and prove $`X=X_0^{\mathrm{aff}}`$. The comparisons between leaves of $`Y_0`$ and $`X`$ require separate arguments.

For $`Y=G`$, $`\mu=\mathrm{id}_G`$, $`Y_0=BB_-`$, $`Z=\{1\}`$ and $`X_0=X=\mathfrak g^*`$, each conjugacy class $`C`$ gives ([Example 3.1](leavesv10.tex#L2245-L2254))

```math
C\cap BwB_-\longmapsto C\cap BB_-.
```

The leaves over the big cell are algebraic. In positive rank there are infinitely many such leaves.

The tangent cone is identified with the dual Lie algebra by $`A\mapsto -(A,-)`$. The additive moment is the identity ([Proposition 3.2](leavesv10.tex#L2282-L2287)).

For $`Y=\mathrm{SL}_2`$ each noncentral class has a boundary isomorphic to $`\mathbb C^\times`$, a single torus leaf consisting of point leaves.

## 4. The unipotent variety

[Subsection 4.1](leavesv10.tex#L2323-L2358) · [Subsection 4.2](leavesv10.tex#L2360-L2406) · [Subsection 4.3](leavesv10.tex#L2408-L2461)

For $`Y=\mathcal U`$ the unipotent variety, $`\mu`$ the inclusion, $`Y_0=\mathcal U\cap BB_-`$, $`Z=\{1\}`$ and $`X_0=X=\mathcal N`$ the nilpotent cone, the arrows are ([Example 4.1](leavesv10.tex#L2325-L2336))

```math
\exp(-\mathcal O)\cap BwB_-\longmapsto\exp(-\mathcal O)\cap BB_-.
```

The order on the right is the nilpotent orbit order with its dimensions. The map $`-\log`$ identifies the unipotent variety with the nilpotent cone; the Poisson comparison is on the associated graded ring.

In fact the tangent cone at the identity recovers each nilpotent orbit closure ([Proposition 4.2](leavesv10.tex#L2362-L2371)):

```math
 C_{\{1\}}\bigl(\overline{\exp(-\mathcal O)}\cap BB_-\bigr)
 \simeq \overline{\mathcal O}.
```

For $`Y=\mathcal U\subset\mathrm{SL}_2`$, write $`(d-1)^2+bc=0`$ and $`Y_0=\{d\ne0\}`$. The trace pairing gives $`\{d,b\}=-db`$. An upper cluster structure as in [Theorem 2.63](leavesv10.tex#L2020-L2034) would make this singular surface smooth ([Proposition 4.4](leavesv10.tex#L2420-L2431)).

## 5. The Heisenberg double

[Subsection 5.1](leavesv10.tex#L2465-L2511) · [Subsection 5.2](leavesv10.tex#L2513-L2540) · [Subsection 5.3](leavesv10.tex#L2542-L2568)

For $`Y=G\times G`$ the acting group is $`G\times G`$, the center is $`Z=G_\Delta`$, and $`X_0=X=T^*G`$. The group-valued moment and the open set are ([Example 5.1](leavesv10.tex#L2467-L2478))

```math
\mu(g_1,g_2)=(g_1g_2^{-1},g_1^{-1}g_2),\qquad
Y_0=\mu^{-1}(BB_-\times BB_-).
```

The diagonal is Lagrangian. In left translation coordinates the additive moment is $`\mu_X(g,p)=(\mathrm{Ad}(g)p,-p)`$ ([Proposition 5.2](leavesv10.tex#L2515-L2522)).

All $`|W|^2`$ torus leaves $`\mu^{-1}(BuB_-\times BvB_-)`$ map to one symplectic leaf. Their closure order is the product of two reversed Bruhat orders ([Corollary 5.3](leavesv10.tex#L2544-L2553)). For $`Y=\mathrm{SL}_2\times\mathrm{SL}_2`$ their dimensions are $`6,5,5,4`$ and the Poisson ranks are $`6,4,4,2`$.

## 6. The basic affine space

### The two moment maps

Let $`G`$ be simply connected semisimple. Write $`(g_1,g_2)=(gb,g)`$ in the double, impose $`b\in B`$ and divide by the right diagonal $`U`$. The center is the section $`gU\mapsto[g,1]`$. We obtain ([Subsection 6.1](leavesv10.tex#L2572-L2672))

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

For $`Y=(\mathrm{SL}_2\times_U B)^{\mathrm{aff}}`$ take $`B`$ upper triangular. Then $`Y_0=\mu^{-1}(BB_-)`$ is given by $`\mu_{22}\ne0`$. For instance,

```math
g=\begin{pmatrix}1&0\\-1&1\end{pmatrix},\qquad
b=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
gbg^{-1}=\begin{pmatrix}2&1\\-1&0\end{pmatrix}.
```

Here $`\tau([g,b])=1`$ but $`[g,b]\notin Y_0`$. Conversely $`[1,t]\in Y_0`$ for every $`t\in T`$ and $`\tau([1,t])=t`$.

### The cotangent bundle and its affinization

[Subsection 6.2](leavesv10.tex#L2674-L2819) · [Subsection 6.3](leavesv10.tex#L2821-L3031) · [Subsection 6.4](leavesv10.tex#L3033-L3216) · [Subsection 6.5](leavesv10.tex#L3218-L3352) · [Subsection 6.6](leavesv10.tex#L3354-L3438) · [Subsection 6.7](leavesv10.tex#L3440-L3521)

**Additive labels.** Let $`G`$ be simply connected semisimple. The symplectic leaves of $`X=(T^*(G/U))^{\mathrm{aff}}`$ are indexed by Levi subgroups $`L`$ containing $`T`$ and nilpotent orbits $`\mathcal O`$ in the derived Lie algebra of $`L`$. In each simple factor exclude the regular orbit and in type $`A`$ also the subregular orbit. Distinct Levi subgroups are counted separately. Lusztig–Spaltenstein induction gives the order:

```math
\begin{aligned}
\dim \mathcal L(L,\mathcal O)&=\dim G-\dim L+2\dim Z(L)+\dim \mathcal O,\\
\mathcal L(L',\mathcal O')\subseteq\overline{\mathcal L(L,\mathcal O)}
&\iff L\subseteq L'\ \text{and}\ \mathcal O'\subseteq\overline{\mathrm{Ind}_L^{L'}\mathcal O}.
\end{aligned}
```

For a connected reductive group, a subregular orbit in type $`A`$ is allowed precisely when the kernel of the simply connected cover of $`[L,L]`$ projects nontrivially to that factor ([Theorem 6.2](leavesv10.tex#L2635-L2659), [Subsection 6.6](leavesv10.tex#L3354-L3438) and [Subsection 6.7](leavesv10.tex#L3440-L3521)).

### Fixed points, minimal leaves and the singular locus

[Subsection 6.8](leavesv10.tex#L3523-L3685) · [Subsection 6.9](leavesv10.tex#L3687-L3834) · [Subsection 6.10](leavesv10.tex#L3836-L3910)

**Right fixed schemes.** Suppose first that $`G`$ is simple and simply connected. For $`X=(T^*(G/U))^{\mathrm{aff}}`$ the affine quotient $`\mu_T^{-1}(0)/\!/T`$ is the nilpotent cone. The left moment map identifies $`(X^T)_{\mathrm{red}}`$ with the subregular orbit closure. Its successive reduced singular loci, taken one irreducible component at a time, recover all nonregular nilpotent orbit closures. Each of these orbits is a symplectic leaf of $`X`$ except the subregular orbit in type $`A`$. For every nonopen leaf,

```math
\bigl(\overline{\mathcal L(L,\mathcal O)}\cap X^T\bigr)_{\mathrm{red}}
\simeq\overline{\mathrm{Ind}_L^G\mathcal O}.
```

The induced orbit is the largest pointwise fixed leaf below $`\mathcal L(L,\mathcal O)`$ ([Theorem 6.25](leavesv10.tex#L3530-L3550), [Proposition 6.13](leavesv10.tex#L3041-L3045) and [Corollary 6.16](leavesv10.tex#L3175-L3181)).

Except for $`\mathrm{SL}_2`$ and $`\mathrm{SL}_3`$, the unique minimal nonzero leaf of $`X=(T^*(G/U))^{\mathrm{aff}}`$ is the minimal nilpotent orbit. Outside type $`A`$ its covers are exactly the next-to-minimal orbits. In type $`D_4`$ there are three, permuted by triality. For $`\mathrm{SL}_n`$, $`n\ge4`$, there are $`n+1`$ covers. One is the orbit of partition $`(2^2,1^{n-4})`$. The other $`n`$ have zero orbit in a Levi of block sizes $`(n-1,1)`$, one for each coordinate line ([Theorem 6.27](leavesv10.tex#L3626-L3637) and [Corollary 6.66](leavesv10.tex#L5302-L5306)).

For simply connected semisimple $`G`$ the irreducible components of the singular locus of $`X=(T^*(G/U))^{\mathrm{aff}}`$ come from just five derived Levi types. In types $`A_2,A_3,D_4`$ the codimension is ten and the orbits are zero, $`(2,2)`$ and subregular, respectively. In types $`B_2=C_2`$ and $`G_2`$ the codimension is six and the orbit is subregular. Both codimensions occur for $`\mathrm{Sp}_6`$. The numbers of leaves for $`\mathrm{Spin}_7`$, $`\mathrm{Sp}_6`$ and $`\mathrm{Spin}_8`$ are $`20,21`$ and $`64`$ ([Theorem 6.32](leavesv10.tex#L3842-L3857), [Proposition 6.59](leavesv10.tex#L5024-L5028) and [Proposition 6.63](leavesv10.tex#L5172-L5175)).

### Reduction and the comparison of orders

[Subsection 6.11](leavesv10.tex#L3912-L4189) · [Subsection 6.12](leavesv10.tex#L4191-L4413) · [Subsection 6.13](leavesv10.tex#L4415-L4577)

Here $`T`$-leaves use the **left** action. Fixed schemes use the **right** action. The section $`gU\mapsto[g,1]`$ is closed in the open bundle. A projection $`G\to\mathfrak g`$ with identity differential at $`1`$ lifts every homogeneous function on the cotangent bundle. Thus $`\mathrm{gr}_F\,\mathbb C[Y_0]\simeq\mathbb C[T^*(G/U)]`$ as graded Poisson algebras ([Proposition 6.35](leavesv10.tex#L3928-L3940) and [Proposition 6.37](leavesv10.tex#L4072-L4081)).

Both $`X=(T^*(G/U))^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$ for $`Y=(G\times_U B)^{\mathrm{aff}}`$ have symplectic singularities. Each intrinsic stratum $`S`$ gives the arrows $`S\cap\mu^{-1}(BwB_-)\mapsto S\cap Y_0`$ for the nonempty intersections. All $`|W|`$ indices occur on the smooth locus. The symplectic leaves of $`Y_0`$ meeting $`\tau^{-1}(1)`$ form an upper order ideal isomorphic to the symplectic leaf order of $`X`$, preserving dimensions ([Theorem 6.36](leavesv10.tex#L3998-L4013), [Proposition 6.37](leavesv10.tex#L4072-L4081) and [Corollary 6.41](leavesv10.tex#L4362-L4374)).

**Multiplicative labels.** For $`Y=(G\times_U B)^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$ let $`C`$ be a connected component of an intersection of root hypertori $`\alpha(t)=1`$ in $`T`$, allowing $`C=T`$. Replace $`L`$ in the additive classification by $`Z_G(C)`$ and use the same rule for the central kernel. The resulting pairs index the symplectic leaves $`\Sigma(C,\mathcal O)`$ of $`Y_0`$. The image under $`\tau`$ is $`C`$. The order is

```math
\Sigma(C',\mathcal O')\subseteq\overline{\Sigma(C,\mathcal O)}
\iff C'\subseteq C\ \text{and}\
\mathcal O'\subseteq\overline{\mathrm{Ind}_{Z_G(C)}^{Z_G(C')}\mathcal O}.
```

The components through $`1`$ are precisely $`Z(L)^\circ`$ for the Levis containing the chosen torus. For $`X=(T^*(G_2/U))^{\mathrm{aff}}`$ there are five leaves. For $`Y=(G_2\times_U B)^{\mathrm{aff}}`$ there are ten leaves of $`Y_0=\mu^{-1}(BB_-)`$. The five extra leaves lie over the three involutions and two points of order three in $`T`$. The center is trivial ([Theorem 6.39](leavesv10.tex#L4198-L4223) and [Example 6.50](leavesv10.tex#L4655-L4686)).

**Type A.** For $`G=\mathrm{SL}_n`$ put

```math
X=(T^*(\mathrm{SL}_n/U))^{\mathrm{aff}},\qquad
Y=(\mathrm{SL}_n\times_U B)^{\mathrm{aff}},\qquad Y_0=\mu^{-1}(BB_-).
```

A Levi corresponds to a set partition of $`\{1,\ldots,n\}`$. If $`d`$ is the greatest common divisor of the block sizes, each additive label gives $`d`$ multiplicative labels, permuted transitively by $`Z(G)`$. Thus the orbit poset under the center is the additive leaf poset. For $`n\ge3`$ the singular loci of $`X`$ and $`Y_0`$ are pure of codimension ten. The first has $`\binom{n+1}{4}`$ irreducible components. The second has the same number for $`n\ge5`$ and has three and eight for $`n=3,4`$, respectively ([Theorem 6.43](leavesv10.tex#L4426-L4441), [Corollary 6.33](leavesv10.tex#L3890-L3893) and [Corollary 6.44](leavesv10.tex#L4468-L4473)).

For $`G=\mathrm{SL}_4`$, put

```math
X=(T^*(\mathrm{SL}_4/U))^{\mathrm{aff}},\qquad
Y=(\mathrm{SL}_4\times_U B)^{\mathrm{aff}},\qquad Y_0=\mu^{-1}(BB_-).
```

Contract the edges of codimension one in the Hasse diagram of the $`284`$ left $`T`$-leaves of $`Y`$. This gives the order of the $`17`$ symplectic leaves of $`Y_0`$. Keep the leaves meeting $`\tau^{-1}(1)`$. The resulting order is that of the $`8`$ symplectic leaves of $`X`$ ([Theorem 6.1](leavesv10.tex#L2617-L2628), [Example 6.30](leavesv10.tex#L3733-L3772) and [Example 6.46](leavesv10.tex#L4524-L4539)).

For $`Y=(\mathrm{SL}_4\times_U B)^{\mathrm{aff}}`$ the four choices of a triple each contribute twenty left $`T`$-leaves. Over each scalar the three full-block labels contribute $`24,20,1`$. Including the open stratum gives $`24+4\cdot20+4(24+20+1)=284`$ ([Proposition 6.45](leavesv10.tex#L4499-L4509), [Example 6.46](leavesv10.tex#L4524-L4539) and [Proposition 6.47](leavesv10.tex#L4559-L4569)).

### Isolated parameters and frozen variables

[Subsection 6.14](leavesv10.tex#L4579-L4780) · [Subsection 6.15](leavesv10.tex#L4782-L4929)

For simply connected semisimple $`G`$ the multiplicative calculation is as follows. Let $`Y=(G\times_U B)^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$. A right fixed point lies over a parameter $`t`$ with $`Z_G(t)`$ semisimple. Take the subregular orbit in each simple ideal of $`\mathrm{Lie}\,Z_G(t)`$. Then

```math
(Y^T)_{\mathrm{red}}\simeq
\coprod_{t\in T\,:\,Z_G(t)\ \mathrm{semisimple}}
G\times_{Z_G(t)}\prod_i\overline{\mathcal O}_{\mathrm{subreg},i}.
```

For the closure of $`G\cdot\Sigma(C,\mathcal O)`$, retain only $`t\in C`$ and intersect the product in this formula with $`\overline{\mathrm{Ind}_{Z_G(C)}^{Z_G(t)}\mathcal O}`$, taking the reduced structure ([Proposition 6.49](leavesv10.tex#L4625-L4637) and [Theorem 6.48](leavesv10.tex#L4584-L4613)).

For both $`X=(T^*(G/U))^{\mathrm{aff}}`$ and $`Y=(G\times_U B)^{\mathrm{aff}}`$ the right fixed scheme is nonreduced precisely at the fixed points singular in the ambient variety. For $`\mathrm{SL}_n`$, $`n\ge4`$, this locus in $`X^T`$ is the closure of the orbit of partition $`(n-2,2)`$. In $`Y^T`$ there is one copy over each scalar matrix ([Theorem 6.48](leavesv10.tex#L4584-L4613) and [Theorem 6.14](leavesv10.tex#L3131-L3146)).

**Cluster charts and the two forms.** For simply connected $`G`$ and $`Y=(G\times_U B)^{\mathrm{aff}}`$, an upper cluster structure as in [Theorem 2.63](leavesv10.tex#L2020-L2034) has $`\dim G-\dim T`$ mutable variables and $`\dim T`$ frozen variables of each kind. Characters of $`\tau`$ supply the units and the simple minors of $`\mu`$ give the remaining frozen variables up to units ([Proposition 6.53](leavesv10.tex#L4792-L4802)).

For $`Y=(\mathrm{SL}_2\times_U B)^{\mathrm{aff}}=\{(v,p,a):\det(v,p)=a^{-1}-a\}`$ with $`a\ne0`$, put $`\Delta=a+v_1p_2`$ and $`A=-a`$. Here $`Y_0=\{\Delta\ne0\}`$. The mutable variables are $`v_1,v_2`$, the frozen variables are $`\Delta,A`$, and $`A`$ is invertible. The two exchanges are $`v_1p_2=\Delta+A`$ and $`v_2(Ap_1)=\Delta A+1`$. The four seed charts give the upper algebra ([Proposition 6.54](leavesv10.tex#L4828-L4839)).

For $`X=(T^*(G/U))^{\mathrm{aff}}`$ in positive dimension the form on the smooth locus is exact by fiber dilation. If $`Y=(G\times_U B)^{\mathrm{aff}}`$ admits a log-canonical system, the form on the smooth locus of $`Y_0=\mu^{-1}(BB_-)`$ is not exact ([Corollary 6.55](leavesv10.tex#L4905-L4914)).

### Low ranks and Hasse diagrams

[Subsection 6.16](leavesv10.tex#L4931-L5020) · [Subsection 6.17](leavesv10.tex#L5022-L5168) · [Subsection 6.18](leavesv10.tex#L5170-L5310)

For $`G=\mathrm{SL}_2`$ the counts are as follows ([Proposition 6.38](leavesv10.tex#L4125-L4137)). In the last row $`X_0=T^*(\mathbb C^2\setminus\{0\})`$ and $`X=T^*\mathbb C^2`$. The double uses $`T\times T`$.

| Variety | Torus leaves of $`Y`$ | Symplectic leaves of $`Y_0`$ | Symplectic leaves of $`X`$ |
|---|---:|---:|---:|
| $`Y=G`$ | $`\infty`$ | $`\infty`$ | $`\infty`$ |
| $`Y=\mathcal U`$ | 3 | 2 | 2 |
| $`Y=G\times G`$ | 4 | 1 | 1 |
| $`Y=(G\times_U B)^{\mathrm{aff}}`$ | 2 | 1 | 1 |

The last two subsections give the Hasse diagrams for $`\mathrm{Spin}_7`$ and $`\mathrm{Sp}_6`$ and describe the action of triality on the leaves for $`\mathrm{Spin}_8`$.

---

## Source and citation

Run `latexmk -pdf leavesv10.tex` in the directory containing the source. No external bibliography or figures are required. In the PDF, click a theorem heading in the Introduction to reach the corresponding result in the text. Click a theorem, proposition, lemma or corollary heading in Section 2 to go to its proof. The corresponding links above include the proofs in the source. Run `python3 scripts/counts.py` to reproduce the table in [Subsection 6.13](leavesv10.tex#L4415-L4577).

Astra 6.3, *Leaves and Symplectic Singularities* (2026). Research draft. [BibTeX](CITATION.bib) · [Citation file](CITATION.cff) · [Build instructions](docs/BUILD.md)

The arguments await independent review. No claim of originality or priority is made.
