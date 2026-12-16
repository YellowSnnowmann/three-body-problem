# b4-a-admission-effective-qe

Node A (admission), inventory residual **a-admission-r6** (a6 / Tarski-Seidenberg),
sharpened. Serves the "effective QE" route of the exact-arithmetic admission tower:
"an effective real quantifier elimination for the parametric-family membership test,
the elementary-decidable fragment beyond the toy a6 formula with its complexity, and
the proof (J4) that a real B-certificate family really is `{x : exists c, phi(x,c)}`
with `phi` polynomial over `Q`." Program: `b4-a-admission-effective-qe.totum.py`.

**Status: proved-conditional; `strict_closed = false`.** This run **corrects a real error**
in the previous version of this leaf and in its base. The previous version restated the
sibling's Lemma K (`b4-a-admission-effective-semialgebraic-qe.md` section 3) as its Lemma Q
and joined it (its J3). **That lemma is false as stated**, and section 3 below refutes it
with an explicit two-point counterexample: the naive projection `{lc_c, disc_c, res_c}` does
**not** cut cells on which the truth of `exists c` is constant. The corrected content:

- **Lemma L** (Fourier–Motzkin, the linear fragment): effective, any number of variables,
  strict and non-strict alike; double-exponential in the number of quantified variables.
  Proved in full by hand (section 2).
- **Refutation** of the naive one-variable projection, with two counterexamples, and the
  exact correction (irreducible factors + derivative-resultants). Proved in full (section 3).
- **Lemma R** (the parametric-linear-block-then-one-variable class): membership decidable by an
  explicit exact procedure; this class **contains the B-certificate family** (its margin atom is
  affine in `m` with coefficient `-2r` in `Q[x][r]`). Proved in full (section 4).
- **Theorem J4-B** and **Theorem J4-C**: the bound-pair family is literally `{x : exists c,
  phi(x,c)}` with `phi` polynomial over `Q`, and its membership is decided by **exact rational
  arithmetic** with no algebraic number. Proved in full (section 5).

The general multi-variable nonlinear QE is a named `sorry` (Tarski–Seidenberg / CAD, quoted
not read), but it is **not needed** for the family class the certificates use: that class is
decided by Lemma R. So the leaf's conclusion (membership decidable for the used family class)
is *proved*; only a strictly larger class needs the quoted theorem.

## Joins made by reading, and sources

No program checks the following. Each is marked **J** and, where load-bearing, its statement
is a named `sorry` in the program.

- **J1.** The set identities of Lemma L (section 2), the two counterexamples (section 3),
  Lemma R (section 4) and Theorems J4-B/J4-C (section 5) are hand proofs over all real inputs.
  The `.totum.py` checks them on exact rational samples only; a sample scan is evidence, not proof.
- **J2.** The general multi-block QE is the sorry `effective_cad_qe`. It is quoted; its sources
  were read only as web-search summaries (2026-12-13), never at source. It is **not** used for
  the B-certificate family.
- **J3.** The identification of the bound-pair family with a node-A certificate family is read
  from `LEAF_B.md` (node A / M1 rows), `B-NONH-AUDIT.md` group 2, and
  `b4-a-admission-tight-invariant-admission.md` (its `K` cut by polynomial atoms `u >= m`).
  A modelling choice, not a machine fact. **This is the only remaining reading join for the
  conclusion.**
- **J4.** The point-sign kernel `a1`-`a4` (the sign of `Q + Q sqrt(s)` and of a general algebraic
  number) is used for the *general* Lemma R (at a point cell, a root of a coefficient or `u`-free
  polynomial) and to evaluate the family formula at a *general algebraic* exact point (a6 cases
  2-3). The **rational** start data of D (LEAF_B.md: exact rational masses, positions, velocities)
  need none of it: for the family the only point cell is `r = |q|`, and the reduced condition
  `2 kappa > |v|^2 r` there is decided by squaring (`4 kappa^2 > |v|^4 |q|^2`), which is Theorem
  J4-C and is pure exact rational arithmetic. `a1`'s own independence theorem is a hand `sorry` in
  its leaf.

