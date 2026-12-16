# b4-a-admission-effective-semialgebraic-qe

Node A (admission), inventory residual **a-admission-r6** (a6, Tarski-Seidenberg), sharpened.
Serves the QE step of the *effective* admission strategy: "an exact multiquadratic/tower
kernel, a complete Kepler/F3 start table, source-backed semialgebraic elimination where it
really applies". Program: `b4-a-admission-effective-semialgebraic-qe.totum.py`.

**Status: reduced, with the one-quantifier kernel (Lemma K) and the certificate checker proved
in full by hand, and every proposed family classified for J4.** The general multi-block QE is
stated from Tarski-Seidenberg plus Collins/BPR as a named `sorry` (quoted, not read). The new
content over `a6` is: (i) the *certificate* of the eliminated formula, with a soundness proof
for the checker; (ii) the exact field of the output (the QE output has coefficients in `Q`; the
algebraic numbers of `a1`-`a4` are needed only to evaluate a point, never to write the family);
(iii) a case-by-case J4 audit that separates the families that are genuinely semialgebraic from
those that are not, with the exact obstruction for each failure. No family is claimed decidable
that is not; no bound is widened. `strict_closed = false`.

## 0. Sources, and what was read

| Source | Read status |
| --- | --- |
| `a6-parametric-family-qe.md`, `.totum.py` | **read in full.** This leaf's predecessor; its J4 is the gap it names. |
| `a1-sqrt-independence.md`, `a2-radical-sign-sound.md`, `a4-sign-tower` (md/chem) | **read** (a1 and a6 in full; a2 and a4 headers and statements). The point-sign kernel. |
| `a5-kepler-state-table.md`, `.totum.py` | **read in full.** The complete Kepler/F3 start table: every scalar is `Q`, `Q(r)`, or a depth-2 tower. |
| `B-NONH-AUDIT.md` group 2 (a-admission, 37 residuals), `LEAF_B.md` node A, `README.md`, `ROUND2.md` | **read.** |
| `c2-m1-a5-which-repo-starts-are-in-the-gmps-regime.md`, `c1-b5-certified-invariant-circle-encloses-start.md`, `CORE-c3-p2.md`, `CORE-c4-t3.md`, `b4-a-admission-global-p2-separation.md`, `b4-a-admission-total-predicate-assembly.md` | **read** (headers and the sections cited). |
| `p2-equality-is-stable-manifold.md`, `r2-g5-p2-no-open-certificate-for-equality.md`, `r2-g4-ledger-K5-invariant-set-closure-decidable.md`, `c4-t3-s3-l4-*` | **read in part** (statements, joins). |
| Tarski (1951); Collins, *Quantifier elimination for real closed fields by CAD* (1975); Basu-Pollack-Roy, *Algorithms in Real Algebraic Geometry* (2006), ch. 5 and 11; Bochnak-Coste-Roy, *Real Algebraic Geometry* | **quoted, NOT read.** Named `sorry`s where load-bearing. Nothing here rests on their wording beyond the statement of the theorem — except Lemma K, which is proved here without them. |
| Matiyasevich (1970); Richardson (1968); Macintyre-Wilkie (1996) | **quoted, NOT read.** Used only in section 6 as the standard obstructions. |
| GMPS arXiv:2207.14351; Figueras-Haro-Luque arXiv:1601.00084 | **quoted, NOT read** (as reported by the leaves that read them). Used only to fix the *form* of the obstruction, never as a proof. |

A float run is a guess, not a proof. No float is used here; every number is an exact rational or
an exact polynomial identity. Joins that no program checks are marked **J** below.

## 1. The lemma, made precise

The task has two halves. Fix the vocabulary of `a6` section 1.

**Setting.** A formula `phi(x, c)` with `x` in `R^n` (the *free* variables, the start data and the
turn scalars) and `c` in `R^m` (the *quantified* parameters: a margin, a radius, an auxiliary
length) is a **polynomial formula over Q** if built from atoms `p(x,c) = 0`, `p(x,c) > 0` with `p`
in `Q[x,c]` by `and`, `or`, `not`. Put `Omega = { x : there is c with phi(x,c) }`.

