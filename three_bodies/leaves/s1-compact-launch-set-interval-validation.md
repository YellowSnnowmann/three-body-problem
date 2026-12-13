# S1 middle region: no interval integration is needed

Serves node S1 of `LEAF_B.md`, kind computation.

**Status: proved-conditional, for a corrected statement.** The statement as given is
ill-posed (part 1, as a first attempt found). Its purpose was to cover the region
`S1 <= R <= S*` by a finite cell list. This note shows that the region needs **no**
computation. A launch at any section `S >= S1` whose inner spin clears an explicit
margin keeps every gap above `d` for its **whole** excursion. That covers any apogee,
any time spent beyond `S`, and the final leg with no return. The margin falls like
`S^(-3/2)`. The proof uses only the bounds of `fact_what_is_left`. It does not use
note 87, the threshold `10^12`, or Taylor models. What is left is one named sorry,
the **grazing band** of launches that fail the test (part 5).

## 0. Joins by reading, and sources

Sources:

- `three_bodies/fact_what_is_left.chem.py`: **read**: the docstrings and statements of
  `a_distance_has_a_top_speed`, `the_nearest_pair_is_at_most_this_far`, section 2
  (`the_pull_of_the_pair...` through `the_energy_of_a_far_body_settles`) and
  `the_spin_of_the_far_body_is_bounded`. The vector calculus in its docstrings is its
  own hand join. I take it as stated.
- `LEAF_B.md`: **read in full**.
- `leaves/s1-spin-and-energy-drift-whole-excursion.md`: **read in full**. Its Lemma I
  makes the same move (time enters only through `dt/R^2 = dw/Lambda`). It does so in
  note 87's units and window, `S >= 10^12`. This note redoes the move from `S1` on, for
  all masses, with the constants of `fact_what_is_left`, and adds no averaging.
- `leaves/s1-tidal-force-and-potential-bounds-general.md`: **read**, the statement only.
  Its `C1 = 2 m3/(1-theta)^3` agrees with J2 below. Nothing here rests on its proof.
- The previous version of this file: **read**. Part 1 keeps its findings (a) to (e).
- `notes/87-b-grazing.md`: **not read by me**. It is quoted through the drift leaf for
  one remark in part 5 (a hit can follow a grazing launch). Nothing rests on it.
- `the_end_state.chem.py`, `what_could_be_kept_map.py`, `notes/89`: **not read**.
  Nothing rests on them. No paper was used.

Hand joins (no program checks them). The `.chem.py` lists the same ones.

- **J1** Vector calculus for the inner pair. With `q = x2 - x1`, `u = q'`, `r = |q|`,
  `kappa = G(m1+m2)`: `q'' = -kappa q/r^3 + T`. So the spin `s = q x u` has
  `s' = q x T`, and the energy `eps = |u|^2/2 - kappa/r` has `eps' = u . T`.
  Also `|s| <= r |u|`, and `|u|^2 = 2 eps + 2 kappa/r`.
- **J2** The tidal bound. `T = G m3 [F(Y - l2 q) - F(Y + l1 q)]` with `F(z) = z/|z|^3`.
  By the mean value theorem along the segment, and `|DF(z)| = 2/|z|^3`:
  `|T| <= 2 G m3 r / z^3`, where `z` is the least distance from body 3 to that segment.
- **J3** A vector that moves at rate at most `b(t)` moves in all at most `int b dt`.
  The `lasts` theorems are about the scalar `int b dt`.
- **J4** The pair stays nearest, and the first failure argument (part 3).
- **J5** The unknowns of one theorem stand for the same quantity in the next one.
- **J6** The facts of `fact_what_is_left`, as stated there, with gaps `>= d` so far:
  `-3K/(2R^2) <= R'' <= -K/(2R^2)` for `R >= S1`; the nearest gap is at most `rho0`;
  `|v_i| + |v_j| <= vm`, so `|u| <= vm`. Note: `a_distance_has_a_top_speed` states only
  `|r_ij'| <= vm`. The bound on `|v_i| + |v_j|` is the middle line of its proof
  (`(|v_i|+|v_j|)^2 <= 2|v_i|^2 + 2|v_j|^2 <= vm^2`, in the centre-of-mass frame; `u` is
  frame-free). I re-read that line here; it is not the theorem's stated conclusion.

