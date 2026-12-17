# s1-escape-and-return-endpoint-hypotheses

Serves node S1 of `LEAF_B.md`. Kind: reduction.

**Status: proved-conditional.** The hand-over is proved from one named hypothesis, DR (the
drift lemma). DR was not in the repo when this was written, and was a named sorry. Since
2026-12-17 the program takes DR from `dr_uniform_in_B` of
[b4-m1-margin-c1-drift-uniform-in-b](b4-m1-margin-c1-drift-uniform-in-b.md), with `gamma = 3/2`
(join J-DR), which rests on the two named sorries of s1-tidal-force-and-potential-bounds-general
(lines 193, 205), which c1's `calculus_segment_bounds` calls. The statement as given is also
corrected in four places (section 6).

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `LEAF_B.md`, rows S1, S2, R, M1 | read |
| `notes/89-b-binary-clock.md` section 5 | read (lines 143 to 200) |
| `notes/108-b-tail-work.md` sections 1, 5 | read in part (the header and section 5). Section 4 (the energy change on every ascent) is quoted from section 5, not re-read. |
| `leaves/s1-far-gaps-and-pair-identity.md` and its chem file | read |
| `leaves/m0-pair-floor-from-spin.md`, `m2-turn-margin-formula.md` | read in part |
| `notes/41-b-matched-limits.md` (tide bound `|s'| <= 16 a^2 / R^3`) | quoted through the leaves above, not re-read |

Joins that no program checks:

0. **J-DR (2026-12-17).** c1's `dr_uniform_in_B` states DR below. For `S >= S*` and a launch
   (`R = S`, `R' >= 0`, the pair nearest) it gives, up to the first return,
   `|a(t) - a(t0)| <= C_a S^-3` and `| |s|(t) - |s|(t0) | <= C_s S^-3/2`, constants free of the
   turn radius `B`: DR with `gamma = 3/2`. Its launch hypotheses follow from an admitted launch
   (section 3): `a(t0)` in `[a_lo+da, a_hi-da]`; `e(t0) <= 1 - eta` with
   `eta = 1 - sqrt(1 - d/a_hi)`, as `J >= 0` and `d <= a <= a_hi` give `1 - e^2 >= d/a`
   (`eccentricity_cap_from_J`); `|h(t0)| <= h_max` from the conserved angular momentum (c1,
   section 3); and `S >= S*`, the section radius chosen once (section 6, item 4). c1 needs no
   NOHIT. c1's own joins are relied on.
1. For the osculating ellipse of the pair at time t: `r(t) >= a(1-e)` and `|s|^2 = kappa a (1-e^2)`.
   Textbook Kepler. The position lies on its own osculating ellipse. Not looked up.
2. The chem file works with scalars. The step from vectors to magnitudes of `s` is by hand.
3. DR below. Not shown here: since 2026-12-17 it is c1's dr_uniform_in_B (join 0), for S >= S*,
   the section radius chosen once (section 6, item 4).
4. The convention that the S1 section radius `S` is the same at launch and at re-entry. It is read from `LEAF_B.md`.
5. The two-line sum in `J_loss_under_drift` is trivial algebra. The program checks the two parts, not the sum.
6. `s1_hands_over_margin` joins its parts with `and`. totum does not link the unknowns of
   different theorems. The instantiation is by reading: `s`, `s2` are `|s|(t0)`, `|s|(t)`; `a`, `a2` are
   `a(t0)`, `a(t)`; the `J` of `margin_from_J` is `J(t) >= j_l - Loss`, with `e(t)` in `[0,1)` and
   `d <= a_lo <= a(t)`. Likewise `handover_margin` proves `J/(2 kappa) >= (j_l-Loss)/(2 kappa)`, and
   the link to the pericentre gap `A >= J/(2 kappa)` is by reading from `margin_from_J`.
7. The audit found that DR must be read under NOHIT (all gaps at least d on `[t0,t1]`), as in the task,
   not as a free-standing claim. See section 4.

Program: `three_bodies/leaves/s1-escape-and-return-endpoint-hypotheses.totum.py`.
`uv run totum` on it: "not finished", 14 theorems, 2 resting on sorry. `--sorries`: one,
`drift_over_excursion`. The other 13 theorems rest only on assumptions (their `given`s).
2026-12-17, totum 0.6.0: `not finished (14 theorems; resting 2 on sorry, 14 on assumptions)`,
about 30 s with c1 loaded; `--sorries` lists two, the two named sorries of
s1-tidal-force-and-potential-bounds-general (lines 193, 205), which c1's `calculus_segment_bounds`
calls, waiting for `drift_over_excursion` and `s1_hands_over_margin`.

