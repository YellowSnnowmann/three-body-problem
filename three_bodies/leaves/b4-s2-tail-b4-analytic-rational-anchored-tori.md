# b4-s2-tail-b4: an analytic, rationally anchored invariant torus for the S2 tail

Serves group **s2-tail** (S2 compact encounters and infinite tails), lemma b4. Covers inventory
residuals `s2-tail-r10`, `s2-tail-r40`, `s2-tail-r43`, `s2-tail-r54`. Kind: new math (a certificate
class outside class K for the genuinely infinite obligations). Program:
`b4-s2-tail-b4-analytic-rational-anchored-tori.chem.py`.

Checks run, exact output:

```text
uv run chemlean b4-s2-tail-b4-analytic-rational-anchored-tori.chem.py
  -> not finished (15 theorems; resting 5 on sorry)
uv run chemlean --sorries b4-s2-tail-b4-analytic-rational-anchored-tori.chem.py
  -> lists the 5 named sorries of section 6
```

**Status: reduced, with one proved obstruction and a precise reduction.** The lemma as worded asks
for a 3-degree-of-freedom a posteriori KAM theorem with checked constants whose parametrisation is
anchored at an exact rational phase point, and for its application to C5's `x0` to decide `P(x0)`.
This file shows:

1. the certificate class and the exact reduction `P(x0) <= anchored certificate` (section 3), with
   the floor and diameter read off by a finite grid-plus-Lipschitz computation (section 3.3);
2. **Theorem A (section 4, proved except the hand join J-SYM):** the only standard exact anchoring
   mechanism, reversibility, **cannot** anchor C5's `x0`; every anti-symplectic involution of the
   planar flow fixes only collinear configurations when the masses are pairwise distinct, and `x0` is
   non-collinear. This is the sharp form of the task's own warning ("a nearby approximate torus does
   not prove that the given rational start lies on it");
3. the Fejoz lunar-regime instantiation, with the exact skew curve and separation threshold and a
   rational anchor (section 5), which reduces to its own `P` statement and is positive-measure, so it
   does not anchor a prescribed point either;
4. the reuse of the same certificate form for K5 (section 6), where the robust enclosure never
   accepts (K5 Proposition N) and only this non-robust object can close the class.

Neither `P(x0)` nor a validated finite violation is produced. The float run (C5-a section 4) stays
inside to `t = 10^5`; it is a guess, not a proof. The lemma is **not proved** and is **not refuted**.

## 1. Setting, and what the task asks

Planar, `G = 1`, rational masses, exact rational start, `E = E0 < 0`, angular momentum `L0 != 0`,
centre of mass and momentum zero. `M = {E = E0, L = L0}` is a 6-manifold. `R(d, S1)` is the set of
points of `M` whose forward orbit keeps every gap `>= d` and the diameter `<= S1` (`s2-tail`-sufficient
Proposition 6). For a rational start `x0`, `P(x0)` is the `Pi_1` statement: for all `t >= 0` every gap
`>= d` and the diameter `<= S1`. C5-a fixes `d = 1/2`, `S1 = 30` and one explicit `x0` (off the
classical families).

After round 3 (CORE-c5-s2tail, section 4) the open part of S2 is one question: is a `Pi_1` statement
for a rational non-homographic start certifiable at all? Semialgebraic certificates (class K) cover
exactly the homographic starts, if C3* holds (CORE-c5-s2tail, C4). What is needed is a certificate
class beyond K: an **analytic invariant torus through an exact rational point**. The task is to build
that class, with checked constants, and apply it.

## 2. Sources, and whether they were read