Program: `s1-compact-launch-set-interval-validation.chem.py`.
`uv run chemlean` says: not finished, 9 assertions, 15 theorems, 14 resting on
assumptions (their `given` and `throughout`), 1 on sorry. `--sorries` lists one:
`grazing_launch_band_outside_the_spin_margin`. No float run was made. The printed
numbers of the example are exact fractions or chemlean roots with error bounds.

## 1. The statement as given

The first attempt found five faults. I agree with all five and keep them.

- (a) No compact launch set: `S1 |E| >= 16 G(m1 m2 + m1 m3 + m2 m3)`, so `S1` is not
  bounded as `E -> 0-`.
- (b) Note 87's `S >= 10^12` is in units of the inner axis, not metres.
- (c) Stepping across `[S1, S*]` takes of order `10^17` inner turns near `S*`. This is
  an estimate, not proved.
- (d) The hand-off to note 87 has a hole near the apex and outside its element window.
- (e) Interval arithmetic needs a strict margin, and `LEAF_B.md` names none.

**What was missing.** Every one of these faults comes from the plan to integrate the
middle region. That plan is not needed. The tidal drift over a whole excursion is
bounded by `int dt/R^3`. That integral is bounded for every excursion beyond `S` by
`4 v*/(K S)`, with `v*^2 = 3K/S`. It holds from `S1` on, with no condition on the
apogee. So the drift is small in one step. No integration is needed, no `S*`, and no
hand-off.

## 2. Corrected statement (S1-margin)

Fix the exact masses, `G`, `d`. Label the near pair `(1,2)` and the far body `3`. Put

- `M = m1 + m2`, `kappa = G M`, `K = G(m1 + m2 + m3)`, `Sigma = G(m1 m2 + m1 m3 + m2 m3)`;
- `rho0 = Sigma/|E|`, `rho = 2 rho0`, `Tbar = Sigma/d`, `vm^2 = 4 Tbar (1/m1 + 1/m2)`;
- `jm^2`, `C = 6 K rho + jm^2` and `S1 = max(8 rho, 2C/K)`, all as in `fact_what_is_left`;
- `Y`, `R = |Y|`: body 3 from the centre of mass of the pair; `s = q x u`, `eps` as in J1.

For a section `S >= S1` put

    v* = sqrt(3K/S),
    Delta_s   = 12 G m3 rho^2 v* / (K S),
    Delta_eps = 12 G m3 rho vm v* / (K S),
    eps_bar   = eps0 + Delta_eps,
    g(x)      = 2 kappa x + 2 eps_bar x^2.

**Launch test.** A state is *admitted at `S`* if all of these hold:

1. `E < 0`, every gap is `>= d`, `r12 <= 2 rho0`, `R = S >= S1` and `R' >= 0`;
2. `eps_bar < 0` and `2 |eps_bar| d <= kappa`;
3. `|s0| > Delta_s` and `(|s0| - Delta_s)^2 > g(d)`.

**Theorem.** Let a state be admitted at `S`. Follow it until `R` first returns to `S`,
or for ever if it does not. Then at every such time:

- `r12 > d`. In fact `|s(t)|^2 >= (|s0| - Delta_s)^2 > g(d)`, and this gives a margin;
- `r13, r23 >= 15 rho0 > d`;
- the pair `(1,2)` stays the nearest pair.

No integration is used. For an exact launch the test is a finite check with rational
numbers and two square roots, which chemlean settles with error bounds.

**Size of the margin.** `Delta_s^2 S^3 K = 432 (G m3)^2 rho^4`, checked. So the margin
falls like `S^(-3/2)`. `Delta_eps` falls the same way.

**What the test loses.** For a Kepler pair, `g(d) = kappa d (2 - d/a)` with
`eps = -kappa/(2a)`. Then `|s|^2 > g(d)` with `d <= a` says exactly that the
pericentre is beyond `d`. So the test is sharp up to the two drifts.

## 3. Proof

Every gap is `>= d` at `t = 0`. Let `t_f` be the supremum of times `t` such that every
gap is `>= d` on `[0, t]` and the excursion is still on. Work on `[0, t_f]`. Every gap
is `>= d` there, by continuity. So J6 holds on it.

