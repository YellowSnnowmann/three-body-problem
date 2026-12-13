# r3. The eccentricity form with the window condition (serves k7-clock, kind new-math)

Status: **proved-conditional.** The statement is true as written in the task, with the
window clause, and the window clause cannot be dropped. Every real-number step is checked
by a program. Two steps are not shown by a program: the forward hit test at an anchor
(a sibling leaf, not mine) and the time reversal of a solution (shown by hand in section 3).
Program: [r3-k7-clock-eccentricity-window.chem.py](r3-k7-clock-eccentricity-window.chem.py).
`uv run chemlean` says "not finished (23 theorems; resting 5 on sorry, 20 on assumptions)".
`--sorries` lists exactly two named steps:
`reversed_curves_solve_the_same_equations` and `sibling_forward_hit_test_at_an_anchor`.
The other three "resting on sorry" are theorems that wait on them.

## Joins by reading, and sources

Each is read and not checked by a program, unless marked.

* **F. The forward hit test at an anchor.** If t0 is a time of the safe prefix, hypothesis (1)
  of note 89 holds at t0 with D = R/(2a), the inner energy at t0 is negative, and the pair gap
  is at least 1 on the forward window [t0, t0 + 7 a^(3/2)], then at t0
  `a(1-e) >= 1 - theta`, `theta = 2512 gamma a^4/R^3`. Source:
  r2-g6a-hit-test-contrapositive, sections 1, 3, 4 and 6 **read**. Its status is "proved",
  but it waits on four named hand steps (bootstrap, clock lemma, polar angle, time reversal).
  Used here as a black box. It is the sorry `sibling_forward_hit_test_at_an_anchor`.
  Its form is the one of r2-g6a-inner-floor-from-periapsis section 1, **read in full**.
* **T. Time reversal of a solution.** Hand proof in section 3. Sorry
  `reversed_curves_solve_the_same_equations`. The idea is textbook for second-order systems
  with forces on positions only. I did not look it up in a book. The part that is not textbook
  is the check with hypothesis (1), section 4. It is by hand and by program.
* **H. Hypothesis (1) at every time, in the -7|w| form.** Source:
  r2-g6a-hypothesis-check, step (b) and the status line, **read**. It is proved-conditional
  on its own joins to h12 and note 95. The scalar core is re-proved here
  (`hypothesis_one_in_the_size_of_w_form_at_half_the_distance`).
* **P. h12 (ii).** `a <= 1 + 4 C p^2` and `R >= c1/p - 2 C1` at every time of a safe prefix of
  any length. Source: h12 as quoted in r2-g6a-inner-floor-from-periapsis J3, **read there**.
  h12 itself was not reread.
* **W. Window geometry.** `W(t) = 7 a(t)^(3/2) < 19.9` for `a <= 2`, and `< 10` for
  `a <= 1.26`. Source: r2-g6a-window-geometry steps 1, 2, 4, **read in full**.
  The counterexample 20.98 / 13.98 is that leaf's. I re-ran it as a program theorem by calling
  it (`the_old_form_alone_misses_the_reversed_side`).
* **Consumers h14 and h311.** Section 4 of each, and the lines that state J4 (h14) and the
  window (h311), **read**. The rest of those two leaves, and their other users, are not reread
  (h15, h22, h323, h41 were searched for the word "eccentricity" and for "window" only).
* **Units.** Window times are in the time units of note 95 (inner parameter 1, floor 1).
  r2-g6a-units-dictionary (read) shows 7 axis units are `7 a^(3/2)` of them.
* No outside paper. No float run. Every number is exact. The Kepler example of section 5 is
  a hand sketch for the full three-body statement. Only its arithmetic is checked.

## 1. The statement, corrected and made precise

Fix the masses and eta. Take p0 as in r2-g6a-hypothesis-check and h12, and let p be so
small that, besides those:

* `p <= 1`, `p <= c1/(4 C1)`, `C p^2 <= 1/4` (so `a <= 2`), `C0 p^3 <= 1/3`;
* for the short form with T >= 20: `C p^2 <= 13/200` (so `a <= 1 + 4 C p^2 <= 1.26`).

Here `C0 = 321536 gamma/c1^3` as in r2-g6a-inner-floor-from-periapsis.
Write `W(t) = 7 a(t)^(3/2)`.

> **Lemma (eccentricity form with the window condition).** Let [0,T] be a safe prefix of h12
> (T >= 0 any length). Let t be in [0,T] with
>
>     [t, t + W(t)]  inside [0,T]      or      [t - W(t), t]  inside [0,T].
>
> Then `a(1-e) >= 1 - theta`, `a >= 1 - theta >= 2/3`, `theta <= C0 p^3`, and
>
>     e(t) <= (3/2)(4 C p^2 + theta) <= (3/2)(4 C + C0) p^2.
>
> **Times with no window.** (With W(t) varying, the no-window set is `{t : t > T - W(t) and t < W(t)}`, which lies inside `(T - sup W, sup W)`; the interval is exact for W fixed. The `T >= 2W` conclusions use sup W.) The set of t in [0,T] with no window on either side is exactly
> the interval `(T - W(t), W(t))` (taking W fixed). It is empty iff `T >= 2W`. So:
>
> * every t has a window if `T >= 39.8`, and if `T >= 20` once `C p^2 <= 13/200`;
> * if `T < W` no t has a window.

What changed against the task text: nothing in the formula. Two things are said that the
task only implied. (i) The past case uses hypothesis (1) in the `-7|w0|` form, not in the
`min(0, w0)` form. (ii) The window is W(t), which depends on t through a(t), and the
second smallness condition is needed for the `T >= 20` form.

## 2. The forward case (from F)

Let `[t, t + W(t)]` lie in `[0,T]`. At t the hypotheses of F hold:

1. (1) at `D = R/(2a)`, by H. The state is that of time t, in the axis units of a(t).
2. The inner energy is negative, `eps < 0`, because `eps <= -1/2 + C p^2 <= -1/4` by P.
3. The pair gap is `>= 1` on the window, because the prefix is safe.

F gives `a(1-e) >= 1 - theta` at t. Now the arithmetic, all checked in the program:

* `e >= 0` (e = |b| is a length), so `a >= a(1-e) >= 1 - theta`
  (`the_axis_is_at_least_the_periapsis`).
* `theta = 2512 gamma a^4/R^3 > 0`. With `a <= 2`, `a^4 <= 16`, and `R >= c1/(2p)` (from
  `R >= c1/p - 2 C1` and `p <= c1/(4 C1)`):
  `theta <= C0 p^3` (`the_periapsis_defect_is_cubic`). With `C0 p^3 <= 1/3`:
  `a >= 2/3` (`the_axis_is_at_least_two_thirds`).
* From `a(1-e) >= 1 - theta`: `a e <= a - 1 + theta`. With `a - 1 <= 4 C p^2` (P) and
  `a >= 2/3`, `e >= 0`: `(2/3) e <= a e <= 4 C p^2 + theta`, so
  `e <= (3/2)(4 C p^2 + theta)` (`the_eccentricity_bound_from_the_periapsis`).
* `p <= 1` gives `theta <= C0 p^3 <= C0 p^2`, so `e <= (3/2)(4C + C0) p^2`
  (`e_at_most_three_halves_of_four_x_plus_theta_with_the_theta_cubic`).

This is the whole forward case. No drift analysis of e is used.

## 3. Time reversal (hand proof; the sorry `reversed_curves_solve_the_same_equations`)

The equations of note 95, in the variables (q, Y) of the pair and of body three, are

    q'' = F1(q, Y),      Y'' = F2(q, Y),

