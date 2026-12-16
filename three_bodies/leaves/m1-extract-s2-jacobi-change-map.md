# m1-extract-s2-jacobi-change-map: mechanical micro-ledger for child s2-jacobi-change-map under parent S2

Date: 2026-12-14. This is the Extract step for child `s2-jacobi-change-map` of parent `S2`
(`LEAF_B.md` row `S2`: "Compact encounters and transfers"). It is read-only: no existing
leaf, program or ledger is edited, and no proof program is written. It splits the child's
claim into one-step obligations whose step is exact algebra, order, substitution, or
quotient/remainder, and lists every excluded piece with the trigger that makes it
ineligible. Nothing here closes `S2`. `strict_closed = false`.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [`s2-jacobi-change-map.md`](s2-jacobi-change-map.md) and [`s2-jacobi-change-map.totum.py`](s2-jacobi-change-map.totum.py) | **read in full**; the child under extraction |
| [`LEAF_B.md`](../../LEAF_B.md), row `S2` (line 108) and the `S2` subtree row (line 38) | **read**; the parent claim |
| [`m1-extract-s2.md`](m1-extract-s2.md), rows `S2-15` to `S2-19` and dropped piece `D15` | **read in full**; the directly linked dependency ledger, whose five coarse rows this file refines |
| [`m1-micro-inventory.md`](m1-micro-inventory.md), `S2` section (11 non-strict children) | **read**; records the child as non-strict |
| `K3-K4-MICRO-LEDGER.md`, `m1-extract-s1-far-gaps-and-pair-identity.md` | **read** for the ledger format and the meanings of `A06`/`A15` |

Whittaker, Szebehely, and notes 107 and 92 are **not read**; the child says nothing rests
on them. The child's `three_bodies/b_anypair.totum.py` "Jacobi" search is a repository
search, not a mathematical source. No float run is used below. Every number here is exact.

The existing program was run read-only: `uv run totum
three_bodies/leaves/s2-jacobi-change-map.totum.py` reports `ok (11 theorems; resting 6 on
assumptions)`. The identities below are the ones it checks; their single-step descriptions
were also re-expanded exactly to state the cancellations. That expansion is bookkeeping for
the table, not a proof program and not evidence for any non-algebraic claim.

## 1. The exact remaining claim of the child

The child is the exact algebra of the change of Jacobi variables `(i,j;k) -> (i,k;j)`. Its
own status line says "proved, with the joins by reading listed below", and section 6 lists
what is not shown. The claim to split, with the read joins separated out, is:

> **S2J.** With masses `m_i,m_j,m_k > 0`, `kappa = m_i+m_j`, `kappa' = m_i+m_k`,
> `M = m_i+m_j+m_k`, and the two pair charts
> `q = x_j-x_i`, `Y = x_k-(m_i x_i+m_j x_j)/kappa` and
> `q' = x_k-x_i`, `Y' = x_j-(m_i x_i+m_k x_k)/kappa'`:
> **(a)** the map is `q' = Y+(m_j/kappa)q`, `Y' = (m_i M/(kappa kappa'))q-(m_k/kappa')Y`,
> i.e. `(q',Y') = A(q,Y)` with `A=[[a,1],[b,-c]]`;
> **(b)** `det A = -1`, `A` is invertible over the rationals, and `A^{-1}=[[c,1],[b,-a]]`;
> **(c)** the third gap is `x_k-x_j = Y-(m_i/kappa)q`;
> **(d)** the weighted form is carried, `n q^2+f Y^2 = n' q'^2+f' Y'^2`, equivalently
> `A^T W' A = W` entry by entry;
> **(e)** with the centre of mass at rest, the position formulas hold and
> `sum m x^2 = n q^2+f Y^2`;
> **(f)** the transfer is an isometry of the two weighted norms, and in the Euclidean norm
> has operator norm `sigma_1(A)`, with `sigma_1^2+sigma_2^2=F^2`, `sigma_1 sigma_2=1`,
> `F^2=1+a^2+b^2+c^2`, and the mass-free bound `sigma_1 <= phi` from `F^2 <= 3`.