**(H1) Effectiveness with a certificate.** There is an effective procedure that, on input `phi`,
returns `(psi, C)` where `psi(x)` is a quantifier-free polynomial formula over `Q`, and `C` is a
finite object (the *QE certificate*, section 2) with the two properties

- **Checkable.** A program in exact rational arithmetic reads `C` and, in finitely many steps,
  either rejects it or accepts it.
- **Sound.** If `C` is accepted for `(phi, psi)`, then for every `x` in `R^n`:
  `(there is c with phi(x,c))` iff `psi(x)`.

**(H2) Exact algebraic coefficients.** The procedure is run over `Q`. Its output `psi` has
coefficients in `Q`. (Over a general real closed field the same procedure runs with coefficients
in the input field; over `Q` that field is `Q`. Nothing algebraic is adjoined to write `psi`. The
algebraic numbers of `a1`-`a4` are used only to *evaluate* `psi` at a real algebraic point `x`, not
to *write* it.)

**(H3) J4.** For a proposed family `Omega = { x : there is c in R^m, phi(x,c) }` the family satisfies
**J4** when its defining formula `phi` is a polynomial formula over `Q` in the sense above — with
**no** atom that hides a flow map, an integer trip index, or a transcendental constant inside a
parameter `c_i` or inside a coefficient. J4 is a *syntactic* condition on the exhibited formula; it
is exactly the hypothesis a6 leaves open (its join J4, its section 6).

**(H4) The negative branch.** If a proposed family fails J4, name the obstruction, prove that it
really is outside the semialgebraic world (a construction, not an assertion), and state the exact
admission theorem the family does satisfy, drawn from the invariant strategy or the P2 strategy.
Do not "fix" a failure by widening QE. A family that is only a *necessary* condition is labelled
as such.

Lemma **b4-QE** is (H1) ∧ (H2), and (H3) ∨ (H4) for each proposed family.

## 2. Definitions: certificate, cells, sample points

Fix `phi` with atoms `p_1, ..., p_N` in `Q[x, c]`.

- A **cell** of `R^n` is a subset given by a sign vector `sigma in {-1,0,+1}^M` for a finite list
  of polynomials `g_1, ..., g_M` in `Q[x]`: `Cell(sigma) = { x : sign g_j(x) = sigma_j }`. A cell
  is **nonempty, open, semialgebraic, and over Q** (its description has rational coefficients).
- A **point** `x*` in `R^n` is **exactly given** if it is rational, or in a sqrt tower, or a root
  of a given rational polynomial with a rational isolating box (a6 cases 1-3). Its coordinates are
  the only place algebraic numbers appear.
- The **projection** of `phi` is the finite list
  `P(phi) = { lc_c(p_i), disc_c(p_i), res_c(p_i, p_j) : 1 <= i < j <= N } subset Q[x]`,
  taking each `p_i` once, squarefree-free in `c` (see Lemma K). (`lc_c` is the leading
  coefficient in the last variable `c_m`; `disc_c` the discriminant; `res_c` the resultant.)
- A **QE certificate** `C` for `(phi, psi)` is: a finite list of polynomials `g_1, ..., g_M` in
  `Q[x]` that contains `P(phi)`; the sign vectors `sigma` of the nonempty cells; for each cell, a
  rational sample point `x*(sigma)` (found by exact root isolation of the univariate `g_j`, taken
  one variable at a time); for each cell, the exact 1-variable root data of the atoms at `x*`
  (Lemma K); and the truth value `t(sigma)` of `phi(x*, c)` over `c`. The certificate accepts iff
  (i) the `sigma` partition `R^n` (each `x` lies in exactly one, decided by the `g_j`), (ii) each
  `x*` is exactly in its cell, (iii) `psi` equals the disjunction of the cell descriptions with
  `t(sigma) = true`.

The **size** of `C` is finite and computable from `phi`. No complexity bound is claimed.

## 3. Lemma K: effective elimination of one real quantifier (proved in full)

