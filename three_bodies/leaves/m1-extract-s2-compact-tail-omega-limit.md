# m1-extract-s2-compact-tail-omega-limit: mechanical micro-ledger for child s2-compact-tail-omega-limit under parent S2

Date: 2026-12-14. Read-only extraction. No proof program is written and no existing file is
edited. This file adds one ledger and closes nothing.

## Scope and sources

Parent **S2** is the `LEAF_B.md` row "An admitted inward crossing, or the initial compact
state": keep all gaps `>= d` until the next launch, including an infinite compact tail if
there is none, and return a valid certificate for the next launch. The child covered here is
the infinite-tail branch, [s2-compact-tail-omega-limit.md](s2-compact-tail-omega-limit.md). Its
program is [s2-compact-tail-omega-limit.chem.py](s2-compact-tail-omega-limit.chem.py).

Read for this extraction: the child leaf in full; its program in full; the `LEAF_B.md` rows S1,
S2, M0 and the S2 subtree (lines 36-38, 108, 110); and the prover note that `show` accepts
rational functions, polynomial inequalities proved by nonnegative sums, `given`, `exact`, and
`sorry`, with integer powers only. The child's own linked programs `the_end_state.chem.py` and
`what_staying_rests_on.chem.py` were **not** reopened; nothing below rests on them. Sibling
leaves that claim to close the child's `H_I` (for example `b4-s2-tail-m0-hypothesis-w.md`) were
not read and are not used; the ledger records `H_I` as the child itself leaves it, open. No
paper and no note was read.

**Joined by reading, checked by no program.** The child's own joins J1-J5 stand: sections 2, 4,
5, 6 are hand proof; the program checks only section 3's scalar algebra and the planar Lagrange
identity; the 3D Cauchy-Schwarz (J2) is read; Liouville in the original coordinates (J3) is
read; "robust certificate" is a definition (J4); no float run is used (J5). The physical
identifications of `I`, `T`, `U`, `E`, `L`, `g`, `R`, `K`, `X`, `Omega` are read joins, not
algebra.

## The exact remaining claim

Fix an exact start `x0`, `E < 0`, `L != 0`, no exit (`R(t) <= S1`), no hit (`g(t) > 0` for all
`t >= 0`). The child's remaining claim is a bundle:

1. **Part (a), floor case (Prop 1).** If `inf_t g(t) = d0 > 0`, the orbit lies in the compact
   set `K = {R <= S1, g >= d0, E fixed}`; hence `Omega` is nonempty, compact, invariant,
   `dist(x(t), Omega) -> 0`, and `Omega subset {g >= d0}`.
2. **Part (a), general case (Prop 2).** Under `H_I: inf_{t>=0} I(t) > 0` the same holds in the
   regularised space `X`.
3. **Section 3 reduction of `H_I`.** From Lagrange-Jacobi, Sundman's inequality, the change
   `u = I^(3/4)`, and a descent bound, `H_I` follows from a uniform bound `|I'| <= M` at entry
   into `{I < I0}`, with the explicit constant `I0/(1 + M^2/(2 L^2))^2`.
