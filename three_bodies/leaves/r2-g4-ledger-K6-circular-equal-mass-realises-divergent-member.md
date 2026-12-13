# r2-g4-ledger-K6: does the equal-mass circular launch realise a divergent member?

Serves `g4-ledger`, kind computation. Program:
`r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.chem.py`.

**Status: reduced, with a validated finite refutation of form (i) and a corrected form (iii).**

- Form (i) of the task (fixed sign of `d_n`, monotone `u_n`) is **false** in the family. One launch,
  validated by ball arithmetic, has `d_1 < 0 < d_2` and `d_3 < 0 < d_4`. This is a theorem about that
  launch and four trips, not about all `n`.
- Form (ii) (a decreasing run with a divergent harmonic pattern) is **not found** and the data
  point against it. The family shows bounded oscillation of `u_n`, not drift.
- The question as asked is **ill-posed** in two places (section 1). The corrected target for K2 is
  *confinement of `u_n`*, not monotonicity (section 6).
- Nothing here is a claim for all `n`. The float runs are guesses and are marked so.

## Joins by reading, and sources

| Source | Status |
| --- | --- |
| `m1o-no-summable-shortcut.md` (all, incl. section 6) | read in full. Class `A`, the dichotomy, sorry `a_real_orbit_realises_a_divergent_member`. |
| `m2-turn-margin-formula.md` sections 1 and 2 | read. Exact formula (F) and tide bound (T1) used as stated. Its two chem `sorry`s (Jacobi split, Taylor remainder) are not re-proved; I re-checked the split and (T1) at the launch state, exactly, in the program. |
| `m1o-equal-mass-octupole-vanishing.md` | read in full. Used only for the size of the tide terms (`R^-3`, `R^-5`). Not needed for any claim. |
| `m1o-equal-mass-circular-launch.md` | header and status line only. Its order count (J4) is **unaudited and not used**. This leaf takes only the launch data of that family. |
| `LEAF_B.md`, `leaves/README.md` | read (definition of `u`, `d_n`, class of the shortcut). |
| Notes 105 to 109 | not read. Statements about them come from the leaves above. |
| Outside papers | none. python-flint 0.9.0 (arb) is used as software; its soundness is trusted, not checked. |

Joins that no chemlean program checks:

1. **J-val.** The five enclosures of section 3 come from a Python ball-arithmetic program. Its source is
   stored as text at the end of the `.chem.py` (not run by chemlean; python-flint is not in that
   environment). The soundness argument is in section 3. Rerunning it takes about 6 minutes.
2. **J-eq.** The Jacobi form of the equations of motion (section 2). I checked the accelerations
   against the Cartesian equations at one state, and energy conservation in both float codes.
3. **J-def.** The definitions of the turn and of `u` are taken from `m2-turn-margin-formula`.
4. Sections 4 and 5 (float runs, mechanism) are guesses and hand arguments. They are marked.

## 1. What was asked, and what is wrong with it

The task: in the equal-mass circular-launch family decide whether `d_n` has a constant sign up to `N`
and whether `R_n` grows with `sum R_n^-3 < infinity`. Output form (i) fixed sign and monotone `u_n`, or
form (ii) a decreasing run with a divergent harmonic pattern.

Two faults.

1. **"Sum of `R_n^-3` finite" is not a property of a finite run.** Every finite sequence has a finite
   sum. Only a rate (a growth law for `R_n`) can be tested. In the family the data say `R_n` does **not**
   grow at all over the window: validated `R_0..R_4 = 9.560 +/- 1.7e-4`, and the float run of 388 trips
   has `max R - min R = 6.7e-5`. So `sum R_n^-3` grows like `n / 9.56^3`. It diverges, and the margin does
   not move. The criterion in `m1o-no-summable-shortcut` section 3 (the shortcut works iff the radii sum is
   finite) is about the *worst case of the free-sign class*. It says nothing about the actual orbit.
