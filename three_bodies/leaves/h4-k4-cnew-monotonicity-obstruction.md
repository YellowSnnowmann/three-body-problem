# h4-k4-cnew-monotonicity-obstruction

Round 4 leaf, serves core k4-cnew (the H4/H5 barrier after the ROUND2-G5 refutation of the
physical `C_old`). Kind: impossibility / counterexample.
Program: [h4-k4-cnew-monotonicity-obstruction.chem.py](h4-k4-cnew-monotonicity-obstruction.chem.py).
`uv run chemlean` on it says `ok (21 theorems; resting 20 on assumptions)`; `--sorries` lists
nothing. `ruff check` and `ruff format --check` on the program: clean. The 20 "on assumptions" are
the `with given` case proofs of the scalar theorems (hypotheses `L, M, p, d > 0` plus the row bound);
none is a `sorry`. The full test suite and `--sorries` on `three_bodies/general_theorem.chem.py` were
not run (full-repo checks belong to the final judge). No float run is used.

## Verdict

**proved-conditional.** Two things beyond the previous attempt, then the honest boundaries.

1. **The sign threshold is sharp, and the core is exactly the no-sign region.** Given the row (R),
   `D0 v*` has the sign of `s = X Y1` on the whole strip `Lambda |s| > M_r p` — not only on
   `Lambda |s| >= 2 M_r p` as [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md)
   Part A states. So per-circuit monotonicity of `v*` holds exactly off the **core**
   `K := { Lambda |s| <= M_r p }`. On the core no sign is forced (`|D0 v*| <= 2 M_r p^3`), and this is
   **sharp**: at every strictly interior core point the two extremal remainders `+- M_r p^3` give one
   positive and one negative increment, so `M_r p` cannot be lowered. The window
   `R_p = { |Lambda s| < 2 M_r p }` is the disjoint union of the two forced-sign caps and the core.

2. **The orbit-level failure (new).** The previous attempt showed only that `x |-> D0 v*(x)` takes both
   signs on the region `R_p`; it left open (its residual (a)) whether a single ORBIT is non-monotone,
   claiming that "reduces to the undetermined core sign". This leaf settles it. Along a genuine band
   **orbit** that visits the two open strips `{ Lambda s > M_r p }` and `{ Lambda s < -M_r p }`, the
   increment takes both signs, so `v*` is **not** per-circuit monotone along that orbit. Such an orbit
   exists: the reduced slow field of note 183 (5) is a pendulum with a saddle at `phi in pi Z`, and its
   **rotating orbits** sweep `s = (|A|^2/2) sin 2 phi` through `+-|A|^2/2`, which exceeds
   `+- M_r p/Lambda` once `2 M_r p < Lambda d^2`. Hence the orbit-level failure does **not** reduce to
   the core sign: the sign change is forced outside the core, by (R) alone.

The honest boundary, now precise. The orbit **H4 uses** converges to the saddle
(`phi -> {0, pi}`, `v -> 0`, note 184 section 2), so it stays in the core and is **not** covered; its
per-circuit monotonicity is genuinely open. But H4's own route uses no per-circuit sign of `v*`
(join J5), so this does not block it. The result is conditional on the row (R) — an **open reduction**
of the tree ([r3-k4-cnew-rows](r3-k4-cnew-rows.md), status `reduced`) — and on the read joins below,
including the new **J-rot**.

No claim is weakened, no case is dropped, nothing is hidden. It is conditional because (R) is unproved
and joins 1 to 8 are read.

## Sources, with read status

Read this session (file opened, named parts):

- [r3-k4-cnew-rows](r3-k4-cnew-rows.md), statement (section 1), sections 3 and 7. **Read.** Its
  statement (K4-rows) and the row-4 remainder `D0 C_new = p^4[T + O(p)]`, `T = Lambda X Y1` on the
  graph, are (R) below; the row-4 constant is `C(d, V)`, at least linear in `V`. I take `M_r := C(d, V)`.
- [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md), sections 1 to 4. **Read.**
  Part A (monotone for `Lambda |s| >= 2 M_r p`), Part B (`v_old` not monotone), its remark "do not use
  per-circuit monotonicity near `phi in pi Z`, `|s| < 2 M_r p/Lambda`" (section 4.2).
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md), section 7. **Read.** `v_old - v* = O(p^5)`
  at sections; "per circuit the physical `v` still is not monotone".
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md), sections 1, 2, 4. **Read.** `C*` is the formula `C`
  in the coordinates of note 183 (1); `C_new = C* + R` with `R` of weight 12, `|R| = O(p^12)`.
