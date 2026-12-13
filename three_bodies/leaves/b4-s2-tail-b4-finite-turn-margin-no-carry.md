# b4-s2-tail-b4-finite-turn-margin-no-carry: the turn margin is a state function

Node b4-s2-tail, group s2-tail (S2 compact encounters and infinite tails). Covers residuals
s2-tail-r16, r17, r28, r32, r33, r39, r61. Program:
`b4-s2-tail-b4-finite-turn-margin-no-carry.chem.py` (runs; 17 theorems; `--sorries` lists 6).

**Status: reduced.** The lemma is a decision plus an interface, and it is a re-packaging of the
B4/B5 dichotomy with the switch removed from every consumer. Three things are shown, and one is not.

* **Shown (exact algebra, on the hand joins J1, J3, J-kink, J4):** the two-sided pinch
  `(2/21) c_min/R_n <= u_n <= c_max/(R_n - b0)` at every turn, its sharp far-turn edge
  `104/441 = 8/9 - 32/49`, the equivalence `MG <=> BR <=> bounded diameter` for frozen pairs **and**
  pair changes, the kind-B common margin `u* = (2/21) c_min/Sigma`, the radius ceiling from a common
  margin, and `inf u_n = 0` in kind O.
* **Shown (the point of the lemma): the margin is a state function.** Beyond `S1` the nearest pair
  is strict (J-kink), so `R_n` and `u_n` are read off the turn state alone, and the lower bound
  `(2/21) c_min/R_n` is a function of `R_n` only. At every pair change the next turn's margin is
  computed afresh from that turn's state. This is `C-orbit = (2/21) c_min/Sigma`, and it needs no
  carried constant, no per-switch loss and no summable loss.
* **Shown (consumer rewrite):** each consumer that carried a switch margin is re-expressed so the
  margin path and the counting path are independent (section 7). The switch count remains a counting
  theorem with hypotheses, off the margin path.
* **NOT shown:** to *return* the explicit `Sigma = sup R_n` one must decide `sup R_n < infinity` for
  the given start. That is Q_II = statement P = Herman, open for rational starts (J-open, section 7).
  And whether the S1 drift leaves (DR, uniform-`S*`) can be fed by the turn margin `u*` is the
  unchecked proviso of B5 section 7 (J-S1). The lemma removes the carry from the interface; it does
  not make kind B easier.

Nothing here is strict-closed: J1, J3, J-kink, J4 are hand or reading, J-open and J-S1 are open, and
no second agent has checked this file.

## 1. Sources, and joins made by reading

| Source | Status |
| --- | --- |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md` (all) | **read in full.** Sections 1-6 are the dichotomy and the pinch; joins J1-J5 reused. |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (all) | **read in full.** Facts B1-B4, the constant `104/441`, the kink-free far-set lemmas 3.1-3.3. |
| `b4-s1-excursions-k3-turn-margin.md` (all) | **read in full.** Both K3 directions, the corrected `Rmax` turn, the kink lemma 5.1-5.2. |
| `b4-s2-tail-b4-analytic-kind-o-arithmetic.md` (all) | **read in full.** The pinch and dichotomy proved with **no BR assumed**; kind O forces Case II; the open J10. |
| `b4-s1-excursions-fresh-common-margin.md` (all) | **read in full.** The `(BS) <=> (FM)` equivalence, the fresh launch margin `j_*`, the no-sum argument. |
| `m2-band-transfer.md` (all) | **read in full.** The state-level transfer counterexample, margin-floor equals radius-ceiling, `C-orbit` named open. |
| `r2-g3-s2-finite-segment-switch-budget.md` (all) | **read in full.** The count `N <= 1 + 2V tau/((h-1)d)` and its hypotheses H1-H3; the finite-segment half only. |
| `s2-switch-certificate-carry.md` (all) | **read in full.** Theorem A (gated shared body forbids the switch), the additive-loss failure, C1-C3. |
| `r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md` (all) | **read in full.** The figure-eight refutation of a universal finite-change bound; the summable-loss pieces B1-B7. |
| `r2-g3-s2-caseII-restated-trichotomy.md` (all) | **read in full.** Theorem T, (U), (L), Theorem A `u_n R_n -> c`, the pair virial, the open Q_II. |
| `CORE-c5-s2tail.md` (all) | **read in full.** The three open pieces, the "most promising next step" P. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` | **read.** The tree and the current hard-core verdict. |
| GMPS, Zhao, Fejoz, Herman, Mather, Chenciner-Montgomery | **quoted, not read.** Named only where a leaf names them. Nothing here rests on them. |