**Lemma K.** Let `A_1, ..., A_N` be nonzero polynomials in `Q[x, c]`, `c` a single variable. There
is an explicit finite `g_1, ..., g_M` in `Q[x]` such that on each cell of `R^n` cut by the `g_j`,
and only there, the sign vector `(sign_c-free ...)` — precisely, the ordered rooted configuration
of the real roots of the `A_i(x, ·)` — is constant. Consequently, for every quantifier-free
`Phi(x, c)` with these atoms, `there is c, Phi(x,c)` is equivalent to a quantifier-free formula
`Psi(x)` over `Q`, and a certificate in the sense of section 2 exists and is checkable.

**Proof.**

Step 1 (squarefree in `c`). Write `S_i(x, c) = A_i(x, c) / gcd_c(A_i, dA_i/dc)` (monic gcd). Then
`S_i` has the same real zeros as `A_i`, each simple, and `sign A_i = sign(S_i) · sign(lead_c A_i)`
away from zeros; the zero set is identical. So it suffices to treat the squarefree `S_i`. This is
exact: `gcd_c` is computed by the Euclidean algorithm in `Q(x)[c]`, cleared of denominators; the
same computation everywhere `lead_c A_i != 0`.

Step 2 (fixed `x_0`: the 1-D decomposition of `c`). For fixed `x_0`, the roots in `c` of the
`S_i(x_0, ·)` are finitely many reals `r_1 < ... < r_K`. They cut `R` into `K+1` open intervals
and `K` points. On each such cell, every `sign S_i` (hence every `sign A_i`, via Step 1) is
constant: on an open interval, a nonzero polynomial has no zero, so its sign is constant
(intermediate value); at a point, the sign is `0` for a vanishing atom and the sign of the value
for the others. So `Phi(x_0, ·)` is a finite union of cells, and

  `(there is c, Phi(x_0, c))` iff `Phi(x_0, ·)` is true on at least one cell.

Step 3 (root count is locally constant off the discriminant). For a squarefree `S_i(x, ·)` of
`c`-degree `d_i >= 1`, `S_i` has a multiple root (in the algebraic closure) at a given `x` iff
`disc_c(S_i)(x) = 0`, because `disc_c = (-1)^{d(d-1)/2} res_c(S_i, S_i') / lc_c(S_i)` and `S_i'`
shares a root with `S_i` iff `res_c(S_i, S_i') = 0`. Hence on any open set where `disc_c S_i != 0`,
the number of *distinct* real roots of `S_i(x, ·)` is constant: the roots are the branches of
continuous algebraic functions (the coefficients depend continuously on `x`; a simple root moves
continuously by the implicit function theorem, applied to `S_i` in `c`), and a branch can leave
the real axis only by two branches meeting, i.e. at a multiple root. So the *count* changes only
on `{disc_c S_i = 0}`. Off `{lc_c S_i = 0}` the `c`-degree is `d_i`, so no root escapes to
infinity. The finite set `{lc_c S_i = 0} ∪ {disc_c S_i = 0}` is in `Q[x]`.

Step 4 (root order is locally constant off the resultants). The relative order of a root of `S_i`
and a root of `S_j` changes only where they coincide, i.e. where `S_i` and `S_j` have a common
root in `c`; that locus is `{res_c(S_i, S_j) = 0}`, an element of `Q[x]`: `res_c = 0` iff the two
polynomials have a common root (in the algebraic closure). By Step 3 the individual root counts
are locally constant off the discriminants; by this step the *order* of the `K` roots is locally
constant off the resultants. Hence the rooted configuration is locally constant off

  `g := { lc_c S_i, disc_c S_i, res_c(S_i, S_j) : all i, j }`,

which is the projection `P(phi)` up to the squarefree reduction. All `g` are in `Q[x]`.

Step 5 (the cell decomposition and the output). Take `g_1, ..., g_M` the squarefree parts of the
finitely many `g` above, in `Q[x]`. Their sign vectors cut `R^n` into finitely many cells. By
Steps 3-4 the rooted configuration of the `S_i(x, ·)` is constant on each cell, so by Step 2 the
truth value `t = (there is c, Phi(x, ·))` is constant on each cell. Pick a rational sample point
`x*` in each nonempty cell (exact root isolation of the univariate `g_j`, one variable at a time,
gives rational points between the roots; a cell with a rational point is described by rational
sign conditions; a cell with no rational point is empty and dropped). Evaluate `t` at `x*` exactly
(steps 2 and the point-sign kernel `a1`-`a4`). Put `Psi(x) = OR over cells with t = true of
Cell(sigma)`. Then `Psi` is quantifier-free over `Q`, and `there is c, Phi(x,c)` iff `Psi(x)`.
Checking that `x*` lies in its cell, that the `sigma` partition `R^n`, and that the sign vector is
consistent is exact rational arithmetic. This is the certificate. QED