Pieces (a) to (e) and the algebraic core of (f) are eligible below. The vector, dynamical,
spectral and numerical readings that (f) and the chart-to-flow uses need are in DROPPED.
The parent ledger's `D15` already marks the same boundary at coarser grain; the rows here
split `S2-15` to `S2-19` into single steps and keep only their scalar algebra.

## 2. Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar hypotheses and whose one step is finite algebra, order, substitution, or
quotient/remainder, with no cited source, no unproved read-only join, no external analysis,
no numerical evidence, and no use of `A06` (FTC 2), `A15` (symbolic trigonometry), or
wave-integral composition. A physical or geometric reading is never written as a hypothesis:
where the child reads one, only the pure scalar statement it would justify is kept and the
reading is in DROPPED. No row assumes its own conclusion.

Legend: **CHECKED** = an existing theorem of the child program checks exactly this row.
**ROUTE** = the row is elementary and totum's `show`/`exact` can carry it, but the
program has no separate theorem for it (it is a division, a specialization, a matrix
product, or a linear solve behind a checked cleared form).

## 3. Notation

`m_i,m_j,m_k > 0`; `kappa=m_i+m_j`; `kappa'=m_i+m_k`; `M=m_i+m_j+m_k`. Work on one
Cartesian component: `x_i,x_j,x_k` are real scalars, and
`q=x_j-x_i`, `Y=x_k-(m_i x_i+m_j x_j)/kappa`, `q'=x_k-x_i`,
`Y'=x_j-(m_i x_i+m_k x_k)/kappa'`. Put `a=m_j/kappa`, `b=m_i M/(kappa kappa')`,
`c=m_k/kappa'`, `n=m_i m_j/kappa`, `f=kappa m_k/M`, `n'=m_i m_k/kappa'`,
`f'=kappa' m_j/M`, `A=[[a,1],[b,-c]]`, `B=[[c,1],[b,-a]]`, `F^2=1+a^2+b^2+c^2`.

## 4. Eligible ledger (S2J-01 to S2J-30, dependency order)