Joins that no program checks (each a named `sorry` in the program). J1, J3, J-kink, J4 are hand
calculus, real analysis and reading, all taken from the leaves above and not re-derived here.

1. **J1. Jacobi equations and energy split.** `Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)]`,
   `R R'' = |Q'|^2 - R'^2 + Q.Q''`, `E = E_pair + nu |Q'|^2/2 - Phi`. B4 section 1, hand calculus.
   Sorry `the_jacobi_equations_and_the_energy_split`.
2. **J3. Real analysis.** A local maximum of `Rmax = max_k R_k` is a local maximum of one smooth
   `R_k`; a continuous function on a closed interval with an interior value above both ends has an
   interior maximum. B4 J3. Sorry `a_local_maximum_of_Rmax_is_a_turn_of_one_R_k`.
3. **J-kink. No kinks beyond `S1`.** Beyond `S1 = 8P/e` the nearest gap is `r <= P/e <= R/8 < R`, so
   the nearest pair is strict and locally constant, and `Rmax` equals the `R` of one fixed pair. So
   `R_n` and `u_n` are functions of the turn state alone. B5 section 3, K3 Lemma 5.1-5.2. Sorry
   `the_far_set_has_a_strict_pair_beyond_the_section`.
4. **J4. No final departure.** `liminf Rmax < infinity`. B4 J4, reading of `the_end_state` and
   `fact_what_is_left`. Sorry `no_final_departure_is_liminf_Rmax_finite`.
5. **J-open. The core.** `sup_n R_n < infinity` for every exact rational start of the fibre with
   `E < 0`, NOHIT(d), NFD (Q_II = statement P = Herman). Sorry
   `is_kind_O_empty_for_every_rational_start`.
6. **J-S1. The S1 feed.** The S1 drift leaves DR and uniform-`S*` use a launch margin; whether they
   can be fed by `u*` at turns in place of a carried launch margin. B5 section 7, the unchecked
   proviso. Sorry `the_S1_drift_is_fed_by_the_turn_margin`.

Float evidence: none. Every number checked is exact (`Fraction`).

## 2. Setting and definitions

`G = 1`, masses `m_a > 0`, exact rational start, `E = -W < 0`. **NOHIT(d):** every gap `>= d > 0`
for all `t >= 0` (so the motion is analytic and global). **NFD:** `liminf diam < infinity` (no final
departure). `Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3`, `P = Sigma`, `b0 = Sigma/W`, `S1 = 8P/e` with
`e = W`.

For the nearest pair `{i,j}` with far body `k`: `q = x_j - x_i`, `Q = x_k - cm_{ij}`, `R = |Q|`,
`c_k = m_k (m_i + m_j)`, `c_min = min_k c_k`, `c_max = max_k c_k`, `u = E_pair(i,j) - E`.

**Turn.** A time `t_n` with `Rmax(t_n) > S` that is a local maximum of `Rmax`, where
`Rmax(t) = max_k R_k(t)`. `R_n = Rmax(t_n)`, `u_n = u(t_n)`. Equivalently (J3) a local maximum of
one `R_k`; by J-kink beyond `S1` this is the strict nearest pair's `R`.

**Kind B.** `sup_n R_n < infinity`. **Kind O.** the `R_n` are unbounded. **MG (margin).** some
`u* > 0` with `u_n >= u*` at every turn. **BR.** `sup_n R_n < infinity` (the same as kind B).

## 3. The pinch (proved, exact, no BR assumed)

**Fact 3.1 (energy bound).** `g <= b0` at every time (`the_nearest_gap_is_bounded_by_the_energy`):
`U = W + K >= W` and `U <= Sigma/g`. This holds for every orbit with `E = -W < 0`, gate or not; it
replaces note 107's `r_ij <= b` and so removes the gate.

**Fact 3.2 ((L), lower bound).** At a turn with `R >= 6 b0`, `b > 0`, `c > 0`:
`u >= c/(R+b) - cR/(2(R-b)^2) >= (2/21) c/R > 0`
(`the_turn_margin_lower_bound_from_six_b0`). Uses only `R' = 0`, `R'' <= 0` and `r <= b0`.

**Fact 3.3 ((U), upper bound).** At a turn `u = Phi - K <= Phi <= c/(R - b0)`.

