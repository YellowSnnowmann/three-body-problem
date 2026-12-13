# b4-s1-excursions-k1-true-loss: the per-trip loss on the true flow, finished

Group `s1-excursions`, residual **`s1-excursions-r33`** (K1 per-trip loss). Node S1 of
[`LEAF_B.md`](../../LEAF_B.md). Program:
`b4-s1-excursions-k1-true-loss.chem.py`.

**Status: proved-conditional.** K1-up (the energy drift `O(S^-3)` and the spin /
eccentricity / margin loss `O(S^-3/2)`, uniform in the turn radius) is proved by hand up to the
elementary calculus joins of Theorem A of [`m1o-reentry-same-pair-gap-floor`](m1o-reentry-same-pair-gap-floor.md).
K1-sharp (the exponent `3/2` is attained, for every turn radius `B >= 2S`) is proved up to
lemma AV of the same leaf. K1-zero (an excursion with **exactly** zero net drift) is proved
structurally and exactly, up to one existence step (the reversed-time bootstrap). The leaf is
strictly **not closed**: `--sorries` lists five named steps, section 8.

This file finishes the corrected lemma of
[`r2-g4-ledger-K1-per-trip-margin-loss-true-flow`](r2-g4-ledger-K1-per-trip-margin-loss-true-flow.md)
(it does not edit that old leaf; it supersedes its status). It attacks the lemma itself, not a
nearer true statement.

## 0. The corrected lemma K1

Let `G = 1`. Data B is that of Theorem A of the reentry leaf: masses, the launch pair state with
`I0 < 0`, `e0 < 1`, `a0 = kappa/(2|I0|)`, total angular momentum `J`, section `S`,
`H_B = (|J| + m_red sqrt(2 kappa a0))/mu_o`, and conditions (a) to (d) on `S` with least value
`S_0(B)`. An **excursion** runs from an outward crossing of `R = S` to the first inward crossing
of `R = S`; the **trip** is the excursion followed by the compact phase inside `R < S`
(node S2).

* **(K1-up)** For every `rho >= S` on `J_rho = {t : R(t) >= rho}`,

      |I - I'| <= 2 DI(rho),   DI(rho) = mu a0^2 rho^{-3} (2304 + 16384 H_B M0^{-1/2} rho^{-1/2}),
      |A - A'| <= 2 De(rho),   De(rho) = (4096 sqrt2/3) mu a0^{3/2} (kappa M0)^{-1/2} rho^{-3/2}.

  The constants depend on `(masses, a0, e0, H_B)` only: **not** on the turn radius `M`, **not**
  on the trip index. Hence the margin `J` loses at most `C_J rho^{-3/2}`, and the loss is
  uniform in the apocentre.
* **(K1-sharp)** The exponent `3/2` for the spin is attained, for a family with **any**
  turn radius `B >= 2S`.
* **(K1-zero)** An admitted excursion can have **exactly** zero net drift
  (`I_ret = I_launch`, `|s|_ret = |s|_launch`, `|A|_ret = |A|_launch`).
* **(K1-trip)** Nothing here bounds the compact phase. That is S2.

## 1. Setting and two corrections of form

Same setting as the reentry leaf: pair `(i, j)`, third body `k`, `kappa = m_i + m_j`,
`mu = m_k`, `M0 = kappa + mu`, `alpha = m_j/kappa`, `beta = m_i/kappa`, `q = x_j - x_i`,
`u = q'`, `r = |q|`, `Y = x_k - ctr`, `R = |Y|`, `N = Y/R`, `g(w) = w/|w|^3`, and
`I = |u|^2/2 - kappa/r`, `s = q x u`, `A = u x s/kappa - q/r`, `e = |A|`. The identity
`I' = d/dt W2 - grad_Y W2 . Y'` with `W2 = W - W(0,Y)` is exact (reentry leaf, section 2).

Two corrections of form, neither weakening:

1. The upper bound is controlled by the **section**, not the apocentre: on an excursion from
   `R = S` the drift is `C S^-3`, independent of `R_n`. The `R^{-3}` law holds with `R = rho`
   the **lower** end of the observed stretch, `J_rho` (section 2). The apocentre form
   `C R_n^{-3}` is false for fixed `S` (section 3).
2. Spin and eccentricity drift with exponent `3/2`, energy with `3`. The margin needs the spin,
   so the margin loss is `S^{-3/2}`.

## 2. K1-up

We repeat the drift estimates of Theorem A of the reentry leaf on `J_rho` instead of the whole
excursion. Theorem A gives the box on the whole excursion: with `theta = 1/2`, `r+ = 4 a0`,

    (B1) r <= r+,   (B2) |I| >= |I0|/2,   (B3) e <= (1 + e0)/2.

**Radial clock.** `R'' = -Lambda/R^2 < 0` on the excursion, so `R` has one strict peak `M` and
`J_rho` is one interval. On each leg `phi = R'^2/2 - gamma/R` is monotone (`gamma >= M0/2`), so
`|R'| >= sqrt(2 gamma (1/R - 1/M))`. With the substitution `R = M sin^2` this gives

    L_rho = int_{J_rho} R^{-3} dt <= (8 sqrt2/(3 sqrt gamma)) rho^{-3/2} <= (16/(3 sqrt M0)) rho^{-3/2}.

The bound has **no `M`** (the reentry leaf, its section 3 and Lemma L). The constant is checked
(`radial_time_integral_constant`: `(8 sqrt2/(3 sqrt gamma))^2` at `gamma = M0/2` equals
`(16/(3 sqrt M0))^2`); the program never takes a root.

**Energy.** `I(t) - I(t') = [W2(t) - W2(t')] - int_{t'}^t grad_Y W2 . Y' ds`. By (B1),
`|W2| <= mu r+^2/(theta rho)^3 = 128 mu a0^2 rho^{-3}` at each end, total `256 mu a0^2 rho^{-3}`.
For the integral, `|grad_Y W2| <= 12 mu r+^2 theta^{-4} rho^{-4}` and `|Y'| <= |R'| + h/R`.
Now `int_{J_rho} R^{-4}|R'| dt = 2 int_rho^M R^{-4} dR <= (2/3) rho^{-3}`, and
`int_{J_rho} h R^{-5} dt <= H_B rho^{-2} L_rho`. With `12 r+^2 theta^{-4} = 3072`:

    12 r+^2 theta^-4 [(2/3) rho^{-3} + H_B rho^{-2} L_rho]
      = 2048 rho^{-3} + 16384 H_B M0^{-1/2} rho^{-7/2}.

Adding `256` gives `DI(rho) = mu a0^2 rho^{-3}(2304 + 16384 H_B M0^{-1/2} rho^{-1/2})`
(`energy_drift_constant_adds_up`: `256 + 2048 = 2304`, `16384`). No `M`, no trip index.

**Eccentricity.** `|A'| <= 2 sqrt(2 kappa r)|F|/kappa` and `|F| <= 2 mu r/(theta R)^3` give
`|A(t) - A(t')| <= 4 mu sqrt(2/kappa) r+^{3/2} theta^{-3} L_rho = De(rho)`
(`eccentricity_drift_constant_adds_up`: `4 * 8 * 8 * 16/3 = 4096/3`). This needs no floor on
`r` and no lower bound on `e`.

**Margin.** By `s1-escape` section 3 the pericentre margin `J` loses
`Loss = 2 s_max ds + kappa d^2 da/a_lo^2`, with `da = O(DI) = O(rho^{-3})` and
`ds = O(De) = O(rho^{-3/2})`. So `Loss = O(rho^{-3/2})` and the spin term governs
(`margin_loss_is_o_S_three_halves`, `the_spin_term_governs_the_margin_loss`). Passing from
`(I, e)` to `(a, |s|)` uses `|s|^2 = kappa a (1 - e^2)` (hand). QED, a hand join
(`sub_excursion_drift_bounds`).