with F1 = -q/r^3 + T (T the tide) and F2 depending on positions only
(r2-g6a-units-dictionary section 1, read). There is no velocity in either force.

*Claim.* Let (q, Y) be a C^2 solution on [t - W, t]. Put `q~(tau) = q(t - tau)`,
`Y~(tau) = Y(t - tau)` for `tau` in [0, W]. Then (q~, Y~) is a C^2 solution on [0, W] with
data at `tau = 0`: `(q(t), -u(t), Y(t), -V(t))`.

*Proof.* By the chain rule, `q~'(tau) = -q'(t - tau)`, so `q~'(0) = -u(t)`, and
`q~''(tau) = q''(t - tau) = F1(q(t - tau), Y(t - tau)) = F1(q~(tau), Y~(tau))`. The same for
Y~. The reversed curve is a solution. QED.

No uniqueness theorem is used. F is a statement about **every** solution that exists on the
forward window with the stated data, so it applies to q~ directly. This matters: the reversed
solution is not a solution of h12 with h12's data at time 0 (the energy hypotheses of h12 are
at the original time 0). F does not ask for them. It asks only for the data at its anchor and
for the window. That is the reading of F that this leaf depends on (join F).

*The gaps.* The three gaps depend on positions only, so the gap at `tau` of the reversed
solution equals the gap at `t - tau` of the original. The reversed window `[0, W]` is safe
iff the past window `[t - W, t]` is safe. Program: `the_reversed_window_is_the_past_window`
(`tau` in [0,W], `t - W >= 0`, `t <= T` give `0 <= t - tau <= T`).

*The inner quantities.* Components, checked in the program by calling the sibling theorem
`time_reversal_keeps_the_inner_scalars` of r2-g6a-window-geometry, which is proved for every
q, u, Y, V with r, R > 0:

* `s = q x u` goes to `-s`; `b = u x s - q/r` is kept, since `(-u) x (-s) = u x s`;
  so `|s|`, `|b| = e` are kept (e = |b| because the inner parameter is 1);
* `|u|^2` is kept, so `eps = |u|^2/2 - 1/r` and `a = -1/(2 eps)` are kept;
* `r`, `R`, the gaps, and `gamma`, `c` (mass ratios) are kept;
* `w = Y.V/R` goes to `-w`.

So the window length `W(t) = 7 a^(3/2)`, the axis units, `R' = R/a`, `lambda`, `D = R/(2a)`
and `theta` are the same for the reversed solution. Only `w` changes sign.

## 4. Hypothesis (1) under reversal, and the past case

(1) of note 89, at the anchor of a window, in axis units:

    R0 + 7 min(0, w0) - 2.04 c > D + 49(1+gamma)/(2 D^2),     lambda = 2 gamma/D^3 <= .001.

For the reversed solution the anchor datum is `-w0`, so we need

    R0 + 7 min(0, -w0) - 2.04 c > D + 49(1+gamma)/(2 D^2).

**The min(0, w0) form does not give this.** Exact counterexample (r2-g6a-window-geometry,
re-run here): gamma = 1, c = 1/2, D = 20, R0 = 22, w0 = 1. Then (1) reads
`22 - 1.02 = 20.98 > 20.1225`, true, and the reversed (1) reads `22 - 7 - 1.02 = 13.98`,
not `> 20.1225`. So the sentence "(1) with min(0, w0) covers the reversed window" is false.

**The `-7|w0|` form does.** If `R0 - 7 aw - 2.04 c > D + G` with `aw >= w0`, `aw >= -w0`
(for example `aw = |w0|`), then both `R0 + 7 min(0, w0) - 2.04 c > D + G` and
`R0 + 7 min(0, -w0) - 2.04 c > D + G`, because `7 min(0, +-w0) >= -7 aw`
(`the_size_of_w_form_gives_both_directions`, checked).