**Step 1. The pair stays nearest (J4).** While `R >= 8 rho = 16 rho0` and `r12 <= 2 rho0`,
we have `r13, r23 >= R - r12 >= 14 rho0 > rho0`. The nearest gap is at most `rho0`
(J6). So it is `r12`, and then `r12 <= rho0 < 2 rho0`. So the set of times with
`r12 <= 2 rho0` is closed, and also open in `[0, t_f]`. It holds `0`, so it is all of
`[0, t_f]`. Thus `r12 <= rho0 <= rho` throughout. Theorem
`the_other_two_gaps_are_far_above_d` checks this arithmetic. It also checks
`r13 >= 15 rho0 > d`, using `d <= r12(0) <= rho0`.

**Step 2. The radial speeds.** `R >= S >= S1` on the excursion, so J6 gives the bounds
on `R''`. Put `Phi = R'^2/2 - 3K/(2R)`.

- Going out (`R' >= 0`), `Phi' = R'(R'' + 3K/(2R^2)) >= 0`, so `Phi` never falls. At a
  turn this gives `v0^2 <= 3K/S`. With no turn by time `t` it gives
  `v0^2 - R'(t)^2 <= 3K/S`. Theorem `going_out_the_speed_squared_falls_at_most...`.
- Coming in (`R' <= 0`), `Phi` never rises. It starts at the turn at `-3K/(2 Rmax) <= 0`.
  So `R'^2 <= 3K/R <= 3K/S`. Theorem `coming_in_the_speed_squared_grows_at_most...`.

Let `W(t) = R'(0) - R'(t) >= 0`. With a turn, `W <= v0 + |R'(t)| <= 2 v*`. With no turn,
`W^2 <= (v0 - R')(v0 + R') <= v*^2`, so `W <= v*` for **every** launch speed. Both are
checked (`the_drop_of_R_prime_is_at_most_...`). Before the turn `W <= v0 <= v*`.

**Step 3. The integrals.** `v0 - R' - (K/2) int dt/R^2` never falls, as its rate is
`-R'' - K/(2R^2) >= 0`. So `int dt/R^2 <= 2W/K <= 4 v*/K`. While `R >= S`,
`int dt/R^3 <= (1/S) int dt/R^2`. Hence

    int_0^t dt/R^3 <= 4 v* / (K S)        for every t of the excursion.

Theorems `R_prime_plus_half_K...`, `int_dt_over_R_cubed_is_at_most...`,
`int_dt_over_R_cubed_over_a_whole_excursion`. Neither the apogee nor the time spent
appears. This is the missing idea.

**Step 4. The tidal pull.** `R >= 8 rho` and `r12 <= rho`. So every point of the segment
from body 1 to body 2 is within `r12` of the centre of mass, and
`z >= R - r12 >= 7R/8` (checked). With J2,
`|T| <= 2 (8/7)^3 G m3 r/R^3 <= 3 G m3 r/R^3`, and `2 (8/7)^3 = 1024/343 <= 3` is checked.

**Step 5. The drifts.** By J1 and J3, `|s'| <= r |T| <= 3 G m3 rho^2/R^3`. Also
`|eps'| <= |u| |T| <= 3 G m3 rho vm/R^3`, as `|u| <= vm` (J6). So
`|s(t) - s0| <= 3 G m3 rho^2 int dt/R^3 <= Delta_s` and
`|eps(t) - eps0| <= Delta_eps`. These are checked as `lasts` theorems on the scalars,
and then `the_drifts_over_a_whole_excursion`.

**Step 6. The gap.** `|s(t)| >= |s0| - Delta_s > 0`, so `|s(t)|^2 >= (|s0| - Delta_s)^2 > g(d)`.
By J1, `|s|^2 <= r^2 |u|^2 = 2 eps r^2 + 2 kappa r <= g(r)`, as `eps(t) <= eps_bar`.
Now `g` rises on `[0, kappa/(2|eps_bar|)]`, and `d` lies in it by test 2. If `r <= d`
then `g(r) <= g(d) < |s|^2`, which is false. So `r12 > d`. Theorem
`a_pair_with_this_spin_and_energy_is_more_than_d_apart` checks this, with cases on
`r <= d`.

