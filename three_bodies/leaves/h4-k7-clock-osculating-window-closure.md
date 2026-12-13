# h4-k7-clock-osculating-window-closure: the window-conditioned eccentricity form from the two-clock hit theorem

Serves the core `k7-clock` (the last of the six osculating lemmas). It is the downstream
assembly: given the new forward periapsis hit theorem of the two-clock route, it proves the
full window-conditioned eccentricity statement, the Newtonian time reversal, the `-7|w|`
transport of hypothesis (1), the two coverage thresholds, and the restriction of every consumer
to times that possess a window.

**Status: proved-conditional.** Every step is shown except one: the forward periapsis hit
theorem `N` of the osculating two-clock route, which is a named `sorry` here. Its home is
[h4-k7-clock-osculating-floor-assembly](h4-k7-clock-osculating-floor-assembly.md) (3\*), whose
own `sorries` are the two clock lemmas C1 and C2; the input packet and element tube that feed it
are proved, but C1 and C2 are not (their files
`h4-k7-clock-lifted-periapsis` and `h4-k7-clock-binet-periapsis` do not exist yet). The time
reversal of a solution and the transport of hypothesis (1) are shown by hand below, not assumed.
Under the strict closure rule (a second agent, no `sorry`, no read-only join, no open reduction)
the leaf is **not closed**, because `N` is not proved here.

Program: [h4-k7-clock-osculating-window-closure.chem.py](h4-k7-clock-osculating-window-closure.chem.py).
`uv run chemlean` says `not finished (6 assertions, 23 theorems; resting 3 on sorry, 21 on
assumptions)`. `--sorries` lists exactly one gap, `osculating_forward_hit_test_at_an_anchor`.
Every number in the program is an exact rational; no float is used.

## Sources, and whether they were read

* [r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md): **read in full.** This
  leaf is the same mathematical statement reached by the old (Sundman/Duhamel) route. Its
  arithmetic, its `-7|w|` transport, its counterexample to the `min(0,w)` form and its consumer
  table are re-derived here against the new hit theorem; nothing is imported from it as a
  premise.
* [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md): **read in
  full.** It forces the window clause; section 7 records why it is consistent with this leaf.
  Its three unshown perturbation steps remain subject to independent verification, as its own
  status says.
* [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md): **read in full.** It is the
  self-contained bootstrap of the *other* (direct) strategy, and it proves the element tube
  `|rho-1| < 15 lambda`, `r < 2.04`, `r|u| < 1.008`, the segment tide bound and both time
  directions. It supplies the bootstrap this leaf's hit theorem consumes, but it makes no
  eccentricity claim; it is a lead, not a premise here.
* [h4-k7-clock-osculating-input-packet](h4-k7-clock-osculating-input-packet.md),
  [h4-k7-clock-osculating-element-tube](h4-k7-clock-osculating-element-tube.md),
  [h4-k7-clock-osculating-floor-assembly](h4-k7-clock-osculating-floor-assembly.md): **read in
  full** (they appeared while this leaf was being written). They fix the hit theorem `N` of
  section 2: the input packet (status "proved"), the element-tube drift `|e-e0| <= 29 lambda` and
  the periapsis bound `r_peri <= 1 - e0 + 46 lambda` (status "proved"), and the assembly of (3\*)
  from the two clock lemmas C1, C2 (status "proved-conditional"; C1 and C2 are its `sorries`).
  The two clock-lemma files (`h4-k7-clock-lifted-periapsis`, `h4-k7-clock-binet-periapsis`) do
  not exist yet. None of these is imported as a premise here; `N` is a `sorry`.
* Programs of the direct strategy (`h4-k7-clock-direct-sundman-oscillator.chem.py`,
  `h4-k7-clock-direct-anchor-conversion.chem.py`, `h4-k7-clock-direct-input-packet.chem.py`):
  **read for their theorem names and headers**; their accompanying markdown was not present at
  the time of writing, so nothing rests on them. The scalar content used here is re-proved.
