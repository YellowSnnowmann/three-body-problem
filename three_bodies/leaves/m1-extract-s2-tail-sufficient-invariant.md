# m1-extract-s2t: mechanical micro-ledger for child s2-tail-sufficient-invariant under parent S2

Date: 2026-12-14. Read-only extraction. No proof program is written and no existing file is
edited. This file adds one ledger and closes nothing.

## Scope and sources

Parent **S2** of `LEAF_B.md` is "compact encounters and transfers": return a finite certificate
that every gap stays at least `d` until the next launch, or for all time. The child covered here
is `three_bodies/leaves/s2-tail-sufficient-invariant.md` (call it the child), which asks what a
finite check of an invariant set can be.

Read for this extraction: the child `.md` in full and the child `.chem.py` in full; and the
directly linked dependency `r2-g3-s2-tail-floor-invariant.md` in full together with its `.chem.py`,
only to see which facts are already checked and which are named joins. The child program's three
non-`sorry` theorems are the anchors. The prover `src/chemlean/prover.py` was read for what
`show` accepts (rational-function identities, order steps by sums of nonnegative parts, squares,
roots, `given`, `exact`). The notes named in the child (note 9, note 9 for the 195 starts),
Herman, Arnold and Fejoz were **not** read here, and nothing below rests on them.

## The exact remaining claim

The child's own status is: the statement as asked is ill-posed, and it is replaced by three
statements.