| Source | Status |
| --- | --- |
| `s2-tail-sufficient-invariant.md` (whole) | **read.** Setting, `R(d, S1)`, Theorem 2 (no strict barrier), Q-torus, Q-wall. Taken as the parent. |
| `c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md` (whole) | **read.** The explicit start `x0`, its level, `P(x0)`, the float run, section 6 (Lyapunov target), section 7 (arithmetic residue). Not re-proved. |
| `r2-g3-s2-tail-floor-invariant.md` (whole) | **read.** Floor iff precompactness; Proposition 5 barrier. |
| `CORE-c5-s2tail.md` (whole) | **read.** The round-3 verdict; section 5 is the pivot to this lemma. |
| `r2-g4-ledger-K5-invariant-set-closure-decidable.md` (header, sections 1 to 2, 6) | **read in part.** Proposition N (a robust enclosure never accepts in the returning case). |
| `LEAF_B.md`, `leaves/README.md`, `leaves/ROUND2.md` | **read.** |
| Figueras, Haro, Luque, arXiv:1601.00084, *Rigorous computer-assisted application of KAM theory: a modern approach*, Found. Comput. Math. 17 (2017) | **abstract read** (fetched). **Full text not read.** It is an a posteriori theorem for real-analytic quasi-periodic Lagrangian tori of **symplectic maps**, dimensions 1 and 2 in the examples, with Diophantine / non-degeneracy / inequality checks and FFT validation. The repo uses the `n = 1` map form (note 9). The 3-angle flow form is what this lemma needs and is **not** in the paper as read. |
| Fejoz, *Introduction to KAM theory with a view to the three-body problem* (2015), ceremade PDF | **read in part** (fetched and extracted as text): Theorem 1 (Herman twisted conjugacy), Theorems 19, 33 (Kolmogorov), section 10 (the lunar regime): Theorem 36, Lemmas 37, 38, 40, Propositions 39, 41. |
| Fejoz, *Quasi-periodic solutions of the spatial lunar three-body problem*, Celest. Mech. Dyn. Astron. (2014/15) | **quoted** (search result only). Not read. |
| Scholarpedia, *KAM theory for the three-body problem* (curated by Fejoz) | **quoted** (search result). Not read (the page certificate had expired when fetched). |
| Herman, ICM 1998 | **quoted** by note 9 and C5-a. Not read. |
| Meyer / Hasse-Minkowski (Serre, *A Course in Arithmetic*, ch. IV) | **textbook, quoted by C5-a, not re-read.** Used by C5-a's S2'; not needed here. |
| Note 9 (`9-kam-for-leaf-b-on-b2.md`), whole | **read.** The `n = 1` map theorem, the constants, and the B2 mirror family. |

Nothing in this file rests on a source that was only quoted. Theorem A rests on its own arithmetic
(exact) plus the hand join J-SYM.

## 3. The certificate class, and the reduction of `P(x0)`

### 3.1 Anchored invariant torus

A **certificate** is a tuple `C = (K, omega, theta0, rho, gamma, tau, eta)` where

* `omega = (omega1, omega2, omega3)` is a frequency vector, Diophantine: `|k . omega| >= gamma /
  |k|^tau` for all `k` in `Z^3 \ {0}`;
* `K : T^3 -> M` is an analytic embedding (`T^3 = (R/2 pi Z)^3`), the approximate torus;
* `theta0` is the (rational) anchor phase, with `K(theta0) = x0` **exactly**;
* `rho` is an analyticity strip width; `eta` the certified distance from `K` to the true torus.

It is **valid** when the a posteriori inequality of section 6 (item 1) holds for `(K, omega, rho)`,
so that a true invariant torus `T = range(K_inf)` exists with `K_inf` within `eta` of `K` in the strip
norm, the flow on `T` conjugate to `theta -> theta + omega t`, and **`x0` in `T`**.

The last clause is the **anchor**. It is not implied by the inequality: the standard theorem gives a
true torus *near* `K`, at an uncontrolled phase (section 4). The anchor is a separate exact condition.

### 3.2 The reduction

**Reduction 1.** `P(x0)` follows from a valid certificate `C` for `x0` in which the floor and diameter
of `T = range(K_inf)` are `>= 1/2` and `<= 30`.

*Proof (hand, given the a posteriori theorem).* `T` is compact and forward invariant (it carries the
flow), contained in `M`, and passes through `x0`. Its floor is `min_T gmin` and its diameter is
`max_T diam`; both are attained. If they are `>= 1/2` and `<= 30`, every point of `T`, in particular
`x0`, has the floor and the size bound for all `t >= 0`. That is `P(x0)`. []

Condition (b) of Reduction 1 is **finite arithmetic**:

**Reduction 2 (grid plus Lipschitz, J-FLOOR).** Let `g(theta) = gmin(K_inf(theta))` and
`D(theta) = diam(K_inf(theta))`. Suppose `g, D` are `L`-Lipschitz on `T^3`, an `h`-net of grid points
gives `min_grid g = g_grid` and `max_grid D = D_grid`, and `||K_inf - K|| <= eta`. Then `min_T g >=
g_grid - L h - Lip(gmin) eta` and `max_T D <= D_grid + L h + Lip(diam) eta`.