* [r2-g6a-inner-floor-from-periapsis](r2-g6a-inner-floor-from-periapsis.md),
  [r2-g6a-window-geometry](r2-g6a-window-geometry.md), [r2-g6a-hypothesis-check](r2-g6a-hypothesis-check.md),
  [r2-g6a-hit-test-contrapositive](r2-g6a-hit-test-contrapositive.md),
  [r2-g6a-units-dictionary](r2-g6a-units-dictionary.md): the sources of the old arithmetic and
  of the counterexample numbers. **Read** by the sibling leaves above; the scalar steps are
  re-proved in my program rather than `use`d, so no `sorry` of theirs is imported.
* Note 95 (`95-b-forced-pair.md`) and note 89 (`89-b-binary-clock.md`): **not read directly
  here**; their definitions (`eps`, `B`, `Psi`, `L`, `E`, `p`, `a`, `e`, `s`) enter only through
  the hypotheses of the hit theorem `N` and through the units dictionary as used by the read
  leaves. Nothing in this leaf rests on a note I did not read beyond `N`'s stated hypotheses.
* No outside paper was read, and nothing rests on one. No float run is used.

## 1. Setting and statement

Fix masses `m1, m2, m3 > 0`, `M = m1 + m2`, `mu_i = m_i/M`, `gamma = m3/M > 0`,
`c = max(mu1, mu2) > 0`. Units (note 95): the inner pair floor is `1`, `mu = 1` for the inner
Kepler parameter, energy in units `G m1 m2 / d`. Write

    q = x1 - x2,  u = q',  r = |q|,  s = q x u,  eps = |u|^2/2 - 1/r,  w = -eps,
    a = 1/(2w)  (w > 0),  b = u x s - q/r,  e = |b|,
    Y = x3 - (mu1 x1 + mu2 x2),  V = Y',  R = |Y|.

The osculating eccentricity satisfies the Kepler identity `e^2 = 1 + 2 eps |s|^2 = 1 - |s|^2/a`,
and `e >= 0` because `e = |b|`. Let `p` be the small parameter of h12 and `C`, `C1`, `c1`,
`C0 = 321536 gamma/c1^3`, `eta` its constants. Write `W(t) = 7 a(t)^(3/2)` and
`theta = 2512 gamma a(t)^4 / R(t)^3`.

**Hypotheses (h12 data at `t = 0`, on every safe prefix `[0, T]`).** As in
[r2-g6a-inner-floor-from-periapsis](r2-g6a-inner-floor-from-periapsis.md) J3 (**read there**):

* h12 (i): the floor — all three gaps `>= 1` on `[0, T]`;
* h12 (ii): `a(t) <= 1 + 4 C p^2`, `R(t) >= c1/p - 2 C1`, `|Psi(t)| <= C p^2`, `eps(t) < 0`
  at every `t` of any safe prefix;
* the pair `12` is the closest at `t = 0`, and `|E + 1/2| <= eta p^2`, `-rho B(0) >= b0 p^2`
  with `b0 >= 0`;
* smallness: `p <= 1`, `p <= c1/(4 C1)` (so `R >= c1/(2p)`), `C p^2 <= 1/4` (so `a <= 2`),
  `C0 p^3 <= 1/3` (so `theta <= 1/3`), and `p <= p0` of r2-g6a-hypothesis-check (hypothesis (1),
  `lambda <= 1/1000`).

> **Lemma (eccentricity form with the window condition).** Let `[0,T]` be a safe prefix
> (any length). Let `t` in `[0,T]` with
>
>     [t, t + W(t)]  inside [0,T]      or      [t - W(t), t]  inside [0,T].
>
> Then at `t`:
>
>     a(1-e) >= 1 - theta,   a >= 1 - theta >= 2/3,   theta <= C0 p^3,
>     e <= (3/2)(4 C p^2 + theta) <= (3/2)(4 C + C0) p^2.

The proof is sections 2 to 5. The hit theorem `N` (section 2, named `sorry`) is consumed only
through its stated hypotheses at the anchor `t`, never through h12 data at `t = 0` other than
(i) and (ii); this is what keeps the argument non-circular (section 6).

## 2. The forward case, from the hit theorem `N`

