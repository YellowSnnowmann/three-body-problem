# b4-s1-excursions-b4-compact-margin-iff-diameter: a compact margin is a diameter bound with a strict floor

Group `s1-excursions`, residual **`s1-excursions-r34`** ("K3 margin", the `K3` row of
`r2-g4-ledger`). Program:
[b4-s1-excursions-b4-compact-margin-iff-diameter.totum.py](b4-s1-excursions-b4-compact-margin-iff-diameter.totum.py).
Serves node M (margin), node S1 (inner passages during an excursion) and node R of
[LEAF_B.md](../../LEAF_B.md), and the parent `what_is_left_is_open` through node D.

**Status: proved-conditional, strict-closed: no.** Both directions of the equivalence are shown:
under `START(S)`, `RET(S)` and `H` as hypotheses, a uniform far-turn margin together with launch
margins is equivalent to a bounded diameter with a strict gap floor. The pair floor is not used, the
energy gap `E_pair - E >= j` is a conclusion and not an input, and the switch kink is covered once
`R_max >= S1 = 8 P/e`. The equivalence rests on the two named `sorry`s **J-peri** and **DR**, on the
interfaces **H** and **RETURN**, and on the hand joins of section 1; the **compact-phase floor** is a
separate obligation that the launch margins do not supply (section 8). No second agent has checked
this leaf, so it is not strict-closed.

**What this version corrects.** The previous version of this leaf said both directions share the two
named steps `DR` and `J-peri`, and it used `DR` in the launch-margin direction. That is wrong. The
launch-margin direction `(BD2) => (Mb)` needs **only** the one-period tide bound `J-peri` and **no**
drift; the trip-floor direction `(Mb) => (BD2 on a trip)` needs **only** the one-trip drift `DR` and
**no** `J-peri`. The two named steps are not shared: `J-peri` sits in direction A alone, `DR` in
direction B alone. The program states this in its header and the two `sorry`s are each consumed by
exactly one direction.

This leaf reproves the two directions of `r2-g4-ledger-K3-margin-from-diameter-bound` from the Jacobi
split, replaces K3's smooth-fixed-pair turn by a local maximum of `R_max` beyond the strict-pair
section (so the switch kink is covered, section 6), and adds the launch-margin side and the exact
placement of the compact-phase floor. It agrees with `b4-s1-excursions-k3-turn-margin` on the turn
directions and adds the launch interface; it supersedes the K3 content where they differ.

## 1. Sources, and the joins no program checks

| Source | Read status |
| --- | --- |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` (all) | **read in full.** Directions A and B, F1-F5, joins 1-5 and section 6 are re-derived or corrected here. |
| `CORE-c1-drift.md` (all) | **read in full.** Section 2A ("the margin is compactness") and section 4.1 are the target of this reduction. |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` and its `.totum.py` | **read in full.** `START(S)`, `RET(S)`, the J-def, the launch margin `J`, `J-peri` and `DR`, and section 5 (the compact clause) are taken from here. |
| `b4-s1-excursions-b4-compact-j-peri.md` | **read in full.** Carries `J-peri` conditionally (three standard analytic steps, all named `sorry` there). |
| `b4-s1-excursions-b4-compact-launch-j-from-floor.md` and its `.totum.py` | **read in full.** The launch interface and the floor-to-margin step. |
| `b4-s1-excursions-b4-drift-dr-uniform-exponent.md` | **read in full.** Carries `DR` (no `sorry`; rests on read-only joins and the H1-out interface). |
| `b4-s1-excursions-k3-turn-margin.md` and its `.totum.py` | **read in full.** The turn directions and the kink lemma are reused. |
| `LEAF_B.md` (nodes R, M, S1; "R and M together"), `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` (group 3, residuals r29-r34) | **read** |
| `m2-turn-margin-formula.md` | **quoted, not read directly.** Only the Jacobi split (F) is used; it is the same split as K3's F1, re-derived by hand here. |
| `b4-m2-transfers-section-and-kink-repair.md` | **quoted by other leaves, not read.** The kink lemma used here is self-contained (section 6); nothing rests on that file. |
| `the_end_state.totum.py` ("R is largest at a turn") | **quoted** through K3 and `c1-a2`, not read directly. Join 4. |
| Textbook mechanics (Jacobi coordinates, Cauchy-Schwarz, the Hessian of `1/|x|`) | **not read in a text.** Derived by hand in sections 4 and 6. |

Joins that no program checks:

1. **J-def.** `NOHIT(x, d)` means every gap is `>= d > 0` for all `t >= 0`, so the motion is smooth
   and analytic. A **far turn** is a time with `R_max >= S1` that is a local maximum of `R_max`. A
   **launch** is an outward crossing of `R_max = S`. A **compact phase** is a maximal interval with
   `R_max <= S`. `START(S)`: `R_max(0) <= S`. `RET(S)`: `R_max(t) <= S` at arbitrarily large times,
   i.e. no final outward leg beyond `S`. "Safe prefix" is as `LEAF_B.md` uses it. Taken from `c1-a2`.
2. **J-split.** The Jacobi split (F1), the distance bounds (F2), `R_max <= diam` (F4), the radial
   equation at a turn (K) and the confinement `g <= P/e` (F3). Hand proofs in section 4. The program
   checks only the arithmetic on numbers, not the vectors.
3. **J-kink.** Beyond `S1` the nearest pair is strict, hence locally constant, so `R_max` is smooth
   there and a local maximum of `R_max` beyond `S1` is a smooth local maximum of the fixed nearest
   pair. Hand proof in section 6; the program checks the scalar inequality. This is the correction to
   K3 join 3.
4. **J-turn.** On an excursion beyond `S1` the value of `R_max` is largest at a turn, and `RETURN`
   says every such excursion ends in a turn. K3 join 4, quoted from `the_end_state.totum.py`, corrected
   to `R_max`. Not proved here.
5. **J-flow.** The orbit is analytic (NOHIT), so `R_max`, `diam`, `g` and every gap are continuous,
   and `R_max` is `C^2` wherever it is smooth.
6. **J-peri** (named `sorry` `actual_gap_reaches_the_osculating_periapsis`): within one inner period
   after a launch the actual pair gap comes within `C_tide S^-3` of the osculating pericentre `q_p`.
   Conditional in `b4-s1-excursions-b4-compact-j-peri` (three standard analytic steps) and
   `b4-s1-excursions-b4-compact-launch-j-from-floor`; not re-derived here. **Used in direction A only.**
7. **DR** (named `sorry` `DR_uniform_in_one_trip`): over one trip `a` and `|s|` move by at most
   `C S^-3` and `C S^-3/2`, uniform in the launch radius, the launch speed, the outer energy, the
   duration and the trip index; hence `J` moves by at most `C_J S^-3/2`. Conditional in
   `b4-s1-excursions-b4-drift-dr-uniform-exponent` and its inputs; not re-derived here. **Used in
   direction B only.**
8. **J-osc.** The instantaneous pair radius at a launch lies on its osculating ellipse, so it is at
   least the pericentre `q_p`. Elementary; no flow. Used in direction B.
9. **J-assembly.** The program checks each theorem's arithmetic but does not check that the unknowns
   of different theorems are the same numbers. The assembly joins the parts with `and`.