| Source | Read status |
| --- | --- |
| `a6-parametric-family-qe.md`, `.totum.py` | **read in full.** The toy, its one `sorry`, and its open J4. |
| `b4-a-admission-effective-semialgebraic-qe.md`, `.totum.py` | **read in full.** Its Lemma K is **refuted** here (section 3). |
| `r2-g10-textbook-tarski-seidenberg-fragment.md`, `.totum.py` | **read in full.** The toy needs no QE; general T stays a `sorry`. |
| `b4-a-admission-tight-invariant-admission.md` | **read.** The admission datum `K` cut by polynomial atoms. |
| `B-NONH-AUDIT.md` group 2, `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md` | **read.** Node-A branch table, residual r6, the used family class. |
| Tarski (1951); Collins, CAD (1975); Basu-Pollack-Roy, *Algorithms in Real Algebraic Geometry* (2006); Davenport-Heintz (1988); McCallum (1998, improved projection) | **read only as web-search summaries, 2026-12-13. The primary texts were NOT opened.** Used for the general statement, the complexity, and the count of known projection corrections; every use is the named `sorry` or a remark. |
| Matiyasevich (1970); Richardson (1968); Macintyre-Wilkie (1996) | **quoted, NOT read.** Used only in section 6 as the standard obstructions. |

A float run is a guess, not a proof. No float is used here; every number is an exact rational
and every identity an exact polynomial fact.

## 1. The lemma, made precise

Fix the vocabulary of `a6` section 1. A formula `phi(x,c)` with `x` in `R^n` (free: the start
data and turn scalars) and `c` in `R^m` (quantified: margins, radii, auxiliary lengths) is a
**polynomial formula over Q** if it is built from atoms `p(x,c) = 0`, `p(x,c) > 0` with `p` in
`Q[x,c]` by `and`, `or`, `not`. Put `Omega = { x : exists c, phi(x,c) }`. A **linear formula**
is the special case where every `p` is affine.

The task has two halves.

- **(QE).** Give an *effective* procedure that, on input `phi` of a stated fragment class,
  returns a quantifier-free `psi(x)` over `Q` with `x in Omega iff psi(x)`, and state the
  fragment's complexity.
- **(J4).** For a real certificate family `Omega`, exhibit `phi` and prove `Omega = {x : exists
  c, phi(x,c)}` with `phi` polynomial over `Q`; this is exactly what `a6` leaves open (its J4).

Section 2 proves (QE) for the linear fragment. Section 3 refutes a claimed fragment. Section 4
proves (QE)/decidability for the parametric-linear-block-then-one-variable class, which is what the
certificates
use. Section 5 proves (J4) and a stronger exact decision for a concrete B-certificate family.
Section 6 states the general case and its obstruction.

## 2. Lemma L: the linear fragment (Fourier–Motzkin), proved

**Lemma L.** Let `phi(x,c)` be a Boolean combination of linear atoms `sum_j a_j x_j + sum_k b_k c_k
<= d` and `< d` with `a_j, b_k, d` in `Q`, any `n >= 0`, any `m >= 1`. Then `Omega = {x : exists
c, phi(x,c)}` equals `psi(x)` for a quantifier-free linear formula `psi` over `Q`, computable by
Fourier–Motzkin. If `phi` is a conjunction of `K` atoms, eliminating the `m` variables yields at
most `K^(2^m)` atoms; the computation is polynomial in the output size.

*Proof.* First a single conjunction of `K` atoms `A c + B x ⋈ d`, `⋈` in `{<=, <}`, treated as
rows `(a, b, strict)` meaning `sum a_j c_j ⋈ b(x)` with `b` affine in `x` (so `<= b` or `< b`).
Eliminate `c_m`.

- Partition by the sign of the coefficient `a_m`: positive rows `P` (`a_m > 0`), negative `N`
  (`a_m < 0`), zero rows `Z` (`a_m = 0`, kept unchanged). For `i` in `P`, `l` in `N`, form the row
  `row(i,l) := a_i[m]·row_l + (-a_l[m])·row_i`. Its `c_m` coefficient is `a_i[m]a_l[m] -
  a_l[m]a_i[m] = 0`, and it is a nonnegative combination of two true inequalities, so it is true
  whenever both parents are. Its **strict flag is `strict_i or strict_l`** (one strict parent
  makes the combination strict: `L < c` or `c < U` forces `L < U`; two goals of `<=` give `<=`).