| id | exact hypotheses | exact conclusion | one proof step | deps | status |
| --- | --- | --- | --- | --- | --- |
| S2J-01 | `kappa=m_i+m_j`; `q=x_j-x_i`; `Y=x_k-(m_i x_i+m_j x_j)/kappa`; `r` real; `x_i^+=x_i+r`, `x_j^+=x_j+r`, `x_k^+=x_k+r` | `x_j^+-x_i^+=q` and `x_k^+-(m_i x_i^++m_j x_j^+)/kappa=Y` | substitute the shifted positions; the common `r` cancels in the difference, and the weighted numerator shifts by `(m_i+m_j)r=kappa r`, which divides out | none | ROUTE |
| S2J-02 | `kappa=m_i+m_j`, `kappa'=m_i+m_k`, `M=m_i+m_j+m_k` | `m_i M+m_j m_k=kappa kappa'` | expand both sides to `m_i^2+m_i m_j+m_i m_k+m_j m_k` | none | CHECKED `the_two_products_agree` |
| S2J-03 | Notation; `q'=x_k-x_i` | `kappa q'=kappa Y+m_j q` | rewrite `kappa Y=kappa x_k-m_i x_i-m_j x_j`; add `m_j(x_j-x_i)`; collect to `kappa x_k-(m_i+m_j)x_i=kappa(x_k-x_i)` | none | CHECKED `q_prime_is_Y_plus_q_part` |
| S2J-04 | S2J-03; `kappa>0` | `q'=Y+(m_j/kappa)q` | divide S2J-03 by `kappa` | S2J-03 | ROUTE |
| S2J-05 | Notation; `kappa' Y'=kappa' x_j-m_i x_i-m_k x_k`; `kappa Y=kappa x_k-m_i x_i-m_j x_j` | `kappa kappa' Y'=m_i M q-m_k kappa Y` | expand both sides; the `x_i` and `x_k` coefficients vanish, and the `x_j` coefficient is `kappa kappa'-m_i M-m_j m_k=0` by S2J-02 | S2J-02 | CHECKED `Y_prime_is_the_stated_combination` |
| S2J-06 | S2J-05; `kappa>0`, `kappa'>0` | `Y'=(m_i M/(kappa kappa'))q-(m_k/kappa')Y` | divide S2J-05 by `kappa kappa'`; use `kappa Y` for the second term | S2J-05 | ROUTE |
| S2J-07 | Notation; S2J-02 | `a c+b=1` | `a c+b=(m_j m_k+m_i M)/(kappa kappa')=(kappa kappa')/(kappa kappa')=1` | S2J-02 | ROUTE |
| S2J-08 | Notation; S2J-07; `A=[[a,1],[b,-c]]` | `det A=a(-c)-1*b=-1` | `det A=-(ac+b)=-1` by S2J-07 | S2J-07 | CHECKED `the_determinant_is_minus_one` |
| S2J-09 | S2J-07; `B=[[c,1],[b,-a]]` | `A B=B A=I_2` | multiply out: `AB=[[ac+b,0],[0,b+ac]]=(ac+b)I`, and likewise `BA`; use `ac+b=1` | S2J-07 | ROUTE |
| S2J-10 | S2J-09; `A,B` as above | every prescribed `(q',Y')` has exactly one preimage `(q,Y)`, namely `B(q',Y')^T`; the 2x2 map is a bijection over `R` (over `Q` for rational masses) | apply `B` on the left of `A(q,Y)^T=(q',Y')^T` and use `BA=AB=I` | S2J-09 | ROUTE |
| S2J-11 | Notation; `kappa Y=kappa x_k-m_i x_i-m_j x_j`; `q=x_j-x_i` | `kappa(x_k-x_j)=kappa Y-m_i q` | subtract `m_i(x_j-x_i)` from `kappa Y`: `kappa x_k-m_i x_i-m_j x_j-m_i x_j+m_i x_i=kappa x_k-(m_i+m_j)x_j` | none | CHECKED `the_third_gap_formula` |
| S2J-12 | S2J-11; `kappa>0` | `x_k-x_j=Y-(m_i/kappa)q` | divide S2J-11 by `kappa` | S2J-11 | ROUTE |
| S2J-13 | Notation | `n' a^2+f' b^2=n` | substitute; common denominator `kappa^2 kappa'`; numerator `m_i m_j(m_k m_j+m_i M)=m_i m_j kappa kappa'` by S2J-02 | S2J-02 | CHECKED `the_weights_satisfy_the_matrix_identity` (e11) |
| S2J-14 | Notation | `n' a-f' b c=0` | substitute: `n'a=m_i m_k m_j/(kappa kappa')` and `f'bc=m_j m_i m_k/(kappa kappa')`; they are equal | none | CHECKED `the_weights_satisfy_the_matrix_identity` (e12) |
| S2J-15 | Notation; S2J-02 | `n'+f' c^2=f` | combine over `M kappa'`: numerator `m_k(m_i M+m_j m_k)=m_k kappa kappa'` by S2J-02, then cancel `kappa'` | S2J-02 | CHECKED `the_weights_satisfy_the_matrix_identity` (e22) |
| S2J-16 | Notation; S2J-13, S2J-14, S2J-15; `q'=a q+Y`, `Y'=b q-cY` | `n q^2+f Y^2=n' q'^2+f' Y'^2` | substitute `q',Y'`; the `q^2`, `qY`, `Y^2` coefficients of the difference are `e11-n=0`, `2e12=0`, `e22-f=0` | S2J-13..15 | CHECKED `the_metric_is_carried` |
| S2J-17 | `m_i x_i+m_j x_j+m_k x_k=0`; `kappa=m_i+m_j`; `M=kappa+m_k`; `kappa Y=kappa x_k-(m_i x_i+m_j x_j)` | `M x_k=kappa Y` | replace `m_i x_i+m_j x_j` by `-m_k x_k`: `kappa Y=kappa x_k+m_k x_k=M x_k` | none | ROUTE |
| S2J-18 | S2J-17; `kappa>0`; `c_0=(m_i x_i+m_j x_j)/kappa` | `c_0=-m_k Y/M` | `kappa c_0=m_i x_i+m_j x_j=-m_k x_k=-m_k kappa Y/M`; divide by `kappa` | S2J-17 | ROUTE |
| S2J-19 | `m_i x_i+m_j x_j+m_k x_k=0`; `q=x_j-x_i`; S2J-18; `c_0` as above | `x_i=c_0-(m_j/kappa)q` | write `m_i x_i+m_j x_j=m_i x_i+m_j(x_i+q)=kappa x_i+m_j q=kappa c_0`; solve for `x_i` | S2J-18 | ROUTE |
| S2J-20 | S2J-19; `q=x_j-x_i` | `x_j=c_0+(m_i/kappa)q` | `x_j=x_i+q=c_0-(m_j/kappa)q+q=c_0+(1-m_j/kappa)q` and `1-m_j/kappa=m_i/kappa` | S2J-19 | ROUTE |
| S2J-21 | Notation; S2J-17..20, i.e. `x_k=kappa Y/M`, `c_0=-m_k Y/M`, `x_i=c_0-(m_j/kappa)q`, `x_j=c_0+(m_i/kappa)q` | `m_i x_i^2+m_j x_j^2+m_k x_k^2=n q^2+f Y^2` | substitute the four position formulas, expand; the `qY` terms cancel and the `q^2`, `Y^2` coefficients are `n`, `f` | S2J-17..20 | CHECKED `inertia_is_the_weighted_square` |
| S2J-22 | Notation | `a<1` | `1-a=m_i/(m_i+m_j)>0` | none | CHECKED `the_entries_lie_in_the_unit_interval` |
| S2J-23 | Notation | `c<1` | `1-c=m_i/(m_i+m_k)>0` | none | CHECKED `the_entries_lie_in_the_unit_interval` |
| S2J-24 | Notation; S2J-02 | `b<1` | `kappa kappa'-m_i M=m_j m_k>0`, so `m_i M<kappa kappa'`; divide by `kappa kappa'>0` | S2J-02 | CHECKED `the_entries_lie_in_the_unit_interval` |
| S2J-25 | Notation | `0<b` | `m_i>0`, `M>0`, `kappa>0`, `kappa'>0`; a quotient of positive factors is positive | none | CHECKED `the_entries_lie_in_the_unit_interval` |
| S2J-26 | `a,b,c,d,lam` real; `A=[[a,b],[c,d]]`; `g11=a^2+c^2`, `g12=ab+cd`, `g22=b^2+d^2`; `F2=a^2+b^2+c^2+d^2`; `det=ad-bc` | `(g11-lam)(g22-lam)-g12^2=lam^2-F2 lam+det^2` | expand both sides and collect in `lam` | none | CHECKED `the_characteristic_polynomial_of_the_gram_matrix` |
| S2J-27 | S2J-26; `A=[[a,1],[b,-c]]`; `F^2=1+a^2+b^2+c^2`; `det A=-1` (S2J-08) | `det(A^T A-lam I)=lam^2-F^2 lam+1` | specialize S2J-26 at `(a,b,c,d)=(a,1,b,-c)`; `F2` becomes `F^2`, `det^2` becomes `1` | S2J-26, S2J-08 | ROUTE |
| S2J-28 | Notation | `a^2+b^2+c^2<=2` (indeed `<2`) | clear denominators: `2-(a^2+b^2+c^2)=m_i P/((m_i+m_j)^2(m_i+m_k)^2)` with `P=m_i^3+2m_i^2m_j+2m_i^2m_k+6m_i m_j m_k+2m_j^2m_k+2m_j m_k^2`; every coefficient of `P` is positive and `m_i>0` | none | CHECKED `the_frobenius_square_is_at_most_three` |
| S2J-29 | S2J-28; `F^2=1+a^2+b^2+c^2` | `F^2<=3` | add `1` to both sides of S2J-28 | S2J-28 | ROUTE |
| S2J-30 | `lam,F` real; `lam>0`; `lam^2-F lam+1=0`; `F<=3` | `lam^2-3lam+1<=0` | `lam^2-3lam+1=(lam^2-F lam+1)+lam(F-3)=lam(F-3)<=0` | none | ROUTE |