2. **"Circular outer launch" has no single meaning here.** I read it as: the inner pair is on an exact
   circle at launch (the family of the J4 leaf). The outer body is launched outward with an exact rational
   state. The inner pair is not circular after the first passage, so the property is not preserved by the
   trip map. Nothing in this leaf depends on J4.

Setting. Planar, `G = 1`, `m1 = m2 = m3 = 1/2` (all three equal, so the inner circular speed is rational).
`q = x2 - x1`, `Y = x3 - (m1 x1 + m2 x2)/(m1 + m2)`, `R = |Y|`. A **turn** is a time with `R' = Y.Y' = 0` and
`R'' < 0` (an apocentre of the outer body). `u = E_pair - E`, with `E_pair` the Kepler energy of the pair
and `E` the total energy, as in `LEAF_B.md`. `u_n` is its value at turn `n` (`n = 0` is the first turn
after launch). `d_n = u_n - u_{n-1}`. This is the **true** trip map, turn to turn, not the averaged map T0.

## 2. Exact facts used

Jacobi equations (`alpha = m2/MP = 1/2`, `beta = m1/MP = 1/2`, `MP = 1`, `D1 = Y + alpha q`,
`D2 = Y - beta q`, `w_x = |x|^-3`):

    q'' = -MP q w_q + m3 (D2 w_D2 - D1 w_D1)
    Y'' = -(1 + m3/MP) (m1 D1 w_D1 + m2 D2 w_D2)

Derivation: `a2 - a1` for the pair, and `a3 - (m1 a1 + m2 a2)/MP` for the third body. The pair's own
force cancels in the second. Energy is
`E = (n/2)|q'|^2 - m1 m2/|q| + (f/2)|Y'|^2 - m3 (m1/|D1| + m2/|D2|)`, `n = m1 m2/MP`, `f = m3 MP/M`.

Two exact consequences, both used by the validated program:

- `dE_pair/dt = n q'.(m3 (D2 w_D2 - D1 w_D1))`. The Kepler part cancels because `n MP = m1 m2`.
- Formula (F) of `m2-turn-margin-formula`: at a turn `u = B/R - f h^2/(2R^2) + tau`, `B = m3 MP`,
  `|tau| <= G m3 n r^2/(R - rho r)^3` (T1). So `u_n = L_n + tau_n` with `L_n` a function of the outer turn
  data `(R_n, h_n)` alone, and `|tau_n| <= T1(R_n)`. The program checks the energy split and (T1) exactly
  at the launch state.

The instance `I`: `q = (1,0)`, `q' = (0,1)`, `Y = (6,0)`, `Y' = (1/8, 17/32)`. All rational. Then
`|q'|^2 = MP/|q|` (exactly circular), `|D1| = 13/2`, `|D2| = 11/2`, and

    E = -139937/878592 = -0.159274156832750582...  (exact, negative),    u(launch) = 0.0342741568...

Outward launch (`Y.Y' = 3/4`). Outer apocentre near `R = 9.56`. That the nearest pair stays the inner pair was not checked
for `I`; the float run shows no jump of `u_n`, which is indirect evidence only.

## 3. Result V (validated): four signs

**Theorem V.** For the instance `I`, the first five turns lie in the time brackets
`[t_n, t_n + 2^-10]` below, with `Y.Y'` positive at the left end, negative at the right end and strictly
decreasing inside. The margin at turn `n` lies in the ball shown. Hence

    d_1 in [-6.03e-7, -3.97e-7]  (negative),    d_2 in [2.69e-6, 2.91e-6]  (positive),
    d_3 in [-9.11e-7, -6.90e-7]  (negative),    d_4 in [3.28e-6, 3.52e-6]  (positive).

