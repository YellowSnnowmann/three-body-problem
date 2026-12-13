# b4-r-return-pair-energy-sign-and-analyticity

Serves nodes **R** and **M0** of [LEAF_B.md](../../LEAF_B.md). Residuals **r-return-r15**
(pair-energy sign) and **r-return-r14** (turn accumulation). Kind: new mathematics (an exact
identity), a robust refutation, and an analytic theorem. Program:
[b4-r-return-pair-energy-sign-and-analyticity.chem.py](b4-r-return-pair-energy-sign-and-analyticity.chem.py)
(runs; 25 theorems, 1 resting on a named `sorry`, 17 on their stated `given(...)` hypotheses).

**Status: refuted** (the sign clause as a pointwise implication), **with a proved correction**.
The lemma asks three things:

1. prove `eps <= 0` for the nearest pair at every near-encounter on the tail, for all time;
2. derive the spin floor from the tide (over a stretch of length `T` need `|s0| > 16 a^2 T/R^3`;
   over an infinite tail this needs a summability or an invariance);
3. prove the analyticity join that turn times cannot accumulate at a finite time.

This escalation adds one new exact identity, **(★) the pair-energy sum rule**, and uses it to
say precisely *why* the sign is not forced. What it finds:

- **(1) Refuted as a pointwise implication, now robustly and structurally.** `eps <= 0` does
  **not** follow from the instantaneous M0 conditions (`E < 0`, every gap `>= d`, `R <= S1` at a
  state). By the new identity
  **(★)** the nearest pair's energy is algebraically coupled to the two far-pair energies, which
  those hypotheses leave free — so no argument from them alone can give the sign. A whole
  **interval** of exact starts meets every pointwise hypothesis with `eps > 0` (Part A1); the
  first pass's single witness is the endpoint `s = 21/20`. The **orbit-level** form (a genuine M0
  orbit carrying such an encounter) is **not** refuted here and stays open; it is the same hair
  as clause (2).
- **(2) Reduced** to the known open core, unchanged. The finite-stretch tide bound is real; its
  local budget over the tail need not be summable. The all-time floor still needs a global
  invariant, and is the c5/M1 core.
- **(3) Proved** given the named joins. Exterior turn times have no finite accumulation point, by
  a `C^2`/Taylor argument that quotes no analyticity; an orbit with infinitely many turns has no
  final unbounded trip. This closes r-return-r14 and confirms
  [b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md).

No node closes. No rational start is decided. The refutation of clause (1) is not treated as
closure of M0.

## 0. Setting

`G = 1`, masses `m_1, m_2, m_3 > 0`, centre-of-mass frame, `E = -W < 0`, `NO-HIT(d)`: every gap
is `>= d > 0` for all `t >= 0`. For the pair `{a,b}`:

```
r_ab = |x_a - x_b|,  u_ab = |v_a - v_b|^2,  kappa_ab = m_a + m_b,
eps_ab = u_ab/2 - kappa_ab/r_ab        (the specific two-body energy of the pair).
M = m_1 + m_2 + m_3,  T = sum_{a<b} (1/2)(m_a m_b/M) u_ab,  U = sum_{a<b} m_a m_b/r_ab,
E = T - U.
```

The **M0 compact tail** is the case with a finite `t_0` and `R(t) <= S1` for all `t >= t_0`,
where `R` is the distance of the third body from the centre of the nearest pair. A **near
encounter** is a time when the nearest gap is small (at or near the floor `d`).

## 1. The new exact identity: the pair-energy sum rule (★)

**Theorem (★).** `sum_{a<b} m_a m_b eps_ab = M E + m_1 m_2 m_3 sum_{a<b} 1/r_ab.`

*Proof.* Expand `eps_ab`:

```
sum_{a<b} m_a m_b eps_ab = sum_{a<b} m_a m_b u_ab/2  -  sum_{a<b} m_a m_b kappa_ab/r_ab.
```

The first term is `M T`: the **Jacobi/Gibbs kinetic split** `T = sum_{a<b} (m_a m_b/M) u_ab/2`
(join J-A0a; standard, Goldstein/Whittaker, quoted). For the second term, `kappa_ab = M - m_c`
where `c` is the third body, so `m_a m_b kappa_ab = M m_a m_b - m_a m_b m_c = M m_a m_b - P3`
with `P3 = m_1 m_2 m_3` (join J-A0c; trivial). Hence