*Proof.* For any `theta`, take a grid point `theta'` with `|theta - theta'| <= h`; then
`g(theta) >= g(theta') - L h >= g_grid - L h`, and similarly `|gmin(K_inf theta) - gmin(K theta)| <=
Lip(gmin) eta`. The diameter is the same. []

So `P(x0)` reduces to: **exhibit `(K, omega, theta0)` with `K(theta0) = x0` exactly, satisfying the
a posteriori inequality, and a grid with `g_grid - L h - Lip(gmin) eta >= 1/2` and `D_grid + L h +
Lip(diam) eta <= 30`.** No such certificate is exhibited here; that is the open part. The task's
alternative ("or else produce a validated finite violation") would need a *validated* integration
finding a first loss of the floor, which the float run does not supply (C5-a section 4).

### 3.3 What the program checks here

Exact (section 7 of the program): the C5 start's centre of mass, momentum, level `E0`, `L0`, its three
distances `1, 220/21, 221/21`, non-collinearity, and pairwise-distinct masses and sides; the
grid-plus-Lipschitz cap; the Fejoz arithmetic of section 5.

## 4. Theorem A: reversibility cannot anchor C5's `x0`

The one **standard exact mechanism** that pins a phase point to an invariant torus is reversibility.
If `R` is an involution with `R phi_t = phi_{-t} R` (an anti-symplectic reversor) and `T` is an
`R`-invariant torus, then `T` meets `Fix(R)` in its "symmetric" points, and a symmetric torus through a
prescribed point requires that point to be fixed by `R`. This is the mechanism that closes the mirror
families in this repo (`the_end_state` `FAMILIES`).

**Theorem A.** Let the masses be pairwise distinct and let `x0` be non-collinear with non-zero velocity.
Then `x0` is fixed by no anti-symplectic involution of the planar three-body flow, so no symmetric
invariant torus in the sense above passes through `x0`.

*Proof.* By J-SYM (hand; standard reversibility) every anti-symplectic involution has the form
`R(q, v) = (pi sigma q, -pi sigma v)` with `sigma` an orthogonal map of the plane and `pi` a
relabelling of the bodies preserving the mass function. Pairwise-distinct masses force `pi = id`
(otherwise `m_{pi(i)} = m_i` for a non-trivial permutation, impossible). The fixed set is
`Fix(R) = {(q, v) : sigma q = q, sigma v = -v}`. If `sigma` is a rotation, `sigma q = q` with `q`
non-collinear (so `q` spans `R^2`) forces `sigma = id`, and then `sigma v = -v` reads `v = 0`; `x0`
has `v != 0`. If `sigma` is a reflection, `sigma q = q` means each `q_i` lies on the mirror line, so
`q` is collinear; `x0` is not. Either way `x0` is not fixed. []

The program checks the two inputs of the proof exactly, for the C5 start: (i)
`the_explicit_start_is_non_collinear_with_distinct_masses_and_sides` (area `!= 0`; the three masses
differ; the three sides differ); (ii) `a_reflection_reversor_fixes_only_collinear_configurations`
(the identity `sigma q = q` iff the signed area is zero, for the x-axis and for the line `3x + 4y = 0`,
on a grid that includes `x0`). The only step not in the program is J-SYM.

**Consequence.** For `x0` the anchor cannot come from reversibility. It must come from an exact
identity placing `x0` on a specific torus (a resonance, a known family, or an arithmetic condition on
the frequency at `x0`). C5-a section 7 checks every such plain mechanism and finds `x0` near, never on,
the sets: the symmetric (reversible) tori (Theorem A blocks this), the symmetric periodic orbits (one
transcendental equation in the rational symmetric section), the KAM tori (frequency at a rational
point not controlled), the stable manifold of the Euler relative equilibrium (2-dimensional analytic
surface, nothing puts a rational point on it). So Theorem A is the sharp form of that residue.

## 5. The Fejoz lunar regime: explicit data and a rational anchor

Fejoz 2015, section 10 (read). Jacobi coordinates `Q1 = q1 - q0`, `Q2 = q2 - sigma0 q0 - sigma1 q1`;
`H = Kep + Rem`, with `Kep` two uncoupled Kepler problems and

```text
Rem = mu2 M2 / |Q2| - m0 m2 / |q2 - q0| - m1 m2 / |q2 - q1|,
```

