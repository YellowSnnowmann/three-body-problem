# r2-g4-ledger-K6: does the equal-mass circular launch realise a divergent member?

Serves `g4-ledger`, kind computation. Program:
`r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.chem.py`.

**Status: proved-conditional, after a correction.** The leaf as posed asks for form (i) or form (ii).
Neither is the answer, and the question rests on a decoupling that the true orbit does not have.

- **The missing idea: the margin and the turn radius are tied.** At every apocentre turn of the outer body
  with `R >= 8 r`, for any masses, `0.484 B/R < u <= 1.006 B/R` (Theorem S, section 2). So `u > 0` at every
  such turn.
- **No real orbit realises a divergent member** (as far apocentres of one kept pair, with `R_n >= 8 r_n`; that this holds for every
  trip of an orbit with `R_n -> infinity` is a sketch, section 9) of the class `A` of `m1o-no-summable-shortcut`. The named
  gap `a_real_orbit_realises_a_divergent_member` is false in its divergent form. A member with `u_n <= 0` at
  some trip is never a sequence of far apocentres (Theorem N, section 3). This covers the members of that
  leaf's sections 2 and 4.
- **A common margin is equivalent to a bound on the turn radii** (Corollary E). So the sign of `d_n` and
  the sum of `R_n^-3` decide nothing. In the coupled class a margin is lost only by `R_n -> infinity`.
  That is node O (or a last outward leg, node R). It is not a sign pattern of `d_n`.
- **Form (i) is false in the family.** The validated signs from the earlier attempt stand: one launch has
  `d_1 < 0 < d_2`, `d_3 < 0 < d_4` (section 5). It is a theorem about one launch and four trips.
- **Conditions.** Theorem S rests on three textbook steps held as named `sorry`s: the Jacobi split and
  the tide bound T1 (both `sorry`s in `m2-turn-margin-formula` too), and a bound on the third derivative
  of `1/|x|`. Hand proofs are in section 2. The validated part rests on J-val.
- **Open core (moved to nodes R and O):** for a launch of the family, `sup_n R_n < infinity`. Theorem S
  makes it equivalent to the margin. Nothing here proves it.

## Joins by reading, and sources

| Source | Status |
| --- | --- |
| `m1o-no-summable-shortcut.md` (all) | read in full. Class `A` (section 1 requires `R_n -> infinity`), the members of sections 2 and 4, the gap of section 6. |
| `m2-turn-margin-formula.md` sections 1 to 5 | read. Formula (F) and bound (T1) are used as stated. Its two `sorry`s are not re-proved; they are named again here. |
| `m1o-equal-mass-octupole-vanishing.md` | read in an earlier attempt. Not used by any claim. |
| `m1o-equal-mass-circular-launch.md` | header, status line and joins list only. J4 is unaudited and **not used**. Only the launch data of that family are taken. |
| `LEAF_B.md`, `leaves/README.md` | read (u, turns, nodes M, R, O; the margin-diameter remark). |
| Notes 105 to 109 | not read. Claims about them come from the shortcut leaf. |
| Arnold diffusion; KAM for the planar three-body problem (Arnold 1963, Jefferys and Moser 1966, Fejoz 2002); oscillatory motions (Sitnikov 1960, Alekseev, Guardia, Martin, Paradela and Seara 2022) | **quoted, not read.** Only in section 8 as orientation. Nothing rests on them. |
| Legendre generating function, `|P_k| <= 1` on `[-1, 1]`; norm of a symmetric multilinear form equals its sup on the diagonal (Banach 1938) | textbook, recalled, not read. Held as the `sorry` `tide_acceleration_bound`. |
| python-flint 0.9.0 (arb) | used as software. Its soundness is trusted, not checked (J-val). |

Joins that no chemlean program checks:

1. **J-val.** The ball enclosures of section 5 come from a Python ball-arithmetic program, stored as text in
   the `.chem.py`. chemlean does not run it. The method is in section 5.
2. **J-eq.** The Jacobi form of the equations of motion (section 4).
3. **J-def.** The margin `u` and the turn come from `LEAF_B.md` and `m2-turn-margin-formula`. A turn
   here is an **apocentre**: `R' = 0` and `R'' <= 0`.
