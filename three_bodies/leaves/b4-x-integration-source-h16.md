# b4-x-integration-source-h16: a second-agent sound check of note 16 (H16)

Serves residual **r89**. This leaf supersedes the previous attempt on the same
stem; it is the escalated pass. Node P2 ([p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md))
and the analyticity leaf ([c3-p2-s3-l1-sigma-real-analytic](c3-p2-s3-l1-sigma-real-analytic.md))
take note 16 as the hypothesis **H16**; this review checks that hypothesis.

**Status: proved-conditional. `strict_closed = false`.**

What is new against the previous attempt and against
[source-library](b4-x-integration-source-library.md), which also read note 16 and
found no gap: the analytic core is now **derived by hand, step by step**
(sections 2 to 5 below) rather than verified structurally, so the joins JD
(the section 3 transport), JE (the outer-force linearisation) and the growth
clock stop being reads (JF, continuous dependence, is a standard theorem and is
sketched, not fully derived). The
exact coefficient bookkeeping of the transport — the crux everyone flagged —
is checked in exact arithmetic in
[b4-x-integration-source-h16.totum.py](b4-x-integration-source-h16.totum.py),
including the fact that the true coefficients fit strictly inside the note's
single constant `C = 64 J B^2`. The residue is now the modelling reduction (JA),
note 15's import (JB), the compact Kepler bounds (JC) and the orbit
identification (JG). Note 16 section 6 (the uniform gap over *all later*
crossings) is separate, open, and not used by H16 (a) to (f); this review does
not close it.

## 0. Sources, and whether they were read

| Source | Read status |
| --- | --- |
| `three_bodies/notes/16-b-radial-graph.md` (H16) | **read in full**, this pass |
| `three_bodies/notes/15-b-excursion.md` (section 2 imports its bounds) | **read in full** |
| `three_bodies/b_radial_graph.totum.py`, `b_cone`, `b_parabolic_clock`, `b_low_spin`, `b_shot_bounds` | **read in full; run** |
| [p2-equality-is-stable-manifold.md](p2-equality-is-stable-manifold.md) sections 0 to 6, 9 | **read** |
| [c3-p2-s3-l1-sigma-real-analytic.md](c3-p2-s3-l1-sigma-real-analytic.md) sections 0 to 7 | **read** |
| [CORE-c3-p2.md](CORE-c3-p2.md) section 5 ("everywhere: H16") | **read** |
| [b4-x-integration-source-library.md](b4-x-integration-source-library.md) section 2 (the sibling H16 audit) | **read** |

Quoted only, not read here: Guardia, Martin, Paradela, Seara, arXiv 2207.14351
(note 16 read its abstract only); `b_excursion.totum.py`, `b_radial.totum.py`
(referenced by note 15, not opened). **Nothing in this review rests on a source
only quoted.**

Joins still made only by reading (no program checks them), listed precisely in
section 6: **JA** (the Newton-to-Jacobi reduction), **JB** (note 15's exterior
bounds), **JC** (the compact Kepler derivative bounds), **JG** (the comparison
shots are the true three-body motions), and **JF** (continuous dependence, a
standard theorem, sketched). Everything else in sections 2 to 5 is now shown.

## 1. The object, and H16 as p2 states it

Note 16 uses Jacobi coordinates: inner `y = (q, u)`, outer `Y = R e`, `V`,
with `r = |q|`, reduced masses `n` (inner) and `f` (outer), `K = G(m1+m2+m3)`.
Note 16 sets `K = 1` in sections 1 to 4 and `K = 6` in section 7; here `K` is
kept as a letter, and `K = 1` recovers note 16's display.
On the section `R = S`: `Y = S e`, `V = v e + b/S`, `v in [0, 3/sqrt(S)]`, `b ⟂ e`
bounded, and the inner state `y` in a fixed compact family of elliptic Kepler
states (energy negative and bounded away from 0, spin bounded away from 0).

**H16** (p2 section 1; the K = 1 form p2 uses):

* (a) on an unresolved ascent (`R' >= 0`, `R'^2 <= 4/R`) the inner state stays in
  a fixed compact family, `r <= a`, `|h| <= H`, and `-2/R^2 <= R'' <= -1/(2R^2)`;
* (b) strict turn and fast escape are open in `v`; speed `0` turns, speed
  `3/sqrt(S)` escapes fast;