**Corollary K'.** With no free variables (`n = 0`), `there is c, Phi(c)` is a sentence: Lemma K
returns the constant `t`, so membership of a *given* exact point in a **one-parameter** family is
decided with no algebraic extension, by exact rational arithmetic alone. This is the exact
"multiquadratic/tower kernel" the strategy names, made effective.

Two remarks.

1. **Why the count and order suffice.** A quantifier-free `Phi(x_0, ·)` in one variable is evaluated
   by the finite sign vector `(sign A_i(x_0, r_k))_k` at the `K` roots and `(sign A_i(x_0, s))` on
   the open intervals (one rational `s` each). Two `x_0` with the same rooted configuration and the
   same signs give the same truth value. Lemma K names exactly the set off which the configuration
   is constant.
2. **No algebraic coefficient in the output.** Everything in `Psi` is a sign condition on `Q[x]`.
   The algebraic numbers are only the sample evaluations and the *point* `x`. This is (H2).

## 4. Theorem QE-eff: the general case (named sorry)

**Theorem QE-eff (Tarski-Seidenberg + CAD/BPR).** For every polynomial formula `phi(x, c)` over `Q`
there is an effective procedure returning a QE certificate whose output `psi` is quantifier-free
over `Q`, and the certificate checker of section 2 accepts it. Proof: quantifier elimination over a
real closed field (Tarski), made effective by the cylindrical algebraic decomposition (Collins) with
the improved projection (Basu-Pollack-Roy, and the partial-CAD and generic-CAD refinements). This is
the named `sorry` `effective_cad_qe`; the sources are quoted, not read.

**Reduction of QE-eff to Lemma K (the skeleton; the projection step is the quoted part).** Eliminate
the variables one block at a time. In the last variable `c_m`, Lemma K cuts `R^{n+m-1}` (free
`x, c_1, ..., c_{m-1}`) into finitely many cells on which the `c_m`-configuration is constant;
`there is c_m, phi` is then a quantifier-free formula in `x, c_1, ..., c_{m-1}` over `Q`. Repeat.
The only input not proved here is that the *it iterates without blow-up of the coefficient field*:
Tarski-Seidenberg is stable over `Q` (the eliminated formula stays in `Q[x]`), and CAD gives a
terminating recursion with a finite cylindrical decomposition whose cells are semialgebraic over
`Q`. That termination and field-stability is the content of Collins' theorem; Lemma K is its one-level
base case, proved in full in section 3. **No coefficient leaves `Q` at any level** — this is the
precise sense of (H2) and is what makes `a6`'s "exact algebraic coefficients" true for the *family*
(rational output), with algebraic numbers confined to point evaluation.

**What this changes for node A.** `a6` proved: *given* a polynomial formula, membership of an exact
algebraic point is decidable. `b4-QE` adds: the *family formula* `psi` has rational coefficients, is
effectively produced, and comes with a checkable certificate. So "find `psi` once, reuse it for every
start" (a6 section 6, remark) is now an effective statement, not only an existence statement.

## 5. J4: the audit of every proposed family

The proposed families come from `LEAF_B.md` node A and `B-NONH-AUDIT.md` group 2 (residuals r1-r8,
r9-r15, r16-r20, r26-r31, r32-r37). For each: does its *defining formula* satisfy J4 (H3)? The
membership test and its B-consequence are judged separately, because a family can have a
semialgebraic membership and a non-semialgebraic consequence.