**Fact 3.4 (sharp far-turn edge).** At a far turn (`r <= b0 <= R/8`) the potential edge is
`8B/(9R)` and the kinetic edge is `32B/(49R)`, so `u R >= (8/9 - 32/49) B`. The exact constant is
`104/441` (`the_sharp_far_turn_lower_edge_is_104_over_441`).

**Theorem 3.5 (two-sided pinch).** At every turn, with `c_min <= c_k <= c_max`,
`(2/21) c_min/R_n <= u_n <= c_max/(R_n - b0)` (`the_two_sided_pinch_at_a_turn`). In particular
`u_n > 0` at every turn. **Its hypotheses are local at the turn.** None says `sup R_n < infinity`.
`BR` is the *conclusion* of kind B, never a premise.

## 4. The dichotomy `MG <=> BR <=> bounded diameter` (proved, exact)

**Theorem 4.1.** Assume `E < 0`, NOHIT(d), NFD, and `S = max(S1, 6 b0, 2 b0/delta)`. Exactly one of:

* **(B)** `sup_n R_n < infinity`; then every turn has `u_n >= (2/21) c_min/sup R_n > 0`, a common
  margin `u*`; and (B5 Theorem 4.1(c), J-kink + Lemma 3.3 there) `sup_t diam < infinity`.
* **(O)** the `R_n` are unbounded; then there are infinitely many turns, `u_n > 0` at every turn, and
  `inf_n u_n = 0`, with `u_n -> 0` along every subsequence with `R_n -> infinity`.

Exclusive and exhaustive. A common margin holds iff (B).

*Proof.* (B gives a margin.) `u_n >= (2/21) c_min/R_n >= (2/21) c_min/sup R_n`
(`kind_b_gives_the_common_margin`). (Margin gives (B).) With `u_n >= u*`, (U) gives
`R_n - b0 <= c_max/u*`, so `R_n <= b0 + c_max/u* =: R*`
(`a_common_margin_gives_a_radius_ceiling`); then `sup R_n <= R* < infinity`
(`the_margin_iff_bounded_turn_radii`). (O has the stated properties.) `sup R_n = infinity` gives
turns; `u_n > 0` by (L); the far subsequence has `u_n <= c_max/(R_n - b0) -> 0`, so `inf u_n = 0`,
and (L) gives `R_n >= (2/21) c_min/u_n -> infinity` (`kind_o_forces_a_vanishing_margin`). QED

This is B4 Lemma B4 and B5 Theorem 4.1, re-checked here; its proof uses only Theorems 3.5 and the
elementary facts J1-J4. **No step assumes BR.** The all-time part of the "bounded diameter" clause is
B5 section 4 (the far-set component argument, Lemma 3.1-3.3 there), read and not re-derived here.

**Consequence 4.2.** The margin question of S2 and M2 is *exactly* `sup_n R_n < infinity` — the
bounded half of the dichotomy — for frozen pairs and for pair changes (B4 Proposition B4', B5
Corollary 5.1, kind-o-arithmetic Consequence 3.2). It is a relabelling, not a smaller problem.

## 5. The margin is a state function; there is no carry (the point of the lemma)

**Lemma 5.1 (fresh turn margin).** Beyond `S1` the nearest pair is strict (J-kink), so at a turn the
state determines `R_n`, the pair `{i,j}` and hence `c_k`, and `u_n = E_pair - E`. The bound
`u_n >= (2/21) c_min/R_n` is a function of `R_n` alone. In particular the margin at turn `n` is
computed from turn `n`'s state; **no turn `m < n`, no switch time, and no switch count enters.**
Program: `the_two_sided_pinch_at_a_turn`, `the_margin_at_a_turn_does_not_mention_the_switch_count`.

**Corollary 5.2 (C-orbit).** In kind B, at every turn and after every pair change, the margin is at
least `C-orbit := (2/21) c_min/Sigma`, and this is the largest constant the pinch method gives
(`kind_b_gives_the_common_margin`). This is the explicit lower bound the lemma asks for. It replaces
the carried loss of g3-s2: a switch is not an event the margin sees.