Rows S2J-22 to S2J-25 are auxiliary order facts checked in the same program; the child
text does not use them, so they are listed but supply no step of the claim.

## 5. Coverage of every case of the child's claim

| case of S2J | eligible rows | dropped rows | what is complete |
| --- | --- | --- | --- |
| Setting: `q,Y` are differences; shift of origin | S2J-01 | DJ-14 | scalar substitution complete; the physical "centre of mass" reading is dropped |
| (a) `q'=Y+(m_j/kappa)q` | S2J-03, S2J-04 | DJ-01, DJ-19 | one scalar component complete |
| (a) `Y'=(m_i M/(kappa kappa'))q-(m_k/kappa')Y` | S2J-02, S2J-05, S2J-06 | DJ-01 | one scalar component complete |
| (a) matrix `A` and "same `A` on each Cartesian component" | S2J-08, S2J-09 | DJ-02 | the 2x2 matrix over `Q(m)` is complete; the `A (x) I_d` reading is dropped |
| (b) `det A=-1` | S2J-07, S2J-08 | none | complete |
| (b) `A^{-1}=[[c,1],[b,-a]]`, invertible over `Q` | S2J-09, S2J-10 | DJ-15 | complete as a 2x2 statement |
| (c) third gap scalar difference | S2J-11, S2J-12 | DJ-01, DJ-19 | complete; the norm identification `r_jk=|...|` is dropped |
| (d) weighted form carried, scalar | S2J-13..S2J-16 | DJ-05 | complete as a quadratic-form identity |
| (d) matrix form `A^T W' A=W` | S2J-13, S2J-14, S2J-15 | none | complete entry by entry |
| kinetic energy `2T` carried | none | DJ-04 | dropped (differentiation reading) |
| (e) position formulas from COM at rest | S2J-17, S2J-18, S2J-19, S2J-20 | DJ-14 | linear solve complete given the COM equation |
| (e) `sum m x^2=n q^2+f Y^2` | S2J-21 | DJ-14 | complete given the position formulas |
| angular momentum `L'=L` | none | DJ-03 | dropped (vector, cross product, by hand) |
| weighted norm: quadratic identity | S2J-16 | DJ-05 | identity eligible; "operator norm exactly 1" is a reading |
| weighted norm: enclosure width exactly `w` | none | DJ-11, DJ-13 | dropped (enclosure/structural statement) |
| Euclidean norm `=sigma_1` | none | DJ-06 | dropped (spectral theory) |
| `sigma_1^2+sigma_2^2=F^2`, `sigma_1 sigma_2=1` | S2J-26, S2J-27 | DJ-07 | the polynomial identity is eligible; the singular-value reading is dropped |
| `F^2=1+a^2+b^2+c^2`, char polynomial | S2J-26, S2J-27 | DJ-07 | complete as algebra |
| `F^2<=3` (`a^2+b^2+c^2<=2`) | S2J-28, S2J-29 | none | complete as order |
| `sigma_1<=phi` mass-free bound | S2J-30 (only `lam^2-3lam+1<=0`) | DJ-08 | the final extraction of `phi` is dropped |
| sharpness of `phi` | none | DJ-10 | numerical evidence |
| enclosure loss statements, `sqrt(2d)`, `sqrt(max/min)` factors | none | DJ-11, DJ-13 | dropped (external/structural) |
| section 6: position solve; polarisation; angular momentum; norm identification and monotonicity | S2J-17..S2J-21 | DJ-01, DJ-03, DJ-06, DJ-08 | the four listed joins match the dropped rows |
| sources: Whittaker, Szebehely, notes 107, 92; `b_anypair` search | none | DJ-12 | cited sources, not read; nothing rests on them |
| `A06`, `A15`, wave-integral composition | none | DJ-16 | the child has no integral or trigonometric atom |