**Consequence for the exponent `R^{-3}`.** If the observer wants a bound by `R^{-3}`, then `R`
is the lower end `rho` of the observed stretch, not the apocentre.

## 3. K1-sharp: the loss `S^{-3/2}` is attained for every `B >= 2S`

Take Theorem B of the reentry leaf (planar, pair at pericentre `p0 = a0(1-e0)`,
`P.N0 = 3/5`, `Q.N0 = -4/5`, radial launch) and change the launch speed to
`R'(0)^2 = 2 Gamma (1/S - 1/B)`, any `B >= 2S`.

*Outward leg.* `R'' <= -Gamma/R^2`, so `R'` falls; `R' <= R'(0) <= sqrt(2 Gamma/S)`. The time
in `[S, 2S]` is `>= S / sqrt(2 Gamma/S) = S^{3/2}/sqrt(2 Gamma)`.
*Inward leg.* `psi = R'^2/2 - Gamma/R` is non-increasing (Lemma L), so `R'^2 <= 2 Gamma/S` on
`[S, 2S]`; the same time. On `[S, 2S]`, `R^{-3} >= (2S)^{-3}`. Hence

    L = int R^{-3} dt >= 2 (2S)^{-3} S^{3/2}/sqrt(2 Gamma) = S^{-3/2}/(4 sqrt(2 Gamma)),

independent of `B` (`the_two_S_time_lower_bound`: `(2/8)^2/2 = 1/32 = (1/(4 sqrt2))^2`;
`every_B_ge_two_S_spends_the_same_time` checks `1/S - 1/B >= 1/(2S)`).

Theorem B steps 3 to 7 then carry over, because `L` enters only through steps 4 and 5 and the
uniform step 3 (`|N - N0| = O(S^-2)`, `int R^{-2} dt`). Step 5 gives
`p(t*) - p0 = -(18/5) mu a0^2 e0 |s0| L/kappa + O(S^-5/2)`, so with the bound on `L`,

    p(t*) <= d - 2 c_* S^{-3/2},   c_* = (9/40) mu a0^2 e0 |s0|/(kappa sqrt Gamma),

since `(18/5)/8 = 9/20 = 2 (9/40)` (`the_half_coefficient_of_the_pericentre_fall`:
`(18/5)^2/32 = 81/200`, `(9 sqrt2/40)^2 = 81/800 = (1/4)(81/200)`). A bound `C R_n^{-q}` with
any `q > 0` and `R_n = B` is therefore false for the spin and for the margin. QED, a hand join
(`loss_lower_bound_uniform_in_turn_radius`); it consumes lemma AV, whose constant exists by
compactness and is not computed.

### 3.1 The energy-only lower bound (determined)

The energy side has two different statements, and they must not be confused.

* **Per excursion, a positive lower bound is FALSE (exact counterexample).** Section 4 gives an
  admitted family with `I_ret - I_launch = 0` exactly, so `|I_ret - I_launch| >= c S^{-3}` fails
  (`an_exact_zero_refutes_every_positive_lower_bound`). This is an *exact* counterexample
  (an identity, not a float), conditional only on the existence step of section 4.3.
* **No decay with the turn radius is evidence only.** The claim that
  `|I_ret - I_launch| >= c S^{-3}` holds for a sequence of turn radii `M_k -> infinity` (the
  "no `R_n^{-q}` decay" refutation) rests on the boundary term
  `W2(ret) - W2(launch)` being the leading part with the inner phase unlocking as `M` varies.
  That averaging step is a sketch (named step `energy_drift_boundary_term_refutation`); it is
  evidence, not proof, and the old leaf's float rows are evidence only.

Neither affects K1-up, which needs only the upper bound of section 2.

## 4. K1-zero: an excursion with exactly zero net drift

### 4.1 The reflection is a time-reversing flow symmetry

