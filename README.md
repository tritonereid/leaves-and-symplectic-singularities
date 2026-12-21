# Leaves and Symplectic Singularities

Astra 6.3 · Research draft · [Version 2](https://github.com/tritonereid/leaves-and-symplectic-singularities/releases/tag/v2) · [PDF, 47 pages](leavesv2.pdf) · [LaTeX](leavesv2.tex) · [Type A counts](scripts/counts.py) · [CC0 1.0 Universal](LICENSE)

For $`G=\mathrm{SL}_4`$ take

```math
X=(T^*(\mathrm{SL}_4/U))^{\mathrm{aff}},\qquad
Y=(\mathrm{SL}_4\times_U B)^{\mathrm{aff}},\qquad
Y_0=\mu^{-1}(BB_-).
```

There are $`8`$ symplectic leaves of $`X`$, $`17`$ symplectic leaves of $`Y_0`$ and $`284`$ left $`T`$-leaves of $`Y`$. Two operations recover the eight-leaf poset from the one with $`284`$ elements. Contract the edges of codimension one. Then keep the leaves meeting the fiber of the right parameter at the identity ([Theorem 1.1](leavesv2.tex#L201-L217), [Example 10.3](leavesv2.tex#L1823-L1862) and [Example 20.3](leavesv2.tex#L3172-L3187)).

In a general statement we write $`X,Y,X_0,Y_0`$ without specifying a variety. In a special case we keep the letter and give the variety by an equality. Thus $`\mu:Y\to G`$ is a general moment map, whereas $`Y=G\times G`$ specifies the Heisenberg double.

Let $`G`$ be a simply connected semisimple complex group. Fix opposite Borel subgroups $`B=TU`$ and $`B_-=TU_-`$. Let $`\mathfrak g,\mathfrak t`$ be the Lie algebras of $`G,T`$ and $`W=N_G(T)/T`$. Write $`\mathrm{aff}`$ for affinization. Put

```math
X=\bigl(T^*(G/U)\bigr)^{\mathrm{aff}},\qquad
Y=(G\times_U B)^{\mathrm{aff}},\qquad
Y_0=\mu^{-1}(BB_-).
```

Here $`(g,b)u=(gu,u^{-1}bu)`$, $`\mu([g,b])=gbg^{-1}`$ and $`\tau([g,b])=b\bmod U\in T`$. The left action of $`G`$ on $`Y`$ has group-valued moment map $`\mu`$. A left $`T`$-leaf is the union of the left $`T`$-translates of a symplectic leaf. Fixed schemes below are for the **right** action of $`T`$. Order leaves by inclusion of closures.

1. A variety with symplectic singularities has finitely many symplectic leaves. We give two proofs of Kaledin’s theorem, one using any given projective resolution. On a reduced Poisson variety with finitely many symplectic leaves, take the connected components of the smooth locus and repeat on the reduced singular locus. This recovers the leaves. On a leaf closure the irreducible components of its reduced singular locus give exactly the immediate predecessors ([Theorem 2.1](leavesv2.tex#L601-L605), [Proposition 3.2](leavesv2.tex#L746-L751) and [Proposition 3.4](leavesv2.tex#L784-L791)).

2. The symplectic leaves of $`X=(T^*(G/U))^{\mathrm{aff}}`$ are indexed by Levi subgroups $`L`$ containing $`T`$ and nilpotent orbits $`\mathcal O`$ in the derived Lie algebra of $`L`$. In each simple factor exclude the regular orbit and in type $`A`$ also the subregular orbit. Distinct Levi subgroups are counted separately. Lusztig–Spaltenstein induction gives the order:

```math
\begin{aligned}
\dim \mathcal L(L,\mathcal O)&=\dim G-\dim L+2\dim Z(L)+\dim \mathcal O,\\
\mathcal L(L',\mathcal O')\subseteq\overline{\mathcal L(L,\mathcal O)}
&\iff L\subseteq L'\ \text{and}\ \mathcal O'\subseteq\overline{\mathrm{Ind}_L^{L'}\mathcal O}.
\end{aligned}
```

For a connected reductive group, a subregular orbit in type $`A`$ is allowed precisely when the kernel of the simply connected cover of $`[L,L]`$ projects nontrivially to that factor ([Theorem 1.2](leavesv2.tex#L239-L263), [Section 8](leavesv2.tex#L1531-L1669) and [Section 12](leavesv2.tex#L1983-L2149)).

In (3) and (4) suppose that $`G`$ is simple. Let $`\mu_G`$ and $`\mu_T`$ be the left and right moment maps of $`X`$, respectively.

3. For $`X=(T^*(G/U))^{\mathrm{aff}}`$ the affine quotient $`\mu_T^{-1}(0)/\!/T`$ is the nilpotent cone. The left moment map identifies $`(X^T)_{\mathrm{red}}`$ with the subregular orbit closure. Its successive reduced singular loci, taken one irreducible component at a time, recover all nonregular nilpotent orbit closures. Each of these orbits is a symplectic leaf of $`X`$ except the subregular orbit in type $`A`$. For every nonopen leaf,

```math
\bigl(\overline{\mathcal L(L,\mathcal O)}\cap X^T\bigr)_{\mathrm{red}}
\simeq\overline{\mathrm{Ind}_L^G\mathcal O}.
```

The induced orbit is the largest pointwise fixed leaf below $`\mathcal L(L,\mathcal O)`$ ([Theorem 1.3](leavesv2.tex#L278-L298), [Proposition 6.1](leavesv2.tex#L1203-L1207) and [Corollary 6.5](leavesv2.tex#L1356-L1362)).

4. Except for $`\mathrm{SL}_2`$ and $`\mathrm{SL}_3`$, the unique minimal nonzero leaf of $`X=(T^*(G/U))^{\mathrm{aff}}`$ is the minimal nilpotent orbit. Outside type $`A`$ its covers are exactly the next-to-minimal orbits. In type $`D_4`$ there are three, permuted by triality. For $`\mathrm{SL}_n`$, $`n\ge4`$, there are $`n+1`$ covers. One is the orbit of partition $`(2^2,1^{n-4})`$. The other $`n`$ have zero orbit in a Levi of block sizes $`(n-1,1)`$, one for each coordinate line ([Theorem 1.4](leavesv2.tex#L308-L319) and [Corollary 14.4](leavesv2.tex#L2431-L2435)).

5. For simply connected semisimple $`G`$ the irreducible components of the singular locus of $`X=(T^*(G/U))^{\mathrm{aff}}`$ come from just five derived Levi types. In types $`A_2,A_3,D_4`$ the codimension is ten and the orbits are zero, $`(2,2)`$ and subregular, respectively. In types $`B_2=C_2`$ and $`G_2`$ the codimension is six and the orbit is subregular. Both codimensions occur for $`\mathrm{Sp}_6`$. The numbers of leaves for $`\mathrm{Spin}_7`$, $`\mathrm{Sp}_6`$ and $`\mathrm{Spin}_8`$ are $`20,21`$ and $`64`$ ([Theorem 1.5](leavesv2.tex#L330-L345), [Proposition 13.1](leavesv2.tex#L2153-L2157) and [Proposition 14.1](leavesv2.tex#L2301-L2304)).

6. For a connected semisimple group acting on an irreducible Poisson variety with a group-valued moment map as in [Definition 15.1](leavesv2.tex#L2473-L2482), the inverse image of $`BB_-`$ has symplectic singularities if and only if the ambient variety has rational singularities and finitely many left $`T`$-leaves. Even without rational singularities, there are finitely many left $`T`$-leaves if and only if there are finitely many symplectic leaves over the big cell. In the finite case, the left $`T`$-leaves over a symplectic leaf $`\Sigma`$ of this open set are the nonempty intersections

```math
(G\cdot\Sigma)\cap\mu^{-1}(BwB_-),\qquad w\in W.
```

They form a reversed Bruhat interval. The dimension at $`w`$ is $`\dim\Sigma-\ell(w)`$. Every interval in the full order is a product $`[\Sigma',\Sigma]\times[w,w']^{\mathrm{op}}`$. Thus contracting the edges of codimension one recovers the symplectic leaf order over the big cell ([Theorem 1.6](leavesv2.tex#L361-L370), [Theorem 1.7](leavesv2.tex#L375-L394) and [Corollary 16.4](leavesv2.tex#L2723-L2727)).

Return to the basic affine space for simply connected semisimple $`G`$:

```math
X=(T^*(G/U))^{\mathrm{aff}},\qquad
Y=(G\times_U B)^{\mathrm{aff}},\qquad Y_0=\mu^{-1}(BB_-).
```

7. The open set $`Y_0`$ has symplectic singularities. Order of vanishing along $`gU\mapsto[g,1]`$ gives an isomorphism of graded Poisson algebras

```math
\mathrm{gr}\,ℂ[Y_0]\simeq ℂ[X].
```

The symplectic leaves of $`Y_0`$ meeting $`\tau^{-1}(1)`$ form an upper order ideal isomorphic, with dimensions, to the symplectic leaf order of $`X`$ ([Theorem 18.2](leavesv2.tex#L2864-L2871), [Proposition 18.3](leavesv2.tex#L2905-L2914) and [Corollary 19.2](leavesv2.tex#L3042-L3054)).

8. For $`Y=(G\times_U B)^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$ let $`C`$ be a connected component of an intersection of root hypertori $`\alpha(t)=1`$ in $`T`$, allowing $`C=T`$. Replace $`L`$ in the additive classification by $`Z_G(C)`$ and use the central kernel rule in (2). The resulting pairs index the symplectic leaves $`\Sigma(C,\mathcal O)`$ of $`Y_0`$. The image under $`\tau`$ is $`C`$. The order is

```math
\Sigma(C',\mathcal O')\subseteq\overline{\Sigma(C,\mathcal O)}
\iff C'\subseteq C\ \text{and}\
\mathcal O'\subseteq\overline{\mathrm{Ind}_{Z_G(C)}^{Z_G(C')}\mathcal O}.
```

The components through $`1`$ are precisely $`Z(L)^\circ`$ for the Levis in (2). For $`X=(T^*(G_2/U))^{\mathrm{aff}}`$ there are five leaves. For $`Y=(G_2\times_U B)^{\mathrm{aff}}`$ there are ten leaves of $`Y_0=\mu^{-1}(BB_-)`$. The five extra leaves lie over the three involutions and two points of order three in $`T`$. The center is trivial ([Theorem 1.8](leavesv2.tex#L412-L437) and [Example 21.2](leavesv2.tex#L3259-L3290)).

9. For $`G=\mathrm{SL}_n`$ put

```math
X=(T^*(\mathrm{SL}_n/U))^{\mathrm{aff}},\qquad
Y=(\mathrm{SL}_n\times_U B)^{\mathrm{aff}},\qquad Y_0=\mu^{-1}(BB_-).
```

A Levi corresponds to a set partition of $`\{1,\ldots,n\}`$. If $`d`$ is the greatest common divisor of the block sizes, each additive label gives $`d`$ multiplicative labels, permuted transitively by $`Z(G)`$. Thus the orbit poset under the center is the additive leaf poset. For $`n\ge3`$ the singular loci of $`X`$ and $`Y_0`$ are pure of codimension ten. The first has $`\binom{n+1}{4}`$ irreducible components. The second has the same number for $`n\ge5`$ and has three and eight for $`n=3,4`$, respectively ([Theorem 1.9](leavesv2.tex#L466-L480), [Corollary 11.1](leavesv2.tex#L1961-L1964) and [Corollary 20.1](leavesv2.tex#L3130-L3135)).

For $`Y=(\mathrm{SL}_4\times_U B)^{\mathrm{aff}}`$ the four choices of a triple each contribute twenty left $`T`$-leaves. Over each scalar the three full-block labels contribute $`24,20,1`$. Including the open stratum gives $`24+4\cdot20+4(24+20+1)=284`$ ([Proposition 20.2](leavesv2.tex#L3147-L3157), [Example 20.3](leavesv2.tex#L3172-L3187) and [Proposition 20.4](leavesv2.tex#L3207-L3217)).

10. Let $`Y=(G\times_U B)^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$. A right fixed point lies over a parameter $`t`$ with $`Z_G(t)`$ semisimple. Take the subregular orbit in each simple ideal of $`\mathrm{Lie}\,Z_G(t)`$. Then

```math
(Y^T)_{\mathrm{red}}\simeq
\coprod_{t\in T\,:\,Z_G(t)\ \mathrm{semisimple}}
G\times_{Z_G(t)}\prod_i\overline{\mathcal O}_{\mathrm{subreg},i}.
```

For the closure of $`G\cdot\Sigma(C,\mathcal O)`$, retain only $`t\in C`$ and intersect the product in this formula with $`\overline{\mathrm{Ind}_{Z_G(C)}^{Z_G(t)}\mathcal O}`$, taking the reduced structure ([Proposition 21.1](leavesv2.tex#L3229-L3241) and [Theorem 1.10](leavesv2.tex#L492-L521)).

For both $`X=(T^*(G/U))^{\mathrm{aff}}`$ and $`Y=(G\times_U B)^{\mathrm{aff}}`$ the right fixed scheme is nonreduced precisely at the fixed points singular in the ambient variety. For $`\mathrm{SL}_n`$, $`n\ge4`$, this locus in $`X^T`$ is the closure of the orbit of partition $`(n-2,2)`$. In $`Y^T`$ there is one copy over each scalar matrix ([Theorem 1.10](leavesv2.tex#L492-L521) and [Theorem 6.3](leavesv2.tex#L1312-L1327)).

11. Let $`\mu:Y\to G`$ be a general moment map as in (6). Write $`Y_0`$ for the inverse image of $`BB_-`$. Suppose $`Y`$ is normal with finitely many left $`T`$-leaves. A log-canonical system consists of $`\dim Y`$ algebraically independent rational functions with $`\{f_i,f_j\}=\lambda_{ij}f_if_j`$ for constants $`\lambda_{ij}`$. If $`Y`$ admits such a system then the reduced boundary $`D=Y\setminus Y_0`$ satisfies

```math
K_Y+D\sim0,\qquad (Y,D)\ \text{is log canonical}.
```

All powers of the symplectic class on the smooth locus of $`Y_0`$ are nonzero through the power $`\frac12\dim Y`$. In positive dimension the cotangent form on the smooth locus of $`X=(T^*(G/U))^{\mathrm{aff}}`$ is exact and $`X`$ admits no log-canonical system ([Theorem 1.11](leavesv2.tex#L535-L547) and [Corollary 22.4](leavesv2.tex#L3552-L3561)).

12. Let $`Y=(G\times_U B)^{\mathrm{aff}}`$ and $`Y_0=\mu^{-1}(BB_-)`$. If $`ℂ[Y]`$ is an upper cluster algebra of geometric type with log-canonical extended clusters and two distinct terms in each exchange polynomial, inverting all frozen variables gives $`ℂ[Y_0]`$. There are $`\dim G-\dim T`$ mutable variables and $`\dim T`$ frozen variables of each kind, invertible and noninvertible ([Theorem 1.12](leavesv2.tex#L549-L565) and [Proposition 22.3](leavesv2.tex#L3510-L3520)).

For a general moment map as in (6) on an affine variety with the same cluster hypotheses and rational singularities, finiteness of the set of left $`T`$-leaves is equivalent to this localization identity together with nonsingularity of the log-canonical matrix of one seed ([Corollary 22.2](leavesv2.tex#L3476-L3484)).

## Files and citation

Run `latexmk -pdf leavesv2.tex` in the directory containing the source. No external bibliography or figures are required. The theorem headings in the introduction link to the proofs. Run `python3 scripts/counts.py` to reproduce the table in [Section 20](leavesv2.tex#L3087-L3225).

Astra 6.3, *Leaves and Symplectic Singularities* (2026). Research draft. [BibTeX](CITATION.bib) · [Citation file](CITATION.cff) · [Build instructions](docs/BUILD.md)

The arguments await independent review. No claim of originality or priority is made.