```
sum_{a<b} m_a m_b kappa_ab/r_ab = M sum_{a<b} m_a m_b/r_ab - P3 sum_{a<b} 1/r_ab = M U - P3 sum 1/r_ab.
```

Subtracting, `sum_{a<b} m_a m_b eps_ab = M T - M U + P3 sum_{a<b} 1/r_ab = M E + P3 sum 1/r_ab`.
`square`

Programs: `the_pair_energy_sum_rule` (the identity, symbolic, no hypothesis);
`the_sum_rule_component_is_the_kinetic_split` and `the_potential_difference_uses_the_third_mass`
(the two components). The identity is a polynomial identity in `(m_a, r_ab, u_ab)`, checked
symbolically by chemlean; a deliberately falsified version is rejected with an explicit
counterexample (a control run, recorded in section 8).

## 2. The sign is not forced: the structural obstruction (Part A1, residual r-return-r15)

### 2.1 Why no pointwise argument can give the sign

By (★), `m_i m_j eps_ij = M E + P3 sum 1/r_ab - m_i m_k eps_ik - m_j m_k eps_jk`. So `eps_ij` is
algebraically determined by `E`, the geometry `r_ab`, **and the two far-pair energies**
`eps_ik, eps_jk`. The M0 hypotheses constrain `E` and the geometry only; they say nothing about
the far-pair energies. Therefore the implication "*pointwise M0 hypotheses* `=>` `eps_ij <= 0`"
cannot be true in general, and the pointwise route to the sign clause (1) is **refuted**. This is the sharp
reason behind the first pass's single witness; the next subsection shows the failure is an open
set, not a coincidence.

### 2.2 An open interval of witnesses

Take equal masses `(1,1,1)`, collinear positions `x = (-1/4, 1/4, s)` and velocities
`v = (2, -2, 0)` (total momentum zero for every `s`). Then

```
r12 = 1/2,  r13 = s + 1/4,  r23 = s - 1/4,
T = (16 + 4 + 4)/6 = 4,  U = 2 + 1/(s+1/4) + 1/(s-1/4),
E(s) = 2 - 1/(s+1/4) - 1/(s-1/4),   u12 = 16,   eps12 = 16/2 - 2/(1/2) = 4.
```

For rational `s` with `3/4 <= s <= 21/20`:

- `r12 = 1/2` is the least gap and equals `d = 1/2`; `r13 >= 1`, `r23 >= 1/2`;
- `R = s <= 21/20 < 11/10 = S1`;
- `E(s) < 0`: `E(s) < 0` iff `s^2 - s - 1/16 < 0`, and
  `s^2 - s - 1/16 = (s - 3/4)(s - 21/20) + (4s/5 - 17/20) <= 0 + (-1/100) < 0`;
- `eps12 = 4 > 0` and the pair spin `ell12 = 0` (collinear).

So **every pointwise M0 hypothesis holds on a whole interval of starts, at each of which the
nearest pair's two-body energy is positive.** At `s = 21/20` this is exactly the first pass's
witness (`E = -1/52`, `eps12 = 4`). Programs: `the_family_kinetic_energy_is_four`,
`the_family_expands_its_energy`, `the_family_quadratic_factorises`,
`the_family_quadratic_is_negative_on_the_interval`, `the_family_has_negative_energy`,
`the_family_meets_every_pointwise_hypothesis_with_a_positive_pair_energy`,
`the_family_contains_the_first_pass_witness`.

**What this does and does not say.** It refutes the implication from the pointwise hypotheses and
shows the failure is robust (an open family). It does **not** exhibit a whole M0 orbit through
these states; whether a tail orbit can carry such a tight-triple encounter with `eps > 0` is
open, and is the same core as clause (2).

### 2.3 Two corollaries of (★): the sign is a joint condition

**Corollary (deep encounter).** If `eps_ik <= 0`, `eps_jk <= 0` and
`M E + m_1 m_2 m_3 sum 1/r_ab >= 0`, then `eps_ij >= 0`. Proof: from (★),
`m_i m_j eps_ij = (M E + P3 sum 1/r) - m_i m_k eps_ik - m_j m_k eps_jk >= M E + P3 sum 1/r >= 0`,
and `m_i m_j > 0`. So at a deep enough encounter a **bound** nearest pair forces at least one
**far pair to be unbound**. Program:
`a_deep_encounter_with_two_bound_far_pairs_unbinds_the_near_pair`.