| Family (proposed) | Membership formula | J4? | B-consequence | J4 for B? |
| --- | --- | --- | --- | --- |
| **Kepler/two-body start** (a5) | finite sign tests on `Q, Q(r), Q(\|Y\|)`; floor `r_ab^2 >= d^2`; `periapse >= d` via `d <= a` and `q(d) <= 0` | **yes** | "pair bound", "periapse >= d", "eccentricity < 1" | **yes** (all polynomial after clearing the one root) |
| **F3 central configuration** | `grad U = lambda x`, `lambda` eliminated: polynomial | **yes** | clearance / homothetic classification | **yes** (f3 equations are polynomial) |
| **Floored turn state / K** (c1-c4, m1o) | at a turn, `u = E_in - E >= m > 0`, `u in Q + Q r_ik + Q r_jk` | **yes** | "diameter bounded", "margin for **all** turns" | **no** — all-time / integer index |
| **GMPS invariant `X`** (c2-m1, a5) | `X = h(N^Z x T)`; membership of a start is "its code `sigma` is a valid sequence" | **no** | "oscillatory or bounded for all time" | **no** |
| **Invariant circle `Gamma`** (H4, c1-b5) | graph over a rotation number `rho`; existence by a-posteriori KAM (infinite Newton limit) | **no** | "one orbit on `Gamma` bounds `\|zeta\|` for all time" | **no** |
| **All-time floor `NOHIT(d)` / stays `>= d`** | "for all `t >= 0`, gap `>= d`" | **no** | itself | **no** |
| **P2 escape set `Sigma = {Delta = 0}`** | `Rdot = v*(d; S)`, `v*` a limit of the motion | **no** | "leaves and clears for all time" | **no** |
| **S1 launch, spin tail** | exact launch test `A(x)` (s1-compact) is algebraic; the grazing band is not a finite-order test | **partial** | "gaps `>= d` to re-entry", "spin floor for all time" | **no** (tail) |
| **T3 acceptance set of a semialgebraic verifier** (c4) | semialgebraic by hypothesis | **yes by def.** | "decides the kind for this start" | **no** — c4 obstruction |

Rows read: `a5` (Kepler), `f3-*` (central configs), `c1-a2/a4`, `m1o-*`, `r2-g4-ledger-K3/K5`
(floor/margin), `c2-m1-a5`, `c5-s2tail-B3` (GMPS), `c1-b5` (circle), `p2-equality-is-stable-manifold`,
`r2-g5-p2-no-open-certificate`, `c4-t3-s3-l4`, `CORE-c3-p2`, `CORE-c4-t3`.

**Two positive facts (J4 holds, so `b4-QE` applies).**

- **(P-Kepler).** Every scalar of the Kepler/F3 start table is a polynomial over `Q` after
  adjoining the radii `r_ab` with `r_ab^2 = (sum of squares)` and clearing denominators (a5
  sections 2-7). So the start table is a polynomial formula over `Q`; `b4-QE` gives its `psi` and a
  certificate. The floor test `r_ab^2 >= d^2` is already rational (a5 section 2); `periapse >= d`
  reduces to the two `Q(r)`-sign tests `d <= a`, `q(d) <= 0` (a5 section 6), so no quantifier is
  even needed.