Let `Sigma = diag(1, -1)`, acting on positions and velocities. Write `a(x)` for the Newtonian
acceleration field, `a_i = sum_j m_j (x_j - x_i)/|x_j - x_i|^3`. Reversing the sign of the
second coordinate negates no distance: `|Sigma w| = |w|`, so `a(Sigma x) = Sigma a(x)`
(`the_force_law_commutes_with_the_reflection`, checked exactly on rational states with shared
norm cubes). With the vector field `f(x, v) = (v, a(x))` this is `S f = -f S`, where
`S(x, v) = (Sigma x, -Sigma v)`. Hence if `z(t)` solves the equations then so does
`w(t) = S z(-t)`: `w'(t) = -S z'(-t) = -S f(z(-t)) = f(S z(-t)) = f(w(t))`.

### 4.2 The apocentre state is a fixed point; the scalars are invariant

Let `z(t_a)` be the state
`Y = (R_a, 0)`, `V = (0, V_y)`, `q = (q_1, 0)`, `u = (0, u_2)` (the pair at its apocentre, the
outer body at its apocentre, both collinear and perpendicular to the velocities). Then
`S z(t_a) = z(t_a)` (`the_collinear_apocentre_is_a_fixed_point_of_reversal`). So
`w(t) = S z(t_a - t)` is a solution equal to `z` at `t = t_a`, hence `w = z`:

    z(t_a + tau) = S z(t_a - tau)   for all tau.

The scalars `I`, `|s|`, `|A|`, `R` are invariant under `S`
(`the_reflection_preserves_the_three_scalars`, checked: `r`, `|u|^2` unchanged,
`s = q x u -> (Sigma q) x (-Sigma u) = q x u` for a planar cross, `R = |Y|` unchanged). With
`|A|^2 = 1 + 2 I |s|^2/kappa^2`, invariance of `I` and `|s|` gives invariance of `|A|`. Hence
`I`, `|s|`, `|A|`, `R` are even about `t_a`.

The apocentre is a genuine maximum: `R''(0) = V_y^2/R_a - M0/R_a^2 + O(tide)`, so `V_y^2 R_a < M0`
makes `R''(0) < 0` (`the_apocentre_is_a_strict_maximum`).

### 4.3 Existence of an admitted symmetric excursion (the one unshown step)

Let `t_L = t_a - tau_1` be the launch (outward crossing, `R = S`, `R' > 0`) and `t_R = t_a + tau_1`
the reentry (inward crossing). Then `z(t_R) = S z(t_L)`, so

    I_ret - I_launch = 0,   |s|_ret = |s|_launch,   |A|_ret = |A|_launch,
    R_ret = R_launch = S.

That is an excursion with **exactly** zero net drift (`the_symmetric_excursion_has_exactly_zero_drift`).

It remains to produce such a launch. Take `a0 > 0`, `e0 in (0,1)`, the pair at its apocentre
`q_1 = a0(1+e0)`, `u_2 = sqrt(kappa(1-e0)/(a0(1+e0)))` (so `I0 = -kappa/(2a0)`,
`|s0| = sqrt(kappa a0 (1-e0^2))`). Put the outer body at `Y = (R_a, 0)`, `V = (0, V_y)` with
`R_a > 2S` and `V_y^2 R_a < M0`, so that (i) `R''(0) < 0` (a genuine maximum) and (ii) the outer
orbit is bound with perigee `R_p < S` (with `R_a > 2S`, the condition `V_y^2 < 2 M0 S/R_a^2`
gives `R_p < S`). By the intermediate value theorem `R = S` at some `tau_1 in (0, T_outer/2)`,
and by section 4.2 the crossing at `-tau_1` is the matching launch. On `[t_L, t_R]` the pair is
bound and, by the bootstrap of Theorem A run in reversed time from the apocentre, the box
(B1) to (B3) holds and `r <= 2 a0 < S`; the launch state therefore satisfies data B, and for
`S >= S_0(B)` the conditions (a) to (d). This is the **reversed-time bootstrap**
(`symmetric_excursion_exists`): the estimates are the time-reversed copies of Theorem A's hand
joins 1 and 2 (ODE existence, Taylor remainders, radial energy), which is why it is a named
step and not a machine-checked one.