**Corollary (all-pairs-bound floor).** If `eps_ab <= 0` for all three pairs, then
`P3 sum 1/r_ab <= M(-E)`, and since `1/r_min` is one summand, `r_min >= P3/(M(-E))`. So the
strong joint hypothesis "all three pairs bound" gives a data-only floor. Program:
`all_pairs_bound_floors_every_gap` checks the sum bound `P3 Ssum <= M(-E)`; the last step
`r_min >= P3/(M(-E))` is the one-line consequence of `Ssum >= 1/r_min`.

Both corollaries say the same thing: **the nearest pair's sign is not a local property; it is
equivalent (through (★)) to a joint statement about all three pairs and `E`, which no pointwise
M0 hypothesis supplies.**

### 2.4 The conditional sign theorem, kept

The one place the sign really lives is a **far** third body. With
`P_att = m_k m_i/r_ik + m_k m_j/r_jk`, `rho' = min(r_ik, r_jk)`, `B_k = m_k(m_i+m_j)`, and
`S_eps = B_k/W = B_k/(-E)`: if `rho' > S_eps` then `mu eps < 0` (Theorem 1 of the first pass;
program `a_far_third_body_forces_a_negative_pair_energy`). And the energy cap alone never gives the
sign: even the far-body cap `|u|^2 <= C/r` (which needs the far condition `R >= 2 gmin`) with
`C = (2/mu)(m_i m_j + 2 m_k(m_i+m_j))`, and
`C - 2 kappa = (2/mu) 2 m_k(m_i+m_j) > 0` strictly, so that cap never gives `eps <= 0`
(Theorem 3; program `the_conservation_cap_never_gives_the_pair_energy_sign`). Both are kept from
the first pass unchanged.

## 3. The spin floor from the tide (clause 2)

Unchanged from the first pass; stated here for a reader who has this file alone.

- **Finite stretch.** By the tide bounds of note 41 (J3, read) the pair spin rate obeys
  `|s'| <= M = 16 a^2/R^3` on a stretch where the third body is far. On a stretch of length `T`,
  `|s| >= |s0| - M T`; if `|s0| > M T` the spin stays positive and, with `eps <= 0` and the
  Lagrange identity `ell^2 <= r^2 |u|^2` (J1), gives the pair floor `r >= (|s0| - M T)^2/(2 kappa)`
  ([m0-pair-floor-from-spin](m0-pair-floor-from-spin.md)). Program:
  `a_larger_initial_spin_than_the_tide_budget_stays_positive`.
- **No summable all-time form.** Each trip changes the spin by at most `128 a^2 S_n^{-3/2}`, and
  `S_n -> infinity` can be as slow as `S_n = n^{2/3}`, for which `sum S_n^{-3/2} = sum n^{-1}`
  diverges (each dyadic block adds at least `1/2`). So no sum of the local tide bounds converges
  for all orbits. Program: `the_local_tide_budget_need_not_be_summable`.

Hence clause (2) is a **reduction** to a global invariant of KAM/Herman type — the c5/M1 core —
not a local error-class statement. This repeats and confirms Theorem E of
[b4-r-return-all-time-encounter-floor](b4-r-return-all-time-encounter-floor.md) and
`m1o-no-summable-shortcut` (its abstract result, quoted).

## 4. Turn times do not accumulate (clause 3, residual r-return-r14)

Setting of section 0, with the extra structure of [fact_what_is_left](../fact_what_is_left.chem.py):
beyond `S1 = max(8 rho, 2 C/K)` the far-body distance obeys
`-3K/(2R^2) <= R'' <= -K/(2R^2) < 0` (J7). A **turn** is a time with `R > S1` and `R' = 0`.

**Theorem 4 (no Zeno turns).** Let `tau` be finite. Then there is `delta > 0` such that no
turn time lies in `0 < |t - tau| < delta`. Hence the turn times have no finite accumulation
point.

*Proof.* Suppose turns `t_n -> tau`, `t_n != tau`, `R(t_n) > S1`, `R'(t_n) = 0`.

- **Step 1.** `R` is continuous (J7), so `R(t_n) -> R(tau) >= S1`.
- **Step 2 (`R(tau) > S1`).** Then `R > S1` on a neighbourhood, which is one trip, and there
  `R'' <= -K/(2R^2) <= -K/(2M^2) < 0` (J7; `M = sup R` finite on a bounded neighbourhood). So
  `R'` is strictly decreasing and has at most one zero, contradicting `R'(t_n) = 0` infinitely
  often.