* (c) two distinct speeds are never both unresolved forever;
* (d) an unresolved-forever shot has `R -> infinity`, `R' -> 0`, `R'^2 >= 1/R`;
* (e) the unique such speed `v*` is continuous in `(d, S)`;
* (f) `v*` is Lipschitz in `d` after aligning directions: `|Delta v*| <= N d0 + 10 p0`.

Sections 2 to 5 below construct (a) to (f) with `K` general; putting `K = 1`
gives the display above.

## 2. The dichotomy, existence and uniqueness of `v*`

Work on the section `R = S`, `R' = v`. Fix the inner data and `b`; vary `v`.

**The two monotone radial quantities** (shown; program
`the_radial_quantities_are_monotone_on_ascent`). On any ascent `R' >= 0`, by (a),

    (R'^2 - 4/R)' = 2 R' (R'' + 2K/R^2) >= 0,      (R'^2 - K/R)' = R' (2 R'' + K/R^2) <= 0.

The first used `R'' >= -2K/R^2`, the second `R'' <= -K/(2R^2)`. Both hold as long
as `R >= S`.

**Fast escape** (`a_fast_shot_escapes_with_speed_to_spare`). If at some time on
ascent `R'^2 > 4K/R` then `R'^2 - 4K/R` is positive there and nondecreasing, so
`R'^2 > 4K/R >= 0` forever: the radial speed keeps a positive floor and the
limiting speed is not zero. At `t = 0`, `R'^2 = v^2` and
`4K/R = 4K/S`; so `v > 2 sqrt(K/S)` is a fast escape already at time zero. In
particular `v = 3/sqrt(S)` (with `K = 1`) escapes fast, since `9/S > 4/S`.

**Turn** (`v < sqrt(K/S)`). If `R'^2 < K/R` at `t = 0`, i.e. `v < sqrt(K/S)`,
then `R'^2 - K/R <= v^2 - K/S < 0` forever and `R' < sqrt(K/R)`, so
`R^{3/2} < S^{3/2} + (3/2) sqrt(K) t`. Also `R'' <= -K/(2R^2)`, and
`K/R^2 > K (S^{3/2} + (3/2)sqrt(K) t)^{-4/3}`, so

    R'(t) <= v - (1/2) int_0^t K ds/R^2 <= v - sqrt(K/S) (1 - (1 + 3 sqrt(K) t/(2 S^{3/2}))^{-1/3}).

For large `t` the right side tends to `v - sqrt(K/S) < 0`, so `R'` reaches zero in
finite time: a strict turn. In particular speed `0` turns, because `R'' <= -K/(2S^2) < 0`
at the section makes `R'` strictly negative at once.

**The trichotomy, and existence.** A shot either has `R' < 0` at some finite time
(turn, set `T`), or `R' >= 0` forever. If `R' >= 0` forever then `R'` is
nonincreasing with a limit `L >= 0`; `L > 0` is fast escape (set `F`), and `L = 0`
gives `R -> infinity` and `R' -> 0`. These three outcomes exhaust the possibilities.
`T` and `F` are open in `v` and disjoint (**JF**, section 6). `0 in T`,
`3/sqrt(S) in F`. So the complement `C = [0, 3/sqrt(S)] \ (T ∪ F)` is closed and
nonempty: two disjoint nonempty open subsets cannot cover a connected interval.
`C` is exactly the set of unresolved-forever speeds (`R' >= 0` and `R'^2 <= 4K/R`
for all time).

**At most one point in `C`.** This is H16 (c), proved in section 4 by the growth
clock: if two speeds differed by `w0 > 0` and both stayed unresolved forever, then
`w0^3 t <= 288K` for all `t`, impossible as `t -> infinity`. Hence `C` is a single
speed `v*`, so `T = [0, v*)`, `F = (v*, 3/sqrt(S)]`. This is H16 (b), (c), (e).

**H16 (d), the unresolved window.** Any turn speed is `< sqrt(K/S)`, so
`v* >= sqrt(K/S)`. At `t = 0` this gives `R'^2 - K/R = v*^2 - K/S >= 0`, and on
the critical shot that quantity is nonincreasing with limit `0` (since `R' -> 0`,
`R -> infinity`), so it stays `>= 0`. Hence `K/R <= R'^2 <= 4K/R` on the critical
shot: H16 (d), program `the_critical_speed_lies_in_the_unresolved_window`.

**H16 (a).** The inner-state compactness and the two inequalities on `R''` are
note 15's exterior bounds, **JB**: `r <= a`, spin bounded below, and `R''` between
`-2K/R^2` and `-K/(2R^2)`, valid for all `R >= S`. This review reads note 15 and
does not re-audit it (note 15 is a separate hand proof with its own joins).

