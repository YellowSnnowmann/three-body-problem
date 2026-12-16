# r2. Window geometry for G6a (serves G6a-note89)

Status: **refuted as stated, corrected statement proved** (up to the hand
proofs and the read joins listed below). The window geometry, the length bound
and the time reversal are right. The conclusion "tau1 must be taken as 40
(not 20)" is **false**: tau1 = 20 works, in two ways (Routes A' and B below).
A second sentence of the statement is also false as worded: hypothesis (1)
with min(0, w0) does **not** cover the reversed window. There is an explicit
state where (1) holds and the reversed (1) fails.

Program: [r2-g6a-window-geometry.totum.py](r2-g6a-window-geometry.totum.py).
It runs: "not finished (20 theorems; resting 4 on sorry, 16 on assumptions)".
`--sorries` lists two named steps, both hand proofs written out here (Step 3
and Step 5). The other two "resting on sorry" are the summary theorems that
wait on them.

## Joins by reading, and sources

Joins that no program checks:

* **J1. Window length.** The window of note 89 is 7 axis units. Axis units
  rescale length by a and time by sqrt(a^3/mu), with a the inner axis **at
  the anchor** (the start of the window). In note 95 units (mu = 1, floor 1)
  it is 7 a95(t0)^{3/2} time units. Read: note 89 section 1;
  r2-g6a-units-dictionary section 4.
* **J2. a95 <= 1 + 4 C p^2 <= 2** at every time of the safe prefix. Read:
  h12 (ii), proved there for any prefix length T. r2-g6a-hypothesis-check
  (a) also gives a95 >= 1/2 (not used here).
* **J3. Hypothesis (1) of note 89.** Read in note 89 section 1:
  R0 + 7 min(0, w0) - 2.04 c > D + 49(1+gamma)/(2 D^2), lambda = 2 gamma/D^3
  <= .001, in axis units at the anchor, w0 = Y0.V0/R0. (The previous round
  could not find it. It is in note 89 and in r2-g6a-bootstrap.)
* **J4. Bootstrap item 1** (Route B only): under (1) at the anchor, and with
  all gaps at least the floor on the window, |rho89 - 1| < 15 lambda on the
  whole window. Here rho89 = 2/r - |u|^2 in the axis units of the anchor.
  Read: r2-g6a-bootstrap, proved there (hand joins J1 to J4 of that leaf).
* **J5. The anchor floor** (Route B only): for an anchor t0 whose forward
  window lies in the safe prefix, eps(t0) >= -1/2 - C p^2. This is the
  output of r2-g6a-inner-floor-from-periapsis (read, sections 1 to 4) with
  the hit test r2-g6a-hit-test-contrapositive (read, sections 3 and 4) and
  (1) from r2-g6a-hypothesis-check (read, sections "Joins" to step 3).
  Those leaves carry their own joins. This leaf only uses their output.
* **J6. lambda = O(p^3).** r2-g6a-hypothesis-check (b): lambda <=
  1024 gamma p^3 / c1^3. Read.
* **Hand proofs here:** Step 3 (time reversal of solutions; chain rule) and
  Step 5 (the last feasible anchor; continuity). Both are named sorries in
  the program.

Sources. Read: h12, h311 (sections on the window and on time reversal), note
89 sections 1 to 4, r2-g6a-bootstrap, r2-g6a-units-dictionary,
r2-g6a-hypothesis-check, r2-g6a-hit-test-contrapositive section 4,
r2-g6a-inner-floor-from-periapsis sections 1 to 4. Note 95 section 1 only
through h12 and the units dictionary. No outside paper. No float run.

## The statement, and what is wrong with it

Given: (a) a window of 7 axis units has length 7 a^{3/2} <= 7 * 2^{3/2}
< 19.9 for a <= 2; (b) if T >= 40, every t in [0,T] has [t, t+19.9] or
[t-19.9, t] inside [0,T]; (c) time reversal (q,u,Y,V) -> (q,-u,Y,-V)
preserves eps, |s|, |b|, a, the gaps, and (1) with w0 -> -w0; (d) "the
constant tau1 of h12 must be taken as 40 (not 20)"; (e) "(1) is stated with
min(0, w0) so the reversed window is covered".

* (a), (b), (c): **true**. Steps 1 to 3.
* (d): **false.** tau1 = 20 suffices. Route A' (Step 4) for p small, with
  reversal; Route B (Steps 5, 6) for every p in the range of h12, with no
  reversal at all.
* (e): **false as worded.** (1) at a state does not imply the reversed (1).
  The true statement is: (1) with -7|w0| in place of 7 min(0, w0) gives both
  sides. All consumers I read check this stronger form (Step 4b).

**Corrected statement.** On a safe prefix [0,T] of h12 with a95 <= 2:

1. (Route A) If T >= 2 sup W, with W(t) = 7 a95(t)^{3/2}, then every t has a
   window of note 89 on one side inside [0,T]. T >= 39.8 suffices for
   a95 <= 2, and T >= 20 suffices once 4 C p^2 <= 13/200 (a95 <= 1.26).
   The past side needs (1) for the reversed state, which follows from (1)
   with -7|w0|.