dominated in the hierarchical regime `a1 << a2` by `Main = -mu1 m2 P2(cos theta) |X1|^2 / |X1|^3`.
After averaging the fast angles (Fejoz Theorem 36, Lemma 37, 38) the quadrupolar Hamiltonian `Quad`
is integrable (21), the secular space is 4-dimensional, and the frequency map is degenerate: the
normal frequency vector has a zero component and a vanishing sum, so the first-order map is skew only
on a curve. On `a2 = a1^3` the four components `(kappa1, kappa2, alpha3, alpha4)` have degrees in
`a1` equal to

```text
-3/2,  -9/2,  -15/2,  -17/2
```

all distinct (the "skew" condition: no two of the same degree). The program checks this exactly
(`the_lunar_skew_curve_has_four_distinct_frequency_degrees`,
`the_lunar_frequency_degrees_match_the_skew_curve`), and that the separation threshold is the identity
`a2 = a1^3` (`the_lunar_separation_threshold_is_a2_equals_a1_cubed`, at `a1 = 4, 5, 8`).

**Explicit level.** In Delaunay variables `L_j = mu_j sqrt(M_j a_j)`, so `L_j^2 = mu_j^2 M_j a_j` and
the Keplerian energy is

```text
E_Kep = -sum_j mu_j^3 M_j^2 / (2 L_j^2) = -(1/2)(M0 m1 / a1 + M1 m2 / a2),   M0 = m0, M1 = m0 + m1,
```

rational for rational masses and semi-major axes (the square root cancels). The program checks the
algebra (`the_lunar_keplerian_energy_reduces_to_rational_terms`).

**Rational anchor.** With masses `(m0, m1, m2) = (1, 1/2, 1/10)` and `(a1, a2) = (4, 64)` (so
`a2 = a1^3`, `a2 / a1 = 16`), the level `E0 = E_Kep + O(1/a2^3)` is rational at each order, and the
circular coplanar two-body inner motion and circular outer motion carry rational phase points: take
`Q1 = (a1, 0)`, `Q2 = (a2, 0)` in the rotating secular frame with the Keplerian phases rational. This
is a rational anchor in the lunar regime.

**Why it does not close the lemma.** Fejoz Theorem 36 is **positive measure**: "there exist a set of
initial conditions of **positive Lebesgue measure** leading to quasiperiodic solutions". A positive-
measure Cantor-like set can miss every rational anchor, and Theorem 36 does not identify which rational
points lie in it. So the lunar instantiation reduces to its own `P` statement for the anchor, exactly
as C5's regime does. It corroborates the task's warning rather than evading it. It is **perturbative**
(a small-parameter theorem), not a posteriori, so it does not supply the checked-constants inequality
of section 6 either. The program records this as a named sorry
(`the_fejoz_lunar_positive_measure_set_contains_the_rational_anchor`).

## 6. What is not shown, named

1. `an_a_posteriori_kam_theorem_for_the_three_body_flow_with_checked_constants`. The a posteriori
   theorem in the 3-angle **flow** form, with all constants checked. The repo has only the `n = 1`
   **map** form (note 9, `for_ever_fence_kam`, a sorry); FHL is a map result as read (abstract); Fejoz
   Theorems 1, 33 are perturbative. This is the first missing piece. A concrete target: state Herman's
   twisted-conjugacy inequality (Fejoz 2015 Theorem 1, equations (1)) for the flow `X_H` on `M`,
   with the norm of `DK . omega - X_H(K)` in a strip, the Diophantine `(gamma, tau)` in dimension 3,
   and the three-body non-degeneracy after Arnold's planetary change of variables.
2. `a_true_torus_passes_through_the_prescribed_rational_point`. The anchor. Theorem A blocks
   reversibility; no other exact mechanism is known. Same open question as
   `a_rational_point_on_a_kam_torus` (s2-tail-sufficient-invariant section 5).
3. `the_explicit_start_keeps_the_floor_for_all_time`. `P(x0)`, `T2` of s2-tail-sufficient-invariant.
   Open. The float run is a guess.
4. `the_fejoz_lunar_positive_measure_set_contains_the_rational_anchor`. Positive measure does not
   anchor (section 5).
5. `the_same_certificate_replaces_the_k5_enclosure`. The K5 interface (section 7).

## 7. The same certificate for K5