The new forward periapsis hit theorem of the osculating two-clock route is stated in axis units
(lengths divided by `a`, times by `a^(3/2)`, so the floor `1` becomes `1/a` and the window
becomes `7`). At an anchor the rescaled state has `rho_ax = 2/r_ax - |u_ax|^2 = 1` (H0); this is
the Jacobi normalisation and follows from `2 a w = 1` by the dictionary
([r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md) U1, **read**). Its form is:

> **`N` (forward hit at an anchor).** Let `rho_ax(0) = 1`, let hypothesis (1) of note 89 hold at
> `D = R_ax(0)/2` with `lambda = 2 gamma / D^3 <= 1/1000`, and let a classical solution exist on
> `[0,7]`. Then there is `t_m` with `0 <= t_m < 7` — in fact `t_m <= 6.53` when the rescaled spin
> is bounded below (`sigma^2 > 1/2`) and `t_m <= 6.81 < 7` when it is small (`sigma^2 <= 1/2`) —
> such that
>
>     r_ax(t_m) <= 1 - e0 + 157 lambda,     e0 = sqrt(1 - |s0|^2) >= 0.

`N` is a named `sorry` here. Its home is
[h4-k7-clock-osculating-floor-assembly](h4-k7-clock-osculating-floor-assembly.md) section 2, (3\*),
which assembles it from its two clock lemmas `clock_one_lifted_eccentricity_angle` (C1, note 89
section 3, small spin) and `clock_two_forced_binet` (C2, note 89 section 4, spin bounded below);
those two are the `sorry`s of that leaf. The independent element-tube route
([h4-k7-clock-osculating-element-tube](h4-k7-clock-osculating-element-tube.md) section 9) gives
the stronger defect `46 lambda`, hence `157 lambda`. The two spin cases are exhaustive, and both
clock times are `< 7`, which is all the window condition needs; the `6.53`/`6.81` split is
residual R1 of the assembly leaf and does not enter here. The constant `46 <= 157` is checked in
the program. `N` is not discharged here because C1 and C2 are not proved in a file yet.

Let `[t, t + W(t)]` lie in `[0,T]`. At the anchor `t` the hypotheses of `N` hold: (1) at
`D = R/(2a)` by the `-7|w|` form (section 4); the inner energy is negative, `eps < 0`, by
h12 (ii); the pair gap is `>= 1` on the window because the prefix is safe. Rescaling (`U2`, `U3`
of the anchor leaf, **read**): `D = R/(2a)`, `lambda = 16 gamma a^3/R^3`, and `t_m <= 6.53` axis
units gives `a^(3/2) t_m < 7 a^(3/2)`, so the floor holds at `t_m`. Then

* **Periapsis (program `periapsis_from_the_hit_test`).** `r(t_m) = a r_ax(t_m) >= 1` and
  `r_ax(t_m) <= 1 - e0 + 157 lambda` give `a(1 - e0) >= 1 - 157 a lambda = 1 - theta`, since
  `157 a lambda = 157 a * 16 gamma a^3/R^3 = 2512 gamma a^4/R^3 = theta`.
* **`e = e0`.** The Kepler identity `e^2 = 1 - |s|^2/a` and the rescaling `|s|^2 = a |s_ax|^2`
  give `e^2 = 1 - |s_ax|^2 = e0^2`; `e, e0 >= 0` give `e = e0`. (The anchor leaf U5, **read**,
  and re-proved in its program.)
* **Axis floor (program `the_axis_is_at_least_the_periapsis`).** `e >= 0` and
  `a(1-e) >= 1 - theta` give `a >= 1 - theta`.
* **Two thirds (program `the_axis_is_at_least_two_thirds`).** `theta <= 1/3` gives `a >= 2/3`.
* **`theta` is cubic (program `the_periapsis_defect_is_cubic`).** `a <= 2` gives `a^4 <= 16`, and
  `R >= c1/(2p)` gives `(2p/c1)^3 R^3 >= 1`, so `theta <= 321536 gamma p^3/c1^3 = C0 p^3`.