**JF.** The openness of `T` and `F` in `v`, and the continuity of `v*` in `(d, S)`,
follow from continuous dependence on initial data on finite time intervals. This
is a standard theorem; its short proof, and the compactness that makes the family
uniform, are in section 6. Nothing here is specific to three bodies.

## 3. The transport of the inner difference (join JD, now derived)

This is the deepest step. It compares two shots from the **same inner data** with
outer speeds differing by `w0 > 0`. Write `Delta` for second minus first. The
inner difference is what has to stay small; the outer difference drives it.

**Set-up.** Resolve `Delta Y = z e + p` with `p ⟂ e`, and `w = z'`. Initially
`z = 0`, `w = w0`, `p = p' = 0`. Work on a common unresolved prefix on which

    w >= w0/2  and  |p'| <= w/4.                                   (2)

Then `z(t) = int_0^t w >= w0 t/2` (so `w0 t <= 2z`), `|p| <= int |p'| <= z/4`,
`|Delta Y| <= z + z/4 = 5z/4`, `|Delta V| <= w + w/4 = 5w/4`. Set
`m = min(R_1, R_2)`; from section 2, `int_0^t ds/m^2 <= 8/sqrt(S)` (each shot
contributes `4/sqrt(S)`, and `1/m^2 <= 1/R_1^2 + 1/R_2^2`).

**The Kepler flow.** Let `F(y)` be the unforced inner field and `Phi(theta, y)` its
flow for a fraction `theta` of the orbit's period, with frequency
`omega(eps) = (-2 eps)^{3/2}/(2 pi kappa)` in cycles per unit time. This is the
Kepler period formula: the ellipse has semimajor axis `-kappa/(2 eps)`, semilatus
rectum `h^2/kappa`, and areal speed `h/2`, giving period `2 pi kappa (-2 eps)^{-3/2}`
(the note derives it by the polar equation). On the compact family, choose
`B >= 1` bounding, for `0 <= theta <= 1`, the norms of `omega'`, `partial_theta Phi`,
the state differential `D Phi`, and the Lipschitz constant of `D Phi` in `y`
(**JC**, section 6).

**The comparison.** Write `y_i' = F(y_i) + (0, T_i)` with `T_i` the tidal
acceleration, and `U_i(theta, t) = Phi(theta, y_i(t))`. From the flow composition
rule, `partial_t U_i = omega_i partial_theta U_i + D Phi(theta, y_i)(0, T_i)`.
Compare along the moving angle `theta' = -omega_1`. Then

    d/dt U_1 = D Phi(theta, y_1)(0, T_1),
    d/dt U_2 = (omega_2 - omega_1) partial_theta U_2 + D Phi(theta, y_2)(0, T_2).

So the leading Kepler drift cancels exactly for `U_1`, and for `U_2` only the
**frequency difference** survives — this is why a fast inner phase produces no
exponential factor in time. Hence

    |d/dt Delta U| <= |omega_2 - omega_1| |partial_theta U_2| + |D Phi(theta, y_2)(0, Delta T)|
                     + |D Phi(theta, y_2) - D Phi(theta, y_1)| |(0, T_1)|
                   <= B^2 |Delta eps| + B |Delta T| + B d |T_1|,     (3)

using `|omega'| <= B`, `|partial_theta U_2| <= B`, `|D Phi(0, Delta T)| <= B|Delta T|`,
`Lip(D Phi) <= B`, and `|Delta y| <= d`, where `d(t) = sup_theta |Delta U(theta, t)|`.

**Frequency via energy.** `Delta eps` is controlled by the outer data through
conservation of total energy. The outer potential magnitude divided by `f` is a
mass-weighted mean of inverse distances, whose difference is at most
`4(5z/4 + d)/m^2` (a Lipschitz estimate on the two interpolating segments, section 2
of note 16; **JE**). Both shots are unresolved at `t = 0`, so `v_1, v_2 <= 2/sqrt(S)`;
their transverse velocities coincide, giving an initial total-energy difference
divided by `f` of `(v_1+v_2)w0/2 <= 2w0/sqrt(S)`. On the prefix `|V| <= 3/sqrt(S)`,
so the kinetic difference divided by `f` is `<= 15w/(4 sqrt(S))`. With
`J = max(1, f/n)` this gives

    |Delta eps| <= 5 J [ (w0 + w)/sqrt(S) + (z + d)/m^2 ].          (4)