## 1. There is no drift lemma yet

The task says "the conclusions of the drift lemma". The repo has none. I searched `leaves/`
and `notes/`. Note 89 section 5 gives a bound on the *osculating pericentre at one distant
time*: `p >= d - 2512 gamma a^4 / R^3`. That is a state bound, not a bound on change along
the excursion. It also says it does **not** control spin in the next close encounter.
Note 108 section 5 gives `|eps'| = O(R^-3)` for a final departure. So this lemma has to
state what it needs. The need is DR.

**DR (pointwise drift over one excursion).** Let the pair be the nearest pair on `[t0, t1]`,
launch at `t0` (R = S, outward), re-entry at `t1` (R = S, inward), `R >= S` between.
Then there are `da, ds >= 0` with, for every `t` in `[t0, t1]`,

    |a(t) - a(t0)| <= da,      | |s|(t) - |s|(t0) | <= ds,

where `da, ds <= C S^-gamma` for constants `C, gamma > 0` that do not depend on the turn
radius `B` of the excursion.

## 2. What S2 may assume: the admission set

Fix `kappa = G(m_i + m_j)`, the floor `d > 0`, and numbers `d <= a_lo < a_hi`, `j > 0`.
A state at the inward crossing is *admitted with margin j* if

* (A1) `a_lo <= a <= a_hi` (osculating semimajor axis of the pair, negative inner energy);
* (A2) `J := |s|^2 - 2 kappa d + kappa d^2 / a >= j`;
* (A3) `R = S >= 2 a_hi + d` (far gaps, section 4).

`J` is the quantity of `s1-far-gaps-and-pair-identity.md`, written out. The condition
`d <= a_lo` matters: the pericentre test `J >= 0` is correct only for `d <= a`
(that leaf proves `d <= 2a` is not enough).

Consequences, proved in the chem file:

* **Pericentre gap.** `a(1-e) - d >= j / (2 kappa)` (`margin_from_J`, `margin_from_J_given_pericentre`).
  From `J a = kappa (p-d)(apo-d)` (`threshold_identity`) and `apo - d <= 2a`.
* **Spin floor.** `|s|^2 >= kappa d + j` (`spin_floor_from_J`, using `a >= d`).
* **Eccentricity cap.** `1 - e^2 >= d / a >= d / a_hi` (`eccentricity_cap_from_J`).
  So `e` and `|s|` are bounded away from the floor `e = 1`, `s = 0` by amounts that are
  functions of `(d, a_hi, kappa, j)` alone.

So "eccentricity and spin bounded away from the floor by a margin that is a function of the
launch margin" is made exact: the margin is `j`, and the bounds are the three above.

## 3. The hand-over and its additive loss

Let the launch state be admitted with margin `j_l`, with `a_lo + da <= a <= a_hi - da`
(a shrunk interval, so that DR keeps `a` inside `[a_lo, a_hi]`). Take `s_max` with
`|s| <= s_max` on the excursion (it exists: `s^2 = kappa a (1-e^2) <= kappa a_hi`). Take
`ds <= |s(t0)|`. Then for every `t` in the excursion (`J_loss_under_drift`):

    J(t) >= j_l - Loss,      Loss = 2 s_max ds + kappa d^2 da / a_lo^2.

Proof. `J = s^2 - 2 kappa d + kappa d^2/a`. Since `|s(t)| >= |s(t0)| - ds >= 0`,
`s(t)^2 >= s(t0)^2 - 2 s_max ds` (`spin_square_loss`). Since `a(t) <= a(t0) + da`,
`kappa d^2 / a(t) >= kappa d^2 / a(t0) - kappa d^2 da / a_lo^2` (`inverse_axis_loss`). QED.

With DR, `Loss <= C' S^-gamma`, so **the margin degrades by a controlled additive amount**.
If `gamma = 5/2` this is the `C S^-5/2` of the task. See section 6 for why I do not claim
that exponent.

**Hand-over.** If DR holds, `j_l > Loss`, and `S` is as in A3, then the re-entry state is
admitted with margin `j_l - Loss`, on `a in [a_lo, a_hi]`. (`s1_hands_over_margin`.)

## 4. The inner gap comes for free, and the far gaps

*Inner gap.* At every `t` of the excursion, `r(t) >= p(t) = a(t)(1-e(t))` (join 1) and
`p(t) - d >= (j_l - Loss)/(2 kappa) > 0`. So `r(t) > d` (`no_hit_without_NOHIT_on_inner_gap`).
Given DR, the inner-gap part of NOHIT is a consequence and need not be assumed separately.
DR itself is to be proved (and is read here) under NOHIT on `[t0,t1]`, since its proof needs
the solution to exist and the osculating elements to be defined. So this is not a way to drop
NOHIT. It only says the inner gap bound follows from DR. It rests wholly on DR.

