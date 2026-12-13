# b4-m1-margin-positive-03-tail-pivot: the per-start compact-tail pivot, and the homographic certificate

Group `m1-margin`, residual **m1-margin-r40** (compact-tail spin floor) of `B-NONH-AUDIT.md`
section 6. Serves node M1 outside H and the S2/M0 compact-tail reading of `LEAF_B.md`; parent
`what_is_left_is_open` through node D. Kind: new math. Program
[b4-m1-margin-positive-03-tail-pivot.chem.py](b4-m1-margin-positive-03-tail-pivot.chem.py)
(16 theorems; `--sorries` lists the four named steps below).

**Status: reduced.** The task's pivot is stated precisely, and one of its two sides is settled: the
homographic tails have an exact, finite, all-time floor certificate, and the homographic part of the
pivot is a decidable finite test (Theorem 1). The other side — that every rational non-homographic
compact tail hits or launches — is **not decided**, in either direction, and is reduced under C3\*
to one arithmetic-dynamical statement (Theorem 2). What is proved unconditionally is the structure
any certificate must have (Theorem 3: thin, non-semialgebraic) and the explicit floors once a spin
floor is available (Theorem 4). The enlarged certificate class branch (B) asks for is defined and
shown to be nonempty only conditional on a hyperbolic invariant set existing inside `R` (Theorem 5).
No rational start is decided. This is **not** closure of M1, of c2, or of r40.

## 0. Sources, and whether they were read