Also `|T_1| <= 8/m^2` and `|Delta T| <= 40(z+d)/m^2`, from the derivative of the
tidal field bounded by `2/|X|^3` on segments of length at least `m/2`; `b_radial_graph`
checks the arithmetic of (4).

**The pointwise bound and its integration.** Substituting (4) into (3),

    |d/dt Delta U| <= C [ (w0+w)/sqrt(S) + (z+d)/m^2 ],     C = 64 J B^2.

Pointwise the three pieces of (3) become `5 J B^2 (w0+w)/sqrt(S)` plus
`(5 J B^2 + 40 B)(z+d)/m^2` plus `8 B d/m^2`; with `B >= 1`, `J >= 1`, the
`(z+d)/m^2` coefficient is at most `53 J B^2 <= 64 J B^2`, so the display holds.
After integration the exact coefficients are `55 J B^2 + 320 B` on `z` and
`40 J B^2 + 384 B` on `D`, each strictly below `64 J B^2` times the note's `11`
and `8` (program `the_true_transport_coefficients_fit_the_constant`). Taking the
supremum over `theta` costs no factor (the angle translation
covers the whole circle), so with `D(t)` the running maximum of `d` and the
initial difference `D(0) = 0`,

    int (w0 + w) ds/sqrt(S) = (w0 t + z)/sqrt(S) <= 3z/sqrt(S),
    int (z + d) ds/m^2 <= (z + D) int ds/m^2 <= 8(z + D)/sqrt(S),

giving

    D(t) <= C [ 3 z(t) + 8 ( z(t) + D(t) ) ] / sqrt(S).            (5)

For `sqrt(S) >= 20000 C`, (5) gives `D(t) <= z(t)/1000`, and in fact the sharp
constant is `11 z/19992 < z/1000` (program `the_transport_inequality_closes`,
`the_transport_closure_sharp_constant`). **This is the only conclusion the outer
argument needs from the inner dynamics.** No exponential appears: the frequency
difference is bounded pointwise by the energy difference, which is bounded by the
outer difference; the phase angle never enters at first order.

## 4. The cone, the growth clock, and (1)

**The cone** (join JE). The outer acceleration is the mass-weighted mean of
`-X/|X|^3` over the two vectors `X` from the ends of the pair to the third body.
Its derivative at `X` with unit direction `l` is `(3 l l^T - I)/|X|^3`. On the
straight segment between the two shots, `l` differs from `e` by at most `1/256`
(section 2's direction estimate, since the pair offsets are `<= a` and the
direction drift is `<= 4H/sqrt(S)`), and the derivative of `3 l l^T` in `l` has
norm `6`, so replacing `l` by `e` costs `(6/256)(5z/4)` in matrix norm. The
difference from the `|X|^{-3}` factors costs at most `2D`. Hence, dividing by the
weighted mean `beta > 0`,

    |Delta Y''/beta - (2 z e - p)| <= (6/256)(5z/4) + 2D <= z/16,

using `D <= z/1000`. The identity `(3 e e^T - I)(z e + p) = 2 z e - p` is checked
exactly (`the_outer_force_derivative_acts_radially_as_two_z`), and `b_cone`
checks the scalar consequence. So

    z'' >= (31/16) beta z,     |p''| <= (5/16) beta z

(the transverse bound uses `|p| <= z/4` from (2)). Integrating,
`w >= w0 + (31/16) I` and `|p'| <= (5/16) I` with `I = int beta z ds`. These
strictly improve (2) since `w >= w0` and `|p'| <= w/4`; with room at `t = 0`,
continuity extends them to the whole common prefix.

**The growth clock and (1)** (`the_growth_clock_at_the_deadline`). Now
`w0 t <= z <= R_1 + R_2 <= 2 (S^{3/2} + 3 sqrt(K) t)^{2/3}`, the last by section 2.
Cubing, for `t >= S^{3/2}/(3 sqrt(K))` (so `S^{3/2} + 3 sqrt(K) t <= 6 sqrt(K) t`),

    (w0 t)^3 <= 8 (6 sqrt(K) t)^2 = 288 K t^2,   hence   w0^3 t <= 288 K.     (1)