- **Soundness.** Any `(c,x)` satisfying every original row satisfies every `row(i,l)`.
- **Completeness.** Read each `N` row as `c_m > L_i(x)` or `c_m >= L_i(x)` (dividing by `a_m < 0`),
  each `P` row as `c_m < U_i(x)` or `c_m <= U_i(x)`. The derived row `row(i,l)` says exactly
  `L_l ⋈ U_i` with `⋈` strict iff either parent is. Every negative-positive pair survived (the
  whole cross product), so `max_l L_l ⋈ min_i U_i` in the combined strictness; choose `c_m` in the
  corresponding interval (open iff strict), and every row holds. Hence `x` is in `Omega`.
- Induct on `m`. Boolean structure is handled by disjunctive normal form (a finite OR of ANDs);
  `Omega` is the OR of the projections. ∎

**Complexity.** With `|P| = p`, `|N| = q`, `|Z| = z`, one elimination leaves `p q + z <= K^2/4 +
K` rows. So `N_0 = K`, `N_{j+1} <= N_j^2/4 + N_j <= N_j^2`, giving `N_m <= K^(2^m)`: **double
exponential in the number of quantified variables `m`**, independent of `n`. Reading each output
row costs `O(n + m)`; the run time is `poly(n+m)·N_m`. This is the bound the search summary of
arXiv:1811.01510 reports as `O((K/2)^(2^m))`; the summary was read, the paper was not (J2). No
better bound is claimed here for this fragment.

The toy of `a6` (one quadratic atom `c*c <= x1`) is **not** linear; Lemma L answers "beyond the
toy" in the *number* of quantified variables and in *strict* atoms, at double-exponential cost.

## 3. The naive one-variable projection is NOT valid (refutation)

The sibling leaf (`b4-a-admission-effective-semialgebraic-qe.md` section 3, Lemma K) claims that
for polynomials `A_1,...,A_N` in `Q[x,c]` (one variable `c`), the finite set
`g = {lc_c A_i, disc_c A_i, res_c(A_i,A_j)}` cuts `R^n` into cells on which "the ordered rooted
configuration of the real roots of the `A_i(x,·)` is constant", so the truth of `exists c` is
constant on each cell, giving a quantifier-free `psi`. The previous version of this leaf restated
this as its Lemma Q and joined it (J3). **The claim is false.** Here is the counterexample.

**Counterexample 1.** `A_1(x,c) = c^2 - x_1`, `A_2(x,c) = c - x_2`, `x = (x_1, x_2)`, and
`phi(x,c) = (A_1 = 0) and (A_2 > 0)`, i.e. `c^2 = x_1 and c > x_2`.

- The projection polynomials are `lc_c A_1 = 1`, `lc_c A_2 = 1`, `disc_c A_1 = 4 x_1`,
  `disc_c A_2 = 1`, `res_c(A_1, A_2) = A_1(c=x_2) = x_2^2 - x_1`. So the cell structure is by
  `sign(4 x_1)` and `sign(x_2^2 - x_1)`.
- At `x^* = (1, 2)`: `4 x_1 = 4 > 0`, `x_2^2 - x_1 = 3 > 0`; sign vector `(+, +)`.
- At `x^{**} = (1, -2)`: `4 x_1 = 4 > 0`, `x_2^2 - x_1 = 3 > 0`; the **same** sign vector `(+, +)`.
- Truth of `exists c, phi`. `c^2 = 1` gives `c = ±1`. At `x^*`, `c > 2` fails for both, so the
  truth is **false**. At `x^{**}`, `c = 1 > -2` holds, so the truth is **true**.

Two points in one sign cell of the projection, with different truth. Hence the projection does not
cut cells on which `exists c` is constant: **Lemma K of the sibling leaf is false as stated**, and
the previous version's Lemma Q (joined J3) is invalid.