- **Step 3 (`R(tau) = S1`).** By J7 the nearest pair is unique near `tau`, so `R` is `C^2` there
  and `phi = R'' + K/(2R^2)` is continuous. `R'(t_n) = 0 -> R'(tau) = 0`. Wherever `R >= S1` one
  has `phi <= 0`, so `phi(t_n) <= 0`; continuity gives `phi(tau) <= 0`. Hence
  `R''(tau) = phi(tau) - K/(2S1^2) <= -K/(2S1^2) < 0`. Write `k = -R''(tau) > 0`. With
  `R'(tau) = 0`, Taylor (J4) gives `R'(t) = -k(t-tau) + e`, `|e| <= C|t-tau|^2`; for
  `0 < |t-tau| < k/C` the linear term dominates and `R'(t) != 0`. Contradiction.

So no accumulation. `square` Programs: `beyond_S1_the_curvature_is_strictly_downward`,
`on_a_bounded_stretch_one_constant_serves`, `the_limit_condition_is_still_downward`,
`just_after_tau_the_radial_speed_is_negative`, `just_before_tau_the_radial_speed_is_positive`,
`turn_times_have_no_finite_accumulation_point`.

**Corollary 2 (no final outward leg after infinitely many turns).** If there are infinitely many
turns, their times are unbounded above: if they were all `<= A`, the turn set would be an
infinite subset of the compact `[0, A]`, hence (J6) have an accumulation point in `[0, A]`,
against Theorem 4. So there is a turn after every time, and an unbounded trip `[a, infinity)`
(which contains no turn and is the last trip) cannot exist. Programs:
`the_trip_count_against_the_last_outward_leg`, `unbounded_turn_times_exclude_a_last_outward_leg`.

**Remark.** The proof uses only `C^2` and the uniform negative curvature; it does **not** need
analyticity. The lemma calls this "the analyticity join", but `R'' <= -K/(2R^2) < 0` (Step 2) and
the limit at `R = S1` (Step 3) already forbid accumulation. The analyticity of a collision-free
motion is used only through `C^2` on the open exterior. This matches
[b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md) Theorem A; no uniform gap between turns
is needed.

## 5. What this settles, and the interface to R and M0

- **r-return-r14 (turn accumulation): closed given the joins.** Theorem 4 and Corollary 2 are
  complete given J4 to J7. Same conclusion as
  [b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md).
- **r-return-r15 (pair-energy sign): refuted as a pointwise implication, obstructed
  structurally.** The sign is not automatic (Part A1); it is coupled through (★) to the far-pair
  energies, which the pointwise hypotheses leave free (section 2.1); it holds conditionally when
  the third body is beyond `S_eps` (section 2.4); it is never a consequence of conservation
  alone. The **orbit-level** form is not decided here.
- **Interface to M0 (and S2).** M0 is case (IIb) of
  [b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md): `R <= S1` for all `t >= T0`, and the
  remaining content is `NB(d, S1)`, the all-time gap floor. By (★) the sign route to `NB` does not
  reduce the problem: `eps_nearest <= 0` is a joint condition on all three pairs, not a local one.
  The floor itself is the named `sorry` (section 6), the c5/M1 hard core.
- **No node closes, no rational start is decided.** The refutation of clause (1) is not closure of
  M0 and is not treated as one.

## 6. The named `sorry`

`the_all_time_spin_floor_is_the_open_core`: the all-time spin floor on the M0 compact tail,
equivalently `NB(d, S1)`, a forward-invariant set `J`, or an invariant surface of KAM/Herman
type. The same object as `the_open_core` of [m0-tail-spin-floor](m0-tail-spin-floor.md) §8 and
`spin_floor_for_all_time` of [r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md) §7.
The sum rule shows the sign route is nonlocal; the local tide route is not summable.

## 7. Joins made by reading, and sources

Hand joins (no program checks them):

- **J-A0a (Jacobi/Gibbs kinetic split).** `T = sum_{a<b} (m_a m_b/M) |v_a - v_b|^2/2`, `M` the
  total mass. Standard; quoted, not read in a text.