| Source | Status |
| --- | --- |
| [m0-tail-spin-floor.md](m0-tail-spin-floor.md) (all) | **read in full.** Theorems A, B, E; Lemma S/S'; the corrected statements C1, C2; the open core item 5. |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) (all) | **read in full.** Statement P; the class-K barrier (C3, C4); the Cantor lemma; the "most promising next step". |
| [CORE-c2-m1.md](CORE-c2-m1.md) (all) | **read in full.** The per-start trichotomy (c4); the "no open certificate" bar (a4); GMPS U, LS. |
| [r2-g3-s2-tail-floor-invariant.md](r2-g3-s2-tail-floor-invariant.md) (all) | **read in full.** Lemma 2, Corollary 3, Proposition 5, N1, Q1/Q2. |
| [m0-pair-floor-from-spin.md](m0-pair-floor-from-spin.md) (all) | **read in full.** The corrected floor `g >= s^2/(2 kappa)` and the tide bound `|s'| <= 16 a^2/R^3`. |
| [b4-m1-margin-positive-01-compact-trichotomy.md](b4-m1-margin-positive-01-compact-trichotomy.md), [-08-global-turn-m2.md](b4-m1-margin-positive-08-global-turn-m2.md) (all) | **read in full.** The H-free margin equivalence and the global-turn pinch; the B/O/P split. |
| [b4-m1-margin-negative-05-real-nonsummability.md](b4-m1-margin-negative-05-real-nonsummability.md) (all) | **read in full.** The real dichotomy `margin <=> bounded returns <=> W(S) < infinity`. |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [README.md](README.md), [ROUND2.md](ROUND2.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6 | **read.** Node M1; the r40 row; "no node closed". |
| GMPS (arXiv:2207.14351), Zhao, Fejoz, Herman, Moeckel, KAM, Liouville, Painlevé, Sundman | **quoted, not read**, each named where used. Nothing rests on any of them except where a `sorry` says so. |
| C3\*, Moeckel's conjecture | **quoted from C5/C4, not read.** Used only as the named reduction hypothesis. |

Joins that no program checks (each is a named `sorry` in the program, or a hand step below):

| Join | Name | Statement |
| --- | --- | --- |
| J-hom | `homographic_reduces_to_a_kepler_conic` | A homographic motion is `x_i = rho Q a_i` with `rho` a Kepler conic (Theorem 1). |
| J-C3 | `c3_star_classification` | C3\*: invariant algebraic subsets of the fibre of dimension `<= 5` lie in the collinear/mirror-isosceles/homographic families (Theorem 2). |
| J-stab | `a_floored_start_in_the_stable_set_of_a_floored_set` | The forward-asymptotic set of a compact floored invariant set is floored (Theorem 5b). |
| J-piv | `the_pivot_for_rational_starts` | P itself (Theorem 6). **The open core.** |
| J-tri, J-def, J-A | — | Triangle inequality; the definitions of trips/turns/`R(d,S1)`; m0 Theorem A (existence of `J` is NOHIT). |

No float is used in any claim. No source was opened that this file does not mark read.

## 1. The pivot, stated exactly, and two corrections

**Setting.** `G = 1` (else carry `G`). Exact rational masses `m_1, m_2, m_3 > 0`, centre of mass at
rest at `0`. Energy `E < 0`, angular momentum `L` with `ell = |L| != 0`. Hit distance `d > 0` and
section radius `S1` fixed as in `the_end_state`/`fact_what_is_left`. Let `F` be the collision-free
part of the fibre `{E, L}` (translations and rotation removed). For `x in F`, write `phi_t x` for the
flow, `gmin(x) = inf_{t>=0} min_{i<j} |x_i(t) - x_j(t)|` (and `0` if a collision occurs),
`diam(x) = sup_{t>=0} max_{i<j} |x_i(t) - x_j(t)|`. Put

    R(d, S1) = { x in F : gmin(x) >= d  and  diam(x) <= S1 },        H = homographic set.

`H` is the Lagrange equilateral family together with the Euler collinear families, one per choice of
which body is between the others (a finite union of algebraic sets with rational coefficients).

> **Pivot P.** For the fixed data `(masses, E, L, d, S1)`, decide whether `R(d, S1) ∩ Q^8 ⊆ H`:
> every rational state of the fibre whose forward orbit keeps every gap `>= d` and the diameter
> `<= S1` for all time is homographic.

Equivalently (the task's wording): either **every** rational non-homographic state hits (`gmin < d`)
or launches (leaves `diam <= S1`) in finite time, **or** there is a rational non-homographic state in
`R(d, S1)` together with an exact certificate of its floor from a class wider than the semialgebraic
ones. This is `CORE-c5-s2tail` Statement P, re-derived here for node M1.

**Correction 1 (existence is empty).** "There is a forward-invariant `J` through `x0` with gaps
`>= d`" is *equivalent* to `x0 ∈ R(d, S1)` (m0 Theorem A): the maximal such set is
`J*(d) = {x : gmin(x) >= d}` intersected with `{diam <= S1}`. So the whole content of the task is the
**finite description** of `J`, not its existence. All of Theorems 1, 2, 5 below are statements about
which *class of descriptions* is complete.

**Correction 2 (no continuous floor on all of `R`).** If a safe start `z` (`gmin(z) > 0`) is a limit
of hitting starts, then every continuous lower bound `f <= gmin` has `f(z) <= 0` (m0 Theorem E).
So the task's warning — "do not ask for one continuous floor function on a set where `closure(Hit)`
meets safe starts" — is a real restriction. The certificate must be per-start and thin, and the
question "does `closure(Hit)` meet `{gmin > 0}`" is hypothesis (W) of m0, still open. Nothing below
assumes (W) false.

## 2. Theorem A, restated as the frame (m0)

**Theorem A (m0).** `J*(d) = {x : gmin(x) >= d}` is forward invariant; it contains every forward
invariant set with gaps `>= d`; `x0 ∈ J*(d)` iff no hit at distance `d`; and `J*(d)` is closed where
the flow is defined. With the diameter cap, `R(d, S1) = J*(d) ∩ {diam <= S1}` is compact.

*Proof.* m0 section 3. Restated to fix the object the pivot is about. `R(d, S1)` compact: closed
(m0) and bounded (`diam <= S1` bounds positions; gaps `>= d` bound the potential, hence velocities,
by `E < 0`). `[]`

So the pivot is exactly: does every rational point of the compact set `R(d, S1)` lie in `H`?

## 3. Theorem 1: the homographic side is an exact, finite certificate

**Theorem 1.** Let `x0 ∈ H`, `E < 0`, `ell != 0`. Then

(a) the motion is `x_i(t) = rho(t) Q(t) a_i`, `Q(t)` a rotation, `a` a central configuration of the
masses (so `grad_i U(a) = lambda m_i a_i` for some constant `lambda`), and `rho` solves the Kepler
equation `rho'' = -G M_tot lambda / rho^2 + j^2 / rho^3`, `j = ell / I_aa`, `I_aa = sum m_i |a_i|^2`,
`M_tot = m_1 + m_2 + m_3` (join **J-hom**);
(b) `rho` is a conic `rho(theta) = p / (1 + e cos theta)`, `p = j^2 / (G M_tot lambda)`,
`e^2 = 1 + 2 E_rho j^2 / (G M_tot lambda)^2`, with periapse `rho_min = p/(1+e)` and apoapse
`rho_max = p/(1-e)`, both positive and finite for `0 <= e < 1`;
(c) the gaps and the diameter are `r_ij(t) = rho(t) |a_i - a_j|`, so
`gmin = rho_min · phi_min` and `diam = rho_max · phi_max`, with
`phi_min = min_{i<j} |a_i - a_j|`, `phi_max = max_{i<j} |a_i - a_j|`;
(d) `x0 ∈ R(d, S1)` iff `rho_min · phi_min >= d` and `rho_max · phi_max <= S1`, a finite exact test;
hence `H ∩ R(d, S1) ∩ Q^8` is decidable, and its certificate is the triple `(a, j, E_rho)`.

*Proof.* (a) is the standard homographic reduction (join J-hom): with `x_i = rho Q a_i` the
accelerations give `rho'' Q a_i = -G rho^{-2} sum_j m_j (a_i - a_j)/|a_i - a_j|^3`, and the central
configuration condition makes the right side `-G M_tot lambda rho^{-2} a_i`; the rotation term adds
`theta'^2 rho a_i`, and `theta' = ell/(I_aa rho^2)` by angular-momentum conservation. (b) is the
Kepler conic (quoted textbook; program `conic_periapse_and_apoapse_are_positive`,
`a_negative_energy_conic_has_eccentricity_below_one`). (c) is homogeneity of the Euclidean distance:
`|x_i - x_j| = rho |a_i - a_j|` (program `homographic_gaps_scale_with_rho`,
`the_shape_constant_is_the_smallest_pair_distance`); `rho` is bounded below and above on `[0, inf)`
by `rho_min, rho_max`. (d): membership `x0 ∈ H` is a finite exact test (the configuration `x0` must
be proportional to one of finitely many central configurations with rational coefficients, and the
velocity must be the homographic velocity for the derived `rho', theta'`); combining with (c) gives
the exact test. `[]`

**Remark 3.1 (nonempty).** `H ∩ R(d, S1)` is nonempty for suitable data: C4 gives an exact Euler
start, masses `(19, 38, 230)`, three different masses and no symmetry, with an all-time floor
`225/226` and a class-K certificate at `T = 0` (program
`the_c4_euler_floor_is_a_positive_rational_below_one`; quoted from C4, not re-derived). So the pivot
`R(d,S1) ∩ Q^8 ⊆ H` is neither vacuous nor trivially true: its left side contains `H ∩ Q^8`, which
is nonempty, and the question is whether it contains anything else.

**Remark 3.2 (the rational homographic set is thin).** `H ∩ Q^8` is a countable union of algebraic
families of dimension `<= 2` in the `8`-dimensional fibre (one shape parameter per central
configuration, plus the conic and the phase). So if the pivot holds, the rational compact tails are a
measurable-thin set. This matches m0 Theorem B: a region-type certificate forces a d-safe past, so
the homographic certificates are exactly the algebraic ones.

## 4. Theorem 2: the pivot reduces, under C3\*, to one arithmetic statement

**Theorem 2 (reduction).** Assume **C3\*** (join J-C3): every invariant algebraic subset of `F` of
dimension at most `5` lies in the collinear, mirror-isosceles and homographic families. Then for
`ell != 0` and any `x0`, a compact semialgebraic forward-invariant certificate `J` through `x0` with
gaps `>= d` exists **iff** `x0 ∈ H`. Consequently

> the pivot P holds for the data  <=>  every rational state of `R(d, S1)` admits a compact
> semialgebraic (class-K) certificate.

*Proof.* C4 Theorem 2 gives "class-K certificate exists `iff` homographic" under C3\*. Both
directions of the displayed equivalence:
`(=>)` P says `R ∩ Q^8 ⊆ H`; every rational state of `R` is then homographic, and a homographic
state has the class-K certificate of Theorem 1(d).
`(<=)` If every rational state of `R` has a class-K certificate, then by C4 Thm 2 each such state is
homographic, i.e. `R ∩ Q^8 ⊆ H`, which is P. `[]`

**Remarks.** C3\* contains Moeckel's no-partially-rigid-motion conjecture for unequal masses
(quoted, not read). So the pivot is **at least as hard as** C3\*/Moeckel: no proof of P can avoid a
classification of low-dimensional invariant algebraic sets or an arithmetic alternative. This is the
same reduction `CORE-c5-s2tail` section 5 names; the leaf records it because the pivot is the
content of r40.

## 5. Theorem 3: the certificate must be thin and non-semialgebraic

**Theorem 3.** For `x0 ∈ R(d, S1)` with a floored compact tail:

(a) if a compact forward-invariant `J` through `x0` is the closure of its interior, then the orbit
of `x0` is d-safe in the **past** too (all gaps `>= d` for `t in R`); a start just after a close
pass therefore has no region-type `J` (m0 Theorem B);
(b) no continuous lower bound `f <= gmin` is positive at a safe `x0` that is a limit of hitting
starts (m0 Theorem E);
(c) the natural guess `A = {|ell_P| >= sigma_0}` for the nearest pair `P` is **not** forward
invariant: the torque `d ell_P / dt` has no fixed sign (r2-g3 Proposition 5; m0 section 7).

*Proof.* (a) m0 Theorem B items 2-5: `mu(J \\ J_inf) = 0` and `J = closure(interior J)` forces
`J = J_inf`, invariant in both time directions. (b) m0 Theorem E. (c) r2-g3 section 5: the torque is
the tide, whose magnitude is bounded but whose sign is free. `[]`

**Consequence.** Under C3\* (Theorem 2), the only certificates for a non-homographic rational tail
are non-semialgebraic: an analytic invariant torus through `x0`, a validated stable set, or another
invariant manifold whose description is not a finite Boolean combination of polynomial inequalities.
This is exactly the class branch (B) of the task must supply if P is false.

## 6. Theorem 4: explicit floors on any accepted tail

The parent needs explicit constants. Once a floor is available, the constants are rational.

**Theorem 4.** On a tail where the nearest pair `{i, j}` has specific pair spin `|s(t)| >= sigma_0`
and two-body energy `eps(t) <= 0`:

(a) the pair gap obeys `g_P(t) >= sigma_0^2 / (2 kappa)`, `kappa = G m_i m_j`
(m0-pair-floor-from-spin, corrected form);
(b) with `iota` the moment-of-inertia floor of Lemma S (m0) and `rho = sqrt(M_tot iota / mu_s)`,
`mu_s = m_i m_j + m_i m_k + m_j m_k`, any gap below `rho/2` forces **both** other gaps above
`rho/2` (Lemma S' isolation; `min = max - |diff|` and the triangle inequality).

Hence, on such a tail, `gmin >= min( sigma_0^2/(2 kappa), rho/2 )`, an explicit rational lower bound
up to the square roots in `rho`.

*Proof.* (a) m0-pair-floor-from-spin: `s^2 <= r^2 |u|^2` (Lagrange) with `eps <= 0` gives
`r >= s^2/(2 kappa)`, and `|s| >= sigma_0`. Program: `gap_floor_from_spin_floor`. (b) If some gap
`r_ij < rho/2`, then `r_max >= rho` (Lemma S', from `I >= iota` and `I <= (mu_s/M_tot) r_max^2`),
and `|r_ik - r_jk| <= r_ij < rho/2`, so `min(r_ik, r_jk) = r_max - |r_ik - r_jk| >= rho - rho/2`.
Program: `min_equals_max_minus_the_gap`, `a_gap_below_rho_over_two_isolates_both_other_gaps`,
`the_cantor_set_contains_the_rational_one_quarter` (the slide-rule arithmetic). `[]`

**Caveats (honest).** (i) Neither `|s| >= sigma_0` nor `eps <= 0` is derived on the infinite tail
here; the tide only bounds `|s'| <= 16 a^2/R^3`, so a floor `sigma = |s0| - M T` needs `|s0| > M T`,
and from `s0 = 0` the tide creates no floor (program
`the_spin_floor_from_the_tide_can_be_negative`). Deriving `sigma_0 > 0` for all time **is** the r40
core. (ii) `eps <= 0` is a hypothesis, not derived (m0-pair-floor-from-spin, "what is not shown").
So Theorem 4 is the *form* of the answer, conditional on the floor; it does not supply the floor.

## 7. Theorem 5: the enlarged class (branch B), and its coverage question

**Definition (class C_an).** A certificate for `x0` is a compact set `Lambda ⊆ F`, forward
invariant, with `gmin >= d` on `Lambda` and `x0 ∈ Lambda`, presented by an exact real-analytic (or
stable-set) description rather than finitely many polynomial inequalities.

**Theorem 5.**
(a) The maximal such set is `R(d, S1)` itself; it certifies `x0` iff `x0 ∈ R(d, S1)` (m0 Theorem A).
Existence is again NOHIT, so the content is the presentation, exactly as in Correction 1.
(b) If `Lambda` is compact, forward invariant and floored (`gmin >= d_0 > 0` on `Lambda`), then every
`x0` in the forward-asymptotic (stable) set of `Lambda` is floored. *Proof:* the orbit approaches
`Lambda`, so for `t >= T` the gaps exceed `d_0/2`; on the compact segment `[0, T]` the gaps have a
positive minimum by Painlevé/continuity; take the smaller. (join J-stab)
(c) **Coverage is open.** Proving that every rational `x ∈ R(d, S1)` lies on a validated invariant
torus through an exact rational point, or in the stable set of a compact floored invariant set
`Lambda ⊆ R`, is exactly the unresolved part of branch (B). For (b) to be non-vacuous, `R` must
contain a hyperbolic compact invariant set (a bounded homographic orbit is a centre, not hyperbolic,
so its own stable set is trivial); the existence of such a `Lambda` inside `R` is itself open.

*Proof.* (a) m0 Theorem A. (b) as stated. (c) m0 section 6 (hypothesis (W)) and C5 sections 4-5: no
such description is known, and the non-triviality of the class needs a hyperbolic invariant set whose
existence is open. `[]`

## 8. Theorem 6: status of the pivot

**Theorem 6.** For every fixed rational data `(masses, E < 0, L, d, S1)`:

* **(A) is not proved.** No argument is given that every rational non-homographic compact tail hits
  or launches. The obstruction is exactly Theorem 2: it would require C3\* together with an
  arithmetic proof that `R(d, S1)` has no rational point off `H`, or a direct dynamical proof. Both
  are open.
* **(B) is not realised.** No rational non-homographic `x0 ∈ R(d, S1)` is exhibited, with or without
  an exact non-semialgebraic certificate. The only exact element of `R ∩ Q^8` in the tree is
  homographic (C4's `(19, 38, 230)` Euler start). C5's float run to `t = 10^5` is evidence only.
* **No rational start is decided**, in either direction. `: r40` stays open.

*Proof.* Direct: sections 3-7 supply the homographic half and the structure; neither the
non-homographic positive statement nor the non-homographic negative statement is among them. `[]`

**Remark 8.1 (a remark on soft decisions, the Cantor lemma).** If `R(d, S1)` has empty interior (as
Herman's conjecture predicts; quoted from C5, not read), then no finite Boolean combination of open
semialgebraic conditions on the start decides P: `R` is closed and nowhere dense, and a closed
nowhere dense set can be dense in the rationals of its convex hull (program
`the_ternary_cantor_set_contains_the_rational_one_quarter`,
`cantor_construction_keeps_endpoints_rational` model the ternary Cantor set, which contains the
rational `1/4`). So density and nowhere-density alone settle nothing; the pivot is genuinely
arithmetic. Conversely if `R(d, S1)` has nonempty interior, it contains rational points by density,
and P reduces to whether that interior meets the non-homographic set. This is C5's Cantor-lemma
observation, restated for the M1 reading.

## 9. What this leaf does and does not do

* **Does.** States the pivot exactly; corrects the two ill-posed points (Correction 1, 2); proves the
  homographic half with an exact finite certificate and a decidable membership test (Theorem 1);
  proves the reduction of the open half to C3\* (Theorem 2); proves the structural thinness of any
  certificate (Theorem 3); gives the explicit floors conditional on a spin floor (Theorem 4); defines
  the enlarged class and states its coverage question (Theorem 5); records the honest open status
  (Theorem 6).
* **Does not.** Decide P, or its negation, for any start. Derive `sigma_0 > 0` on the tail (that is
  r40 itself). Discharge C3\*, J-hom, J-stab. Use H, GMPS, or any unread source as a premise.
* `strict_closed = false`: the four joins J-hom, J-C3, J-stab, J-piv are named `sorry`s and J-piv is
  the open core.

## 10. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-positive-03-tail-pivot.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-03-tail-pivot.chem.py
```

Exact result: the first prints `ok` then
`not finished (16 theorems; resting 4 on sorry)`. `--sorries` lists exactly the four named steps:
`homographic_reduces_to_a_kepler_conic`, `c3_star_classification`,
`a_floored_start_in_the_stable_set_of_a_floored_set`, `the_pivot_for_rational_starts`. No float
literal appears; every other theorem is exact rational arithmetic. `ruff`/`pytest` and `--sorries`
on `general_theorem.chem.py` are the final judge's and were not run (no file there changed). No other
file was edited; nothing was committed.