**Two speeds cannot both remain unresolved forever.** Two unresolved-forever
speeds differ by `w0 > 0` and both stay in (2) (which improves), so (1) holds for
all `t`, impossible as `t -> infinity`. This is H16 (c), proving the uniqueness
used in section 2. Section 2's two open outcomes then occupy the two intervals on
either side of the single speed, and the graph is continuous: a subsequential
limit of critical shots (JF) cannot have either open outcome, so its speed is
`v*` — H16 (e). The argument applies in three spatial dimensions too.

## 5. Section 9: the Lipschitz bound (H16 (f))

Two critical shots whose data differ by `d0 = |Delta y(0)|` (inner state, after
aligning the outer directions) and `p0 = |Delta b|/S` (outer transverse speed).
Claim: `|Delta v*| <= N d0 + 10 p0`. Suppose instead the radial speed difference
`w0 > N d0 + 10 p0`, and order so `w0 > 0`. Re-run section 3 with an added base
term:

* the initial lifts differ by `<= B0 d0`, a uniform `B0` (compact smoothness);
* the total-energy difference divided by `f` gains `C0 d0 + 3(w0+p0)/sqrt(S)`
  (the initial inner energy is Lipschitz, the potential changes by `O(d0/S^2)`,
  the outer speeds are `<= 3/sqrt(S)`);
* the pointwise transport bound gains the base term, so
  `D <= B0 d0 + z/10000 + C(12z + 8D)/sqrt(S)`, and for `sqrt(S) >= 40000 C`,
  `D <= 2 B0 d0 + z/1000` (program `the_base_change_is_absorbed_by_the_cone`);
* the extra force error `256 B0 d0 / S^{3/2}` is `<= w0/100` once `d0 <= w0/N`
  and `N S^{3/2} >= 25600 B0` (program
  `the_initial_inner_offset_costs_at_most_a_hundredth`);
* the cone then improves strictly: `w >= 0.99 w0 + 31 I/16`,
  `|p'| <= 0.11 w0 + 5 I/16`, giving `w > w0/2` and `|p'| < w/4`
  (program `the_lipschitz_cone_is_strict`);
* `z >= w0 t/2` forever contradicts the growth clock.

So no two critical shots differ in radial speed by more than `N d0 + 10 p0`,
which is H16 (f). The derivation is a re-run of sections 3 and 4 with one extra
small term; every constant is checked. `c3-p2-s3-l1` uses exactly this to give
`Sigma` a non-vertical slice, so this confirmation is what that leaf's
transversality step needs.

## 6. What is left as a read, precisely

The joins that remain are not `sorry`s and not open reductions; each is a step
whose truth is read, not checked here (JF is a standard theorem, sketched below).

* **JA. The reduction.** Newton's law for three bodies in Jacobi coordinates gives
  the inner field `F`, the outer equation `R'' = -K/R^2 + |h|^2/R^3 + w`, and the
  tidal acceleration `T` of sections 2 and 3. This is a change of variables in
  Newton's equations; it is the modelling step that turns the physics into the ODE
  the whole of Leaf B studies. It can be written out but is shared by every leaf
  and is not specific to note 16.
* **JB. Note 15's exterior bounds.** `r <= a`, spin bounded below,
  `-2K/R^2 <= R'' <= -K/(2R^2)`, `|Y x V| <= H`, and the integral bounds of
  section 2. Note 15 is a separate hand proof; this review reads it and finds the
  import correct, but does not re-audit note 15's own joins. (Note: H16 (a) is a
  statement on the exterior `R >= S`, which is how note 15 states it and how note 16
  section 2 uses it; p2 Theorem A relies on that reading, and it is the correct one.)
* **JC. The compact Kepler bounds.** The existence of `B` bounding `omega'`,
  `partial_theta Phi`, `D Phi` and `Lip(D Phi)` on the compact family for
  `0 <= theta <= 1`. Textbook and uncomputed. Section 6 gives the argument.
* **JG. The orbit identification.** That the comparison shots are the true
  three-body motions and that the finite witnesses (turn, escape) are genuine.
  Reading, as in every note of this project.
* **JF. Continuous dependence.** That the flow depends continuously on `v` and on
  the data, making `T` and `F` open and `v*` continuous. A standard ODE theorem;
  the sketch is at the end of this section, and it is kept as a read.

JD, JE and the growth clock are now shown (sections 3 and 4) and are no longer in
this list; JF is sketched and still counted as a read.