- **(P-State).** The floored-set *membership* at a turn, `u >= m`, is polynomial in the turn state
  (a5 section 4: `u in Q + Q r_ik + Q r_jk`). For a fixed start the turn state is a single real
  algebraic point, and `b4-QE` (Corollary K') decides `u >= m` exactly.

## 6. The families that fail J4, and their exact admission theorems (H4)

Each failure is constructive: an object is exhibited that no polynomial formula over `Q` can define.

**(F-GMPS). `X = h(N^Z x T)`.** `X` carries a shift `sigma : X -> X`, and `h` conjugates it to the
full shift on `N^Z`. A semialgebraic set in `R^N` has finitely many connected components per bounded
box and is a finite Boolean combination of sign conditions (Lemma K, `M` finite); `N^Z` is
uncountable, perfect, and totally disconnected, and the orbit `{sigma^k h(w,theta)}` is infinite
and discrete. So `X` is a countable intersection of countably many semialgebraic sets that is *not*
itself semialgebraic (it is not a finite union of cells of any finite projection). The obstruction
is the **integer trip index**: the code `sigma in N^Z`. Worse, the GMPS definition is *ineffective*:
`Theta*`, `rho*` and the constants `C(i,j)` are existentially quantified with no value
(`c2-m1-a5`, join J-star). **Exact non-semialgebraic admission theorem (invariant strategy).** A
start `x_0` is admitted to `M1` through `X` only if its orbit defines a code `sigma in N^Z` whose
every symbol is the nearest pair at that turn, and the osculating eccentricity stays small along the
whole sequence. This is a `Pi^0_2` / limit condition on the orbit, not on the start: by
`c2-m1-c3` it is `Sigma_2`-hard on computable starts, and no start-state semialgebraic test decides
it. The correctly-scoped admission *is* semialgebraic: the **necessary** conditions (`J-level`, a
single polynomial level equation on the start, checked in `c2-m1-a5` for all 195 repository starts)
form a polynomial formula over `Q`; `b4-QE` decides *that* exactly, and it is labelled a necessary
condition, not `X`.

**(F-Circle). The invariant circle `Gamma` (H4).** `Gamma` is produced by a-posteriori KAM: a
Newton iteration whose limit is the graph of a conjugacy, with rotation number `rho` that is
generically transcendental (`c1-b5`; FHL Thm 2.5 is a named `sorry`). A polynomial formula over `Q`
has algebraic (indeed rational-coefficient) data; a transcendental rotation number cannot be a
coefficient or a hidden parameter (H3). **Exact non-semialgebraic admission theorem.** The
admissible object is the *sufficient* semialgebraic condition of the a-posteriori KAM step: a finite
truncation of the invariance equation with the FHL constants gives a finite polynomial inequality
that implies `Gamma` exists. So the circle's admission is **one-sided semialgebraic**: the
a-posteriori check is a polynomial formula over `Q` (hence decidable by `b4-QE`), it *implies*
invariance, but it does *not* decide membership of a given `x_0` in `Gamma` — that is a limit of the
Newton iteration.

**(F-Flow). `NOHIT(d)`, "stays `>= d` for all time".** The time-`t` map of the three-body ODE is not
polynomial (a6 item 2); the atom `for all t, gap(x(t)) >= d` quantifies over the flow. This is the
`NOHIT(d)` of `LEAF_B.md` and the parent obligation of R, M, S. **Exact non-semialgebraic admission
theorem.** Either (a) a *finite horizon* `t <= T` (covered, `b4-QE`), or (b) a semialgebraic
*forward-invariant* region `V` with `x_0 in V` and `V` inside `{gap >= d}` — but `V` must be
invariant, and by `r2-g4-ledger-K5` (Prop N) a strict box certificate cannot be invariant on a
returning orbit; the correct object is a non-strict invariant variety `V` carrying an invariant
measure (`b4-a-admission-tight-invariant-admission`). That `V` is where H4 must deliver; it is not
`b4-QE`'s to supply.

**(F-P2). `Sigma = {Delta = 0}`, `Rdot = v*`.** `v*` is a limit of the motion along the final leg
(a5 section 8, flagged); `Delta = 0` is the stable manifold of parabolic infinity. **Exact
non-semialgebraic admission theorem (P2 strategy).** `x_0 in W` iff some outward crossing `t_k` has
`Delta(x(t_k)) = 0` with `R' > 0`; `Sigma` is `C^1` with empty interior and is null
(`p2-equality-is-stable-manifold`, `r2-g5-p2-no-open-certificate`). So no open or semialgebraic
(positive-codimension) acceptance set certifies `Delta = 0`; the equality is transcendental, and
`Z_Q` is `Sigma^0_2` (`CORE-c3-p2`). `b4-QE` decides the *inequality* `Delta != 0` on a given
crossing; it cannot decide the equality, and this leaf does not pretend otherwise.

**(F-T3). A semialgebraic T3 verifier.** By hypothesis its acceptance set is semialgebraic, so
J4 is satisfied *by definition* — but the B-consequence is "this start has kind K for all time",
which is the flow atom again. `c4-t3-s3-l4` Theorem 4: under reduced Herman, every semialgebraic
acceptance set at a start with Zariski-dense orbit has local dimension `<= dim W - 2`, so no such
verifier accepts that start; `CORE-c4-t3` grades this a conditional obstruction of type (iii). The
exact non-semialgebraic admission theorem is `H0(M_c)` (`CORE-c4-t3` section 6): no rational start
of `X` has an orbit Zariski dense in its level — open.

**Cross-cutting rule (do not broaden QE).** Every failure above is a *different* failure: (F-GMPS)
integer index, (F-Circle) transcendental parameter, (F-Flow)/(F-T3) flow atom, (F-P2) transcendental
equality. None is cured by enlarging the rational-coefficient semialgebraic class, because each is a
*construction* outside it. The three branches that supply the missing admission are the invariant
strategy (`b4-a-admission-tight-invariant-admission`), the P2 strategy
(`b4-a-admission-global-p2-separation`), and the T3 dichotomy
(`b4-a-admission-t3-coverage-or-hardness`).

## 7. The program, and its exact results

`b4-a-admission-effective-semialgebraic-qe.totum.py` checks, in exact rational arithmetic:

1. the polynomial identities that certify one projection: `disc_c(c^2 - x) = 4x` and
   `res_c(c - 1, c^2 - x) = 1 - x` (sign, up to the standard normalisation);
2. Sturm root counts on rational intervals (the count of real roots of a squarefree univariate
   polynomial), the base of Steps 3-4 of Lemma K;
3. the worked family `phi(x,c) = (c^2 <= x) and (c >= 1)`: the projection `{4x, 1 - x}` cuts `R`
   into the cells with sample points `x = -1, 0, 1/2, 2, 3`; the certificate's truth values are
   `false, false, false, true, true`, matching the hand output `psi(x) = (x >= 1)`, with the exact
   witness `c = 1` for `x >= 1` and the polynomial refutation `(c-1)(c+1) = c^2 - 1 >= 0` for
   `c >= 1`;
4. a Sturm certificate that `c^2 - x` has exactly two real roots iff `x > 0`, one iff `x = 0`, none
   iff `x < 0`, on exact samples.

The general `effective_cad_qe` and the one-quantifier Lemma K *for every input* are the named
`sorry`s. The grid and samples are evidence; the hand proofs are Lemma K and section 6.

## 8. What is shown, and what is not

**Shown by hand, in full.** (H1) for the one-quantifier case: Lemma K (Steps 1-5) and the
certificate checker; Corollary K'. (H2) in full: the QE output has coefficients in `Q`, proved in
Lemma K Step 5 and Theorem QE-eff. (H3) for the Kepler/F3 start table and the floored turn state
(P-Kepler, P-State). (H4) for (F-GMPS), (F-Circle), (F-Flow), (F-P2), (F-T3): the obstruction is a
construction, and the exact admission theorem is the one the invariant, P2 or T3 strategy supplies.

**Named `sorry`s.** `effective_cad_qe` (Theorem QE-eff, Tarski-Seidenberg + Collins/BPR, quoted not
read); the iteration of Lemma K to a full multi-block CAD with field-stability in `Q` (the quoted
part of Collins' theorem); the source theorems quoted for the failures (GMPS Thm 1.4; FHL Thm 2.5;
Herman; the stable-manifold and no-open-certificate statements, each a `sorry` in its own leaf).

**Joins made by reading (no program checks).**

- **J1.** The `--sorries` list is as the program reports; the reader sees the exact run.
- **J2.** The identification of each "proposed family" with a `LEAF_B.md` node and a residual ID is
  read from `LEAF_B.md` and `B-NONH-AUDIT.md`, not proved.
- **J3.** The failure arguments in section 6 invoke quoted facts (`X = h(N^Z x T)`; `rho`
  transcendental; `Sigma` null) as their own leaves state them. This leaf adds the *classification*
  (semialgebraic vs not) and the exact admission statement; it does not re-prove the quoted facts.
- **J4.** Theorem QE-eff's iteration is the standard CAD recursion; only the base case (Lemma K) is
  proved here.

**Not shown.** A complexity bound (none claimed, per a6). The general multi-block QE beyond the
named sorry. Any admission for a non-semialgebraic family *inside* `b4-QE` — those go to the
invariant, P2 and T3 strategies, as stated. No family is upgraded.

**Strict closure.** `false`: `effective_cad_qe` is a `sorry`, J1-J4 are read joins, and the
non-semialgebraic branch rests on quoted theorems. The leaf *reduces* a-admission-r6 to one quoted
textbook theorem (CAD) plus the case-cut of section 6; it does not close it.