*Far gaps.* `r <= a(1+e) < 2 a_hi`. With `R >= 2 a_hi + d` both far gaps are at least `d`
(`far_gap_from_section`, with `s1-far-gaps-and-pair-identity` for the Jacobi identities).
That is A3.

## 5. The final leg (no return)

Take a final departure. Assume the pair stays nearest and `R(t) -> infinity`.

* Note 108 section 5: `W(S)`, the total of `|eps'|` outside S, is finite, so `a(t)` has a
  limit. The same tide bound `|s'| <= 16 a^2 / R^3` is integrable in time when `R` grows at
  least like `t^(2/3)` (the zero-speed outer parabola). I did not prove that growth from
  hypotheses. It is part of P1 and P3, not of S1.
* **Hypothesis TAIL.** `T_tail(t) := int_t^infty (|da/dt| + |d|s|/dt|) dt` is finite and
  `-> 0`, with the same `Loss` form: `Loss(t) = 2 s_max T_s + kappa d^2 T_a / a_lo^2`.
* **Conclusion.** If `j_l > Loss(t0)` then for all `t >= t0`, `r(t) > d` with
  `r(t) - d >= (j_l - Loss(t0))/(2 kappa)`. This is the same proof as section 4 with the
  excursion replaced by `[t0, infty)`. So a final leg is a *positive-clearance* tail.
* **The `J = 0` equality case is not handled here.** The margin must be strictly positive.
  A final escape whose limiting `J_infty = 0` (periapse exactly `d`) is node P2/P3
  (note 16 critical value). S1 does not claim it. Equality cannot be recovered from any
  `j_l - Loss > 0` argument, since `Loss > 0` eats an arbitrarily small margin.

## 6. Corrections to the statement as given

1. **"the conclusions of the drift lemma" is not available.** Replaced by DR (section 1).
2. **The exponent.** The task says `C S^-5/2`. I cannot derive that. A hand estimate: the
   tide integral over the legs is `int R^-3 dt`. Near-Kepler outer motion has
   `|R'| ~ sqrt(2 B_k / (f R))`, so `dt ~ sqrt(R) dR`, giving `int_S R^(-5/2) dR ~ S^(-3/2)`.
   That suggests `S^(-3/2)` for the crude (non-averaged) bound. The extra gain to `S^(-5/2)`
   would need the inner phase to average out the tide. That is not shown anywhere I read,
   and note 108 section 4 shows a *lower* bound `eta` on energy change per ascent that I did
   not re-read. So: any `gamma > 0` suffices for this lemma, `gamma = 5/2` is a goal for DR,
   and my unaveraged guess is `3/2`. This estimate is a sketch, not a proof.
3. **"inner gap >= d" is not an admission condition.** A gap alone says nothing about the
   next encounter. The conditions are A1 to A3, with the pericentre threshold taken with
   `d <= a` (the correction of the earlier leaf).
4. **Iteration.** Passing `j_l - Loss` through S1 does not accumulate over trips. S2 hands
   S1 a fresh launch state each trip. What must hold is that S2's launch margin is at least
   a uniform `j_*` and that `S` is chosen with `Loss(S) < j_*` once for all trips. Note 108
   section 5 shows `W(S) = infinity` for unbounded returns, so the *sum* of losses over
   trips diverges. This lemma is safe only because it needs one trip. The uniform `j_*`
   and uniform `a_lo, a_hi` are obligations of S2, R and M (the common-margin issue of M1).
   They are **not** supplied here. Also DR must be uniform in the turn radius B, since B
   grows along unbounded returns.

## 7. What is shown and what is left

Shown (chem file, assumptions only): identity for `J`, pericentre margin `>= j/(2 kappa)`,
spin floor, eccentricity cap, far-gap bound, the two drift-loss estimates, and the
gap-from-margin step.

Left, as sublemmas:

* **DR**, uniform in B, with an exponent. Named sorry `drift_over_excursion` until 2026-12-17;
  now c1's theorem (J-DR), open only through the two named sorries of
  s1-tidal-force-and-potential-bounds-general (lines 193, 205), which c1's
  `calculus_segment_bounds` calls.
* **TAIL** for the final leg (integrability from the escape speed hypotheses of P1).
* **S2 delivers a uniform launch margin `j_*`, `a_lo`, `a_hi`** (not in this lemma).
* The equality case `J_infty = 0` (P2, P3).
* The note 87 check named in the earlier S1 leaf is still open.