**Remark 5.3 (why no carry is needed).** The old consumers carried the margin from trip to trip
(`j_{n+1} >= j_n - L`, `L = C S^{-3/2} > 0`), which runs out after finitely many trips
(`b4-s1-excursions-fresh-common-margin` section 2, `m1o-reentry-same-pair-gap-floor`). The turn
margin does not carry: it is `(2/21) c_min/R_n`, a number at the turn. This is B5 section 6 (K1 is
"the reason carry fails… not used by the margin") and the fresh-common-margin section 2 ("(FM) does
not carry anything").

## 6. The kind-B / kind-O decision interface

The lemma asks to "return either an explicit `Sigma = sup R_n < infinity` and `u* = (2/21) c_min/Sigma`,
or a kind-O certificate." Theorem 4.1 makes this a decision with a clean interface:

* **To return the kind-B side,** one must exhibit `Sigma < infinity` for the given start. The margin
  is then `u* = (2/21) c_min/Sigma` (Corollary 5.2), or the sharp form `104 B_min/(441 Sigma)`
  (Theorem 3.5). Both are state functions; neither needs H, a gate, or a switch.
* **To return the kind-O side,** one must exhibit infinitely many turns with `R_n -> infinity`; then
  `u_n R_n` is pinched between `104 B_min/441` and `c_max` and `inf u_n = 0` (Theorem 4.1(O),
  B5 Corollary 5.1). A kind-O certificate is accepted only with this parent consequence, not as
  closure of Q_II (kind-o-arithmetic Theorem 5.2).

**The decision is the open core.** Deciding which side holds is `sup R_n < infinity`, i.e. Q_II =
statement P = Herman (J-open). The lemma is therefore a *decision plus interface*, not a proof of
kind B. Its value is that the interface is now free of the switch and of the carried margin. This is
the honest reading of the task ("resolves B4/B5 as a decision plus interface, not merely a
relabelling"): it is the interface that moves, not the decision.

## 7. The consumer rewrite (residuals r28, r32, r33, r39, r61)

Each consumer that carried a switch margin is re-expressed so the margin path and the counting path
are independent. The program checks the two generic facts
(`the_switch_count_is_a_counting_theorem_with_hypotheses`,
`the_margin_at_a_turn_does_not_mention_the_switch_count`).

| Residual | Consumer (before) | Rewritten (no carry) |
| --- | --- | --- |
| **r28** switch budget | `r2-g3-s2-finite-segment-switch-budget`: `tau* = ((e/c-1)(h-1)d)/(2V)` needs a per-switch loss `c` (its sorry `per_switch_loss_c`, its H1-H3). | The **counting** theorem `N <= 1 + 2V tau/((h-1)d)` stays, with hypotheses, and is **off the margin path**. The margin needs no `c`. `tau* > 0 iff e > c` is a statement about carried certificates only. |
| **r32** certificate carry | `s2-switch-certificate-carry`: additive loss `e - Nc` fails on infinitely many switches; summable loss C1-C3 open. | The turn margin is `(2/21) c_min/R_n`, a state function (Lemma 5.1). No additive, summable or Lyapunov carry is required to state it. C1-C3 are untouched but not on the margin path. |
| **r33** m2 band transfer | `m2-band-transfer`: `psi(e)` bounded along switches is the bounded-diameter claim; `C-orbit` open. | `C-orbit` is now explicit: `(2/21) c_min/Sigma` (Corollary 5.2). The state-level transfer counterexample is not contradicted (it is about a margin *jump at a state*; the turn margin is not read at the crossing state). |
| **r39** K4 ledger | `r2-g4-ledger-K4`: (A) finite `N_ch` refuted universally (figure-eight); (B) summable loss open. | The margin does not use `N_ch`. The figure-eight refutation of a universal finite-change bound **stands** (it is not contradicted). K4-kink is not needed: beyond `S1` there is no kink (J-kink). |
| **r61** S1 feed | `b4-s1-excursions-fresh-common-margin`: launch margin `j_*` from DR + J-peri, "conditionally in the r2-g1 leaves". | The launch value is obtained **fresh** from the exit state (section 8), never carried. The feed reduces to bounded diameter plus strict floor (J-S1), not to a carried constant. DR and J-peri stay named. |

The **only** place a launch value is genuinely used is the S1 clause (i-b), and it is derived from
the same validated orbit (bounded diameter + strict floor) rather than carried — this is exactly the
proviso B5 section 7 named unchecked. Whether DR and J-peri can themselves be fed by `u*` at turns
(J-S1) is open.

## 8. The S1 launch value, recomputed and not carried (arithmetic)

The osculating periapsis margin is `J = kappa (q - d)(2a - q - d)/a` with `kappa = G(m_i + m_j)`.
With the strict floor `d + delta/2 <= q` and `q <= a <= a_hi`,
`J >= kappa (delta/2)^2/a_hi`
(`a_turn_margin_and_a_strict_floor_give_a_fresh_launch_margin`, exact). This is fresh-common-margin
step 3 of section 4. The value depends on the current exit state; no constant survives a switch.

## 9. Interface with H (outside-H dependence, stated, not assumed)

Where an outside-H theorem needs H, only the interface is named. This leaf does **not** assume H:

* **H as uniform safe-prefix diameter.** H gives one number `D_max` with `diam <= D_max` on every safe
  prefix. Then Theorem 3.5 gives `u_* = 104 B_min/(441 D_max)` (k3-turn-margin Claim A). This leaf
  instead uses the state-function form `(2/21) c_min/Sigma`, which is pointwise in time and needs no
  H. If H holds, `Sigma <= D_max` and the two forms agree up to the constants (`104/441` vs `2/21`,
  both from the same pinch).
* **H is not supplied here.** The all-time diameter bound is H (subtree H, owned elsewhere) plus the
  open Q_II. Nothing in this leaf proves either.

## 10. Sorries, and what stays unshown

`--sorries` on the program lists exactly these six:

* `the_jacobi_equations_and_the_energy_split` (J1) — hand calculus, B4 section 1.
* `a_local_maximum_of_Rmax_is_a_turn_of_one_R_k` (J3) — real analysis.
* `the_far_set_has_a_strict_pair_beyond_the_section` (J-kink) — hand, B5 section 3 / K3 5.1.
* `no_final_departure_is_liminf_Rmax_finite` (J4) — reading.
* `is_kind_O_empty_for_every_rational_start` (J-open) — **open**, Q_II = statement P = Herman.
* `the_S1_drift_is_fed_by_the_turn_margin` (J-S1) — **open**, the B5 section 7 proviso.

The first four are hand or reading steps proved in the named leaves; they are sorries only because no
program checks them. The last two are open problems. `per_switch_loss_c` is **not** in this program's
sorries, because nothing here depends on it.

## 11. Residuals covered

| ID | Statement | Status here |
| --- | --- | --- |
| s2-tail-r16 | B4 trichotomy | re-checked (Theorem 4.1), no BR |
| s2-tail-r17 | B5 margin core | reproduced as the dichotomy + the state-function form (Lemma 5.1) |
| s2-tail-r28 | switch budget | rewritten off the margin path (section 7) |
| s2-tail-r32 | certificate carry | rewritten off the margin path (section 7) |
| s2-tail-r33 | m2 band transfer | `C-orbit = (2/21) c_min/Sigma` explicit (Corollary 5.2) |
| s2-tail-r39 | K4 | `N_ch` off the margin path; figure-eight refutation retained (section 7) |
| s2-tail-r61 | S1 turn-margin feed | reduced to J-S1, named open (sections 7, 8) |

## 12. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-finite-turn-margin-no-carry.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b4-finite-turn-margin-no-carry.chem.py
```

Result: `not finished (17 theorems; resting 6 on sorry, 10 on assumptions)`, no false step.
`--sorries` lists the six named above. All numbers are exact (`Fraction`); no float is used.
No test suite and no ruff were run, by instruction. `general_theorem.chem.py` was not touched.

## 13. Summary

* **Proved (exact, on J1, J3, J-kink, J4):** the two-sided pinch `(2/21) c_min/R_n <= u_n <=
  c_max/(R_n - b0)` and its sharp far-turn edge `104/441`, with **no BR assumed**; the dichotomy
  `MG <=> BR <=> bounded diameter` for frozen pairs and pair changes; the kind-B common margin
  `(2/21) c_min/Sigma`; the radius ceiling; `inf u_n = 0` in kind O.
* **Proved (the point): the turn margin is a state function.** Beyond `S1` the pair is strict
  (J-kink), so the margin is read at the turn; `C-orbit = (2/21) c_min/Sigma`; no carry.
* **Rewritten:** the five consumers (switch budget, certificate carry, band transfer, K4, S1 feed);
  the switch count is a counting theorem with hypotheses, off the margin path.
* **Reduced to two open inputs:** J-open (Q_II = statement P = Herman) — to *return* `Sigma` one must
  decide `sup R_n < infinity`; and J-S1 (the S1 drift fed by the turn margin). The lemma removes the
  carry from the interface; it does not make kind B easier. No node closes.