**H supplies the `-7|w|` form.** r2-g6a-hypothesis-check bounds `|w'| <= (3/2) V0` and
`R' >= X0 = 21 V0 + 5 + 196(1+gamma)` and `c <= 1`, `R' >= 1`. With `D = R'/2` and
`y = 1/R' <= 1`, `G = 98(1+gamma) y^2 <= 98(1+gamma)`, and

    R' - 7 |w'| - 2.04 c - D - G >= R'/2 - (21/2) V0 - 2.04 - 98(1+gamma) >= 0.46 > 0.

The program checks this with `aw` in place of `7 min(0, w)`
(`hypothesis_one_in_the_size_of_w_form_at_half_the_distance`). The old leaf checked it with
`7 w >= -(21/2) V0` for the forward sign only. Here both signs are one inequality.
`lambda = 16 gamma/R'^3 <= .001` is a statement about `R'` only, so reversal keeps it.

**The past case.** Let `[t - W(t), t]` lie in `[0,T]`. The reversed solution has a forward
window `[0, W]` that is the past window run backwards (section 3), safe, with (1) holding at
`tau = 0` (this section) and `eps(t) < 0` kept. F applies to it and gives
`a(1-e) >= 1 - theta` with the **same** a, e, R, theta as the original at t. Section 2
(arithmetic only) finishes. Program: `the_reversed_state_meets_the_forward_hypotheses`, then
`the_eccentricity_form_with_the_window_condition`.

**The covering facts.** `a_forward_window_fits_when_t_is_early` (`t <= T - W`) and
`a_past_window_fits_when_t_is_late` (`t >= W`) are the two sides. If `T >= 2W` and
`t > T - W` then `t > W` (`every_time_has_a_window_once_T_is_twice_the_window`). With
`W < 19.9`, `2W < 39.8`; with `W < 10`, `2W < 20` (`the_two_window_thresholds_are_39_8_and_20`).
`W < 19.9` is `49 a^3 <= 392 < 396.01` (r2-g6a-window-geometry step 1, read; program there).

## 5. The window clause cannot be dropped

* **No window at all.** If `T < W` then every t in [0,T] has `t > T - W` and `t < W`, so no
  window on either side (`a_prefix_shorter_than_one_window_gives_no_time_a_window`).
* **A Kepler picture (hand sketch, not a three-body orbit).** The inner pair on an ellipse
  with a = 1, e = 1/2, body three far away, so the tide is O(p^3) and the energy and (ii) of
  h12 hold. Then `r = 1 - (1/2) cos E` and `t = E - (1/2) sin E`. Start at apoapsis
  (`E = pi`, r = 3/2). The floor `r >= 1` holds until `E = 3 pi/2`, after
  `pi/2 + 1/2 < 7` time units (`the_apoapsis_start_of_the_kepler_example_has_a_prefix_shorter_than_seven`,
  with `pi < 3.1416`, classical, quoted). So a safe prefix of length about 2.07 starts at
  e = 1/2, while h12's data at t = 0 (`|E + 1/2| <= eta p^2`, `-rho B >= b0 p^2`) do not
  bound e. Since `W = 7`, no time of this prefix has a window. So the data of h12 do not
  give `e <= C p^2` there, however small p is. The step "from a nearby circle of orbits to a
  real three-body orbit with these data and a safe prefix of this length" is a perturbation
  argument I did **not** write. So the failure of the form at such times is a sketch, and
  what is proved is that the proof has no input there.
* **Why the drift trick does not help.** r2-g6a-inner-floor-from-periapsis section 5: drift
  carries `eps` (rate `u.T`), and `e^2 = 1 + 2 eps |s|^2` moves by O(p^3) per time unit, which
  is O(p^(3/2)) in e near e = 0. So even a carried e would not be O(p^2).

## 6. Consumers

I list each place I know where `e` or `|b|` is bounded at a time of a prefix.