* **Eccentricity (program `the_eccentricity_bound_from_the_periapsis`).** `a e <= a - 1 + theta`,
  `a - 1 <= 4 C p^2`, `a >= 2/3`, `e >= 0` give `e <= (3/2)(4 C p^2 + theta)`
  (multiply by `a - 2/3 >= 0`).
* **Final form (program `e_at_most_three_halves_of_four_x_plus_theta`).** `theta <= C0 p^3` and
  `p <= 1` give `theta <= C0 p^2`, so `e <= (3/2)(4 C + C0) p^2`.

This is the whole forward case. No drift analysis of `e` is used.

## 3. Time reversal (hand proof; named `sorry` `reversed_curves_solve_the_same_equations`)

The equations of the setting, in the variables `(q, Y)`, are `q'' = F1(q, Y)`, `Y'' = F2(q, Y)`,
with `F1 = -q/r^3 + T` (`T` the tide) and `F2` depending on positions only (h4-k7-clock-direct-first-exit
sections 2, **read**; both are derived from Newton there).

*Claim.* Let `(q, Y)` be a `C^2` solution on `[t - W, t]`. Put `q~(tau) = q(t - tau)`,
`Y~(tau) = Y(t - tau)` for `tau` in `[0, W]`. Then `(q~, Y~)` is a `C^2` solution on `[0, W]` with
data at `tau = 0` equal to `(q(t), -u(t), Y(t), -V(t))`.

*Proof.* By the chain rule, `q~'(tau) = -q'(t - tau)`, so `q~'(0) = -u(t)` and
`q~''(tau) = q''(t - tau) = F1(q(t - tau), Y(t - tau)) = F1(q~(tau), Y~(tau))`. The same for
`Y~`. The reversed curve is a solution. QED.

No uniqueness theorem is used. `N` is a statement about **every** solution that exists on the
forward window with the stated data, so it applies to `q~` directly; it does not require h12's
data at time `0` (the energy hypotheses of h12 are at the original time `0`), only the data at
its anchor and the window. This is the reading of `N` this leaf depends on.

*The window.* The three gaps depend on positions only, so the gap at `tau` of the reversed
solution equals the gap at `t - tau` of the original. The reversed window `[0, W]` is safe iff
the past window `[t - W, t]` is safe. Program: `the_reversed_window_is_the_past_window`
(`tau` in `[0,W]`, `t - W >= 0`, `t <= T` give `0 <= t - tau <= T`).

*The inner scalars (program `the_reversed_state_keeps_the_axis_and_the_eccentricity`).*
`s = q x u` goes to `-s`; `b = u x s - q/r` is kept, since `(-u) x (-s) = u x s`; so `|s|`,
`|b| = e` are kept. `|u|^2` is kept, so `eps = |u|^2/2 - 1/r` and `a = -1/(2 eps)` are kept.
`r`, `R`, the gaps, and `gamma`, `c` are kept. `w = Y·V/R` goes to `-w`. Hence `W(t) = 7 a^(3/2)`,
the axis units, `D = R/(2a)`, `lambda`, and `theta` are the same for the reversed solution; only
`w` changes sign.

## 4. Hypothesis (1) under reversal, and the `-7|w|` form

Hypothesis (1) of note 89 at the anchor, in axis units, is

    R0 + 7 min(0, w0) - 2.04 c > D + 49 (1 + gamma) / (2 D^2),    lambda = 2 gamma / D^3 <= 1/1000.

For the reversed solution the anchor datum is `-w0`, so its (1) reads
`R0 + 7 min(0, -w0) - 2.04 c > D + 49(1+gamma)/(2 D^2)`.

* **The `min(0, w0)` form does not cover the reversed window.** Exact counterexample (program
  `the_min_form_alone_misses_the_reversed_side`): `gamma = 1`, `c = 1/2`, `D = 20`, `R0 = 22`,
  `w0 = 1`. Then (1) reads `22 - 1.02 = 20.98 > 20.1225`, true; the reversed (1) reads
  `22 - 7 - 1.02 = 13.98`, which is not `> 20.1225`. So "the `min(0,w0)` form covers the
  reversed window" is false.