No case is omitted and no case is in both lists. The union of the eligible rows covers
(a) to (e) and the algebraic core of (f) on one scalar component. Every step that turns
that scalar algebra into a statement about vectors, flows, norms or enclosures is in
DROPPED, so the ledger does not deliver the parent's transfer constant by itself.

## 6. DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| DJ-01 | Scalar-to-vector polarisation: "each identity is on one scalar component; the vector case follows because a quadratic identity in scalars gives the dot-product identity" (child header, section 1, section 6) | unproved read-only join, stated as such in the file. The scalar rows S2J-03 to S2J-16 are kept; the passage to `q.q`, `q.Y`, `Y.Y` is dropped |
| DJ-02 | "The same `A` acts on each Cartesian component, so on `R^d x R^d` it is `A (x) I_d` for `d=2,3`" (section 2) | unproved read-only join: a tensor-product reading, not checked by the program |
| DJ-03 | Angular momentum: `L'=sum W'_{ab}u'_a x u'_b=sum(A^T W'A)_{cd}u_c x u._d=L` (section 4) | the child calls it "by hand"; it uses cross products, the vector join DJ-01, and the matrix identity. A read-only join, not a scalar algebra step |
| DJ-04 | Kinetic energy: "since `A` is constant, `u.'=A u.`, so `2T=n'|q'.|^2+f'|Y'.|^2`" (section 3) | external analysis: differentiating the flow and reading the quadratic form along it. The algebraic identity S2J-16 is kept; the transfer along a motion is dropped |
| DJ-05 | Weighted norm: "section 3 gives `|Au|_{W'}=|u|_W`, so the operator norm is exactly 1" (section 5) | the quadratic-form identity is S2J-16; the operator-norm and isometry language is a functional-analytic reading, and "an enclosure of width `w` has width exactly `w`" is a statement about enclosures, not an algebra row |
| DJ-06 | Euclidean norm: "the norm of `A (x) I_d` is the spectral norm `sigma_1` of `A`" (section 5) | external analysis: identification of a Euclidean operator norm with a singular value of the 2x2 matrix |
| DJ-07 | `A^T A` trace `F^2`, determinant `1`; `sigma_1^2+sigma_2^2=F^2`, `sigma_1 sigma_2=1`, `sigma_1^2=(F^2+sqrt(F^4-4))/2` (section 5) | external spectral theory (singular values and the eigenvalue formula). S2J-26/S2J-27 keep only the checked characteristic-polynomial identity; the singular-value conclusions are dropped |
| DJ-08 | Monotonicity of `sigma_1` in `F^2`, `F^2>=2`, and the step `F^2<=3 => sigma_1<=phi` (section 5, and section 6 "monotonicity ... by hand") | external analysis and a by-hand monotone step resting on DJ-07. S2J-28 to S2J-30 keep only the algebra and order up to `lam^2-3lam+1<=0`; extracting `phi` is dropped |
| DJ-09 | `sigma_1(A^{-1})=sigma_1(A)` via the adjugate of a 2x2 matrix (`det=-1`) (section 5) | external analysis: a singular-value statement about the inverse. The rational inverse itself is eligible (S2J-09, S2J-10) |
| DJ-10 | Sharpness: the float scan reaching `1.61803379` and `1.99999992`, "the bound is the supremum, not attained" (section 5) | numerical evidence; the child itself says "a guess, not proved" |
| DJ-11 | Enclosure use: ball radius `sigma_1 w<=phi w`; coordinate-box conversion with `sqrt(2d)`; comparing `W` and `W'` widths with `sqrt(max(n,f)/min(n,f))` factors (section 5) | external/structural statements about enclosures and coordinate boxes, not algebra rows; they also rest on DJ-05 to DJ-08 |
| DJ-12 | Sources: Whittaker, Szebehely, repo notes 107 and 92; the `b_anypair.totum.py` "Jacobi" search (joins list) | cited sources not read; the child says "nothing here rests on them". The repository search is not a mathematical step |
| DJ-13 | "There is no other loss: the map is exact and linear ... the only loss is the norm change" (section 5) | interpretive claim about enclosure transfer and norm comparison; external to the algebra |
| DJ-14 | "The centre of mass is used only for the moment of inertia"; the physical COM-at-rest reading and "solving is by hand and short" for the position formulas (section 1, section 3, section 6) | structural/geometric input. S2J-17 to S2J-21 take the COM equation `m_i x_i+m_j x_j+m_k x_k=0` as an explicit scalar antecedent and prove only the linear solve and the identity; the physical premise is not proved |
| DJ-15 | "`A^{-1}` ... is the same change with `j` and `k` swapped" (section 2) | definitional relabelling of the reverse chart, not an algebra obligation. The matrix inverse is kept as S2J-09/S2J-10 |
| DJ-16 | `A06` (FTC 2), `A15` (symbolic trigonometry), wave-integral composition | explicitly ineligible by the round rule. This child has no integral or trigonometric atom; nothing here imports them |
| DJ-17 | The status assertion "proved, with the joins by reading" and any claim of closure of `S2` | a status/closure claim, not an implication; this extraction makes no such claim (`strict_closed = false`) |
| DJ-18 | The parent row `S2-17` stated for arbitrary componentwise real vectors | the vector form is DJ-01; only the scalar quadratic identity S2J-16 is eligible |
| DJ-19 | `r_ij=|q|`, `r_ik=|q'|`, `r_jk=|x_k-x_j|=|Y-(m_i/kappa)q|` as norm statements (section 2) | the norm identification is the vector join DJ-01. The scalar difference `x_k-x_j=Y-(m_i/kappa)q` is eligible (S2J-11, S2J-12) |

## 7. Boundary

This is a mechanical decomposition, not a proof of `S2` and not a proof of the child. The
eligible rows prove, on one scalar component, the two chart formulas, the determinant and
rational inverse, the third-gap difference, the weighted quadratic identity and its matrix
entries, the COM linear solve and the inertia identity, and the algebraic facts behind the
norm discussion (`F^2<=3`, the characteristic polynomial, `lam^2-3lam+1<=0`). They do not
prove any statement about vectors, flows, angular momentum, singular values, operator norms,
enclosures, or the golden-ratio transfer constant: those attach the scalar rows to geometry
and analysis through DJ-01 to DJ-11 and DJ-14. The parent ledger's `S2-15` to `S2-19` are the
coarse versions of S2J-03 to S2J-16 and S2J-21; its `D15` agrees with DJ-01, DJ-03, DJ-06 to
DJ-10. Every row above is a single exact implication; every piece that needs a cited source,
an unproved read-only join, external analysis, numerical evidence, or `A06`/`A15`/wave-integral
composition is named in DROPPED. No row is a self-declared strict closure. `--sorries` on
`general_theorem.totum.py` is unchanged by this file.