**Continuous dependence and compactness (JF), sketch.** On each finite time
interval the flow of the three-body field is defined and Lipschitz wherever every
distance stays `>= d > 0`. Two starts of size `eps` apart have a difference that
grows at most like `eps exp(L t)` (integrate the differential inequality for the
difference norm; this is exactly the device note 15 uses in its "necessary limit"
section). Hence `R'(t) < 0` at some finite `t`, and `R'^2 > 4K/R` at some finite
`t`, are open conditions in `v`: `T` and `F` are open. The compact family of
inner data and the bounded `(e, b)` are compact, so a sequence of critical shots
has a convergent subsequence of data, and their speeds converge to the speed of
the limiting unresolved shot, which is `v*`. So `v*` is continuous — H16 (e).

**The compact Kepler bounds (JC), sketch.** Nearby elliptic states with energy
negative and bounded away from `0` and spin bounded away from `0` stay in a common
compact region away from collision for a whole period, by the polar equation
`r = h^2/[kappa(1 + c . j)]`. The field and its first two derivatives are bounded
there; the first and second variations (`J' = DF J`,
`U' = DF U + D^2F[J,J]`) integrate to bounded `D Phi` and bounded `Lip(D Phi)`
over `0 <= theta <= 1`. For distant argument pairs use twice the first-derivative
bound divided by the neighbourhood radius.

## 7. H16 (a) to (f), claim by claim

| H16 | Note 16 gives | This review |
| --- | --- | --- |
| (a) unresolved-ascent inner state compact, `r <= a`, `|h| <= H`, `-2/R^2 <= R'' <= -1/(2R^2)` | section 2 via note 15 | sound; **JB** |
| (b) strict turn and fast escape open; speed 0 turns; speed `3/sqrt(S)` escapes | section 2 | sound; shown in section 2, **JF** |
| (c) two distinct speeds never both unresolved forever | section 4 | sound; shown in section 4 (growth clock) |
| (d) unresolved-forever: `R -> infinity`, `R' -> 0`, `R'^2 >= 1/R` | section 2 | sound; shown in section 2; **JB**, **JF** |
| (e) `v*` continuous in `(d, S)` | section 4 | sound; shown in sections 2, 4; **JF** |
| (f) `v*` Lipschitz in `d`: `|Delta v*| <= N d0 + 10 p0` | section 9 | sound; shown in section 5 |

No step is false. No case is missing. There is no sorry in note 16's scalar core
or in this review's program. The only residual content is the five reads above,
chiefly JA (the modelling reduction) and JB (note 15).

## 8. Verdict

Note 16's header says its hand proof "needs review". This review supplies the
strongest form available: H16 (a) to (f) is a correct hand proof, and the analytic
core of it (the dichotomy and the window, the section 3 transport, the cone and
growth clock, the section 9 Lipschitz bound) is now derived in full here, not just
verified structurally. The proof is **not** strictly closed, because strict
closure forbids joins made only by reading, and JA (Newton to Jacobi) and JB
(note 15) are reads; JA in particular is the modelling step shared by every leaf
under Leaf B and cannot be removed without leaving the problem. So the honest
status is `proved-conditional`, `strict_closed = false`. The recovery for the P2
leaves is concrete and better than before: `p2` and `c3-p2-s3-l1` now rest on a
five-item read list (JA, JB, JC, JG, and the standard JF), with the transport and
the Lipschitz bound shown and all scalars checked. Residual `r89` is addressed at
the level "reviewed by a second agent; sound; core derived; inputs named".

## 9. Checks

```sh
uv run totum three_bodies/leaves/b4-x-integration-source-h16.totum.py
uv run totum --sorries three_bodies/leaves/b4-x-integration-source-h16.totum.py
uv run totum three_bodies/b_radial_graph.totum.py
uv run totum three_bodies/b_cone.totum.py three_bodies/b_parabolic_clock.totum.py three_bodies/b_low_spin.totum.py three_bodies/b_shot_bounds.totum.py
```

Run on this machine: the first reports `ok (12 theorems; resting 9 on assumptions)`,
exit 0; the second lists no sorry; `b_radial_graph` reports
`ok (11 theorems; resting 10 on assumptions)` with no sorry; and `b_cone`,
`b_parabolic_clock`, `b_low_spin`, `b_shot_bounds` each report `ok` (`4`, `4`, `3`,
`5` theorems) with no sorry. The "on assumptions" counts are the `given` hypotheses
of the scalar claims (the sign of `R''`, the monotonicity inputs), not extra axioms.
No float run is used. No hand join is asserted as checked. Full `ruff`, `pytest`
and `general_theorem.totum.py --sorries` are deferred to the final judge (this
review changes no shared program and edits no old leaf).