| n | t_n | u_n (ball) | R_n (ball) | max radius of state at t_n |
| --- | --- | --- | --- | --- |
| 0 | 40.9208984375 | 0.0336884 +/- 4.1e-8 | 9.560 +/- 1.5e-4 | 2.3e-15 |
| 1 | 144.148681640625 | 0.0336879 +/- 6.3e-8 | 9.560 +/- 1.5e-4 | 1.2e-12 |
| 2 | 247.377197265625 | 0.0336907 +/- 4.5e-8 | 9.560 +/- 1.5e-4 | 2.6e-11 |
| 3 | 350.605224609375 | 0.0336899 +/- 6.6e-8 | 9.560 +/- 1.6e-4 | 2.4e-10 |
| 4 | 453.83349609375 | 0.0336933 +/- 5.4e-8 | 9.560 +/- 1.7e-4 | 1.9e-9 |

(radii as printed by arb, which rounds up; the program adds 1 percent more). The `g'` enclosure is
`-0.0450 +/- 8e-5` at every turn. The enclosure of `E - E_0` contains 0 and has radius at most `6.1e-10`
at the last turn, which is a check on the whole run, not a proof step.

**How it is validated (hand argument, J-val).** The state is eight reals. For each step of length at most
`1/16`:

1. Taylor coefficients of the flow to order 18 are computed by Picard iteration on power series, in
   ball arithmetic at 192 bits. Derivatives with respect to the eight initial values come from forward
   mode (dual series).
2. An a priori box `B` for `x([0,h])` is found by the condition `P([0,h]) + [0,h]^19 x_19(B) subset B`,
   with `x_19(B)` the 19th coefficient computed from the box `B`. This is the standard Taylor enclosure
   test. The remainder of the flow is `h^19 x_19(B)`. The same holds for the flow Jacobian, with an
   enclosure `W` of the variational flow found by the same kind of test.
3. The set is carried as a centre plus a parallelepiped, `x = c + A r`, by the mean value form
   `x(h; x0) in x(h; c) + J (x0 - c)`, with `J` an enclosure of the flow Jacobian on the hull. `A` is
   re-orthogonalised by QR each step (Lohner). Pivoting by column norm was tried first and made the
   boxes grow like `e^(0.9 t)`. It was removed. Without pivoting the radius grows polynomially.
4. At each turn, `g = Y.Y'` and `g'` are enclosed. The bracket test is: `g(t_n) > 0`, `g(t_n + 2^-10) < 0`,
   and `g' < 0` on the flow box between. So exactly one apocentre is inside. `u` is enclosed at the left
   end plus `[0,2^-10]` times an enclosure of `dE_pair/dt` on the box. This avoids the wide box that the
   rotating phases give.

I trust the arb library and my own implementation of the steps above. A mistake in step 2 or 3 would make
the balls too small. Two checks bear on that: the energy drift ball contains 0 at every turn, and the
float run (guess) agrees with all five ball centres to the printed digits.

## 4. Float evidence (guess, not proof)

All numbers in this section are floats from `scipy` DOP853, `rtol 1e-13`, energy drift below `3e-12`.

- **Instance `I`, 388 turns** (t up to 40000). `u_n` stays in `[0.0336806, 0.0339037]`, a window of
  `2.2e-4`. `sum |d_n| = 1.1e-3`. The largest partial sum of `d_n` is `2.2e-4`. 282 of 386 consecutive
  pairs of `d` change sign. `R_n` varies by `6.7e-5`. The spectrum of `u_n` has a fast part at about `pi`
  rad per trip (amplitude `1.8e-6`, which is why the validated `d_n` alternate) and a slow beat of
  amplitude about `1e-4` at about 0.03 rad per trip.
- **Instance `(1/8, 8/15)`, 76 turns.** `sum |d_n| = 9.9e-3`, net change `4.9e-6`, largest partial
  sum `1.3e-4`. Cancellation ratio about 2000.
- **Scan, 24 launches** (`S0` in 6, 7; radial speed 0.05, 0.125, 0.2; tangential 0.45 to 0.56; to
  t = 6000; all had no close approach below 2). In every case `u_n` stays in a window of `5e-6` to
  `9e-4`, and the net change is no larger than the window. The longest run of one sign of `d_n` was
  **16** turns (launch `(0.125, 0.45, 7)`), then 14, 10, 9, 8. These runs are slow beats. The
  partial sums stay inside the window.