**Step 7. Closing.** On `[0, t_f]` every gap is strictly above `d` (Steps 1 and 6).
If the excursion were still on after `t_f`, continuity would keep every gap `>= d` a
little longer. That contradicts the choice of `t_f`. So `t_f` is the end of the
excursion, or infinity. QED.

## 4. An exact example

`m1 = m2 = m3 = 1`, `G = 1`, `d = 1/10`. The pair has `q = (1,0)` and `u = (0, 7/5)`, with
its centre at rest at the origin. Body 3 is at `Y = (13000, 0)` with `Y' = (1/100, 0)`.
The bodies are collinear, so `r13 = 13000.5` and `r23 = 12999.5` are rational, and so
are `E`, `rho0`, `S1` and `vm^2`.

The program checks with exact numbers: `E < 0`; `r12 = 1 <= 2 rho0`; `S1 = 12593.5... <= 13000`;
`R' = 1/100 >= 0`; and tests 2 and 3. It uses chemlean's `sqrt` with error bounds for
`v*` and `vm`. Each comparison settles, or it would be an error. It prints
`Delta_s = 0.00112...` and `Delta_eps = 0.00147...`. The spin margin is
`(|s0| - Delta_s)^2 - g(d) = 1.577...`. So the example is admitted, and its whole
excursion is certified, whatever its apogee.

The example shows the test is not empty. It is not a statement about the inputs of
`general_theorem.chem.py`.

## 5. What remains

**S1-graze (the one sorry).** A launch that fails test 2 or 3 is not certified. Its
pericentre is within about `Delta_s/sqrt(kappa d)` of `d`, or its pair is close to
unbound. For such a launch the claim "every gap stays `>= d`" can be false. The drift
leaf, quoting note 87, says the averaged spin change can have either sign and a hit can
follow. I did not check that myself, so nothing rests on it. This is why the band is a
sorry and not a case to drop: `grazing_launch_band_outside_the_spin_margin`. Two ways
out:

1. Node M supplies a common margin at launches: `|s0|^2 - g0(d) >= m > 0` and
   `eps0 <= -e < 0`, with `g0(x) = 2 kappa x + 2 eps0 x^2`. Then choose `S >= S1` so large
   that `Delta_s` and `Delta_eps` fall below those margins, which is possible as both
   fall like `S^(-3/2)`. A larger `S` makes the compact region of S2 larger, and that is
   S2's cost, not S1's. One care point: `rho`, `vm` and `jm` do not depend on `S`, but
   the launch state at `S` does. So the margin must be stated at the section actually
   used. This is a precise smaller statement for M.
2. Or the band is decided another way, for example by a hit certificate, or by note 87's
   averaged sign when `S` is in its window.

**What this removes from the old reduction.** The sub-statements S1-flow, S\*-lower and
S1-slab of the first attempt are not needed for admitted launches. The cover of a
middle region by cells is not needed at all. S1-pair is settled by Step 1, from `S1` on,
with no need for `20 rho0`. S1-box becomes test 1 to 3, which is an exact check on one
state, not a cover of a compact set. The floors `E <= -eps` and `|L| <= Lmax` are no
longer needed. Each launch has its own `S1(E, L)`, and the test uses it.

**Not claimed.**

- Nothing about the re-entry state beyond the bounds above. S2 starts there.
- The constants are not optimal. `3 G m3` could be `2 (16/15)^3 G m3`, using
  `r12 <= rho0`. The factor `2` in `W <= 2 v*` is lost only with a turn.
- `vm` is crude: it is built from `Tbar = Sigma/d`. It enters only `Delta_eps`, which
  is multiplied by `int dt/R^3`.

## 6. Verdict

The statement as given is ill-posed (part 1). In corrected form, S1-margin is proved,
on the hand joins J1 to J6, for every admitted launch. That covers any apogee and the
final leg. It needs no cell list and no interval flow. The program checks every scalar
step and the exact example. One named sorry is left. It is the grazing band, which
the corrected statement leaves out explicitly, and which goes to node M as a margin
requirement.