4. **Part (c).** `Omega` meets the binary-collision set `Z` iff `liminf g = 0`.
5. **Part (c').** The open question whether an orbit exists with no hit and `liminf g = 0`.
6. **Prop 4.** No hit and `Omega cap Z = empty` imply `inf_t g > 0`.
7. **Part (b).** The task's equivalence is false as written; the corrected statement is
   Theorem B (a forward-invariant closed set in `{g >= d}` containing `x(T0)`).
8. **Theorem R and Corollaries R1-R3.** A robust certificate forces an open set `W`, a compact
   `A = closure(W)` of whole orbits, recurrence, a past test, and a remark on the dynamics.

## Method and drop rule

A row is **eligible** only when it is a self-contained elementary implication that current
chemlean can check: a finite polynomial or rational identity, an order or division step with
explicit sign antecedents, or a substitution. Explicit scalar hypotheses appear only as the
exact antecedents of that one step; no desired conclusion is written as a hypothesis. A row is
**dropped** if it needs A06 (definite integral or FTC2), A15 (symbolic trigonometry), the
wave-integral composition, a cited mathematical source, an unproved read-only join, external
analysis (limits, continuity, topology, differentiation, convexity), or numerical evidence.
The child uses none of A06, A15, or a wave integral.

The prefix `S2CT` is this child's. `L2` denotes the squared angular momentum `L^2` (`> 0`).

## Coverage of the child's cases

| Case of the claim | Eligible rows | Dropped pieces (ids below) |
| --- | --- | --- |
| prop 1, compact set `K` (bounded gaps -> bounded `U`, `T`, speeds) | S2CT-10, S2CT-11, S2CT-12, S2CT-13 | S2CT-D01, S2CT-D06, S2CT-D17 |
| prop 1, omega-limit conclusion (`Omega` nonempty/compact/invariant) | none | S2CT-D06 |
| prop 2 (`H_I`, compact piece of `X`) | none | S2CT-D03, S2CT-D05 |
| section 3, Lagrange-Jacobi and Sundman algebra | S2CT-01, S2CT-02, S2CT-03, S2CT-04 | S2CT-D18 |
| section 3, `u = I^(3/4)` descent and Lemma 3 constant | S2CT-05, S2CT-06, S2CT-07, S2CT-08, S2CT-09 | S2CT-D04 |
| section 3, the `|I'|` bound itself | none | S2CT-D03, S2CT-D04 |
| part (b), task equivalence refuted | S2CT-14, S2CT-15 | S2CT-D10 |
| part (b), Theorem B corrected | none | S2CT-D11 |
| part (c), `Omega` meets `Z` iff `liminf g = 0` | none | S2CT-D07 |
| part (c'), existence with no hit and `liminf g = 0` | none | S2CT-D09 |
| prop 4, no hit plus `Omega cap Z = empty` gives a floor | none | S2CT-D08 |
| Theorem R, robust certificate -> open invariant set and past | none | S2CT-D12 |
| Corollary R1, backward-segment necessary test | none | S2CT-D13 |
| Corollary R2, invariant set / first integral | none | S2CT-D14 |
| Corollary R3, positive-volume dynamics | none | S2CT-D15 |
| regularised measure | none | S2CT-D16 |
| leaf question (rational family, no KAM) | none | S2CT-D19 |
| float / numerical evidence | none | S2CT-D20 |
| sources, joins, physical identifications | none | S2CT-D01..D18 |

## Eligible obligations (dependency order)

Each row is one step. "Checked by" names the child-program theorem when the exact theorem is
already there; otherwise the row is a proposed atomic step of the child's own hand proof, of
the same rational/order shape the child program already checks and is expected to be accepted
by current chemlean.

| id | exact hypotheses | exact conclusion | one proof step | checked by |
|---|---|---|---|---|
| S2CT-01 | `Ipp = 4*E + 2*U`; `E = T - U` | `2*T = Ipp - 2*E` | substitute `E` and expand; both sides have one normal form | new (Lagrange-Jacobi substitution, section 3) |
| S2CT-02 | reals `qx,qy,vx,vy` | `(qx*vx + qy*vy)^2 + (qx*vy - qy*vx)^2 = (qx^2+qy^2)*(vx^2+vy^2)` | expand both sides; the mixed terms cancel | `lagrange_identity_in_the_plane` |
| S2CT-03 | `s > 0`; `u2 = (3/4)*q/s - (3/16)*p^2/s^5` | `u2*s^5 = (3/4)*(s^4*q - p^2/4)` | multiply by `s^5` and clear; both sides coincide | `i_to_the_three_quarters_is_convex_when_i_i2_beats_a_quarter_of_i1_squared` |
| S2CT-04 | `I > 0`, `w > 0`, `4*w*I <= L2`, `I*Ipp >= L2 + p^2/4 - 2*w*I` | `I*Ipp >= L2/2 + p^2/4` | `4*w*I <= L2` gives `-2*w*I >= -L2/2`; add to the lower bound | `a_small_i_gives_half_the_spin_term` |
| S2CT-05 | `q > 0`; `a = (3/4)*q*M`; `b = q^2` | `a^2 = (9/16)*b*M^2` | square the equation for `a` and substitute `b = q^2` | new (entry-speed square) |
| S2CT-06 | `L2 > 0`; `k = 3*L2/8`; `k > 0`; `a^2 = (9/16)*b*M^2` | `a^2/(3*k) = b*M^2/(2*L2)` | substitute `k` and cancel the common factor `9/8` | new (dip constant) |
| S2CT-07 | `k > 0`; `(3*k/2)*m <= a^2/2 + (3*k/2)*n` | `m <= n + a^2/(3*k)` | subtract `(3*k/2)*n` and divide by `3*k/2` | `the_dip_depth_bound_from_the_decreasing_energy_like_sum` |
| S2CT-08 | `m <= n + a^2/(3*k)`; `n = b`; `a^2/(3*k) = b*M^2/(2*L2)`; `k > 0`; `L2 > 0` | `m <= b*(1 + M^2/(2*L2))` | substitute `n` and `a^2/(3*k)`, then factor out `b` | new (dip in inverse-root variables) |
| S2CT-09 | `m > 0`, `b > 0`, `c > 0`, `Imin > 0`, `I0 > 0`; `m^2*Imin = 1`; `b^2*I0 = 1`; `m <= b*c` | `Imin >= I0/c^2` | square `m <= b*c` (all positive), substitute `m^2 = 1/Imin` and `b^2 = 1/I0`, cross-multiply by `Imin*I0` | new (inertia floor, Lemma 3 constant) |
| S2CT-10 | `g > 0`, `d0 > 0`, `g >= d0`, `m1 > 0`, `m2 > 0` | `m1*m2/g <= m1*m2/d0` | `g >= d0 > 0` gives `1/g <= 1/d0`; multiply by `m1*m2 > 0` | new (one potential term) |
| S2CT-11 | `d0 > 0`; `U = u12 + u13 + u23`; `u12 <= M12/d0`, `u13 <= M13/d0`, `u23 <= M23/d0`; `M = M12 + M13 + M23` | `U <= M/d0` | add the three inequalities and substitute `U` and `M` | new (sum of potential terms) |
| S2CT-12 | `E = T - U`; `U <= Umax` | `T <= E + Umax` | `T = E + U` and `U <= Umax`; add `E` | new (kinetic upper bound) |
| S2CT-13 | `m1 > 0`; `(1/2)*m1*v1sq <= T`; `T <= Tmax` | `v1sq <= 2*Tmax/m1` | combine to `(1/2)*m1*v1sq <= Tmax`; multiply by `2/m1 > 0` | new (speed bound from one kinetic term) |
| S2CT-14 | `g <= d`; `d < d1` | `g < d1` | transitivity `g <= d < d1` | `a_sup_step_is_a_gap_of_one_more_than_d_at_the_witness` |
| S2CT-15 | `d < d1`; `d > 0`; `g = d` | `g >= d` and `g < d1` | substitute `g = d`; reflexivity `d >= d`, then the hypothesis `d < d1` | new (strict-floor witness; the closed condition is not the strict one) |

All fifteen rows are conditional rational algebra and order. S2CT-02, S2CT-03, S2CT-04, S2CT-07
and S2CT-14 are already checked by the child program. S2CT-01, S2CT-05, S2CT-06, S2CT-08,
S2CT-09, S2CT-10, S2CT-11, S2CT-12, S2CT-13 and S2CT-15 are atomic pieces of the same hand
proof; none is a desired conclusion disguised as a hypothesis.

**Note on S2CT-09.** This is exactly Lemma 3's conclusion with `c = 1 + M^2/(2*L2)`, in the
form current chemlean needs (a positive square root is replaced by a variable `m` with
`m^2*Imin = 1`, so no rational power appears).

## Dropped pieces, and why each is ineligible

| id | piece of the child's claim | ineligibility |
|---|---|---|
| S2CT-D01 | **`regularised_space_facts`** (Levi-Civita/KS regularised space is a smooth complete manifold, `g` continuous, physical time increasing) | cited mathematical source (textbook, not read), and an unproved read-only `sorry`; external analysis of the time change |
| S2CT-D02 | **J2**, the quaternion 3D Cauchy-Schwarz `(I'/2)^2 + |L|^2 <= I*2T` | unproved read-only join; only the planar scalar identity S2CT-02 is checked |
| S2CT-D03 | **`H_I` / `inertia_stays_away_from_zero`** (`inf_t I > 0`), and the uniform bound on `|I'|` at entry into `{I < I0}` | open in the child (section 6, item 1); the partition of kinetic energy among pairs is not controlled. Not an elementary implication |
| S2CT-D04 | convexity of `u = I^(3/4)` on a maximal interval where `I < I0`, "first descends then ascends", and the derivative `d/dt(u'^2/2 + (3k/2)u^(-2/3)) = u'(u'' - k*u^(-5/3)) <= 0` | external analysis (differentiation and convexity); only the algebraic consequence S2CT-07 is kept |
| S2CT-D05 | **Prop 2**, "the orbit lies in a compact piece of `X`" and the regularised-velocity bound from the regularised energy equation | unproved read-only hand join plus external analysis; the regularised space itself is D01 |
| S2CT-D06 | **omega-limit facts** (nonempty, compact, invariant, `dist(x(t), Omega) -> 0`) and `Omega subset {g >= d0}` from continuity of `g` and closedness of `{g >= d0}` (`tail_lemma_needs_compactness`) | cited mathematical source / textbook, and an unproved read-only `sorry`; topology and limits are external |
| S2CT-D07 | **part (c)**, both directions of "`Omega` meets `Z` iff `liminf g = 0`", including that a limit with `g = 0` is a binary collision | external analysis (continuity, compactness, subsequences, limits); the identification of `Z` is a read join |
| S2CT-D08 | **Prop 4**, "no hit and `Omega cap Z = empty` imply `inf_t g > 0`", and its non-computability | external analysis (continuous `g` on a compact segment, `dist(x(t), Omega) -> 0`) plus a non-computability claim |
| S2CT-D09 | **part (c')**, existence of an orbit with no hit, bounded, `E < 0`, `L != 0`, `liminf g = 0` | open; the child says it has no construction |
| S2CT-D10 | the flow-level **middle-window counterexample** to the task's (b) equivalence, and "`T1 <= T0` is not forced" | model / external analysis of a general flow; only the scalar strictness is kept (S2CT-14, S2CT-15) |
| S2CT-D11 | **Theorem B** as a flow statement: `N = closure of the forward orbit` is forward-invariant and closed, and the `(<=)` membership implication `x(t) in N subset {g>=d}` | topology and the flow map are read joins; the d'-versus-d strictness content is S2CT-14/S2CT-15 only |
| S2CT-D12 | **Theorem R**: `F`, `W = int F`, and `A = closure(W)` open/closed/compact, `phi_t(A) = A`, Liouville volume, Poincare recurrence | cited mathematical sources (Liouville, Poincare) plus measure theory and topology; external analysis |
| S2CT-D13 | **Corollary R1**, the backward-segment necessary test | numerical / validated-enclosure evidence; external integration of the past |
| S2CT-D14 | **Corollary R2**, "`A` is a union of whole orbits", invariant sets versus level sets of a smooth integral, the trapped-region reading | reading / external; a first-integral claim is not an elementary implication |
| S2CT-D15 | **Corollary R3**, "`int F = empty` for generic Arnold diffusion", positive-volume dynamics | reading / external analysis; cites dynamics not derived here |
| S2CT-D16 | the **regularised measure** (the time-changed flow keeps a measure) | cited mathematical source (quoted, not shown) |
| S2CT-D17 | **physical identifications** of `I = sum m_i|q_i|^2`, `T`, `U`, `E = T - U`, `L`, `g`, `R`, `K`, `X`, `Omega`; that `K` is the compact set of Prop 1 | physical-modelling read join; the algebra S2CT-10..S2CT-13 is conditional on it and proves nothing about the real flow by itself |
| S2CT-D18 | using S2CT-02 to obtain the **3D** Sundman inequality and the scalar derivation of `I*Ipp >= L2 + p^2/4 - 2wI` from the joint quaternion identity | the 3D step is D02; the connection from the physical flow to the scalar antecedents is a read join |
| S2CT-D19 | the **leaf question**: a family of rational starts off symmetry with a robust certificate and no KAM tori | open / external; no family is proposed |
| S2CT-D20 | any **float run** or numerical value of `d0`, `d'`, `T1`, `M`, or `I0` | numerical evidence; a float run is a guess, not a proof |

**Explicit check against the forbidden categories.** This child imports **no** A06 (no
definite integral or FTC2), **no** A15 (no symbolic trigonometry), and **no** wave-integral
composition. Its non-mechanical parts are the cited textbook facts (D01, D06, D12, D16), the
open `H_I` and (c') (D03, D09), the read joins (D02, D05, D17, D18), and the external analysis
(D04, D07, D08, D10, D11, D12), each tagged with the category that excludes it.

## What this reduces to

The mechanical part of this child is exactly S2CT-01..S2CT-15: the Lagrange-Jacobi
substitution, the planar Lagrange identity, the `u = I^(3/4)` convexity identity, the
half-spin order step, the entry-speed square, the dip constant, the dip-depth order step, its
inverse-root form, the inertia-floor inversion, the compactness bounds for Prop 1 (one
potential term, the sum, the kinetic bound, one speed), and the strict-gap/strict-floor order
facts behind the refutation of the task's (b). It does **not** prove `H_I` (D03), does not
prove that `Omega` exists as a compact invariant set (D06), does not prove part (c) or the
(c') existence question (D07, D09), does not prove Prop 4 (D08), and does not prove Theorem B
or Theorem R (D11, D12). What remains and blocks parent S2's infinite-tail branch is
non-mechanical: the cited regularisation and omega-limit theory, the open `H_I`, the open
existence for (c'), and the Liouville/recurrence argument of Theorem R. Hence this ledger
claims **no strict closure**, and `strict_closed` stays false.