4. **J-turn.** At `R' = 0`, `R R'' = |Y'|^2 + Y.Y''`. Differentiate `R^2 = Y.Y` twice. One line, by hand.
5. **J-T.** Theorem N joins two checked facts (a member reaches `u <= 0`; every far apocentre has
   `u > 0`) by a one-line contradiction. Corollary E joins the two sides of the sandwich the same way.
6. Sections 6 and 7 (float runs, mechanism) are guesses and hand arguments. They are marked.

## 1. What was asked, and what is wrong with it

The task: in the equal-mass circular-launch family, decide whether `d_n = u_n - u_{n-1}` has a constant sign
up to `N`, and whether `R_n` grows with `sum R_n^-3 < infinity`. Output form (i) (fixed sign, monotone `u_n`)
or form (ii) (a decreasing run with a divergent harmonic pattern, realising the shortcut's gap).

Four faults.

1. **The class `A` treats `u_n` and `R_n` as independent.** The shortcut leaf says so: "how `u_n` is
   defined from the orbit is not used. This is the main join." But by formula (F), `u_n` at a turn is
   `B/R_n` up to the motion term and the tide. With the apocentre condition the motion term is at most
   half of `B/R_n` (section 2). So `u_n` and `R_n` fix each other up to a factor of about 2. The divergent
   members of `A` break this tie. The question "does a real orbit realise one" has a structural answer:
   no. A family computation is not needed.
2. **"Sum `R_n^-3` finite" is not a property of a finite run.** Every finite sum is finite. And in the
   coupled class it does not decide the margin anyway (section 3).
3. **The earlier attempt's Lemma C was outside `A`.** It took `R_n = R` constant. Class `A` requires
   `R_n -> infinity`. It is kept below only as a statement about a constant-radius toy, and nothing uses it.
   By Theorem S, `R_n -> infinity` along a subsequence already forces `u_n -> 0` along it, on every orbit.
   So class `A`'s own premise (unbounded returns) is the loss of the margin, whatever the signs.
4. **"Circular outer launch" has no single meaning here.** As in the earlier attempt, it is read as: the
   inner pair is on an exact circle at launch (the family of the J4 leaf). The trip map does not keep it so.

## 2. Theorem S: the turn sandwich (any masses)

Notation of `m2-turn-margin-formula`: `M_p = m1 + m2`, `M = M_p + m3`, `n = m1 m2/M_p`, `f = m3 M_p/M`,
`alpha = m2/M_p`, `beta = m1/M_p`, `rho = max(alpha, beta)`, `B = G m3 M_p`, `q`, `r = |q|`, `Y`, `R = |Y|`,
`h = |Y x Y'|`, `w = B/R`, `x = r/R`. The pair is fixed, the far body is body 3.

> **Theorem S.** At a turn with `R' = 0` and `R >= 8 r`:
>
>     u <= (345/343) B/R.
>
> If also `R'' <= 0` (an apocentre):
>
>     u >= (2325/4802) B/R > 0.484 B/R.
>
> No hypothesis on `h` is needed.

`m2-turn-margin-formula` has `0.74 w <= u` under the extra quoted hypothesis `R >= 2 h^2/(G M)` (its join
3). Theorem S replaces that hypothesis by the apocentre condition and pays with the constant (0.484 for
0.74). The apocentre condition is part of the definition of a turn here (J-def).

**Proof.** Five steps. The program checks steps (c) to (e) for every case, from the stated inputs.

(a) *Formula (F)* (m2, section 1, `sorry` there): `u = w - f h^2/(2R^2) + tau`. *Bound (T1)* (m2,
section 2, `sorry` there): `|tau| <= T1 = G m3 n r^2/(R - rho r)^3 = w alpha beta x^2/(1 - rho x)^3`.

(b) *The tide on the outer acceleration.* The equations of motion give (section 4)

    Y'' = -G M (beta F(Y + alpha q) + alpha F(Y - beta q)),    F(z) = z/|z|^3.

Write `Y'' = -G M F(Y) + a_tide`. Taylor at `Y` in the direction `q`. The first-order terms are
`DF(Y) q (beta alpha - alpha beta) = 0`. The integral remainder at `t` is
`int_0^t (t - s) D^2F(Y + s q)[q, q] ds`, and its size is at most `(t^2/2) r^2 sup ||D^2 F||` on the
segment. Now `F = -grad(1/|z|)`, so `D^2 F = -D^3(1/|z|)`. The Legendre series
`1/|z + s v| = sum_k (-s)^k P_k(cos theta)/|z|^(k+1)` (unit `v`) gives a third directional derivative
`|d^3/ds^3 (1/|z + s v|)| <= 3! / |z|^4`, since `|P_3| <= 1`. The norm of a symmetric trilinear form on a
Euclidean space is its sup on the diagonal (Banach). So `||D^2 F(z)|| <= 6/|z|^4`. On the segment
`|z| >= R - |t| r >= R - rho r` (needs `rho r < R`). Hence

    |a_tide| <= G M (beta 3 alpha^2 + alpha 3 beta^2) r^2/(R - rho r)^4 = 3 G M alpha beta r^2/(R - rho r)^4.

This is the `sorry` `tide_acceleration_bound`. It is the same kind of step as (T1), one order higher.

(c) *The apocentre condition* (J-turn). At `R' = 0`, `|Y'| = h/R` and
`R R'' = h^2/R^2 - G M/R + Y.a_tide`. With `R'' <= 0` and `|Y.a_tide| <= R |a_tide|`:
`h^2/R^2 <= G M/R + R |a_tide|`. Multiply by `f/2` and use `f G M = B`:

    f h^2/(2 R^2) <= w/2 + P,    P = f R |a_tide|/2 <= (3/2) w alpha beta x^2/(1 - rho x)^4.

Chem: `at_an_apocentre_the_outer_motion_is_at_most_half_the_kepler_term_plus_the_push`.

(d) *Constants.* `x <= 1/8` and `rho <= 1` give `1 - rho x >= 7/8`. With `alpha beta <= 1/4`:
`T1 <= (1/4)(1/64)(512/343) w = 2w/343` and `P <= (3/2)(1/4)(1/64)(4096/2401) w = 24w/2401`.
Chem: `far_means_one_minus_rho_x_at_least_seven_eighths`, `far_tide_is_at_most_2_over_343_of_w`,
`far_push_is_at_most_24_over_2401_of_w`.

(e) *Sum.* Lower: `u >= w - (w/2 + 24w/2401) - 2w/343 = (2325/4802) w`. Upper: the motion term is
`>= 0`, so `u <= w + 2w/343 = (345/343) w`. Chem: the two `..._margin_is_at_least/most_...` theorems and
`the_sandwich_constants_are_what_the_md_says`. []

The upper side holds at every turn. The lower side needs `R'' <= 0`. At a pericentre turn far out (the
outer body comes in and turns back out) `u` can be negative. That is a hyperbolic flyby, an escape. It is
not a return.

## 3. Consequences for the shortcut class `A`

Fix the pair. Let `(u_n, R_n)` be the values at the successive apocentre turns with `R_n >= 8 r_n`. Call this a
**true far sequence**.

**Theorem N (no divergent member is realised).** No true far sequence has `u_n <= 0` at any `n`. So no
member of `A` that reaches `u <= 0` is a true far sequence. This covers the member of section 2 of the
shortcut leaf (`d_n = -C R_n^-3`, `u_n -> -infinity`) and the oscillating member of its section 4
(`liminf u_n = -infinity`). Moreover a member is excluded as soon as `u_n < (2325/4802) B/R_n` at one trip.

*Proof.* Theorem S gives `u_n >= (2325/4802) B/R_n > 0` (J-T). []

Exact instance (program): the harmonic member with `R_n^3 = n + 874` (so `R_0 = 9.56`), `C = 1/8` (the size of
`B alpha beta r^2` at `r = 1`) and `u_0` = the launch margin of section 4. It reaches `u < 0` first at trip
276. It leaves the sandwich already at trip 70. So it is not a true far sequence from trip 70 on.

**Corollary E (margin is radius).** For a true far sequence:

- if `u_n >= e > 0` for all `n`, then `R_n <= (345/343) B/e` for all `n`;
- if `R_n <= S` for all `n`, then `u_n >= (2325/4802) B/S` for all `n`.

So **a common margin exists iff `sup_n R_n < infinity`**. `inf_n u_n = 0` iff `R_n` is unbounded. Chem:
`a_common_margin_bounds_every_far_turn_radius`, `a_bound_on_far_apocentre_radii_gives_a_common_margin`.

This sharpens the remark in `LEAF_B.md` that "R and M together are equivalent to bounded diameter". On far
apocentres, **M alone** is equivalent to bounded turn radii. The class `A` assumes `R_n -> infinity`, so
by Corollary E every true sequence with that property loses the margin (`u_n -> 0`), whatever the signs
of `d_n`. And no true sequence goes below zero. The shortcut's dichotomy ("closes iff `sum R_n^-3 < infinity`")
is about the decoupled class. On true far sequences the deciding quantity is `sup R_n`.

**The coupled class still contains slow losses.** The program checks a member with
`u_{n+1} = u_n - kappa u_n^3` and `R_n = (3/4) B/u_n`. It lies inside the sandwich, obeys `|d_n| <= C R_n^-3`,
falls, stays positive, and has `sum_{n<N} R_n^-3 = (u_0 - u_N)/(kappa (3B/4)^3)` exactly. By hand, `u_n -> 0`, so
`R_n -> infinity` with a *finite* radii sum. A member with `R_n^3 ~ n` and `u_n ~ B/R_n` also fits inside the
sandwich with `|d_n| ~ n^-4/3 <= C/n` (hand). So in the coupled class the loss happens with summable or
divergent radii sums alike. Only `sup R_n` matters.

What Theorem N does **not** say: it does not say the margin is kept. Margin loss by `R_n -> infinity`
(oscillatory or near-parabolic motion, node O) is not excluded. Whether such motion occurs in this family
is the open core.

## 4. Setting and the instance

Planar, `G = 1`, `m1 = m2 = m3 = 1/2` (all equal, so the inner circular speed is rational).
`q = x2 - x1`, `Y = x3 - (m1 x1 + m2 x2)/(m1 + m2)`. Jacobi equations (`alpha = beta = 1/2`, `M_p = 1`,
`D1 = Y + alpha q`, `D2 = Y - beta q`, `w_z = |z|^-3`):

    q'' = -M_p q w_q + m3 (D2 w_D2 - D1 w_D1)
    Y'' = -(1 + m3/M_p) (m1 D1 w_D1 + m2 D2 w_D2)

Derivation: `a2 - a1` for the pair, and `a3 - (m1 a1 + m2 a2)/M_p` for the third body. The pair's own
force cancels in the second. Also `dE_pair/dt = n q'.(m3 (D2 w_D2 - D1 w_D1))`.

The instance `I`: `q = (1,0)`, `q' = (0,1)`, `Y = (6,0)`, `Y' = (1/8, 17/32)`. All rational.
`|q'|^2 = M_p/|q|` (exactly circular), `|D1| = 13/2`, `|D2| = 11/2`, and

    E = -139937/878592 = -0.15927415683275058...  (exact, negative),    u(launch) = 0.0342741568...

Outward launch (`Y.Y' = 3/4`). Outer apocentre near `R = 9.56`.

## 5. Result V (validated): four signs, and the sandwich on real data

**Theorem V.** For `I`, the first five apocentres lie in brackets `[t_n, t_n + 2^-10]`. In each, `Y.Y'` is
positive at the left end and negative at the right, and its derivative is negative on the bracket. The
margin, `R` and `r` on the bracket lie in these balls:

| n | t_n | u_n (ball) | R_n (ball) | r_n (ball) |
| --- | --- | --- | --- | --- |
| 0 | 40.9208984375 | 0.0336884 +/- 4.03e-8 | 9.560 +/- 1.52e-4 | 0.992 +/- 5.35e-4 |
| 1 | 144.148681640625 | 0.0336879 +/- 6.21e-8 | 9.560 +/- 1.47e-4 | 1.002 +/- 6.39e-4 |
| 2 | 247.377197265625 | 0.0336907 +/- 4.41e-8 | 9.560 +/- 1.62e-4 | 0.992 +/- 5.26e-4 |
| 3 | 350.605224609375 | 0.0336899 +/- 6.51e-8 | 9.560 +/- 1.55e-4 | 1.002 +/- 4.13e-4 |
| 4 | 453.83349609375 | 0.0336933 +/- 5.32e-8 | 9.560 +/- 1.69e-4 | 0.992 +/- 4.64e-4 |

Hence

    d_1 in [-6.03e-7, -3.97e-7]  (negative),    d_2 in [2.69e-6, 2.91e-6]  (positive),
    d_3 in [-9.11e-7, -6.90e-7]  (negative),    d_4 in [3.28e-6, 3.52e-6]  (positive).

Also `R_n >= 8 r_n` at all five turns, and every ball of `u_n` lies inside `[0.484 B/R, 1.006 B/R]` for every
`R` in the ball of `R_n` (`u_n R_n / B` is about 0.644). That is a check of Theorem S on real data. It is
not needed for the proof. The enclosure of `E - E_0` contains 0 at every turn. Chem:
`the_five_enclosures_fix_the_signs_of_d_1_to_d_4`, `the_validated_turns_are_far_and_inside_the_sandwich`.

**How it is validated (J-val, hand).** The state is eight reals. For each step of length at most `1/16`:

1. Taylor coefficients of the flow to order 18 come from Picard iteration on power series, in ball
   arithmetic at 192 bits. Derivatives with respect to the eight initial values come from forward mode.
2. An a priori box `B` for `x([0,h])` passes the test `P([0,h]) + [0,h]^19 x_19(B) subset B`. The
   remainder is `h^19 x_19(B)`. The flow Jacobian gets an enclosure `W` by the same kind of test.
3. The set is a centre plus a parallelepiped, carried by the mean value form and re-orthogonalised by QR
   each step (Lohner, no pivoting; pivoting made the boxes grow like `e^(0.9 t)`).
4. At each turn, `g = Y.Y'` and `g'` are enclosed, and the bracket test is run. `u` is enclosed at the left
   end plus `[0, 2^-10]` times an enclosure of `dE_pair/dt` on the bracket box. `R` and `r` are enclosed on
   the bracket box.

This run was repeated in this attempt, with `r_n` added to the output (`drive_r.py`). The `u_n` balls match
the earlier run digit for digit.

## 6. Two exact hand lemmas

**Lemma O (the tide telescopes).** If `u_n = L_n + tau_n` with `|tau_n| <= W`, then
`sum_{n<N} d_n = L_N - L_0 + tau_N - tau_0` for every `N`. One line. The program checks 39 random exact cases.
It moves the question onto the outer turn data.

**Lemma M (monotone with a floor gives summable radii).** If `d_n <= 0` and `|d_n| >= c R_n^-3` for `n < N`, then
`sum_{n<N} R_n^-3 <= (u_0 - u_N)/c < u_0/c`. Telescoping, with `u_N > 0` now from Theorem S (the earlier attempt
had to assume it). The program checks exact closures.

## 7. Float evidence and mechanism (guess, not proof)

Floats from `scipy` DOP853, `rtol 1e-13`, energy drift below `3e-12`, from the earlier attempt. Not rerun.

- **Instance `I`, 388 turns.** `u_n` stays in a window of `2.2e-4`. `sum |d_n| = 1.1e-3`. The largest
  partial sum of `d_n` is `2.2e-4`. `R_n` varies by `6.7e-5`. The spectrum of `u_n` has a fast part near
  `pi` rad per trip (amplitude `1.8e-6`) and a slow beat of amplitude about `1e-4` at about 0.03 rad per trip.
- **Scan, 24 launches.** In every case `u_n` stays in a window of `5e-6` to `9e-4`. The longest one-sign
  run of `d_n` was 16 turns. The partial sums stay inside the window.

*Reading (heuristic, new).* The slow beat has the size of the quadrupole tide at `R = 9.56`
(`m3 n (3/4)/R^3 = 1.1e-4`). The tide's phase at the turns moves by `2 omega T` mod `2 pi` per trip. With
`T = 103.228` (validated turn spacing) and `omega` near 1, `2 omega T` is near `66 pi` if `omega = 1.0043`. Then
the stroboscopic phase moves slowly, as seen. So the beat is likely the tide `tau_n` sampled once per trip,
which Lemma O removes from every partial sum. This reading is not checked. The inner frequency shift of
0.4 percent was not measured.

## 8. Verdict and the corrected statement

> **Corrected K6.** (a) *(Theorem S, N, E; any masses.)* On every true far sequence of apocentre turns of one
> pair, `0.484 B/R_n < u_n <= 1.006 B/R_n`. No member of the class `A` that reaches `u <= 0` is realised. A
> common margin holds iff `sup_n R_n < infinity`.
> (b) *(Theorem V; one launch.)* In the equal-mass circular-launch family `d_n` has no fixed sign: validated
> alternation `-, +, -, +` for `n = 1..4` on `I`.

(a) is proved conditional on the three textbook `sorry`s of section 2. (b) is conditional on J-val.

Consequences for the ledger.

1. **The realisability gap is closed in the negative.** `a_real_orbit_realises_a_divergent_member` (shortcut,
   section 6) is false for far apocentre turns. The K obstruction does not need a structural property of
   the signs. The tie (F) with the apocentre condition is enough.
2. **K2 (sign coupling, monotone trip map) is not needed** for the margin, and is false in this family
   (Theorem V). K2 can be replaced by a bound on `sup R_n`.
3. **M1's margin question is the same as nodes R and O for a fixed pair.** No separate margin argument
   is needed once the radii are bounded, and none can work without it.
4. **For H and T3.** There is no divergent-harmonic realisation to rule out or to exploit. What H must
   deliver is the radius bound. T3 must cover orbits of type O, which are exactly the orbits that lose the
   margin.

## 9. What is not shown

- **The open core**, `the_far_apocentre_radii_of_one_orbit_stay_bounded`: for a launch of the family,
  `sup_n R_n < infinity` over all far apocentres. It is equivalent to a common margin (Corollary E). No argument
  is given. Orientation only (quoted, not read): KAM tori exist for the planar three-body problem in the
  hierarchical regime (Jefferys and Moser 1966, Fejoz 2002). The reduced planar problem has 3 degrees of
  freedom, so tori do not separate an energy level. A given rational launch cannot be shown to lie on one
  by a finite computation, short of a computer-assisted KAM proof. Oscillatory motions with
  `limsup R = infinity` and `liminf R < infinity` are known in some restricted and full models (Sitnikov,
  Alekseev; Guardia, Martin, Paradela and Seara 2022). Whether they occur in this family is not known here.
- **Pair identity and `R_n >= 8 r_n` for all trips.** Theorem S is about far apocentres of one pair. That the
  pair is kept and that `R_n >= 8 r_n` at every turn are hypotheses (nodes M2, S). They hold at the five
  validated turns. For large `R` they follow from `r <= G m1 m2/(-E_pair)` and the upper sandwich. That
  argument is a sketch here, not a proof.
- **Theorem S's inputs.** `jacobi_split_of_m2`, `tide_bound_T1_of_m2`, `tide_acceleration_bound` are textbook
  calculus, proved by hand in section 2, held as `sorry`s.
- **The averaged map T0** was not used. Everything is the true flow.
- **Dropped from the earlier attempt:** the `sorry` "the sign pattern holds for every launch and every n".
  No claim needs it now, and it is not claimed. Lemma C (constant radii) is dropped too, as it was outside `A`.

## 10. Rerun

The `.chem.py` holds `VALIDATED_INTEGRATOR_SOURCE` and `DRIVER_SOURCE` as text. Save them as `val_clean.py`
and `drive_r.py` in one folder and run `python3 drive_r.py 17 32 1 8
40.921480,144.149396,247.377761,350.605909,453.834052` with python-flint 0.9.0. The five turn times are DOP853
floats, used only to place the brackets. It prints the balls of section 5 and the four signs. It took about
6 minutes (360 s) on this machine.

`uv run chemlean three_bodies/leaves/r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.chem.py`
reports "not finished (27 theorems; resting 15 on sorry, 10 on assumptions)". `--sorries` lists five:
`jacobi_split_of_m2`, `tide_bound_T1_of_m2`, `tide_acceleration_bound` (textbook, section 2),
`the_ball_arithmetic_run_is_sound` (J-val) and `the_far_apocentre_radii_of_one_orbit_stay_bounded` (the open core).