- **J-A0b.** `U = sum_{a<b} m_a m_b/r_ab`. Definition.
- **J-A0c.** `M - (m_a + m_b) = m_c` for the third body `c`. Trivial; also checked by program.
- **J1 (Lagrange identity).** `|q x u|^2 + (q.u)^2 = r^2 |u|^2`, so `ell^2 <= r^2 |u|^2`. Hand;
  same as J2 of [b4-r-return-all-time-encounter-floor](b4-r-return-all-time-encounter-floor.md).
- **J3 (tide bounds of note 41).** `|U_pert| <= 16 a/R^3` and `|s'| <= 16 a^2/R^3`. Read in
  [notes/41-b-matched-limits.md](../notes/41-b-matched-limits.md) sections 1 and 2.
- **J4 (`C^2` regularity and Taylor).** Under `NO-HIT`, a collision-free Newtonian motion is real
  analytic, so `R` for a fixed pair is `C^2` and `R'(t) = R'(tau) + R''(tau)(t-tau) + e`,
  `|e| <= C|t-tau|^2`. Textbook real analysis; quoted.
- **J5 (Rolle / strictly decreasing `R'`).** Textbook; quoted.
- **J6 (Bolzano-Weierstrass).** Textbook; quoted.
- **J7 (curvature bound and nearest-pair uniqueness).** Beyond `S1`, `R'' <= -K/(2R^2) < 0`, and
  near a time with `R = S1` the nearest pair is unique, so `R` is one `C^2` function and
  `phi = R'' + K/(2R^2)` is continuous. `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`
  of `fact_what_is_left.chem.py` and J2 of [b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md).
  Read (statements).

Sources, with read status ("read" = read in this worktree, by me).

| Source | Status |
| --- | --- |
| [m0-pair-floor-from-spin](m0-pair-floor-from-spin.md), [m0-tail-spin-floor](m0-tail-spin-floor.md), [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) (the task leads) | **read in full** |
| [b4-r-return-all-time-encounter-floor](b4-r-return-all-time-encounter-floor.md), [b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md) | **read in full** |
| [r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md), [CORE-c5-s2tail](CORE-c5-s2tail.md) | **read in full** |
| [notes/41-b-matched-limits.md](../notes/41-b-matched-limits.md) | **read** (sections 1 and 2) |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `B-NONH-AUDIT.md` §5 | **read** |
| GMPS, Zhao, Fejoz, Chazy, McGehee, Herman, KAM, Goldstein/Whittaker, `m1o-no-summable-shortcut` (its abstract result) | **quoted, not read**; nothing here rests on them |

No float run is used as proof. Nothing rests on a source that was only quoted.

## 8. Program output and checks run

```sh
uv run chemlean three_bodies/leaves/b4-r-return-pair-energy-sign-and-analyticity.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-pair-energy-sign-and-analyticity.chem.py
uv run ruff check three_bodies/leaves/b4-r-return-pair-energy-sign-and-analyticity.chem.py
uv run ruff format --check three_bodies/leaves/b4-r-return-pair-energy-sign-and-analyticity.chem.py
```

Recorded exactly:

```
b4-r-return-pair-energy-sign-and-analyticity checked
three_bodies/leaves/b4-r-return-pair-energy-sign-and-analyticity.chem.py: not finished (25 theorems; resting 1 on sorry, 17 on assumptions)
  three_bodies/leaves/b4-r-return-pair-energy-sign-and-analyticity.chem.py:452: theorem 'the_all_time_spin_floor_is_the_open_core'
    to show: the all-time spin floor on the M0 compact tail (= NB(d,S1), the c5/M1 hard core); the sum rule shows the sign route is nonlocal, and the local tide route is not summable
```

`ruff check` and `ruff format --check` both pass. The 17 "assumptions" are the `given(...)`
hypotheses of the theorems that use one (the conditional sign theorem, the family inequalities,
the sum-rule corollaries, the tide and turn arithmetic); the identity (★) and the other
unconditional symbolic theorems rest on nothing. A control run (a scratch file, not kept) with a
deliberately falsified sum rule was rejected by chemlean with an explicit counterexample, so the
identity is checked and not vacuous. The general theorem's check
`--sorries three_bodies/general_theorem.chem.py` was also run (no file there was changed): it
reports `not finished (10 theorems; resting 1 on sorry, 9 on assumptions)` with the single
`sorry` `what_is_left_is_open` at line 328. No `sorry` is hidden.