* **The `-7|w0|` form does.** If `R0 - 7 aw - 2.04 c > D + G` with `aw >= w0` and `aw >= -w0`
  (for example `aw = |w0|`), then both the forward and the reversed (1) hold, because
  `7 min(0, \pm w0) >= -7 aw` (program `the_size_of_w_form_gives_both_directions`).
* **The `-7|w|` form is available.** The input packet gives `|w'| <= (3/2) V0`, `R' >= X0` and
  `c <= 1`, `R' >= 1`. With `D = R'/2`, `y = 1/R' <= 1`, `G = 98(1+gamma) y^2`, the inequality
  `R' - 7 aw - 2.04 c - D - G > 0` holds (program
  `hypothesis_one_in_the_size_of_w_form_at_half_the_distance`). `lambda = 16 gamma/R'^3 <= 1/1000`
  is a statement about `R'` only, so reversal keeps it.

**The past case.** Let `[t - W(t), t]` lie in `[0,T]`. The reversed solution has a forward window
`[0, W]` that is the past window run backwards (section 3), safe, with (1) holding at `tau = 0`
(this section) and `eps(t) < 0` kept. `N` applies to it and gives `a(1-e) >= 1 - theta` with the
**same** `a, e, R, theta` as the original at `t`. Section 2 (arithmetic only) finishes. Program:
`the_reversed_state_meets_the_forward_hypotheses`, then
`the_eccentricity_form_with_the_window_condition`.

## 5. Coverage thresholds (program `the_two_window_thresholds_are_39_8_and_20`)

With `W(t)` depending on `t` through `a(t)`, the set of `t` in `[0,T]` with no window on either
side is `{t : t > T - W(t) and t < W(t)}`, which lies inside `(T - sup W, sup W)`; the interval
is exact for `W` fixed, and the `T >= 2W` conclusions use `sup W`.

* `W < 19.9` for `a <= 2` (program `the_window_is_below_19_9_when_the_axis_is_below_two`:
  `W^2 = 49 a^3 <= 392 < 396.01 = 19.9^2`). So if `T >= 2 W` then `T >= 39.8`, and every `t`
  has a window (program `every_time_has_a_window_once_T_is_twice_the_window`).
* `W < 10` for `a <= 1.26`. The short form needs `C p^2 <= 13/200`, so `a <= 1 + 4 C p^2 <= 1.26`
  and `W < 10`; then `T >= 20` suffices.
* If `T < W` no `t` in `[0,T]` has a window (program
  `a_prefix_shorter_than_one_window_gives_no_time_a_window`).

## 6. Non-circularity, and the consumer restriction

**Non-circularity.** `N` consumes only: the data of the solution at the anchor `t`; hypothesis
(1) at `t` in the `-7|w|` form; and the existence and safety of the window. h12 (i), (ii) and
the `t = 0` data are used only (a) to place `a` in `[1/2, 2]` and `theta <= C0 p^3` and (b) to
supply (1) through the input packet. None of these uses the eccentricity bound this leaf proves
(r2-g6a-inner-floor-from-periapsis section 4, "Not circular", **read there**). The input packet
itself is proved without (b') in the two-clock route (its statement). So the argument is not
circular.

**Consumer restriction.** The bound `e <= (3/2)(4 C + C0) p^2` is licensed **only** at a time `t`
that possesses a window `[t, t + W(t)]` or `[t - W(t), t]` inside `[0,T]`. In particular:

| Consumer | What it needs | What this leaf licenses |
|---|---|---|
| h14 (inner eccentricity band) | `e` at every point of a traverse | its lemma has a one-sided window of `20 >= W` as a hypothesis (J4); so `t` has a window and the bound applies. The rate bound `|b| <= 15 d p^2` is h14's own; the units of its "20 physical time units" against `W` in note-95 units were not rechecked (r3-eccentricity-window O4) |
| h311 (floor, small `e`) | `e` at every point of a traverse | its window of `W(t) = 7 a(t)^{3/2} < 10` (J3, with `C p^2 <= 13/200`) puts straight `> 14` units from both ends, so both sides fit; the bound applies |
| h323 (J5 quotes h311), h15 | `e` at traverse points | inherits h311's window; no new use |
| any use of `e` at a time within `W` of an end of a prefix shorter than `2W` | `e` at a time with no window | **not covered.** Reroute to a time with a window, or take `T >= 39.8` (or `T >= 20` with `a <= 1.26`) |

The round-2 worry ("h14 and h311 use `e` at every time, justified by (b') alone") is resolved in
this way: they use `e` at points of a traverse, with a window as a **hypothesis**, and the window
is supplied by the traverse length. I found no use of `e` at a time of a prefix shorter than
`2W` without a window, but I did not read every leaf that cites h14 or h311.

## 7. The apoapsis counterexample is respected, not contradicted

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) (**read**) is a
sequence of starts with `a = 1`, `e = 1/2`, third body at `R` of order `1/p^2`, and a safe prefix
`[0,4]`, on which `e` stays near `1/2`. It refutes the claim "`e <= C p^2` at every time of every
short safe prefix". Here `a = 1`, so `W = 7`, and `T = 4 < 7`: no time of `[0,4]` has a window
on either side (program `a_prefix_shorter_than_one_window_gives_no_time_a_window`). This leaf
therefore draws **no** eccentricity conclusion at such times, and the counterexample does not
touch it. The counterexample is exactly the reason the window clause is kept: it cannot be
replaced by a bound uniform over short safe prefixes. Its own three unshown perturbation steps
(section 8 of its file) remain subject to independent verification; this leaf does not rely on
them beyond the statement that no window exists, which is pure arithmetic (`4 < 7`).