| User | What it needs | What it gets from the Lemma |
|---|---|---|
| h14 (inner eccentricity band, `|b| <= 15 d p^2`) | e at every point of a traverse | Its lemma **already has** a one-sided window of 20 units as a hypothesis (J4). Since `W < 19.9 < 20`, that window contains `[t, t+W]` or `[t-W, t]`, and the Lemma applies with the past side via section 4. h14 also bounds `7|w|`, so it has the `-7|w|` form (read in r2-g6a-hit-test-contrapositive section 6; not rechecked in h14). |
| h311 (floor, small e, `e <= 50 d p^2`) | e at every point of a traverse | Its lemma has "the window of 7 inner units" as a hypothesis (J3). That is a window of **7 a^(3/2)**, not 7: with `a <= 1.26` it is below 10, and J3 says every point is more than 14 units from both ends, so both sides fit. Correct "7 inner units" to `W(t) = 7 a(t)^(3/2) < 10`. This needs `C p^2 <= 13/200`, one more smallness condition. |
| h323 (J5 quotes h311), h15 (traverse points "have a window on both sides") | e at points of a traverse | They inherit h311's window. No new use of e at a time without a window found. |
| h12 | does not use e | No change. (b') is proved without e (r2-g6a-inner-floor-from-periapsis). |
| Anyone using e at an **early or late** time of a short prefix (within W of an end, `T < 2W`) | e at a time with no window | **Not covered.** Reroute to a time with a window, or take `T >= 39.8` (or `T >= 20` with `a <= 1.26`). |

So the round 2 worry ("h14 and h311 use it at every time, justified by (b') alone") is
resolved, from what I read, in this way: they use it at points of a traverse, with a window
as a **hypothesis**, and the window is supplied by the traverse length, not by (b'). What is
**not** justified is any use of e at a time within W of the start or the end of a prefix
shorter than 2W. I found no such use, but I did not read every leaf that cites h14 or h311.
Two open points of the consumers, not of this leaf: the J4 rate bound of h14 (read there as
"read, not derived") and the units of h14's "20 physical time units" against
`W` in note 95 units (the units dictionary says 7 axis units are `7 a^(3/2)` note 95 units;
physical and note 95 time differ by the factor sqrt(kappa) which I did not chase).

## 7. What is shown, and what is open

Shown, by program (exact rationals, no sorry):

* the window cover and its exact complement `(T - W, W)`;
* the reversed window is the past window, and stays in [0,T];
* the `-7|w|` form of (1) at `D = R'/2`, and that it gives (1) for both signs of w;
* the counterexample to the `min(0, w0)` form (called from the sibling program);
* the arithmetic from `a(1-e) >= 1 - theta` to `e <= (3/2)(4 C p^2 + theta)`, with
  `theta <= C0 p^3` (called from the r2 program).

Shown by hand: the time reversal of a solution (section 3).

Open, named:

* **O1.** `sibling_forward_hit_test_at_an_anchor` (join F): the hit test at a forward anchor,
  with its own four hand steps in r2-g6a-hit-test-contrapositive. Also the reading that F
  needs only the data at its anchor and the window, and not the h12 data at t = 0 (section 3).
* **O2.** `reversed_curves_solve_the_same_equations`: written out in section 3. It is a sorry
  only because the program has no ODE.
* **O3.** The perturbation step behind the Kepler picture of section 5, if one wants the
  claim "the form is false at such times" and not only "not proved".
* **O4.** The two consumer points at the end of section 6 (J4 of h14; units of its window).

## Checks run

`uv run chemlean three_bodies/leaves/r3-k7-clock-eccentricity-window.chem.py`: "not finished
(23 theorems; resting 5 on sorry, 20 on assumptions)". `--sorries` lists O1 and O2 only.
Negative controls on a scratch copy (deleted): replacing `< 7` by `< 2` in the Kepler
duration theorem is rejected ("fails for pi = 7677/2500"). The full suite and ruff were not
run, by instruction. No other file was edited.