What goes wrong, precisely. The sibling's Step 4 says "the relative order of two roots changes
only where `res_c = 0`". That statement is *true* locally, but its consequence is not: the cell
`{sign(res) = +}` is disconnected (here it is `{x_2 > sqrt(x_1)} ∪ {x_2 < -sqrt(x_1)}`, separated
by the region `{res < 0}`), and the order differs on the two components while `res` keeps the same
sign. Local constancy off `res = 0` does not imply constancy on a (possibly disconnected) sign
cell. A valid projection must be finer.

**The correction needed, part 1 (derivative-resultants).** Add, for every pair, `res_c(A_i',
A_j)`. Here `A_1' = 2c`, and `res_c(2c, c - x_2) = lc(2c)^{deg(c-x_2)}·(c - x_2)|_{c=0} = 2·(0 -
x_2) = -2 x_2` (the Sylvester determinant of `[[2,0],[1,-x_2]]`), whose sign separates `x^*` from
`x^{**}`: it is negative at `x^* = (1,2)` and positive at `x^{**} = (1,-2)`. The program checks
both facts (`naive_projection_fails_two_points_one_cell`,
`naive_projection_needs_a_derivative_resultant`).

**The correction needed, part 2 (irreducible factors).**

**Counterexample 2.** `A_1 = c^2 - x_1`, `A_2 = c^2 - x_2`, and `phi(x,c) = (A_1 = 0) and (c > 0)
and (A_2 < 0)`, i.e. `x_1 > 0 and x_1 < x_2`. Here `res_c(A_1, A_2) = (x_1 - x_2)^2` is a perfect
square: its sign is `+` wherever `x_1 != x_2`, so it does not distinguish `x_1 > x_2` from
`x_1 < x_2`, yet the truth differs (true at `(1,4)`, false at `(4,1)`, same sign vector
`(+, +, +)`). A valid projection must also take the **irreducible (squarefree) factors** of the
resultants, so that `(x_1 - x_2)^2` is replaced by `x_1 - x_2`. The program checks this
(`naive_projection_needs_irreducible_factors`).

Both corrections are together *necessary*, and this matches the known history of projection
formulas (McCallum's improved projection, the "well-oriented" conditions; quoted, read only as a
search summary, J2). That a corrected projection `pi` is *valid* — that the truth of `exists c` is
then constant on each `pi`-cell — is a genuine theorem (Tarski/Collins), stated as the named
`sorry` in section 6, **not** proved here. The point of this section is the precise obstruction:
the naive route the previous leaf used is provably insufficient, so the correction is not cosmetic.

## 4. Lemma R: the parametric-linear-block-then-one-variable class, decided

The certificates do not need general multi-variable QE. Their quantified parameters split into a
**linear block** `u` and a **single remaining variable** `r`. For that class there is an exact
decision procedure, proved in full.

**Lemma R.** Let `x` range over `R^n` and let the quantified variables be `(u, r)` with `u` in
`R^k` and `r` in `R`. Suppose every atom of `phi(x, u, r)` is either

- (i) affine in `u` with coefficients in `Q[x][r]`: `sum_j a_j(x,r) u_j + b(x,r) ⋈ 0` with `a_j, b`
  in `Q[x][r]` and `⋈` in `{=, >, >=}`; or
- (ii) `u`-free: `c(x,r) ⋈ 0` with `c` in `Q[x][r]`.

Then the sentence `exists (u,r), phi(x, u, r)` is decided, for each exact rational `x`, by an
explicit finite computation in `Q`.

*Proof.* Fix a rational `x`. Every atom becomes a condition on `(u,r)` whose coefficients are
univariate polynomials in `r` with rational coefficients. Let `G` be the finite set of polynomials
in `r` obtained from the `a_j`, the `b` and the `c` by closing under the Fourier–Motzkin
combination rule used below (`a_i[m]·a_l[j] − a_l[m]·a_i[j]` and `a_i[m]·b_l − a_l[m]·b_i`); `G` is
finite because the `u`-block has finitely many variables and each combination is a fixed polynomial
expression in earlier members, so the number of members and their degrees stay bounded. The real
roots of the members of `G` cut `R` into finitely many points and open intervals (the *cells*),
computable exactly by Sturm's theorem together with the sign patterns.