10. **Float evidence only** (K3's): 200000 random draws gave `u R / B >= 0.498` at an outer `R'' = 0`.
    The proved constant is `104/441 = 0.2358`, so the proof is not tight. Not part of the proof.

`H` is a hypothesis throughout; nothing here depends on how H is proved.

## 2. Setting and the two conditions

`G = 1` (otherwise put `G` in every `B` and in `kappa`). Masses `m1, m2, m3 > 0`, `E = -e < 0`,
`NOHIT(x, d)`, `P = m1 m2 + m1 m3 + m2 m3`. For a nearest pair `{i, j}` at a time, far body `k`:

    M_p = m_i + m_j,  f = m_k M_p / M,  B_k = m_k M_p,  kappa = m_i + m_j,
    alpha = m_j / M_p,  beta = m_i / M_p,  q = x_j - x_i,  r = |q|,
    Y = x_k - (m_i x_i + m_j x_j)/M_p,  R = |Y|,  d_i = |Y + alpha q|,  d_j = |Y - beta q|,
    u = E_pair - E.

`R_max(t) = max over the three pairs {a, b} of R_ab(t) = |x_c - c_ab|`; `g(t)` is the least gap,
`diam(t)` the largest. `B_min`, `B_max` are the extrema of `B_k` over all choices of far body and
nearest pair. `S1 = 8 P/e`. The launch margin is the osculating quantity, with osculating semi-axis
`a`, pericentre `q_p = a(1-e_osc)` and apocentre `Q = a(1+e_osc)`:

    J = |s|^2 - 2 kappa d + kappa d^2/a = kappa (q_p - d)(Q - d)/a,   q_p + Q = 2a.

**The two conditions.**

* **(BD)** — bounded diameter with a strict gap floor:
  * (BD1) `sup_t diam(t) < infinity`; equivalently (by F4 and the triangle inequality) `H`;
  * (BD2) `inf_t g(t) >= d + delta` for some `delta > 0`.
* **(M)** — the margins:
  * (Ma) `u >= u_* > 0` at every far turn;
  * (Mb) `J >= j_* > 0` at every launch through `S`;
  * (Mc) every gap on every compact phase is `>= d + delta_c`, `delta_c > 0`.

## 3. The lemma, corrected

Let the orbit have `E < 0`, NOHIT and `M1` (the same inner pair on excursions), and fix
`S >= S_0(j_*, delta_c)`, where `S_0` is the largest of `S1`, `P/e + d + delta_c`,
`(4 C_J/j_*)^(2/3)` (DR's radius) and `2 V T_in` (J-peri's radius); the constants depend only on the
masses, `E`, `d`, `j_*`, `delta_c`.

> **Lemma (corrected).** Under `START(S)`, `RET(S)` and `H`:
> **(1)** `(BD) => (M)` with `u_* = 104 B_min/(441 D_max)` (`D_max` from `H`), `delta_c = delta`, and
> `j_* = kappa (delta/2)^2/a_hi`; the launch clause `(Mb)` needs `J-peri` and **no** drift.
> **(2)** `(M) => (BD)` with `R_max(t) <= S_* := max(S1, R_max(0), P/e + B_max/u_*)`, so
> `diam <= S_* + P/e`, and `inf gap >= d + min(delta_c, delta_trip)` with
> `delta_trip = 3 j_* d/(8 kappa a_hi)`; the trip floor needs `DR` and **no** `J-peri`.
> **(3)** `(Ma) and (Mb)` alone give `(BD1)` (through `RETURN`) but **not** `(BD2)`: `(Mc)` is a
> separate obligation (section 8).

**Correction to the task wording.** The task says "a uniform turn margin together with launch margins
is equivalent to bounded diameter with a strict gap floor". As posed this is false in the `(M) => (BD)`
direction: `(Ma) and (Mb)` control only the excursions and their ends, and say nothing about a gap
inside a compact phase, so they give `(BD1)` and not `(BD2)`. The corrected statement carries the
compact-phase floor `(Mc)` as a third clause of `(M)`. This is the same correction as `c1-a2`
section 2 item 3 and `CORE-c1-drift` section 2A; the point of this leaf is to place it exactly. The
rest of the task wording is confirmed: the pair floor is not needed (section 7), `E_pair - E >= j` is
the margin `u` and is a conclusion (section 7), and the switch kink is covered beyond `S1`
(section 6).

## 4. The two directions

**(F1) Jacobi split.** In the centre frame the kinetic energy is `(n/2)|q'|^2 + (f/2)|Y'|^2`, so

    E = E_pair + (f/2)|Y'|^2 - m_k (m_i/d_i + m_j/d_j),   u = m_k (m_i/d_i + m_j/d_j) - (f/2)|Y'|^2.

**(F2) Distances.** The pair centre `c` lies on the segment `[x_i, x_j]`, so `x_k - x_i = Y + alpha q`
with `|alpha q| <= r`, and likewise for `j`; hence for `R > r`, `R - r <= d_i, d_j <= R + r`.

**(F3) `g <= P/e`.** From `U >= e` and `U <= P/g` for the smallest gap `g` (`m0-confinement-bound`
part (a), sharp form). The nearest gap `r = g`.

**(F4) `R_max <= diam`.** Each `R_ab` is the distance from a body to a point of the opposite segment,
so `R_ab <= max(d_ac, d_bc) <= diam`.

**(F5) `u <= B_k/(R - r)`.** In (F1) drop `-(f/2)|Y'|^2 <= 0` and use (F2).

**Radial equation at a turn (K).** `Y'' = F_k/f` with `F_k = -m_k[m_i (Y + alpha q)/d_i^3 + m_j
(Y - beta q)/d_j^3]`. At `R' = 0`, `Y'` is perpendicular to `Y`, so `f R'' = f h^2/R^3 + Yhat.F_k` with
`h = |Y x Y'| = R|Y'|`. By Cauchy-Schwarz each term of `-Yhat.F_k` is at most `m_k m_i/d_i^2`, so
`-Yhat.F_k <= B_k/(R - r)^2`; with `R'' <= 0`, `(f/2)|Y'|^2 <= B_k R/(2 (R - r)^2)`.

**(F6) Axis bound.** On a far turn `u <= e/2` (from `R - r >= 2 B_max/e` and F5), so `E_pair <= -e/2`
and the osculating axis `a = m_i m_j/(2|E_pair|) <= m_i m_j/e = a_hi`. Chem:
`the_far_set_bounds_the_pair_axis`.

### (BD) => (M)

`(Ma)`. By (BD1) and F4 every far turn has `R <= D_max`; by (F3) `r <= P/e = S1/8 <= R/8`. With (F1),
(F2), (K): `d_i, d_j <= 9R/8` gives `pot >= 8 B_k/(9R)`; `R - r >= 7R/8` gives
`(f/2)|Y'|^2 <= 32 B_k/(49R)`; so `u >= (8/9 - 32/49) B_k/R = 104 B_k/(441 R) >= 104 B_min/(441 D_max)
= u_*`. Chem: `a_far_turn_keeps_a_fixed_part_of_B_over_R`,
`a_diameter_bound_gives_the_common_margin`. No pair floor is used.

`(Mc)`. Trivial: `delta_c = delta` from (BD2).

`(Mb)`, **with J-peri and no drift.** Fix a launch at `t0` with `R = S >= S_0`. By (F6) `a <= a_hi`,
so `a` lies in a fixed range. Over `[t0, t0 + T_in]` the far body keeps `R >= S/2` and the pair
relative motion stays within `C_tide S^-3` of the Kepler ellipse of `t0`, which reaches `r = q_p` once
per period (J-peri). The floor (BD2) bounds that actual gap below by `d + delta`, so
`q_p >= d + delta - C_tide S^-3 >= d + delta/2` once `C_tide S^-3 <= delta/2`. With
`Q - d >= q_p - d >= delta/2` and `1/a >= 1/a_hi`, the exact factorisation (chem: `J_factorisation`)
gives `J >= kappa (delta/2)^2/a_hi = j_*`. Chem: `the_strict_floor_gives_the_launch_margin` (which
returns the `sorry` `actual_gap_reaches_the_osculating_periapsis`). **No DR is used here.**

### (M) => (BD)

`(BD1)`. At a far turn (F5) gives `u <= B_k/(R - r)`; with `u >= u_*` and `B_k <= B_max`,
`R - r <= B_max/u_*`; with `r <= P/e` (F3), `R <= P/e + B_max/u_*`. On an excursion the largest
`R_max` is at a turn (J-turn), off the excursions `R_max <= S1`, and the initial segment is covered by
`R_max(0)` (START(S)). So `R_max(t) <= S_*` for all `t`, and every gap is `<= S_* + P/e` by the
triangle inequality. Chem: `a_common_margin_bounds_every_turn_radius`,
`a_radius_bound_gives_a_diameter_bound`.

`(BD2)`, **with DR and no J-peri.** On an excursion, (Mb) holds at the launch and DR keeps
`J(t) >= 3 j_*/4` throughout the trip (once `C_J S^-3/2 <= j_*/4`, i.e. `S >= (4 C_J/j_*)^(2/3)`). The
exact factorisation gives `q_p - d = J a/(kappa (Q - d))`, and with `a >= d` (as `q_p > d`, and
`q_p <= a`) and `Q - d <= 2 a_hi` this is `>= 3 j_* d/(8 kappa a_hi) = delta_trip`. The actual gap is
`>= q_p` (J-osc), so the pair gap is `>= d + delta_trip` on the trip. The two far gaps are
`>= R - r >= d + delta_c` because `S >= P/e + d + delta_c`. On a compact phase (Mc) gives
`>= d + delta_c`. So `inf gap >= d + min(delta_c, delta_trip) > 0`. Chem:
`a_launch_margin_floors_the_trip` (which returns the `sorry` `DR_uniform_in_one_trip`),
`the_floor_is_the_least_of_three_positive_numbers`. **No J-peri is used here.**

Both `u_*` and `j_*` are explicit in `(masses, E, d, D_max, delta, delta_c)`. The losses of different
excursions are never added: each launch carries a fresh `j_*` (that is (Mb)). This is the sense in
which "a margin uniform in the excursion index is compactness, not drift": the margin is a function of
the bound `D_max` and the floor, with no sum over excursions.

## 5. The two named steps are not shared

The previous version used `DR` in the launch-margin direction, so it read the two directions as
sharing both named steps. The corrected placement is:

* **Direction A** `(BD2) => (Mb)`: the floor on the actual gap, carried once by `J-peri` to the
  osculating pericentre `q_p`, gives the margin. This is a statement about one inner period from a
  launch; it carries **no** drift, because the loss over one period is already in the `C_tide S^-3`
  term of `J-peri`. `DR` is not invoked.
* **Direction B** `(Mb) => (BD2 on a trip)`: the margin at the launch, carried over one trip by `DR`,
  gives the floor on the trip. This is a statement about one trip of osculating elements; it carries
  **no** `J-peri`, because the pointwise fact `r >= q_p` (J-osc) already converts the osculating
  pericentre to the actual gap. `J-peri` is not invoked.

This is exactly the reduction of `CORE-c1-drift` section 2A: the per-trip loss `C S^-3/2` limits only
a certificate that carries the margin from excursion to excursion, and none is needed for the
far-turn margin `(Ma)`, which follows from the diameter bound alone (section 6). The two named steps
sit in different directions and neither direction needs both.

## 6. The switch kink is covered beyond S1

K3 defined a turn as a smooth local maximum of `R` for one fixed pair, and left a maximum of `R_max`
that sits on a change of the nearest pair to M2 (its join 3). Beyond `S1` no such maximum exists.

**Lemma 6.1.** At a time with `R_max >= S1 = 8 P/e`, the nearest pair is strict.

Proof. Let `{i, j}` be a nearest pair, so `R_ij = R_max >= S1`. Its gap is `r = g <= P/e` (F3), so
`r <= P/e <= S1/8 <= R_max/8 = R_ij/8`. The other two gaps are at least `R_ij - r >= 7 R_ij/8 > r`:
the third body is at distance `R_ij` from the pair centre, which is inside the segment `[x_i, x_j]`, so
its distance to an end is at least `R_ij - r`. Hence `{i, j}` is the strict nearest pair. Program:
`beyond_the_section_the_nearest_pair_is_strict` checks `r <= R/8` and `R - r > r` on numbers. QED.

**Corollary 6.2.** On `{t : R_max(t) > S1}` the nearest pair is locally constant, so `R_max` equals
the `R` of one fixed pair and is smooth (analytic) there. Hence a local maximum of `R_max` beyond `S1`
is a smooth local maximum of the fixed nearest pair, with `R' = 0` and `R'' <= 0`. So the corrected
turn of section 2 carries K3's smooth analysis, and no switch kink remains beyond `S1`.

Proof. Gaps and `R_max` are continuous (J-flow), so the two strict inequalities of Lemma 6.1 persist on
a neighbourhood and the nearest pair is locally constant; there `R_max = R_ij` for a fixed pair,
analytic because the motion is analytic and `R_ij > 0`. QED.

The order of the three gaps can still swap where two gaps are equal and `R_max < S1`; such a time is a
compact-phase switch, not a turn of this leaf, exactly as in K3. This is the task's clause "the switch
kink is covered once beyond `S1 = 8 P/e` the nearest pair is locally constant", made exact.

## 7. The pair floor, and `E_pair - E >= j`

**The pair floor is not used.** The lower bound on `u` (step `(Ma)`) uses only an *upper* bound on `r`
(F3, `r <= P/e`): the potential term is bounded below by `d_i, d_j <= R + r` and the kinetic term above
by `d_i, d_j >= R - r`. A lower bound `r >= s^2/(2 kappa)` never enters. The launch margin `(Mb)`
likewise uses only the axis upper bound `a <= a_hi` (F6), never a floor on `r`. The floor serves node S,
not this equivalence; this corrects K3 section 6 item 1 (which already said so) by exhibiting both
steps.

**`E_pair - E >= j` is a conclusion.** At a far turn `u = E_pair - E` is the margin itself. Step
`(Ma)` *concludes* `u >= u_*` from the diameter bound; step `(Mb)` concludes `J >= j_*` from the floor.
Using `E_pair - E >= j` as an *input* to `(Ma)` would be circular: it is the same number that is being
bounded. So the task's "`E_pair - E >= j`" appears only as the conclusion of the bounded-diameter side,
and as the hypothesis `j = u_*` of the margin side `(M)`. Chem: the whole program.

## 8. The compact-phase floor is a separate obligation

`(Ma)` and `(Mb)` are conditions at far turns, at launch instants, and, through DR, on excursions.
Every theorem that delivers them (K3, the sandwich of K6/`c2-m1-a1`, `uniform-S-star`) is proved for
`R >= S` or at a single instant. The compact phase is the flow between a re-entry and the next launch,
with all three bodies inside `S`; no proved statement controls a gap there beyond NOHIT (`gap >= d`).

Consequences, all by reading:

* Without `(Mc)`, step `(M) => (BD2)` gives only `inf gap >= d` on the compact phases, i.e. NOHIT.
  That is not `(BD2)`.
* The launch margin at the next launch is a number at one instant, a function of the exit state. It
  does not constrain how close a gap came to `d` during the encounter before it.
* So `(Ma) and (Mb)` give `(BD1)` but not `(BD2)`. Whether they are *insufficient* for an actual
  orbit — one with `u_n >= u_*`, `J_n >= j_*` and compact-phase gaps tending to `d` from above — needs
  an orbit in `T_d` with uniform excursion data. I have none and I do not claim one. Such an orbit is
  exactly a member of `T_d` with excursion data uniform (`c1-a2` section 6).

This is the task's clause "the compact-phase floor is not implied by the launch margins", and it is
the same statement as `c1-a2` section 5 and `CORE-c1-drift` section 2A item 3. The compact-phase floor
is the S2 compact-tail problem (`CORE-c5-s2tail`), so `(Mc)` is exactly where this equivalence meets
hard core c5. **The interface with the H fleet:** where an outside-H theorem needs `(Mc)`, it needs
exactly the statement "every gap on every compact phase is `>= d + delta_c` for some `delta_c > 0`";
this leaf states that interface and leaves the proof of it to the separate H/c5 fleet.

## 9. What is not shown

* **H.** Nothing here proves a diameter bound; `(BD1)` and `H` are the same statement and are a
  hypothesis.
* **RETURN.** Nothing here proves every excursion ends in a turn.
* **J-peri** (direction A) **and DR** (direction B). The launch margin `(Mb)` from the floor rests on
  `J-peri`; the trip floor rests on `DR`. Both are named `sorry`s.
* **The compact-phase floor `(Mc)`.** A separate obligation (section 8); not derived.
* **The kink continuity (Corollary 6.2)**, **J-osc**, **J-turn** and **J-flow** are hand steps; the
  program checks only the scalar inequality of Lemma 6.1.
* The vector steps (F1), (F2), (F3), (F6), (K) are hand proofs; the program checks arithmetic on
  numbers.
* The float run is evidence for the constant only.
* No second agent has checked this leaf, so it is not strict-closed.

## 10. Check

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run totum three_bodies/leaves/b4-s1-excursions-b4-compact-margin-iff-diameter.totum.py
uv run totum --sorries three_bodies/leaves/b4-s1-excursions-b4-compact-margin-iff-diameter.totum.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-b4-compact-margin-iff-diameter.totum.py
```

`totum` and `--sorries` both report:

    b4-s1-excursions-b4-compact-margin-iff-diameter.totum.py: not finished (13 theorems; resting 5 on
    sorry, 11 on assumptions)

`--sorries` lists exactly two sites, each in one direction:

* `actual_gap_reaches_the_osculating_periapsis` (line 74) — `J-peri`, **direction A**; waiting for
  `the_strict_floor_gives_the_launch_margin` and `the_compact_margin_iff_diameter`.
* `DR_uniform_in_one_trip` (line 90) — `DR`, **direction B**; waiting for
  `a_launch_margin_floors_the_trip` and `the_compact_margin_iff_diameter`.

`ruff check` on this file: **All checks passed.** The thirteen theorems are
`actual_gap_reaches_the_osculating_periapsis`, `DR_uniform_in_one_trip`,
`the_far_set_bounds_the_pair_axis`, `J_factorisation`, `the_strict_floor_gives_the_launch_margin`,
`a_launch_margin_floors_the_trip`, `the_floor_is_the_least_of_three_positive_numbers`,
`a_far_turn_keeps_a_fixed_part_of_B_over_R`, `a_diameter_bound_gives_the_common_margin`,
`a_common_margin_bounds_every_turn_radius`, `a_radius_bound_gives_a_diameter_bound`,
`beyond_the_section_the_nearest_pair_is_strict`, `the_compact_margin_iff_diameter`. No false claim;
no float run. `general_theorem.totum.py` and `totum` were not touched.