* **Q-robust** (the child's Theorem 2). In a regular level `M` of `(E, L)`, planar, `E < 0`, no set
  `A = {p_1 >= 0, ..., p_m >= 0}` with smooth `p_a`, compact, and a strict inward derivative on
  every vanishing `p_a`, exists non-empty. So the strict barrier certificate of the earlier leaf
  never applies.
* **Q-wall** (open). An invariant compact hypersurface of `M` inside `{gmin >= d}`, or a union of
  whole orbits with interior. This is Herman's question for the floored set.
* **Q-torus** (open). An invariant torus through one exact rational start, with the floor read
  from it, needs an a posteriori KAM theorem with checked constants in three degrees of freedom
  and a rational point on the torus.

The remaining claim that this ledger breaks up is Q-robust, plus the machine-checkable scalar
content of the child's section 2 (the compactness bounds for `R`) and its section 7 sub-lemmas 1
to 3. Q-wall and Q-torus are dropped as open, not as mechanically incomplete.

## Method and drop rule

A row is **eligible** only when it is a self-contained elementary implication that current
chemlean can check: a finite polynomial or rational-function identity, an order step, a
substitution, or a quotient step, with exact rational or symbolic hypotheses. Explicit scalar
hypotheses are used only as the exact antecedents of that one step; no desired conclusion is
written as a hypothesis. A row is **dropped** if it needs A06 (a definite integral or the
fundamental theorem), A15 (symbolic trigonometry), the wave-integral composition, a cited
mathematical source, an unproved read-only join, external analysis, or numerical evidence.

No piece of this child uses A06, A15 or the wave-integral composition: its proof has no integral
and no trigonometry. The drops below are sources, joins, measure/topology and open questions.

## Coverage of the child's cases

| Child component | Eligible rows | Dropped ids |
| --- | --- | --- |
| section 1, point 1 (finite check is empty; floor iff precompact) | none | S2T-D15 |
| section 1, point 2 ((i)/(ii) not exclusive; KAM torus) | none | S2T-D16, S2T-D24, S2T-D25 |
| section 1, point 3 and section 3 remark (K with interior) | none | S2T-D17, S2T-D03 |
| corrected **Q-robust**, Theorem 2 | S2T-M01 to S2T-M19 (skeleton) | S2T-D01 to S2T-D14, S2T-D22 |
| corrected **Q-wall** | none | S2T-D23, S2T-D17 |
| corrected **Q-torus** | none | S2T-D24, S2T-D25, S2T-D26 |
| section 2, reading argument | none | S2T-D18 |
| section 2, Proposition 6 (R compact) | S2T-M13, S2T-M14, S2T-M15 | S2T-D19 |
| section 2, Proposition 7 (recurrence) | none | S2T-D20 |
| section 2, Herman consequence | none | S2T-D21 |
| section 3, step 1 (A forward invariant) | none | S2T-D01 |
| section 3, step 2 (closure of interior) | S2T-M19 | S2T-D02 |
| section 3, step 3 (Liouville, both ways) | none | S2T-D03, S2T-D04 |
| section 3, step 4 (no `p_a` vanishes) | none | S2T-D05 |
| section 3, step 5 (open and closed) | none | S2T-D06 |
| section 3, step 6, Hill region and scale | S2T-M01 to S2T-M04, M16 to M18 | S2T-D07, S2T-D12 |
| section 3, step 6, no local maximum of `U_s` | S2T-M05 to S2T-M12 | S2T-D08, S2T-D09, S2T-D10, S2T-D11 |
| section 3, step 6, non-compact `C0` and the lift | none | S2T-D12, S2T-D13, S2T-D14 |
| section 7, sub-lemmas 1 to 3 | M01, M02; M05 to M12; M19 | none |
| section 7, sub-lemmas 4 to 10 | none | D03, D09, D13, D22, D23, D24, D25, D21 |
| dependency facts (Proposition 1, Proposition 5, N1, spin floor) | none | D15, D01, D27, D28 |

Every case of Q-robust is reached: the regular-value branch (`M` a manifold, D07), the `L0 != 0`
Hill scale (M01 to M04, M18), the `L0 = 0` branch (D12), the strict minimum at equal distances
(M05 to M12), the energy/gap bounds (M13 to M15), and the strict-inward scalar toy (M19). The
non-compactness, the path lift, the classification of central configurations and the barrier
assembly are dropped with the ids above; no eligible row claims them.

## Eligible obligations

Notation: `U` is the positive force function, so the potential energy is `-U`; `K` is kinetic
energy; `L` is angular momentum; `I` is the moment of inertia; `x = 1/lambda` is the inverse
scale of a shape with `I = 1`; `gmin` is the least gap; `g_P` is the gap of the kept pair. Route
names are the kind of chemlean step, not a proof file. None of these rows was re-run here; each
is a rational-function identity, an order step or a substitution of the shape the prover already
checks (M01, M02, M05 to M07 and M19 are exactly the child program's checked theorems).

### A. The best scale on a ray (child section 3, step 6; program theorem 1)

**S2T-M01 - best-scale identity (algebra).**
Hyp: `E, U, L, x` are real and `L != 0`.
Concl: `E + U x - (L^2/2) x^2 = E + U^2/(2 L^2) - (L^2/2) (x - U/L^2)^2`.
Step: expand the square and collect; the two sides are the same polynomial.

**S2T-M02 - the identity is a ceiling (order).**
Hyp: `E, U, L, x` real, `L != 0`.
Concl: `E + U x - (L^2/2) x^2 <= E + U^2/(2 L^2)`.
Step: the difference is `(L^2/2)(x - U/L^2)^2 >= 0`; add it.

**S2T-M03 - the ceiling is nonnegative from the spin condition (order).**
Hyp: `E < 0`, `L != 0`, `U` real, `U^2 >= -2 E L^2`.
Concl: `E + U^2/(2 L^2) >= 0`.
Step: multiply `U^2 >= -2 E L^2` by `1/(2 L^2) > 0`, then add `E`; equivalently `2 E L^2 + U^2 >= 0`.

**S2T-M04 - positive root comparison (order, substitution).**
Hyp: `E < 0`, `L != 0`, `U > 0`, `W >= 0`, `W^2 = -2 E L^2`, `U^2 >= -2 E L^2`.
Concl: `U >= W`.
Step: substitute `W^2` for `-2 E L^2` to get `U^2 >= W^2`; `U^2 - W^2 = (U - W)(U + W)`, and
`U + W > 0`, so `U - W >= 0`. Prose: `W` is the positive root `sqrt(-2 E) |L|`.

### B. Equal distances minimise the force function at fixed inertia (program theorem 2)

**S2T-M05 - cubic factorisation (algebra).**
Hyp: `r, rho` real.
Concl: `r^3 - 3 rho^2 r + 2 rho^3 = (r - rho)^2 (r + 2 rho)`.
Step: expand and collect.

**S2T-M06 - the cubic is nonnegative (order).**
Hyp: `r > 0`, `rho > 0`.
Concl: `r^3 - 3 rho^2 r + 2 rho^3 >= 0`.
Step: by M05 it is `(r - rho)^2 (r + 2 rho)`, a square times a positive factor.

**S2T-M07 - reciprocal tangent bound (order, quotient).**
Hyp: `r > 0`, `rho > 0`.
Concl: `1/r >= 3/(2 rho) - r^2/(2 rho^3)`.
Step: M06 reads `2 rho^3 >= 3 rho^2 r - r^3`; divide by `2 rho^3 r > 0`.

**S2T-M08 - weighted tangent sum over the three pairs (order).**
Hyp: `w1, w2, w3 > 0`, `r1, r2, r3 > 0`, `rho > 0`.
Concl: `sum_i w_i/r_i >= (3/(2 rho)) sum_i w_i - (1/(2 rho^3)) sum_i w_i r_i^2`.
Step: M07 for each `i`, multiplied by `w_i > 0` and added.

**S2T-M09 - fixed inertia gives the harmonic bound (substitution).**
Hyp: `w1, w2, w3 > 0`, `r1, r2, r3 > 0`, `rho > 0`,
`sum_i w_i r_i^2 = rho^2 sum_i w_i`.
Concl: `sum_i w_i/r_i >= (sum_i w_i)/rho`.
Step: substitute the second-moment equality into M08; the right side is
`(3/(2 rho) - 1/(2 rho)) sum_i w_i`.

**S2T-M10 - the slack of the tangent bound (algebra).**
Hyp: `r > 0`, `rho > 0`.
Concl: `1/r - 3/(2 rho) + r^2/(2 rho^3) = (r - rho)^2 (r + 2 rho)/(2 rho^3 r)`.
Step: cross-multiply by `2 rho^3 r > 0` and use M05.

**S2T-M11 - a weighted sum of nonnegative slacks is zero termwise (order).**
Hyp: `a1, a2, a3 >= 0`, `w1, w2, w3 > 0`, `sum_i w_i a_i = 0`.
Concl: `a1 = a2 = a3 = 0`.
Step: each `w_i a_i <= sum_j w_j a_j = 0` and `w_i a_i >= 0`; `w_i > 0` gives `a_i = 0`.

**S2T-M12 - equality forces equal distances (order, substitution).**
Hyp: `r1, r2, r3 > 0`, `rho > 0`, and
`1/r_i - 3/(2 rho) + r_i^2/(2 rho^3) = 0` for `i = 1, 2, 3`.
Concl: `r_i = rho` for `i = 1, 2, 3`.
Step: M10 writes each zero as `(r_i - rho)^2 (r_i + 2 rho)/(2 rho^3 r_i)`; the denominator and
`r_i + 2 rho` are positive, so `(r_i - rho)^2 = 0`.

### C. Energy and speed bounds for Proposition 6 (child section 2)

**S2T-M13 - force function from the least gap (order).**
Hyp: `m1, m2, m3 > 0`, `r12, r13, r23 >= d > 0`.
Concl: `m1 m2/r12 + m1 m3/r13 + m2 m3/r23 <= (m1 m2 + m1 m3 + m2 m3)/d`.
Step: `1/r_ij <= 1/d`, multiplied by `m_i m_j > 0` and added.

**S2T-M14 - kinetic energy from the energy (substitution, order).**
Hyp: `P <= B`, `T = E0 + P`, all real.
Concl: `T <= E0 + B`.
Step: substitute `T = E0 + P` and add `E0` to `P <= B`.

**S2T-M15 - each speed from the kinetic energy (order).**
Hyp: `m1, m2, m3 > 0`, `T = (1/2)(m1 |v1|^2 + m2 |v2|^2 + m3 |v3|^2)`, `T <= C`, `C >= 0`.
Concl: `|v_i|^2 <= 2 C/m_i` for `i = 1, 2, 3`.
Step: `(1/2) m_i |v_i|^2 <= T <= C` since the other two terms are nonnegative; multiply by
`2/m_i > 0`.

### D. The kinetic split behind the Hill region (child section 3, step 6)

**S2T-M16 - completed-square identity (algebra).**
Hyp: `m1, m2, m3 > 0`; planar positions `(x_i, y_i)` and velocities `(u_i, v_i)`;
`I = sum_i m_i (x_i^2 + y_i^2) > 0`; `L = sum_i m_i (x_i v_i - y_i u_i)`; `omega = L/I`;
`K = (1/2) sum_i m_i (u_i^2 + v_i^2)`.
Concl: `K - L^2/(2 I) = (1/2) sum_i m_i [(u_i + omega y_i)^2 + (v_i - omega x_i)^2]`.
Step: expand the right side; the linear terms give `omega sum_i m_i (y_i u_i - x_i v_i) = -omega L`
and the quadratic terms give `(omega^2/2) I`; with `omega = L/I` the right side is
`K - omega L + omega^2 I/2 = K - L^2/(2 I)`.

**S2T-M17 - kinetic energy is at least the rigid rotation (order).**
Hyp: the hypotheses of M16.
Concl: `K >= L^2/(2 I)`.
Step: M16 writes `K - L^2/(2 I)` as a sum of squares with positive masses; it is `>= 0`.

**S2T-M18 - Hill region nonnegativity (substitution).**
Hyp: `E0 = K - U` (`U` the positive force function), `I > 0`, `K >= L^2/(2 I)`.
Concl: `E0 + U - L^2/(2 I) >= 0`.
Step: `K = E0 + U`; substitute `K >= L^2/(2 I)` and subtract.

### E. The strict-inward scalar step (child section 3, step 2; program theorem 3)

**S2T-M19 - strict inward step, linear model (substitution, order).**
Hyp: `p(y) = y`, `phi_t(x0) = x0 + t`, `x0 = 0`, `s > 0`.
Concl: `p(phi_{-s}(x0)) < 0`.
Step: `phi_{-s}(0) = -s` and `p(-s) = -s`; `-s < 0`.

## Dropped pieces and why each is ineligible

Each entry names the criterion: **A06** (definite integral or the fundamental theorem), **A15**
(symbolic trigonometry), **W** (wave-integral composition), **S** (cited source, not read),
**J** (unproved read-only join), **E** (external analysis: measure, topology, limits, recurrence,
density), **N** (numerical evidence). No entry needs A06, A15 or W; the labels are kept for
completeness, and none occurs.

| id | dropped piece | why ineligible |
| --- | --- | --- |
| S2T-D01 | Section 3, step 1: `A` is forward invariant, by the first-exit (Nagumo) argument of Proposition 5 of `r2-g3-s2-tail-floor-invariant`. | Unproved read-only join (that leaf's J2) and external first-exit analysis. **J, E.** |
| S2T-D02 | Section 3, step 2, general part: from `p_a(x) = 0` and derivative `> 0`, `p_a(phi_s x) > 0` for small `s > 0`; continuity keeps the others positive; `x` is in the closure of the interior. | Mean-value/differentiability and continuity of the flow. **E.** Its scalar toy is M19. |
| S2T-D03 | J1: the flow on a regular level of `(E, L)` keeps a volume (Gelfand-Leray quotient of Liouville). | Unproved read-only join; measure theory. **J, E.** |
| S2T-D04 | Section 3, step 3: `mu(A)` finite, `mu(phi_t A) = mu(A)`, `A \\ phi_t(A)` relatively open and null, hence empty; `phi_t(A) = A`. | Needs J1 and measure theory. **J, E.** |
| S2T-D05 | Section 3, step 4: no `p_a` vanishes on `A`, by set membership and `phi_s(A) = A`. | Set logic plus step 3 (D03/D04). **E, J.** |
| S2T-D06 | Section 3, step 5: a compact closed `A` is a union of connected components of `M`. | Point-set topology. **E.** |
| S2T-D07 | `M` is a smooth 6-manifold and `(E0, L0)` is a regular value (no relative equilibrium on `M`). | Differential topology and a read regularity assumption. **E, J.** |
| S2T-D08 | Section 3, step 6: on a compact `C0`, `U_s` attains a maximum; a maximum above `c` is an interior local maximum; a maximum equal to `c` makes `U_s` constant. | Extreme-value theorem and compactness. **E.** |
| S2T-D09 | J2: the critical points of `U_s` are the Lagrange triangle and one collinear point per ordering (Euler, Lagrange, Moulton). | Cited textbook, not read. **S.** |
| S2T-D10 | Section 3, step 6: `U_s` has no local maximum; the triangle is the global minimum; a collinear critical point is the minimum along its arc (using `U_s -> infinity` at the arc ends and Moulton uniqueness). | Uses D09, limits, and J5. **S, E, J.** |
| S2T-D11 | J5: the mirror symmetry of `U_s` on the collinear arc, so the gradient there is tangent to the arc. | Unproved hand join. **J.** |
| S2T-D12 | Section 3, step 6: `C0` is not compact; it comes arbitrarily close to a collision, where `U_s` is arbitrarily large and a gap arbitrarily small. Also the `L0 = 0` branch: `F >= 0` reads `U >= -E0` and the ray reaches a triple collision. | Limits, unboundedness and compactness, not a finite implication. **E.** |
| S2T-D13 | J3: components of an analytic sublevel set are path connected (Lojasiewicz, not read). | Cited source, not read. **S.** |
| S2T-D14 | J4: a path of shapes in `{U_s >= c}` lifts to a path in the level, by a continuous unit section along a contractible path. | Unproved hand join. **J.** |
| S2T-D15 | Section 1, point 1 / dependency Proposition 1: `K` the closure of the forward orbit; "there is `K`" is equivalent to the floor (floor iff precompact). | Cited dependency plus compactness. **J, E.** |
| S2T-D16 | Section 1, point 2: (i) and (ii) are not exclusive or exhaustive; a start on a KAM torus can have leavers in every neighbourhood and still stay. | External KAM analysis. **E.** |
| S2T-D17 | Section 1, point 3 and section 3 remark: a compact forward-invariant `K` with interior is invariant both ways; its boundary is a union of whole orbits; strictness is never available; exact tangency is an invariant hypersurface. | Uses J1, measure and topology. **J, E.** |
| S2T-D18 | Section 2, reading argument: a method given finitely many digits of a real says the same of nearby reals, so its verdict is an open condition. | External analysis about algorithms, not a real-arithmetic implication. **E.** |
| S2T-D19 | Section 2, Proposition 6: `R` is closed, compact and forward invariant; (ii) is equivalent to `R` having empty interior, by density of rationals. | Topology and density. **E.** The scalar bounds are M13 to M15. |
| S2T-D20 | Section 2, Proposition 7: the interior of `R` lies in the non-wandering set, by Poincare recurrence. | Needs J1 and measure-theoretic recurrence. **J, E.** |
| S2T-D21 | Section 2: if the non-wandering set has empty interior, (ii) holds for every `d, S1`; this is Herman's question (ICM 1998, section 7, quoted by note 9, not read). | Cited source, not read; external. **S, E.** |
| S2T-D22 | Section 3: Theorem 2 assembly, "no strict barrier set exists", and its named `sorry no_strict_barrier_certifies_any_regular_start`. | Depends on D01 to D14; assembly of named sorries, no strict closure. **E, J, S.** |
| S2T-D23 | Section 4, Q-wall: an invariant compact hypersurface of `M` inside `{gmin >= d}`, or an open set of starts with a floor. | Open; Herman's question. **S, E.** |
| S2T-D24 | Section 5, Q-torus (first part): an a posteriori KAM theorem for the flow with three angles and checked constants (Figueras-Haro-Luque, via note 9, not read). | Open; cited source, not read. **S, E.** |
| S2T-D25 | Section 5, Q-torus (second part): a rational point on a KAM torus; positive measure does not decide it. | Open arithmetic/measure question. **E.** |
| S2T-D26 | Section 5 and the joins table: the `FAMILIES` reading that the 195 starts have no symmetry, and symmetric families are exact by construction. | Read join about another program (`the_end_state.chem.py`) and external. **J, E.** |
| S2T-D27 | Dependency N1: the explicit near-collision family for masses `(1,1,2)` and `k = 1..40`, and the scaling form. | A finite instance (`k <= 40`), not a proof for every `k`; numerical/instance evidence, and not used by Q-robust. **N.** |
| S2T-D28 | Dependency Lemma 2, Corollary 3 and Lemma 4 (spin-floor reduction), and the open `spin_floor_for_all_time`. | Out of scope for this child's barrier claim; the spin floor is the open core. **E, J.** |

## Joins made by reading

No program checks these, and no eligible row rests on them.

- **J-Liouville.** Invariant volume on a regular level (D03).
- **J-central.** The classification of central configurations (D09) and the mirror symmetry (D11).
- **J-analytic.** Path connectedness of analytic sublevel components (D13) and the shape lift (D14).
- **J-barrier.** The first-exit argument (D01) and the differentiability/continuity step (D02).
- **J-homogeneity.** The scaled form `U(lambda s) = U(s)/lambda` and `I(lambda s) = lambda^2 I(s)`,
  read from the definition; M01 to M04 and M18 take the scaled formula as given. Dropped with D12.

## What this ledger does not do

It does not write or run a proof program. It does not edit any existing file. It does not declare
the child or parent S2 strict or closed. The eligible rows certify only the ray identity and its
ceiling, the positive-root comparison, the cubic and its reciprocal tangent bound, the
fixed-inertia minimum and its equality case, the energy and speed bounds, the completed-square
kinetic split, the Hill-region nonnegativity, and the linear inward step. The barrier theorem,
the non-compactness of the shape component, the classification of central configurations, the
path lift, the measure and recurrence arguments, and Q-wall and Q-torus remain dropped and open.
No row above may be read as closing the child.