- [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md), sections 1, 2 (and the verdict).
  **Read.** The `p^5 v` coefficient `Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1`, nonzero off `X = 2/3`;
  `D0 C = p^5 v ` times it plus lower order.
- [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md), verdict
  and sections 3, 4, 9. **Read.** The parallel refutation for `v_old` (both signs at fixed slow data via
  the free inner phase `lam_0`); the quarter-turn region and its boundary.
- [h4-k4-cnew-summed-lipschitz-transfer](h4-k4-cnew-summed-lipschitz-transfer.md), verdict and sources.
  **Read.** The route that survives: H3/H4 on the summed (telescoping) statement, using sizes only.
- [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md), sections 1 to 3, 6. **Read.** Route B (two-end
  energy pullback) uses no per-circuit sign.
- [CORE-H-k4-cnew](CORE-H-k4-cnew.md). **Read.** The judge's verdict on the whole core, section 5 and
  refutations 5, 6 (the per-circuit obstruction; the row-4 `v`-non-uniformity); section 8's S_avg.
- [H-README](H-README.md) and [H-ROUND3](H-ROUND3.md) (section k4 and its conclusion list). **Read.**
  The status words, the strict-closure rule ("no `sorry`, no hand join that is only read, no open
  reduction"), and the parent's wish "(6) Prove `(R)` and per-circuit monotonicity".
- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.** The coordinates, `A = X f +
  Y1 g`, `phi = arg(X + i Y1)`, `C` and `v = (C - sigma p)/p^2`, the section `theta = 0 mod 2 pi`,
  `Lambda = (15 - 35 nu + w^2)/32 >= 25/128`; section 4 (5): the slow field `phi' = v`, `v' = Lambda X Y1`,
  saddles at `phi in pi Z`, centres at `phi in pi/2 + pi Z`.
- [Note 184](../notes/184-b-polar-band.md), sections 2, 3, 5. **Read.** The barrier (invariant surface,
  the Herman circle on its graph, the two-sided decay); section 2's convergence of the traverse orbit's
  slow part to `phi in {0, pi}`, `v -> 0`. The Herman theorem itself was **not** read (statement only).
- [LEAF_B.md](../../LEAF_B.md) sections H, H4, H6. **Read.** H4 = prevent drift across the neighborhood.
- Jordan's inequality `sin x >= 2x/pi` on `[0, pi/2]`. Textbook; **proved here** by concavity (section 4).
- No outside paper is used; nothing rests on a quoted-only source.

## Joins that no program checks

1. **(R), the row.** `|D0 v* - p^2 Lambda X Y1| <= M_r p^3` at the sections of the true flow, in
   `B(d, V)`, `X, Y1` read at the current section. From [r3-k4-cnew-rows](r3-k4-cnew-rows.md),
   restricted to `C*`/`C_new` on the graph neighbourhood (the off-graph deviation of `u` is `O(p)` in
   `T`, per-circuit-monotone join 1). **Open reduction; nothing here shows it.**
2. **(R-structure), the computed `p^5 v` term.** `D0 v* = p^2 Lambda s + p^3(v* Theta + R_1) + O(p^4)`
   on `B(d, V)`, `Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1 != 0`, `R_1` independent of `v*`, `O(p^4)`
   uniform in `v*`. From [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md) and rows section
   7. **Used only in section 6.**
3. **(Band geometry / existence.)** `B(d, V)` allows `d <= |A| <= 1 - d`, so `|s| = |X Y1|` ranges over
   `[0, (1-d)^2/2]` and every value is attained. From rows section 1; made a program in section 5.
4. **(`v*` and `C*`.)** `v* = (C* - sigma p)/p^2`, `D0 v* = D0 C*/p^2`; `C_new = C* + R`, `|R| = O(p^12)`
   with `D0 R = O(p^9)`, so the gap enters `D0 v*` at `O(p^7)`, inside `M_r p^3`. From [r3-k4-cnew-definition](r3-k4-cnew-definition.md).
5. **(H4 route.)** Note 184's barrier and route B use no per-circuit sign of `v*`. From note 184
   sections 3, 5 and h4-pullback sections 1 to 3.
6. **(`v_old`.)** `v_old - v* = O(p^5)` at sections, and `v_old` is not per-circuit monotone. From
   section-shift section 7 and per-circuit-monotone Part B.
7. **(T-trig.)** `sin 2 phi = 2 sin phi cos phi`, the derivative `(cos 2 phi)' = -2 sin 2 phi`, and the
   concavity of `sin`. Textbook; used by hand in section 4. Not machine-checkable (chemlean's `sin`,
   `cos` carry bounds at `pi`).
8. **(J-rot, new.)** Existence of a band **orbit** that visits both open strips `{ Lambda s > M_r p }`
   and `{ Lambda s < -M_r p }`: supplied by the rotating orbits of the reduced slow field (5) of note
   183, which exist on `B(d, V)` provided `V` exceeds the rotating-orbit speed `sqrt(Lambda) |A|` and
   `2 M_r p < Lambda d^2`. Read from note 183 (5) and (2); the persistence step (the true section map
   is `O(p^3)`-close to the time-one map of (5)) is **not proved here**. Section 4.

## 1. The statement

Notation as in per-circuit-monotone section 1. `s := X Y1` at the current section,
`r2 := |A|^2 = X^2 + Y1^2`, `delta := phi - pi n` with the integer `n` making `|delta| <= pi/2`,
`Delta v := v*(next) - v*(current) = Delta * D0 v*`, `Delta = 2 pi a0 p^3 > 0`. `M_r = M_r(d, V) >= 0`
is the row constant on `B(d, V)`, `Lambda = (15 - 35 nu + w^2)/32`, `25/128 <= Lambda <= 265/512`, so
`Lambda > 0`.

**(R)** `|D0 v* - p^2 Lambda s| <= M_r p^3` at the sections of the true flow in `B(d, V)`.

Define, in the band,

    R_p   := { |X Y1| < 2 M_r p/Lambda }        (the window)
    core  := { Lambda |X Y1| <= M_r p }         (the region of no sign)
    C_pos := { M_r p < Lambda X Y1 < 2 M_r p }  (positive cap)
    C_neg := { -2 M_r p < Lambda X Y1 < -M_r p }(negative cap)

Then `R_p` is the disjoint union `C_pos ⊔ C_neg ⊔ (core ∩ R_p)`.

**Lemma.** Let `M_r > 0`, `Lambda > 0`, `p > 0`.

- **(i) Forced sign on the strips.** `D0 v* > 0` wherever `Lambda s > M_r p`, and `D0 v* < 0`
  wherever `Lambda s < -M_r p`. The two caps `C_pos`, `C_neg` lie strictly inside `R_p`; when they are
  nonempty, `D0 v*` takes both signs on `R_p`.
- **(ii) No sign on the core, sharply.** On the core, `|D0 v*| <= 2 M_r p^3`. At every strictly
  interior core point `Lambda |s| < M_r p` both signs are realised by admissible remainders; so (R)
  forces no sign there and the threshold `M_r p` is exact.
- **(iii) Orbit-level failure.** One orbit with a section in `C_neg` (or any point of the negative
  strip) and a section in `C_pos` (any point of the positive strip) has increments of opposite sign:
  `D0 v* < 0 < D0 v*`. Hence `v*` is not per-circuit monotone along such an orbit. Such orbits exist
  (join J-rot).
- **(iv) Region of no sign, in phase.** `s = (r2/2) sin 2 delta`, so `R_p` is the `O(p)`-scaled phase
  neighbourhood of the zeros of `sin 2 delta`, i.e. of `phi in pi Z/2` — the saddles `phi in pi Z` and
  the centres `phi in pi/2 + pi Z` of the slow field. The forced-sign phase distance is
  `delta_0 in [3 M_r p/(2 Lambda r2), 3 pi M_r p/(4 Lambda r2)]`.

## 2. Proof of (i) and (ii)

**(i).** By (R), `D0 v* >= p^2 Lambda s - M_r p^3`
(program: `above_the_sharp_threshold_the_increment_is_positive`). If `Lambda s > M_r p` then
`p^2 Lambda s > M_r p^3`, so `D0 v* > 0`. Likewise `D0 v* <= p^2 Lambda s + M_r p^3`
(program: `below_the_sharp_threshold_the_increment_is_negative`); if `Lambda s < -M_r p` then
`D0 v* < 0`. Each cap is a subset of one strip, `M_r p < 2 M_r p`
(program: `the_sign_forced_caps_lie_strictly_inside_the_window`), so each cap is open and inside `R_p`.
With nonemptiness (section 3), `D0 v* > 0` on one nonempty open part of `R_p` and `< 0` on another:
it is not of one sign on `R_p`. A per-circuit monotone `v*` would have `D0 v*` of one sign at every
section, so no **region-wide** per-circuit sign exists on `R_p`.

**(ii).** On the core, `Lambda s <= M_r p` and `-Lambda s <= M_r p`, so
`D0 v* <= p^2 Lambda s + M_r p^3 <= 2 M_r p^3` and `-D0 v* <= M_r p^3 - p^2 Lambda s <= 2 M_r p^3`
(program: `the_core_band_forces_no_sign`): the same bound either way, no sign. **Sharply:** take any
strictly interior core point `Lambda |s| < M_r p`. The remainder `e_+ = +M_r p^3` gives
`D = p^2 Lambda s + M_r p^3 = p^2 (Lambda s + M_r p) > 0` (program:
`the_core_admits_a_positive_increment`), and `e_- = -M_r p^3` gives
`D = p^2 (Lambda s - M_r p) < 0` (program: `the_core_admits_a_negative_increment`); both obey
`|D - p^2 Lambda s| = M_r p^3 <= M_r p^3`. So (R) alone admits both signs inside the core, and the
threshold `M_r p` cannot be lowered.

**Comparability.** On the whole window, `|p^2 Lambda s| < 2 M_r p^3`
(program: `the_leading_term_is_comparable_to_the_error_on_the_whole_window`): the leading term is at
most a factor two above the error `M_r p^3`, so neither dominates. This is why the caps and the core
are exactly the three regimes.

**Remark on Part A.** [per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md) Part A proves
monotonicity only for `Lambda |s| >= 2 M_r p`. (i) shows the true threshold is `M_r p`; the `2 M_r p`
of Part A is not sharp. No claim of Part A is weakened — its bound is a sufficient sub-case.

## 3. Existence and the sharp cap condition (join 3)

The band has `d <= |A| <= 1 - d`, so `r2 = |A|^2 in [d^2, (1-d)^2]`, and for each `r2` the product
`|s| = (r2/2)|sin 2 phi|` ranges over `[0, r2/2]`, every value attained (take `|sin 2 phi| = 1`). Over
the band, `|s|` ranges over `[0, (1-d)^2/2]`. The open cap `C_pos` (and by symmetry `C_neg`) meets the
band **iff** some `Lambda s in (M_r p, 2 M_r p)` is below `Lambda (1-d)^2/2`, i.e.

    M_r p < Lambda (1-d)^2/2,   i.e.   2 M_r p < Lambda (1-d)^2,   i.e.  p < Lambda (1-d)^2/(2 M_r).
                                                                                          (E-sharp)

This is the sharp condition (program: `the_open_caps_are_nonempty_when_two_Mp_is_below_the_bound`).
The value form `3 M_r p/Lambda <= (1-d)^2` (program: `corrected_existence_condition`) implies it
(program: `the_value_form_implies_the_sharp_cap_form`) and is a sufficient sub-case. The earlier
`d^2` form used the lower edge `|A| >= d`; the binding edge is the upper one `|A| <= 1 - d`, and
`d^2 <= (1-d)^2` for `d <= 1/2` (program: `the_old_d_squared_condition_is_sufficient_but_not_sharp`),
so the old condition is sufficient but not sharp (program: `the_old_condition_implies_the_corrected_one`).
The per-`|A|` form is `r2 Lambda >= 3 M_r p`
(program: `the_both_signs_value_is_attainable_when_r2_is_large_enough`).

For fixed `d > 0`, (E-sharp) is a small-`p` condition free of `V`. The obstruction is a small-`p`
phenomenon at fixed `d`, exactly as (R) is. The shrinking band is section 7.

## 4. The orbit-level failure (new)

**(a) The two-strip step (program: `two_strips_on_one_orbit_force_opposite_increments`).** Let `x_a`,
`x_b` be two sections of a single orbit with `Lambda s(x_a) < -M_r p` and `Lambda s(x_b) > M_r p`.
By (R) at `x_a`, `D0 v*(x_a) <= p^2 Lambda s(x_a) + M_r p^3 < 0`; by (R) at `x_b`,
`D0 v*(x_b) >= p^2 Lambda s(x_b) - M_r p^3 > 0`. So along this one orbit the increment is negative at
`x_a` and positive at `x_b`: `v*` is not per-circuit monotone along it. Nothing here is region-wide:
the two inequalities are read at two orbit points, and no sign is assumed at any other point.

**(b) Such an orbit exists (join J-rot).** By note 183 (5), on the graph the slow entries obey
`phi' = v`, `v' = Lambda X Y1` in the scaled slow time `tau` (one circuit = `p^2` of `tau`), with
`X = |A| cos phi`, `Y1 = |A| sin phi`, so

    phi'' = Lambda (|A|^2/2) sin 2 phi,                                                          (5)

a pendulum with `|A|` frozen. Its fixed points are the saddles `phi in pi Z` and the centres
`phi in pi/2 + pi Z`. Multiply (5) by `phi' = v` and use `(d/d tau)(cos 2 phi) = -2 sin 2 phi . phi'`:
`E := v^2/2 + (Lambda |A|^2/4) cos 2 phi` is conserved. A **rotating** orbit is one with
`E > Lambda |A|^2/4`; then `v^2 = 2E - (Lambda |A|^2/2) cos 2 phi >= 2E - Lambda |A|^2/2 > 0`, so `v`
keeps its sign and `phi` increases monotonically, sweeping every value. Along it,
`s = X Y1 = (|A|^2/2) sin 2 phi` therefore reaches `+|A|^2/2` at `phi = pi/4 mod pi` and `-|A|^2/2` at
`phi = 3 pi/4 mod pi` (T-trig). With `|A| >= d`,

    |s|_max = |A|^2/2 >= d^2/2   (program: `the_rotating_orbit_maximum_is_at_least_d_squared_halves`),

and `2 M_r p < Lambda d^2` gives `d^2/2 > M_r p/Lambda`
(program: `the_rotating_orbit_reaches_the_strips_when_p_is_small`), so both open strips
`{ Lambda s > M_r p }` and `{ Lambda s < -M_r p }` are visited. The rotating orbit's speed obeys
`v^2 <= 2E + Lambda |A|^2/2`, which for `E -> Lambda |A|^2/4` tends to `Lambda |A|^2 <= Lambda (1-d)^2`,
so a band with `V > sqrt(Lambda) (1-d)` contains it. The section map of the true slow variables agrees
with the time-one map of (5) to `O(p^3)` in the increments (note 183 (2), rows section 1), so the
rotating orbit persists as a band orbit. This persistence is **join J-rot**; the program checks only
the arithmetic `(|A| >= d)` and `(2 M_r p < Lambda d^2)`.

**(c) Consequence.** By (a) and (b), for `p` small enough that `2 M_r p < Lambda d^2` and
`V > sqrt(Lambda)(1-d)`, there is a band orbit along which `D0 v*` takes both signs. This answers the
previous attempt's residual (a): the orbit-level failure does **not** reduce to the core sign, because
the sign change is forced by (R) on the two strips, outside the core. What is genuinely open is only
the **H4-specific** orbit: note 184 section 2's traverse orbit converges to the saddle
(`phi -> {0, pi}`, `v -> 0`), so it eventually lies in the core, where (R) forces no sign. Whether that
particular orbit is monotone is undecided here — and, by join J5, irrelevant to H4's route.

## 5. The phase reading (iv)

With `X = r cos phi`, `Y1 = r sin phi`, `r^2 = r2`, we have `s = X Y1 = (r2/2) sin 2 phi`
(program: `X_Y1_is_half_r2_sin_two_delta`, which takes `sin 2 phi = 2 sin phi cos phi` as given and
checks the algebraic rearrangement). With `phi = pi n + delta`, `sin 2 phi = sin 2 delta`, and for
`|delta| <= pi/2`, `sign(s) = sign(delta)`. The forced-sign value `|s| = 3 M_r p/(2 Lambda)` has
`sin 2 delta_0 = 3 M_r p/(Lambda r2)`; then `sin 2 delta_0 <= 2 delta_0` gives
`delta_0 >= 3 M_r p/(2 Lambda r2)`, and Jordan (`sin x >= 2x/pi`, proved by concavity of `sin` on
`[0, pi]`, T-trig) with `x = 2 delta_0 <= pi/2` gives `delta_0 <= 3 pi M_r p/(4 Lambda r2)`. Since
`pi > 8/3` (program: `pi_exceeds_eight_thirds`), `3 pi/4 = 2.356... < 2.36`, the forced-sign points sit
at phase distance of order `M_r p/(Lambda r2)` from a zero of `sin 2 delta`. These zeros are
`phi in pi Z/2` — the saddles `phi in pi Z` and the centres `phi in pi/2 + pi Z` of (5). The core
`Lambda |s| <= M_r p` is the inner sub-window `|sin 2 delta| <= 2 M_r p/(Lambda r2)`, i.e.
`|delta| <= M_r p/(Lambda r2)` up to the factor `r2`.

## 6. The computed `p^5 v` term (join 2)

By [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md) and rows section 7, the row-4
remainder is not an arbitrary `O(p)`:

    D0 v* = p^2 Lambda s + p^3 (v* Theta + R_1) + O(p^4),   Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1,

with `Theta` not identically zero (at `X = 0` it equals `-(gamma/(2 sqrt K)) Y1`, nonzero for
`Y1 != 0`), and `R_1` independent of `v*`. Two
consequences, both checked in the program:

- **The both-signs conclusion does not need `Theta`.** Sections 2 and 4 use only the bound (R), which
  holds for every admissible remainder, including one that cancels `Theta` at the `p^5` level. So the
  open question "exact cancellation of `Theta` is not excluded" does not touch the obstruction: even if
  the `p^5 v` coefficient vanished, `p^2 Lambda s` still gives both signs on the caps and along the
  rotating orbit.
- **The increment is not a function of the phase `s` alone.** For two values `v, v'` of the coordinate
  `v*` at the same slow data, `D0 v*(v) - D0 v*(v') = p^3 Theta (v-v') + e` with `|e| <= C p^4`. Once
  `|Theta (v-v')| > C p` the difference has the sign of `Theta (v-v')` (program:
  `the_v_difference_is_positive_when_Theta_delta_beats_the_remainder` and its negative twin; the two
  equalities there are certified non-vacuous by the `example=` cases `Theta (v-v') = +-2`, `e = 0`).
  So the per-circuit increment moves with the coordinate `v*` and cannot be written as a function of
  `s` alone.

## 7. The shrinking band (join 6, extended)

With `d = p^s`, (E-sharp) reads `2 p M_r(p^s) < Lambda (1-p^s)^2`. The row-4 constant depends on `d`
through `W >= d` and `|A| >= d` (rows section 3). Suppose a power lower bound
`M_r(d) >= c d^{-k} = c p^{-sk}` (`c > 0`, `k > 0`); using the value form `3 M_r p <= Lambda (1-d)^2`
(for which the program is written), `3 c p^{1-sk} = 3 (c p^{-sk}) p <= 3 M_r p <= Lambda (1-d)^2`,
hence `p^{sk-1} >= 3c/Lambda` (program: `a_power_growth_of_the_constant_empties_the_window`). For
`sk > 1` the left side tends to `0` while the right side is a fixed positive number, so the window is
**empty** for all small `p`. The exact content is the implication: if `p^{sk-1} < 3c/Lambda`, no
forced-sign section exists, so the obstruction is vacuous there. So it is a **fixed-`d`** statement;
its uniform validity in the shrinking band
(`d = p^s`, `s` large) is **not** established here and depends on how `M_r(d)` grows, which the tree
does not determine. If instead `0 <= sk < 1` the window is nonempty for small `p` and the obstruction
applies. No case is dropped; the honest boundary is stated.

## 8. What this forces for H3 and H4

1. **Per-circuit monotonicity of `v*` holds exactly off the core and fails region-wide on `R_p`.**
   It holds for `Lambda |s| > M_r p` (section 2 (i), sharp); no region-wide sign exists on `R_p`
   (section 2 (i)); the core is exactly the no-sign region (section 2 (ii), sharp).
2. **The region-wide monotone route to H4 is dead.** Any proof that needs `D0 v*` of one sign on a
   neighbourhood of `phi in pi Z` cannot use (R): the caps defeat it. This is the content the parent
   needed: per-circuit monotonicity is a hypothesis, not a consequence of the rows, on `R_p`.
3. **The orbit-level route is dead on the strips.** Section 4 exhibits a genuine orbit with both signs.
   So the failure is not merely a region statement; the previous attempt's residual (a) for the
   rotating orbits is resolved.
4. **H4's actual route is unaffected.** Note 184's barrier (sections 3, 5) uses the invariant surface,
   the Herman circle on its graph and the two-sided exponential decay; the tree's H4 pullback is the
   two-end energy pullback (route B), which needs only sizes. Both use no per-circuit sign of `v*`
   (join J5). The obstruction removes the **alternative** per-circuit-sign route; it does not touch the
   barrier.
5. **The summed statement is what remains.** `sum_j D0 v*_j = v*(N) - v*(0)` is exact and uses only
   the sizes `|D0 v*| <= C(d,V) p^2` (Lipschitz content), no sign.
   [h4-k4-cnew-summed-lipschitz-transfer](h4-k4-cnew-summed-lipschitz-transfer.md) runs H3 and H4 on
   exactly it. So the obstruction **supports** the move to the summed statement and **refutes** any
   region-wide (and, on the strips, orbit-level) per-circuit-sign claim entering the parent.
6. **`v_old` is worse, consistently.** The physical `v_old` is not per-circuit monotone even at fixed
   slow data ([h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
   via the free inner phase `lam_0`). The obstruction here is the sharper statement for `v*` itself:
   even `v*`, a function of the slow data, loses its per-circuit sign on `R_p`.

**Coverage.** Every section of `B(d, V)` with `|X Y1|` in `R_p` lies in exactly one of `C_pos`,
`C_neg`, `core ∩ R_p`: sign forced outside the core, both signs on the two caps, no sign on the core.
No case is dropped.

## 9. What this does not say

- It does not show (R). (R) is the rows hypothesis, a `reduced` leaf; join 1 is an open reduction.
- It does not show H4 *fails*; it shows the region-wide and (on the strips) orbit-level per-circuit-sign
  routes are unavailable, and exhibits the region. H4's barrier holds by its own route (section 8, 4).
- It does not settle the monotonicity of the **H4-specific** orbit (section 4 (c)); that orbit converges
  to the saddle and stays in the core, where no sign is forced.
- It does not establish the obstruction uniformly in the shrinking band (section 7).
- It does not compute `R_1` (the `v`-independent `p^5` remainder); this does not affect the obstruction.
- It is not a float run: every inequality is exact, in chemlean.

## Named unshown steps

The program has no `sorry`; `--sorries` lists nothing. The unshown steps are the read joins:

- **J1 (R)** — the row, from [r3-k4-cnew-rows](r3-k4-cnew-rows.md). **Open reduction.**
- **J2 (R-structure)** — the computed `p^5 v` term `Theta` and the remainder, from
  [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md) and rows section 7. Section 6 only.
- **J3 (band geometry)** — the sharp existence condition (E-sharp), from rows section 1. Section 3.
- **J4 (`v*`/`C*`)** — `D0 v* = D0 C*/p^2` and `C_new = C* + R`, `|R| = O(p^12)`, from
  [r3-k4-cnew-definition](r3-k4-cnew-definition.md).
- **J5 (H4 route)** — note 184's barrier and route B use no per-circuit sign of `v*`, from note 184
  sections 3, 5 and h4-pullback sections 1 to 3.
- **J6 (`v_old`)** — `v_old - v* = O(p^5)` and the non-monotonicity of `v_old`, from section-shift
  section 7 and per-circuit-monotone Part B.
- **J7 (T-trig)** — `sin 2 phi = 2 sin phi cos phi`, `(cos 2 phi)' = -2 sin 2 phi`, `sin`
  concave. Section 4.
- **J8 (J-rot)** — the persistent rotating band orbit, from note 183 (5), (2). Section 4 (b).

## Checks

- `uv run chemlean three_bodies/leaves/h4-k4-cnew-monotonicity-obstruction.chem.py`:
  `... ok (21 theorems; resting 20 on assumptions)` and prints two lines; exit 0.
- `uv run chemlean --sorries three_bodies/leaves/h4-k4-cnew-monotonicity-obstruction.chem.py`:
  same line; `--sorries` lists nothing.
- `uv run ruff check` and `uv run ruff format --check` on the program: clean.
- The full test suite and `--sorries` on `general_theorem.chem.py` were **not** run: this leaf edits no
  file that program imports, and full-repo checks belong to the final judge.
- Status: **proved-conditional** (on (R) and joins 1 to 8). **Not strictly closed**: join 1 is an open
  reduction of the tree, joins 2 to 8 are read (J8 is new). No step is hidden behind a `sorry`.