- A Cartesian screen with `m1 = m2 = 1` and `m3` in 1/2, 1, 2 showed the same picture. One launch
  (`m = 1/2`, apocentre 12, pericentre 6, start radius 8) had six equal-sign `d_n` in a row with
  `|d_n|` *growing* from `4.5e-6` to `1.0e-5`, then turning. That is a half period of a beat.

Reading the numbers against (T1): in the three launches I compared by hand (not all 24), the oscillation half-width of `u_n` is
below `T1(R)` (for instance `R = 9.48`: `T1 = 1.7e-4`, half-width `1.2e-4`). The tide is the whole
effect, as formula (F) says.

## 5. Why the signs are not fixed (hand, plus two exact lemmas)

**Mechanism (heuristic, not proved).** At a turn `u_n = L_n + tau_n`, `|tau_n| <= T1(R_n)` of order
`R^-3`. The tide `tau_n` is a quadrupole term with the phase `cos 2(phi_n - theta_n)`, where `phi_n` is
the inner phase and `theta_n` the outer direction at turn `n`. The inner phase advances by `omega T_n`
per trip, with `T_n` about 103 here and `omega = 1`. A shift of `omega T` by `delta` moves that phase by
`2 delta`, and that part of `d_n` is `tau_{n+1} - tau_n`, of size `T1` and free in sign. This is the
`R^-3` size that the shortcut class `A` reads as "drift". It is not a drift. The partial sums of this part
telescope.