Run Fourier–Motzkin on a cell. Eliminate `u_1`: on the cell the sign of every coefficient
`a_j(x, ·)` is constant (a nonzero polynomial has no root in an open cell; at a point cell the sign
is a fixed rational), so each type-(i) atom falls into the positive, negative or zero class with a
fixed sign; combining each positive with each negative row gives rows whose coefficients are
members of `G` (hence of constant sign on the cell), and the `u`-free atoms (type (ii)) pass
through unchanged. Iterating eliminates all of `u`, leaving a finite set of *reduced rows*
`0 ⋈ p(x, r)` with `p` in `G`, together with the `u`-free atoms. Because Fourier–Motzkin is exact
pointwise (Lemma L), for every `r` in the cell `exists u, phi(x, u, r)` holds iff every reduced row
and `u`-free atom holds at `r`. Since every member of `G` has constant sign on the cell, that
condition is a fixed truth value on the cell: evaluate at any rational sample point of an open
cell, or at the algebraic point of a point cell (the point-sign kernel `a1`-`a4`; see J4). Hence
each cell either contributes a witness `r` or not, and `exists (u,r), phi(x, u, r)` holds iff some
cell contributes. Finitely many cells, finitely many conditions: a finite exact test. Done. ∎

**Why this covers the certificate.** The B-certificate atom (section 5) is the pair `(m > 0)`
(affine in the margin `m`, coefficient `1` in `Q[x][r]`) and `(2 kappa - r|v|^2 - 2 r m >= 0)`
(affine in `m` with coefficient `-2 r` in `Q[x][r]`), with the adjoined radius atoms `r > 0` and
`r^2 - |q|^2 = 0` (both `u`-free). So `u = m`, `r = r`, and the class applies: the single
coefficient of `m` is `-2 r`, whose sign is constant on every cell (in particular negative on
`r > 0`), so Fourier–Motzkin eliminates `m`, leaving the `u`-free conditions on `r`; membership is
decided exactly, with no general QE and no numeric search. That is the "remove numeric search"
purpose of `a6`, discharged for this family.

**Relation to the toy and to the earlier statement.** The `a6` toy (`c > 0`, `c*c <= x1`,
`c <= x2`) is the special case `u` empty, `r = c`. An earlier form of this lemma allowed the
`u`-block coefficients only as rational *constants* and the remaining atoms only `u`-free of
degree `<= 2`; the bilinear margin atom `-2 r m` is not of that shape, so that form did **not**
cover the family. The class above repairs exactly that gap: the `u`-coefficients may depend on `r`,
and the remaining variable `r` may have any degree, since a univariate rational-polynomial formula
is decided by Sturm. The `u`-free atoms need the point-sign kernel only at point cells; for the
bound-pair family the exact-rational route of Theorem J4-C avoids even that.

## 5. J4 for a real B-certificate family (proved), and an exact-rational decision

**Setting.** For one inner pair, write relative position `q` in `Q^2`, relative velocity `v` in
`Q^2`, and `kappa > 0` in `Q`. The pair two-body energy is `eps = |v|^2/2 - kappa/|q|`. The B/M1
admission at one turn is "the pair is bound with a margin": node A's datum
(`tight-invariant-admission`, its `K` cut by the atom `u >= m`) instantiated at this pair.

Define the quantified parameters `c = (m, r)` and
`phi(x, c) := (m > 0) and (r > 0) and (r*r = |q|^2) and (2*kappa - r*|v|^2 - 2*r*m >= 0)`.
`phi` is a polynomial formula over `Q`: `m, r` are quantified; `2, kappa, |q|^2, |v|^2` are integer
combinations of the rational data; the last atom is affine in `m` and of degree 2 in `r`. No
algebraic number is a coefficient. Put `Omega = {x : exists (m,r), phi(x,(m,r))}`.

**Theorem J4-B.** `Omega = { x : |q| > 0 and eps(x) < 0 }`.