2. (Route B) If T >= 19.9 (so tau1 = 20), every t in [0,T] lies in a
   **forward** window [t0, t0 + W(t0)] contained in [0,T]. With J4, J5, J6
   this gives eps(t) >= -1/2 - C' p^2 at every t, which is h12 (b').

## Step 1. The length (program)

W^2 = 49 a^3 <= 392 < 396.01 = 19.9^2, so W < 19.9
(`seven_axis_units_are_below_19_9`). Also sqrt(392) lies in (19.79, 19.9)
(`seven_times_two_to_the_three_halves_is_close_to_19_8`). If a <= 1.26 then
49 a^3 <= 98.02 < 100 and W < 10
(`the_window_is_below_ten_when_a_is_at_most_1_26`). h12 (ii) gives
a <= 1 + 4x with x = C p^2, so a <= 1.26 once x <= 13/200
(`a_at_most_1_26_when_four_c_p_squared_is_small`).

## Step 2. Two-sided geometry (program)

Let T >= 2W. If t <= T - W, then [t, t+W] is in [0,T]. Otherwise
t > T - W >= W, so [t - W, t] is in [0,T]
(`a_point_early_in_the_prefix_has_a_future_window`,
`the_threshold_is_twice_the_window`, `forty_is_at_least_twice_the_crude_window`).
Sharp for this route: at T = 20, t = 10 and W > 10 neither side fits
(`tau_one_equal_to_twenty_fails_for_route_a_with_the_crude_window`).

A detail: W depends on the anchor. For a past window [t - W, t], the
reversed orbit starts at t, so its axis units use a95(t). So both windows of
t have the same length W(t), and sup W over the prefix is what counts.

## Step 3. Time reversal (hand, plus program for the algebra)

*Solutions go to solutions.* Newton's equations in the variables of note 95
(or note 89) read q'' = F1(q, Y), Y'' = F2(q, Y): the forces depend on
positions only (r2-g6a-units-dictionary section 1, read). Let
q~(tau) = q(t0 - tau), Y~(tau) = Y(t0 - tau). By the chain rule
q~'(tau) = -u(t0 - tau) and q~''(tau) = q''(t0 - tau) = F1(q~, Y~), the same
for Y. So (q~, Y~) solves the same equations, starts at (q, -u, Y, -V) at
time t0, and its forward window [0, W] is the past window [t0 - W, t0] of
the original orbit, run backwards. Gaps at matching times are equal, so the
reversed window is safe iff the past window is safe. (Named sorry
`reversed_curves_solve_the_same_equations`.)

*The quantities.* In components (`time_reversal_keeps_the_inner_scalars`,
proved for every q, u, Y, V with r, R > 0):

* s = q x u goes to -s, so |s| is kept; b = u x s - q/r is kept, because
  (-u) x (-s) = u x s; so |b| and e are kept.
* |u|^2 is kept, so eps = |u|^2/2 - 1/r and a = -1/(2 eps) are kept. The
  same for B and |V|^2. r, R and the gaps depend on positions only.
* w = Y.V/R goes to -w.

So (c) is true: reversal keeps eps, |s|, |b|, a, B, all gaps, and sends w0
to -w0. Since a is kept, the axis units of the reversed anchor are those of
the original state at t0, so the rescaled R0, c, D, gamma, lambda are the same
and only w0 flips (in axis units w~ = sqrt(a/mu) w, read in the dictionary).

## Step 4. Hypothesis (1) under reversal

**4a. (1) alone is not enough.** Take gamma = 1, c = 1/2, D = 20
(lambda = 2/8000 <= .001), R0 = 22, w0 = 1 in axis units. Then
R0 + 7 min(0, w0) - 2.04 c = 20.98 > D + 49(1+gamma)/(2 D^2) = 20.1225, so
(1) holds. The reversed (1) reads 22 - 7 - 1.02 = 13.98, which is not above
20.1225. (`hypothesis_one_alone_does_not_cover_the_reversed_side`, exact.)
So "stated with min(0, w0) so the reversed window is covered" is false as
logic. A state moving outward (w0 > 0) need not have a safe past window by
note 89's bootstrap. This is a counterexample to the implication, not an orbit
of h12: it says nothing about whether such a state arises there.

**4b. The fix.** If R0 - 7|w0| - 2.04 c > D + 49(1+gamma)/(2 D^2), then (1)
holds with min(0, w0) and with min(0, -w0)
(`hypothesis_one_with_the_size_of_w_covers_both_sides`, two cases taken by
the prover). This is what the consumers check: r2-g6a-hypothesis-check
bounds |w'| <= (3/2) V0 and checks the inequality with -(21/2) V0, which is
the -7|w'| form. r2-g6a-hit-test-contrapositive section 4 says the same of
h14 and h311 (read). So under h12's information both sides are covered, but
by the bound on |w0|, not by the min(0, w0) form.