**Lemma O (exact, with the program's finite check).** Let `u_n = L_n + tau_n` with `|tau_n| <= W`. Then for
every `N`, `sum_{n<N} d_n = L_N - L_0 + tau_N - tau_0` and so differs from `L_N - L_0` by at most `2W`.
The program checks the identity on 39 random exact cases. The identity is one line (telescoping).
So the **tide part never accumulates**, whatever its sign. This lemma does not say that `L_n` stays
bounded. It moves the question onto the outer turn data.

**Lemma C (exact).** In the class `A` of `m1o-no-summable-shortcut`, take `R_n = R` constant and
`d_n = (-1)^n C R^-3`. Then `|d_n| = C R^-3` (the bounds hold with equality), `sum R_n^-3 = infinity`, and
the partial sums of `d_n` stay in `{0, -C R^-3}`, so `u_n` is bounded. So the divergence of `sum R^-3`
is not enough for a divergent margin, even inside `A`. The program checks 2000 steps in exact arithmetic.
The family behaves like this member, with one change: the sign pattern is a quasi-periodic beat, not
a strict alternation.

**Lemma M (monotone implies summable radii; hand, finite exact check).** Suppose `d_n <= 0` for all
`n < N` and `|d_n| >= c R_n^-3`. Then `sum_{n<N} R_n^-3 <= (u_0 - u_N)/c <= u_0/c`. This is a telescoping
sum. So a fixed-sign run *with the floor* has summable radii, with the bound `u_0/c`, and a divergent
harmonic run (`|d_n| = C R_n^-3`, `sum R^-3 = infinity`) cannot last: with constant `R` it exits after
`N > u_0 R^3/C` steps, and the margin is then negative. The program checks the closure `R = 1/u`,
`d_n = -c u_n^3`, for which `sum u_n^3 = (u_0 - u_N)/c` exactly (6 steps; the exact numbers grow
as `3^n` digits), and the exit count for a constant-radius run.

What this says about the two forms:

- **Form (i) cannot be the structure of this family**, by Theorem V: the signs alternate.
- **Form (ii)**: a decreasing run of `N` trips with `|d_n| >= c R^-3` costs `N c R^-3 <= u_0` of the margin.
  With `u_0 = 0.034`, `R = 9.56`, `c` equal to the observed `|d|` scale `1e-6`: up to `3e4` trips before the
  margin is gone. No such run is seen. The longest equal-sign run is 16, with `|d_n|` rising and falling
  through zero, so no floor `c R^-3` holds along it. This is the shape of a beat, not of a harmonic
  drift.

## 6. Verdict and the corrected statement

The task asks for form (i) or (ii). Neither is the outcome. What the evidence supports:

> **Corrected K6.** In the equal-mass circular-launch family, `d_n` has no fixed sign (validated at
> `N = 4` on `I`). The margin `u_n` is, on every run seen, a bounded quasi-periodic sequence about a
> slowly moving mean, with `|u_n - u_0| <= 1e-3` while the radii `R_n` are constant to `1e-4`. `sum |d_n|`
> diverges and `sum d_n` does not.

Consequences for the ledger.

1. **K2 (sign coupling, monotone trip map) should be dropped as a target** for this family. The
   monotone structure is false, with one validated launch as the witness. The structure to look for is a
   **bound on `sup_n |u_n - u_0|`**, i.e. confinement of `(R_n, h_n)`. Lemma O says the tide part is
   free. So K2 must control the mean part only.
2. **The free-sign class `A` is too large** for M1 in this family in the other direction too: its
   worst member (`d_n = -C R^-3`) needs `|d_n|` at the full bound `T1`, with the sign fixed. The data
   have `|d_n|` at about `1e-2` of `T1`, and signs that cancel.
3. **For H and T3.** There is no divergent-harmonic *realisation* here to rule out or to exploit. What
   is open is whether the slow mean `L_n` drifts. In `I` the float mean rises by about `2e-4` over 80 trips
   and then falls back in the 388-trip run. That is a beat, so the float window is too short
   to tell a drift from a long period. The window of validated trips (4) is far too short.
4. **The shortcut dichotomy is not a statement about this family.** It is a statement about worst cases of
   `A`. Do not read "`sum R_n^-3 = infinity`" here as danger.

## 7. What is not shown

- Any claim for all `n`, or for all launches of the family. One launch and four trips are validated.
  `the_sign_pattern_holds_for_every_launch_of_the_family_and_every_n` is a named `sorry`.
- `the_ball_arithmetic_run_is_sound` is a named `sorry` (J-val).
- **The open core:** `the_outer_turn_data_stay_in_a_compact_set_for_all_trips`. It asks that
  `sup_n |u_n - u_0| < infinity` on this family. The numbers suggest it. No argument is given. The natural
  routes are the ones named in `m1o-no-summable-shortcut` section 5 (invariant circle or Lyapunov function
  of the trip map). Averaging theory says the secular part conserves the inner energy at every power of
  `1/R`. Whether that survives to all trips (non-secular terms, resonance of `2 omega T` with `2 pi`) is
  not argued here.
- The averaged map T0 was not used. Everything is the true flow. Whether T0 (with its error classes)
  reproduces the oscillation `tau_n` was not tested.
- Other masses. Only `m1 = m2 = m3 = 1/2` is validated. The float screens used other masses and agree in
  kind.
- `R_n` growth. I found no growth. A growth law for `R_n` cannot be given from a flat sequence.

## 8. Rerun

The `.chem.py` file holds `VALIDATED_INTEGRATOR_SOURCE` and `DRIVER_SOURCE` as text. Save them as
`val_clean.py` and `drive_clean.py` and run `python3 drive_clean.py 17 32 1 8
40.921480,144.149396,247.377761,350.605909,453.834052` with python-flint 0.9.0. The five turn times are
float values from DOP853, used only to place the brackets. The run prints the five balls and the four
signs, and takes about 6 minutes.

`uv run chemlean three_bodies/leaves/r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.chem.py`
checks 13 theorems. Three rest on `sorry` (listed by `--sorries`): the ball run, the all-`n` claim, and the
confinement. The README row for this leaf is **reduced**.