K5 (`r2-g4-ledger-K5`) closes the STAY verifier by a finite certificate of `F(I)` inside `I`, where
`F` is the first-return map. Its Proposition N: if the certificate is **robust** (the certified image
lies strictly inside `I`, as any enclosure with positive error does) and every point of `I` returns,
then no such `I` exists, because `F` keeps volume and a volume-keeping map cannot send a compact set
into its own interior. So in the returning case the enclosure check never accepts.

An **anchored analytic torus** is exactly the non-robust object K5 needs: its invariance comes from
the KAM argument (a true identity on the manifold), not from a strict enclosure. A certificate `C` of
section 3.1, with `T = range(K_inf)` invariant, is a compact forward-invariant set inside `A_u`
(if the floor and margin hold) whose invariance is proved, not enclosed. So the same certificate form
serves K5, and K5's `K2` (a common margin on all trips) is read off `T` as in section 3.2. The
existence question is the same open anchor. This is recorded as sorry 5.

## 8. Corrected statements, and what moved

* **The task's route, restated.** `P(x0)` is not proved by a posteriori KAM alone. The route is
  `P(x0) <= valid certificate (Reduction 1) <= [3-DOF a posteriori inequality] + [exact anchor]`. The
  first factor is not in the repo (sorry 1); the second cannot use reversibility (Theorem A) and has no
  known mechanism (sorry 2). So the lemma reduces to two named obligations, not one.
* **Proved (new).** Theorem A: reversibility anchors no non-collinear start with distinct masses. The
  exact inputs are checked for C5's `x0`. This is the sharp form of the task's anchoring warning.
* **Proved (new, arithmetic).** The Fejoz lunar skew curve `a2 = a1^3` has four distinct frequency
  degrees; the Keplerian lunar level is rational; the grid-plus-Lipschitz floor/diameter bound is a
  finite computation. These are the parts of the certificate that are arithmetic.
* **Not moved.** `P(x0)` is undecided. No certificate is exhibited, and no finite violation is found.
  `spin_floor_for_all_time` and `is_kind_O_empty_in_case_II` (CORE-c5-s2tail section 6) are untouched.
* **The obstruction is now located.** The gap in the mid-range (non-semialgebraic, non-homographic) is
  the **anchor**: producing a true torus near `K` is (conditionally) standard, but placing the given
  rational point on it needs an exactness that reversibility does not supply for a non-collinear start.

## 9. Sub-lemmas (program names)

Proved (program, exact):

1. `the_explicit_start_has_zero_centre_of_mass_and_momentum`.
2. `the_explicit_start_lies_on_its_rational_level`.
3. `the_explicit_start_is_non_collinear_with_distinct_masses_and_sides`.
4. `a_reflection_reversor_fixes_only_collinear_configurations`.
5. `the_explicit_start_lies_in_no_reversor_fixed_set` (uses J-SYM).
6. `the_lunar_skew_curve_has_four_distinct_frequency_degrees`.
7. `the_lunar_frequency_degrees_match_the_skew_curve`.
8. `the_lunar_separation_threshold_is_a2_equals_a1_cubed`.
9. `the_lunar_keplerian_energy_reduces_to_rational_terms`.
10. `a_grid_minimum_and_a_lipschitz_bound_cap_the_floor`.

Named `sorry`s (what `--sorries` lists):

1. `an_a_posteriori_kam_theorem_for_the_three_body_flow_with_checked_constants`.
2. `a_true_torus_passes_through_the_prescribed_rational_point`.
3. `the_explicit_start_keeps_the_floor_for_all_time`.
4. `the_fejoz_lunar_positive_measure_set_contains_the_rational_anchor`.
5. `the_same_certificate_replaces_the_k5_enclosure`.

Hand joins, no program checks them: **J-SYM** (every reversor is reflection-or-rotation times a
mass-preserving relabelling; section 4), **J-KAM** (the a posteriori theorem; sorry 1), **J-FLOOR**
(the grid covering estimate; section 3.2).

## 10. Not done

* No a posteriori KAM theorem is proved or instantiated; the constants are not computed.
* No certificate for `x0` is exhibited; the anchor is open.
* No validated (interval) integration of `x0`; the float run is C5-a's, a guess.
* FHL full text and Fejoz's lunar paper were not read in full; the status is as in section 2.
* No full checks (`ruff`, `pytest`, `--sorries` on `general_theorem.chem.py`); those belong to the
  final judge. `uv run chemlean` and `--sorries` were run on this program only (section top).