*Proof.* Let `r = |q| > 0`. Multiply the last atom by the positive `2r`:
`2 kappa - r|v|^2 - 2 r m = 2r(kappa/r - |v|^2/2 - m) = 2r(-eps - m)`, so `phi` holds iff `m > 0`,
`r > 0`, `r^2 = |q|^2`, and `m <= -eps`. (⊇) If `|q| > 0` and `eps < 0`, take `r = |q| > 0` and
`m = -eps/2 > 0`; then `2r(-eps - m) = 2r(-eps/2) = -r eps > 0`. (⊆) If `phi` holds for some
`m > 0, r > 0`, then `0 <= 2r(-eps - m) < 2r(-eps)` because `m > 0, r > 0`, so `-eps > 0`, i.e.
`eps < 0`, and `|q| = r > 0`. ∎

**Theorem J4-C (exact rational membership).** For rational `x`, membership in `Omega` is decided
by: `|q|^2 > 0` and (`|v|^2 = 0` or `4 kappa^2 > |q|^2 |v|^4`). This is a finite exact rational
test; `r = |q|` is never formed.

*Proof.* By Theorem J4-B it suffices to decide `|q| > 0 and eps < 0`. Write `qq = |q|^2`,
`vv = |v|^2`. Now `eps < 0 iff vv/2 < kappa/|q| iff vv |q| < 2 kappa` (multiply by the positive
`2|q|`). If `vv = 0` this is `0 < 2 kappa`, true since `kappa > 0`. If `vv > 0`, then both sides of
`vv |q| < 2 kappa` are positive, so squaring is an equivalence: `vv^2 qq < 4 kappa^2`, i.e.
`4 kappa^2 > qq vv^2`. And `|q| > 0 iff qq > 0`. All quantities are rational. ∎

So the family is literally `{x : exists c, phi(x,c)}` with `phi` polynomial over `Q` (closes `a6`'s
J4 for this family), **and** its membership is exactly decided without any algebraic number or
search. The program checks the cleared-`eps` identity
(`bound_pair_margin_is_the_cleared_eps`), the exact-rational decision against the existential on
samples including `|q| = 0` and the parabolic boundary `eps = 0`
(`bound_pair_exact_rational_membership_decision`), acceptance of the interior margin, rejection of
unbound and parabolic pairs, and the rational coefficients of the atoms.

**The all-time clause is a different family.** Node B needs the floor *for all time*:
`{ x : for all t >= 0, gap(x(t)) >= d }`. That atom quantifies over the flow `x(t)`, which is not
polynomial in the start (`a6` item 2); no `phi(x,c)` with polynomial atoms has that form. So J4-B/C
hold for the **single-time / turn membership** family and fail for the all-time floor family,
which goes to the invariant strategy (`b4-a-admission-tight-invariant-admission`, `H4`), as stated.

## 6. The general class: the named sorry, its complexity, and the obstruction

**Theorem QE-eff (quoted).** For every polynomial formula `phi(x,c)` over `Q` there is an
effective procedure returning a quantifier-free `psi` over `Q`. This is the named `sorry`
`effective_cad_qe`: Tarski–Seidenberg, made effective by cylindrical algebraic decomposition
(Collins) with the improved projection (Basu–Pollack–Roy). Read only as search summaries (J2).
It is **not needed** for the B-certificate family (Lemma R decides that), so the leaf's conclusion
does not rest on it.

**Complexity (quoted, not load-bearing).** Collins' CAD is doubly exponential in the number of
variables, `(s d)^(2^O(k))` for `s` polynomials of degree `d` in `k` variables; Davenport–Heintz
(1988) prove doubly-exponential size is unavoidable in the worst case. Read as search summaries
only. No bound below this is claimed for the general case.

**The obstruction (proved in section 3).** The naive projection `{lc_c, disc_c, res_c}` does not
give a valid QE; two counterexamples show its cells do not have constant truth. A valid projection
must additionally take derivative-resultants and irreducible factors (McCallum-style), and that it
is then valid is Tarski/Collins, a genuine theorem not reproduced here. This is the precise reason
the previous leaf's citation of "just project" was insufficient and the general case stays a
`sorry`: **not** a lack of effort, but a proved insufficiency of the naive fragment.

## 7. What stays outside (stated, not smuggled)

1. **Integer trip index.** `exists n in N` quantifies over `Z`, not `R`; with polynomial equations
   membership is undecidable in general (Matiyasevich, quoted, not read). QE covers a fixed finite
   horizon only. This is the M1-across-all-trips gap.