**Route A'.** With Steps 1, 2, 3 and 4b, tau1 = 20 already works for Route A
when a95 <= 1.26 (W < 10, so 2W < 20:
`twenty_is_at_least_twice_the_window_for_a_near_one`). This needs only
4 C p^2 <= 13/200, one more smallness condition on p0. With only a95 <= 2,
Route A needs T >= 39.8.

## Step 5. Route B: forward windows suffice (hand proof)

Let W(s) = 7 a95(s)^{3/2} and g(s) = s + W(s) on [0,T]. On the safe prefix
eps(s) <= -1/2 + C p^2 < 0 (h12 (ii)), and eps is continuous (positions and
velocities are continuous, r >= 1). So a95 = -1/(2 eps) and g are
continuous. Assume T >= 19.9. Then g(0) = W(0) < 19.9 <= T
(`the_first_anchor_fits_when_t_is_at_least_19_9`, with Step 1).

**Claim.** Every t in [0,T] lies in [t0, g(t0)] for some t0 in [0,t] with
g(t0) <= T.

*Proof.* Let S = {s in [0,t] : g(s) <= T}. S contains 0, and S is closed as
the preimage of a closed set under a continuous map on a closed interval.
Let t0 = max S. If t0 = t, the window [t, g(t)] works. If t0 < t, then
g(s) > T for every s in (t0, t]. Letting s decrease to t0, continuity gives
g(t0) >= T, and g(t0) <= T since t0 is in S. So g(t0) = T >= t, and t lies in
[t0, g(t0)] = [t0, T], which is in [0,T]. QED. (Named sorry
`the_last_feasible_anchor_covers_every_time`; the scalar end is
`the_anchor_window_ends_inside_the_prefix_and_reaches_t`.)

No lower bound on W is needed and no reversal. A single anchor that serves a
point later in its window is the missing idea.

## Step 6. Route B: the floor travels along the window

Fix t and the anchor t0 of Step 5. Assume (1) at t0 (J3, from
r2-g6a-hypothesis-check, which checks it at every time of the prefix) and
the floor on [t0, g(t0)], which is inside the safe prefix.

* At the anchor: eps(t0) >= -1/2 - x with x = C p^2 (J5).
* Along the window: in the axis units of t0, rho89 = -2 eps~ and
  eps~(t) = a95(t0) eps95(t). So rho89(t) = -2 a95(t0) eps95(t), and with
  eps95(t0) = -1/(2 a95(t0)) this is **eps95(t) = eps95(t0) rho89(t)**.
  (Read from the dictionary formula eps~ = (a/mu) eps, mu = 1 in note 95
  units.)
* J4 gives 0 <= rho89(t) <= 1 + 15 lambda (rho89 >= .985 > 0).
* Then eps(t) >= -1/2 - x - 15 lambda when 0 <= x <= 1/2
  (`the_inner_energy_floor_passes_along_the_window`: eps(t0) < 0, so
  eps(t0) rho89 >= eps(t0)(1 + 15 lambda) >= (-1/2 - x)(1 + 15 lambda)).
* J6: lambda <= k p^3 with k = 1024 gamma/c1^3, so 15 lambda <= 15 k p^2 for
  p <= 1 (`a_tide_of_order_p_cubed_is_of_order_p_squared`).

So eps(t) >= -1/2 - (C + 15k) p^2 at every t in [0,T], for T >= 19.9. This
is h12 (b') with tau1 = 20, the constant h12 itself proposed.

## What this changes for the siblings (no file edited)

* r2-g6a-inner-floor-from-periapsis (current version) already goes further: its
  drift step gives (b') on a prefix of any length, so tau1 is not needed at
  all. Route B here is then a second, independent route to tau1 = 20, which
  needs the bootstrap (J4) and the continuity argument; it is not the sharpest.
  Older text that says "tau1 = 40" is superseded.
* r2-g6a-hit-test-contrapositive section 4 is right that a consumer who
  checks only min(0, w0) has only the future window. Route B uses only
  future windows, so that point no longer matters for (b').
* The previous version of this leaf said (1) was not in the repository. It
  is in note 89 section 1; that join is now read and closed.

## What is open (precise)

Nothing in the corrected statement beyond the joins above.

* The two hand proofs (Step 3 chain rule, Step 5 continuity) are written out
  here. They are named sorries only because the program has no calculus.
* Route B rests on J4, J5, J6, which are outputs of sibling leaves with
  their own joins and statuses (r2-g6a-hypothesis-check is
  proved-conditional; r2-g6a-bootstrap is proved by hand). If J5 fails,
  Route B fails with it; Route A' needs J5 only at each anchor too, so the
  two routes stand or fall together on J5.
* Prefixes shorter than 19.9 are not covered (the old O3 of the sibling,
  now with 19.9 in place of 40).

## Checks run

`uv run totum three_bodies/leaves/r2-g6a-window-geometry.totum.py`:
"not finished (20 theorems; resting 4 on sorry, 16 on assumptions)".
`--sorries` lists `reversed_curves_solve_the_same_equations` and
`the_last_feasible_anchor_covers_every_time`; the two summary theorems wait
on them. The full suite and ruff were not run, by instruction.