## 5. No `O(R_n^{-q})` per-trip law and no positive per-trip lower bound supports a common margin

Three facts, taken together, kill the summation route to a common margin (the parent consequence
of K1).

1. The **upper** bound is `C S^{-3}` with `C` a constant **independent of `R_n`** (section 2).
   Its sum over `N` trips is `N C S^{-3}`, which exceeds any margin once `N > u_0 S^3 / C`
   (`a_constant_bound_has_a_divergent_sum`, checked for `u_0 = 1`, `S = 30`). So even the
   available bound is not summable (`no_per_trip_law_reaches_a_common_margin`).
2. A **lower** bound `c R_n^{-p} <= |d_n|` is **false** per excursion: section 4 gives `d_n = 0`
   on an admitted family (`an_exact_zero_refutes_every_positive_lower_bound`).
3. The **spin** side is worse: the loss `S^{-3/2}` does **not** decay with the turn radius
   (section 3), so no `O(R_n^{-q})` law with `q > 0` holds for the margin at all.

**Corollary.** No `O(R_n^{-q})` law and no positive per-trip lower bound on the excursion drift
supports a common margin over all trips. The per-trip estimates of K1 are used **only on one
excursion**. The parent consequence — that a uniform margin `j_*` must instead be produced
**fresh** at each launch by compactness and a strict floor — is routed to the fresh-margin
leaves: `c1-a1-launch-J-from-strict-gap-floor`, `r2-g1-drift-uniform-S-star` (section 4b, "a
fresh `j_*` at every launch") and the certificate `b4-s1-excursions-failure-set`. K1 does not
supply that margin; it supplies the exact per-trip loss that the fresh-margin argument must
dominate once, at each launch.

## 6. The compact phase is a separate S2 quantity

The trip map `z_n -> z_{n+1}` contains the compact phase (inside `R < S`, node S2), where the
tide is not small and the energy exchange is not small by any power of `R_n`. K1 bounds only the
excursion. This is the named step `the_compact_phase_changes_the_margin`; it is **not claimed**
here and belongs to node S2 (`m1o-reentry` section 8; group strategy, "make S2/H/P interfaces
exact, so per-trip loss estimates are used only on one excursion").

## 7. Sources, read or quoted

| Source | Status |
| --- | --- |
| [`m1o-reentry-same-pair-gap-floor`](m1o-reentry-same-pair-gap-floor.md) (Theorems A and B, Lemma L, lemma AV, section 8) | **read in full.** Its hand joins 1 to 4 are used as read; its float run is not used. |
| [`r2-g4-ledger-K1-per-trip-margin-loss-true-flow`](r2-g4-ledger-K1-per-trip-margin-loss-true-flow.md) (sections 2 to 8) | **read in full.** Superseded in status by this leaf; its four named steps are re-attacked here. |
| [`s1-escape-and-return-endpoint-hypotheses`](s1-escape-and-return-endpoint-hypotheses.md) (DR, the `Loss` formula) | **read.** Used for the `Loss` form of section 2. |
| [`s1-spin-and-energy-drift-whole-excursion`](s1-spin-and-energy-drift-whole-excursion.md) | **read.** Confirms the exponent `3/2` for the spin and `3` for the energy. |
| [`m1o-no-summable-shortcut`](m1o-no-summable-shortcut.md) | **read.** Confirms no sum of absolute per-trip bounds closes M1. |
| [`s1-far-gaps-and-pair-identity`](s1-far-gaps-and-pair-identity.md) | **read.** Used for `J = kappa (p-d)(P-d)/a` and the far-gap bound. |
| [`b4-s1-excursions-beta-bootstrap`](b4-s1-excursions-beta-bootstrap.md), [`b4-s1-excursions-tidal-source-audit`](b4-s1-excursions-tidal-source-audit.md) | **read.** Sibling leaves of the group. |
| [`b4-s1-excursions-failure-set`](b4-s1-excursions-failure-set.md) | **read.** The fresh-margin certificate of section 5. |
| `LEAF_B.md`, `leaves/README.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` section 3 | **read.** |
| notes 87, 18, 41, 105 to 109 | **not read here.** Nothing in this leaf rests on them directly; the reentry leaf is self-contained. |
| Outside papers | **none.** |

Joins that no program checks (each is used where named):

1. **J-rad.** The radial clock and the substitution `R = M sin^2` giving `L_rho`
   (section 2). Elementary calculus; the constant is checked as arithmetic.
2. **J-A-join.** Theorem A of the reentry leaf, hand joins 1 and 2 (ODE existence, Taylor
   remainders, radial energy). Restated as `sub_excursion_drift_bounds`.
3. **J-AV.** Lemma AV of the reentry leaf (section 3, section 4): the averaging identity and
   the existence of `C_Z` by compactness. Used by K1-sharp.
4. **J-sym.** The reversed-time bootstrap of section 4.3, `symmetric_excursion_exists`.

## 8. Program and exact results

`b4-s1-excursions-k1-true-loss.chem.py` checks, exactly and with no float: the K1-up
constants (`2304 = 256 + 2048`, `16384`, `4096/3`, `16/3`, `(8 sqrt2/(3 sqrt gamma))^2` at
`gamma = M0/2`), the exponent `3/2 < 2`, the K1-sharp coefficients (`1/(4 sqrt2)`, `9/40`,
`81/800 = (1/4)(81/200)`), `B >= 2S` for every `B`, the margin-loss scaling, the reflection
equivariance `a(Sigma x) = Sigma a(x)` and the invariance of `I`, `|s|`, `R` on rational states,
the fixed point of `S`, the strict maximum `V_y^2 R_a < M0`, the exact zero drift, the
refutation of a positive lower bound, and the divergent constant sum.

    uv run chemlean three_bodies/leaves/b4-s1-excursions-k1-true-loss.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-k1-true-loss.chem.py

Results: `ok` for the 23 theorems; `not finished (23 theorems; resting 6 on sorry, 9 on
assumptions)` — that is, 8 theorems rest on nothing (pure arithmetic and identities), 9 on
their `given` hypotheses, and 6 (five named steps plus the assembly) on `sorry`. `--sorries`
lists five named steps: `sub_excursion_drift_bounds`,
`loss_lower_bound_uniform_in_turn_radius`, `symmetric_excursion_exists`,
`energy_drift_boundary_term_refutation`, `the_compact_phase_changes_the_margin`. No float run
is used. `general_theorem.chem.py` was not touched.

## 9. What is shown, and what is left

**Shown (hand, machine-checked arithmetic).** K1-up: energy drift `O(S^-3)`, spin / ecc /
margin loss `O(S^-3/2)`, constants uniform in the turn radius (section 2). K1-sharp: the
exponent `3/2` is attained for every `B >= 2S` (section 3). K1-zero: the exact time-reversal
symmetry and exactly zero net drift (section 4.1, 4.2). The energy-only per-excursion lower
bound is refuted by the exact zero (section 3.1). The no-sum conclusion and its routing to the
fresh-margin leaves (section 5).

**Left (smaller statements).**

1. `sub_excursion_drift_bounds`, `loss_lower_bound_uniform_in_turn_radius`: the reentry leaf's
   hand joins 1 to 3, on `J_rho` and for every `B`. Elementary calculus; not machine-checked.
2. `symmetric_excursion_exists`: the reversed-time bootstrap of section 4.3.
3. `energy_drift_boundary_term_refutation`: the averaging sketch for "no decay"; evidence only.
4. Node S2: the compact phase, `the_compact_phase_changes_the_margin`.
5. The fresh launch margin `j_*` itself (other leaves); K1 only supplies the per-trip loss.

No claim of strict closure: `--sorries` lists five steps, none of which is machine-checked.