2. **Flow-map atom.** `NOHIT(d)` is about the flow, not of the form `phi` unless an invariant
   region is supplied. Lemma L/R decide membership in a *given* region, not existence of one.
3. **exp, sin, cos, angles.** Transcendental atoms leave the semialgebraic world (Richardson;
   Macintyre–Wilkie, quoted, not read). Angles recovered as `(cos, sin)` with `cos^2 + sin^2 = 1`
   are covered.
4. **Existence, not membership.** QE decides membership once `Omega` is exhibited; producing the
   invariant set is H4 / M1, not this leaf.

## 8. The program and its exact results

`b4-a-admission-effective-qe.totum.py` (14 theorems; 13 proved, 1 on `sorry`):

- **Fourier–Motzkin (Lemma L).** A two-quantifier non-strict family and a **strict** pair are
  eliminated exactly; the projections match the hand output on exact samples, the row count stays
  bounded, and the strict-combination rule gives `{c>0, c<x} -> {x>0}`.
- **Refutation (section 3).** Two exact points in one sign cell with different truth
  (`naive_projection_fails_two_points_one_cell`); the derivative-resultant `-2 x_2` separates them
  (`naive_projection_needs_a_derivative_resultant`); the perfect-square resultant shows irreducible
  factors are needed (`naive_projection_needs_irreducible_factors`).
- **Beyond-toy cubic (section 3 instance).** `c >= 1 and c^3 <= x` gives `{x >= 1}`, witness
  `c = 1`, rejection by `c^3 - 1 = (c-1)(c^2+c+1) >= 0`.
- **J4-B / J4-C family.** The cleared-`eps` identity, the exact-rational decision, acceptance and
  rejection (including the parabolic boundary and `|q| = 0`), and the atoms' rational coefficients.

Results (exact):

```
uv run totum three_bodies/leaves/b4-a-admission-effective-qe.totum.py
  -> not finished (14 theorems; resting 1 on sorry)
uv run totum --sorries three_bodies/leaves/b4-a-admission-effective-qe.totum.py
  -> effective_cad_qe (line 409)
uv run ruff check three_bodies/leaves/b4-a-admission-effective-qe.totum.py
  -> All checks passed
```

The previous version's second `sorry` (`doubled_exponential_lower_bound`) is dropped: it was not
load-bearing, only a scope remark, now stated in section 6 as a quoted remark. Full checks
(`ruff` over the repo, `pytest`, `--sorries` on `general_theorem.totum.py`) belong to the final judge.

## 9. What is shown, what is open

**Shown by hand, in full.** Lemma L (Fourier–Motzkin, soundness and completeness, strict and
non-strict, with the `K^(2^m)` atom bound). The **refutation** of the naive one-variable projection,
with both corrections, and its exact consequence (the previous Lemma Q / sibling Lemma K is false).
Lemma R (the parametric-linear-block-then-one-variable class is decided exactly). Theorem J4-B (the bound-pair
family is `{x : exists c, phi}` with `phi` polynomial over `Q`) and Theorem J4-C (exact-rational
membership, no algebraic number).

**Corrections carried.** The previous version of this leaf joined the sibling's Lemma K (its J3);
this run proves that lemma false (section 3) and replaces the join by Lemma R, proved here. The
previous `doubled_exponential_lower_bound` `sorry` is demoted to a quoted remark.

**Named `sorry`s.** `effective_cad_qe` (general multi-variable nonlinear QE, quoted). It is used
for families outside the linear and the parametric-linear-block-then-one-variable classes, and **not** for the
B-certificate family.

**Joins by reading.** J2 (the general QE source), J3 (the modelling identification of the family
with a node-A certificate family), J4 (the point-sign kernel, only for general algebraic points).

**Strict closure: false.** `effective_cad_qe` is a `sorry`; J2-J4 are reading joins; and the
all-time floor clause is outside this leaf by construction (it goes to the invariant strategy). The
leaf **proves** the effective QE for the linear fragment and the exact decision for the family class
the certificates use (so the leaf's conclusion is proved), **refutes** the naive nonlinear fragment,
and leaves the general multi-variable nonlinear case to the quoted theorem with a proved
obstruction. It does not close node A.