## 8. What is shown, and what is open

Shown by program (exact rationals; the one `sorry` is `N`, listed below):

* the cover of the time line by one-sided windows, and its exact complement
  `(T - W, W)` (for fixed `W`);
* the two coverage thresholds `39.8` and `20`;
* the reversed window is the past window and stays in `[0,T]`;
* the reversed state keeps `a` and `e`;
* the `-7|w|` form of (1) at `D = R'/2`, and that it gives (1) for both signs of `w`;
* the exact counterexample to the `min(0,w0)` form;
* the arithmetic from `a(1-e) >= 1 - theta` to `e <= (3/2)(4 C + C0) p^2`, with
  `theta <= C0 p^3`;
* `46 <= 157`, and `157 * 16 = 2512`, `8 * 2512 * 16 = 321536`.

Shown by hand: the time reversal of a solution (section 3); the transport of hypothesis (1)
(section 4); the non-circularity and consumer reading (section 6).

Open, named:

* **`N` = `osculating_forward_hit_test_at_an_anchor`** (section 2): the forward periapsis hit
  theorem of the two-clock route, whose home is
  [h4-k7-clock-osculating-floor-assembly](h4-k7-clock-osculating-floor-assembly.md) (3\*) from
  its clock lemmas C1, C2. This is the one `sorry` here.
* **Named hand steps, each shown above and therefore not gaps:** `reversed_curves_solve_the_same_equations`
  (section 3), `the_size_of_w_form_gives_both_directions` (section 4). They are named in the r3
  leaf as `sorries` only because chemlean has no ODE; here the reversal is written out in full.
* **O1.** The reversed form of `N` is *derived* here by time reversal; if `N` is instead taken
  with both directions as a single hypothesis, section 3 is unnecessary but section 4 is not.
* **O2.** The units of h14's "20 physical time units" against `W` in note-95 units, and the
  rate bound `|b| <= 15 d p^2` of h14 — both h14's own, not this leaf's.
* **O3.** The apoapsis counterexample's three perturbation steps (its own open list).

## 9. Checks run

`uv run chemlean three_bodies/leaves/h4-k7-clock-osculating-window-closure.chem.py`:
`not finished (6 assertions, 23 theorems; resting 3 on sorry, 21 on assumptions)`. The three
"resting on sorry" are `N` and the two theorems that wait on it.
`uv run chemlean --sorries` on the same file lists exactly one gap,
`osculating_forward_hit_test_at_an_anchor`, and the two waiting theorems. The "assumptions" are
the `given` hypotheses of the scalar implications, discharged in the prose proof. The full test
suite, ruff, and `--sorries` on `general_theorem.chem.py` were not run, by instruction.
