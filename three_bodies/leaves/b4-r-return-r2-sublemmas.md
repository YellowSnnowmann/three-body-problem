# b4-r-return-r2-sublemmas

Serves node **R** (and M0) of [LEAF_B.md](../../LEAF_B.md). Residual **r-return-r10**.
Kind: reduction. Files: this note and
[b4-r-return-r2-sublemmas.totum.py](b4-r-return-r2-sublemmas.totum.py)
(`uv run totum` and `--sorries`: `ok (21 theorems; resting 11 on assumptions)`, **no
`sorry`**).

This file settles the three sub-lemmas **S2, S3, S4** that
[r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) left open. It
**supersedes** [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md) and
the earlier version of this file. It **corrects** the earlier version's verdict on S2.

* **S2.** The earlier file claimed S2 was *refuted* by the axial family, resting on a named
  `sorry` for "the axial family admits a zero-speed departure". That is an **overclaim**: the
  zero-speed (parabolic) escape in the isosceles family is **not** in the corpus, and the
  corpus itself lists it as the cited, unread Chazy/McGehee fact (`H-exist`). This file proves
  the parts that **are** provable (a new escape family whose limiting speed **tends to zero**,
  the exact monotone quantity, the exact speed formula) and reduces S2 to the **precise**
  open statement "the isosceles family has a zero-speed escape". So S2 is **not decided**;
  it is bypassed by the note-179 route.
* **S3.** Proved. The explicit `C` and clock-order `p` dependence, with the corrected
  exponents planar `C > 2H+5`, spatial `C > 2H+6`.
* **S4.** Proved. The 1 % slack interface between the true `NOHIT` and the reported `hit`.

## Joins made by reading, and sources

No program checks the following; the `.totum.py` checks only exact arithmetic and symbolic
cancellation. Its `given(...)` are analytic steps stated as hypotheses.

* **J1 (S2, reduction).** The spatial isosceles (pair–axis) family is invariant, and its
  reduced equations and gap formulas are those of [c1-b1](c1-b1-isosceles-subspace-invariant-and-rational.md)
  §2 to §5 and [c1-b3](c1-b3-isosceles-u-margin-iff-z-bounded.md) §1. I read both. The
  rotation by `pi` about the axis plus uniqueness of the ODE gives invariance (c1-b1
  Claim 2.1, 2.2).
* **J2 (S2, central force).** The tidal force on the pair is central, so the binary spin
  `S = q x u` is conserved and axial (checked algebraically; the dynamical conclusion is
  c1-b1 §3).
* **J3 (S2, the monotone quantity).** `W = (f/2) zeta'^2 - B/zeta` has
  `W' = B zeta'(1/zeta^2 - zeta/s^3) >= 0` on an outward leg. The algebra is checked here;
  the reading is c1-b3 §6, re-derived.
* **J4 (S2, the escape family).** The identity `(f/2) v_inf^2 = W_inf = W0 + B I`, with
  `I = int_0^inf zeta'(1/zeta^2 - zeta/s^3) dt in [0, 1/zeta0]`, and the limit `zeta'
  -> v_inf` exist. This is the limit argument for a monotone bounded quantity; the algebra
  (`I >= 0`, `I <= 1/zeta0`, `v_inf^2 = 2 mu I`) is checked. Hand.
* **J5 (S2, openness of hyperbolic escape).** The region `{zeta >= Z, W >= delta}` is
  forward-invariant, and membership at one time is open in the initial data. Hand (the same
  refinement as [b4-t-termination-flow-chazy-escape](b4-t-termination-flow-chazy-escape.md) §5).
* **J6 (S3).** Notes 132 §3 (`C > p+3`, planar), 178 (`C > p+4`, space), 131 §2 (a fixed
  order works, and larger orders keep a power margin), 125 §1 (no effective `p` or `R0`)
  as written; [r4-exponent-comparison](r4-exponent-comparison.md) Theorem B (`p >= 2H+2`).
* **J7 (S4, program).** `settled_by` / `any_start` report a `hit` when a squared distance is
  at most `(near*101/100)^2`. I read the header and the `_advance`/`_walk`/`settled_by`
  functions; I did not re-derive the interval arithmetic.
* **J8.** Notes 132, 178, 179, 182 are hand arguments that no program checks; nothing here
  says they are right.

Sources, with read status ("read" = read in this worktree, by me).

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md` | read |
| [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md) | read |
| [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) | read in full |
| [r4-exponent-comparison](r4-exponent-comparison.md), `.totum.py` | read in full |
| [c1-b1](c1-b1-isosceles-subspace-invariant-and-rational.md), [c1-b3](c1-b3-isosceles-u-margin-iff-z-bounded.md) | read in full |
| [c1-b4-isosceles-section-map-and-twist-near-escape](c1-b4-isosceles-section-map-and-twist-near-escape.md) | read (sections 0 to 4.4, 7) |
| [CORE-c1-drift](CORE-c1-drift.md) | read (sections 2 to 4) |
| [b4-r-return-parabolic-rational-locus](b4-r-return-parabolic-rational-locus.md) | read in full |
| [b4-t-termination-flow-chazy-escape](b4-t-termination-flow-chazy-escape.md) | read (sections 2, 5) |
| notes `41`, `132`, `178`, `179`, `182` | read in full |
| `three_bodies/settled_by.totum.py`, `any_start.totum.py` | header and the hit/`_advance`/`_walk` functions read |
| Chazy 1922, McGehee 1974, Marchal-Saari 1976; Hu et al. JEMS 2023 | **quoted, not read.** Named only where the corpus names them |

No float run is used as proof.

## 1. S2. The equal-mass spatial projection `|Proj e_inf|`

Notation. `e = Y/R` is the **outer** unit direction, `S = q x u` the inner binary spin,
`S_hat = S/|S|`. Note 182's `Proj` is the projection onto the plane perpendicular to the
binary axis, so `|Proj e|^2 = 1 - (e . S_hat)^2`, which is `0` exactly when `e` is parallel
to `S` (`the_projection_vanishes_exactly_on_the_axial_direction`). (This `e` is not the inner
eccentricity `e_inf = |A_inf|/kappa` of r1.)

### 1.1 The axial (spatial isosceles) family is exact, and `|Proj e| = 0` identically

Take equal inner masses `m1 = m2 = m`, third mass `m3`, and the spatial isosceles start of
c1-b1 §2 / c1-b3 §1 (read): body 1 at `(rho, z)`, body 2 at `(-rho, z)` (`rho` a plane
vector), body 3 on the axis at `(0,0,z3)`, centre of mass at rest. Write `r = |rho|`,
`zeta = z - z3 = (M/m3) z` with `M = 2m + m3`, `s = sqrt(r^2 + zeta^2)` for the two equal
gaps, `d12 = 2r`. The family is invariant under the rotation by `pi` about the axis plus
uniqueness of the ODE (J1). In it:

* the outer separation is `Y = (0,0,-zeta)`, so `e = +-(0,0,1)`;
* the relative coordinate `q = (2a,2b,0)` and velocity `u = (2p,2q,0)` lie in `z = 0`, so
  `S = q x u` is along `+-z` (`the_binary_spin_is_axial_in_the_axial_family`);
* the net force on body 3 is axial, and the tidal force on the pair is central (checked).

Hence `e . S_hat = +-1` and `|Proj e|^2 = 0` **for all time**. If the inner pair is
non-circular, the limit `e_inf = |A_inf|/kappa > 0` (the r1 condition), and `S_inf != 0`
(r1 §6). So the **axial family is a family of starts on which S2's conclusion fails**, *if*
the family contains a zero-speed departure. That is the whole question, settled in 1.5.

### 1.2 The exact monotone quantity and the escape criterion

In the axial family the outer equation is exact (c1-b3 §1, J1, J2):

    f zeta'' = -B zeta / s^3,     f = 2 m m3 / M,   B = 2 m m3,   s = sqrt(r^2 + zeta^2),

with `B/f = M = 2m + m3`. Define

    W = (f/2) zeta'^2 - B/zeta.

Then `W' = B zeta'(1/zeta^2 - zeta/s^3)`, and `1/zeta^2 - zeta/s^3 >= 0` because `s >= zeta`
(`the_monotone_quantity_is_non_decreasing_on_an_outward_leg`). So **`W` is non-decreasing on
an outward leg** (`zeta' >= 0`). This is exact: no frozen-parameter bracket is needed, unlike
the older file's `Y'' = -(2m+M) Y/R1^3` comparison.

**Escape criterion.** If `W0 := W(0) >= 0` on an outward start, then `W >= 0` for all later
time, so `(f/2) zeta'^2 = W + B/zeta >= B/zeta > 0`; hence `zeta' > 0` for all time and
`zeta -> infinity` (`the_outward_speed_stays_positive_when_the_defect_is_nonnegative`). The
leg never turns. (For `W0 < 0` the orbit can turn around and fall back; c1-b3 §6.)

### 1.3 A new escape family whose limiting speed tends to zero

**Theorem (proved here).** Fix a bound inner start with nonzero pair spin (`c != 0`,
c1-b3 §2), and let `zeta0 > 0` be the initial pair-centre height. Set the outer speed
`zeta'0 = sqrt(2B/(f zeta0)) = sqrt(2M/zeta0)`, the **parabolic Kepler speed**, i.e. `W0 = 0`.
Then for all large `zeta0` the axial start has `E < 0`, `NOHIT`, escapes (`zeta -> infinity`,
`zeta' > 0`), and its limiting speed obeys

    v_inf^2 = 2 M I,     0 <= I <= 1/zeta0,     hence  v_inf^2 <= 2 M / zeta0  ->  0.

*Proof.* `W0 = 0`, so it escapes (1.2). Along the escape `zeta` is strictly increasing, so
change variable to `zeta`:

    W_inf = W0 + B I,    I = int_0^inf zeta'(1/zeta^2 - zeta/s^3) dt
                         = int_{zeta0}^inf (1/zeta^2 - zeta/s^3) d zeta,

and `(f/2) v_inf^2 = W_inf = B I`, so `v_inf^2 = (2/f) B I = 2 M I`
(`the_limiting_speed_squared_equals_two_mu_times_the_defect_integral`). The integrand lies in
`[0, 1/zeta^2]` (`the_speed_defect_integrand_is_between_zero_and_one_over_zeta_squared`),
so `0 <= I <= int_{zeta0}^inf d zeta / zeta^2 = 1/zeta0`, giving `v_inf^2 <= 2 M / zeta0`
(`the_parabolic_family_limiting_speed_squared_is_at_most_two_mu_over_zeta0`). *`E < 0`:*
`E = E_pair + W + B(1/zeta - 1/s) = E_pair + B r^2/(zeta s (zeta+s))` at `t = 0` with
`W = 0`, which is `< 0` for `zeta0` large because `E_pair < 0` and the second term `-> 0`.
*`NOHIT`:* c1-b3 §2 (2b) gives `r >= c^2/(4 m Pi) > 0` for all time, so `d12 = 2r` and
`s >= r` stay above the floor. ∎ (J4.)

So the axial family contains starts with `E < 0`, `NOHIT`, an escape, and limiting speed
**arbitrarily close to zero**. This strictly strengthens the older file, which asserted the
limiting speed was zero by a bare continuity appeal. It is **not** the exact-zero statement.

### 1.4 Hyperbolic escape is an open condition

The region `G = {zeta >= Z, W >= delta}` (with `Z >= r_max`, `delta > 0`) is
forward-invariant: in `G`, `zeta' > 0` and `W' >= 0`, so both inequalities persist, and the
orbit escapes with `lim W >= delta`, i.e. `v_inf^2 >= 2 delta / f > 0`. Membership in `G` at
one time is open in the initial data (continuous dependence). So the **positive-speed isosceles
escapes form an open set** (J5; the same refinement as b4-t-termination-flow-chazy-escape §5,
which proves it for the general far body). Consequently the **infimum of escape speeds over a
connected family of starts is not attained by a positive-speed escape**: a threshold start is
either a returner or a zero-speed escape.

### 1.5 The exact speed formula and the precise obstruction

From 1.3, the exact relation for any escaper from height `zeta0` and initial defect `W0` is

    (f/2) v_inf^2 = W0 + B I(W0, zeta0),     0 <= I(W0, zeta0) <= 1/zeta0.

A **zero-speed escape** (`v_inf = 0`) is therefore exactly a solution of the scalar equation

    (E)   W0 = - B I(W0, zeta0)  <  0,   with the orbit escaping.

By 1.3, large `zeta0` with `W0 = 0` gives `(f/2) v_inf^2 = B I in (0, B/zeta0]` — **positive**
but tending to `0`; by 1.4, the set of hyperbolic (positive-speed) escapers is open, so `(E)`
is **not** supplied by either. Equation `(E)` is the exact, decidable-shape frontier.

**Obstruction (precise, and corrects the earlier `sorry`).** The corpus does **not** prove
that `(E)` has a solution, i.e. it does not prove that the isosceles family has a zero-speed
escape:

* [c1-b3](c1-b3-isosceles-u-margin-iff-z-bounded.md) §6 and
  [c1-b4](c1-b4-isosceles-section-map-and-twist-near-escape.md) Theorem B construct only
  **hyperbolic** (positive-speed) isosceles escapes at `kappa = varpi^2 |E| < 1/4`, with the
  limiting speed bounded below.
* [c1-b4](c1-b4-isosceles-section-map-and-twist-near-escape.md) §4.3 and §7 state explicitly
  that `kappa = 1/4` (the parabolic, critical level) *"is not decided here; parabolic escape
  is not excluded"*.
* [b4-r-return-parabolic-rational-locus](b4-r-return-parabolic-rational-locus.md) §3.1 records
  the general existence of a zero-speed departure as `H-exist`, the **cited and NOT read**
  Chazy 1922 / McGehee 1974 existence, and proves it nowhere; §4.3 leaves even the decoupled
  arithmetic open.

So `(E)` is **exactly** `H-exist` restricted to the spatial isosceles family. The earlier
file's one `sorry` was not a bespoke gap: it is the corpus's own named-open/cited fact,
dressed up as an appeal to "continuity of the flow in the initial data". The honest status of
S2 is therefore **not decided**, not *refuted*.

### 1.6 Verdict on S2

Two readings, both honest:

1. **Conditional refutation.** If the isosceles parabolic escape exists (Chazy/McGehee
   `H-exist`, cited and standard but **not read**, `(E)`) with a **non-circular** inner pair
   (so the r1 condition `e_inf > 0` holds, 1.1), then the axial family realises a
   start with `E < 0`, `NOHIT`, a zero-speed departure, `e_inf > 0`, and `|Proj e_inf| = 0`.
   Then S2 is **false**, and note 182's spatial route for equal masses has a genuine gap at
   the radial corner `e || S`. This is what the earlier file asserted, minus the false
   claim that it was proved.
2. **Node R does not need S2.** The primary route is note 178 **with note 179**: 179 states
   its first-leg result for equal inner masses in plane and space **with no restriction on
   direction** (read; the audit leaves `r2-g6-r-note179-sec3-4-…` §7 confirm "no direction
   restriction", and the sec5 leaf records the 126 projection condition as **dropped**). So
   the 179 route covers the axial case and every direction **without** `|Proj e|`. Its
   dependencies are Theorem T's FL-eq, SP and G131, not S2.

Either way the residual for S2 is: "the isosceles family has a **non-circular** zero-speed
escape" (non-circular so that `e_inf > 0`, the r1 condition; a circular escape would not meet
that hypothesis and would not touch S2), the precise `H-exist`, and it is **not** resolved
here. No node closes on it.

## 2. S3. The explicit dependence of `C` and `p`

The exclusion has the shape: for each fixed `eta, H, D` there are `C > 1`, `R0` such that
every integer-radius record `X(R)`, `R >= R0`, is farther than `R^(-C)` from every real
algebraic tuple of entry degree `<= D` and height `<= R^H`, provided `M >= R^C` and the
eccentricity condition (2). The constants enter as follows (J6).

* **The clock order `p`.** `p = p(H, D, masses, E, L, d, eta)`, the order at which the
  truncated clock `J_p` beats the drift error through FL-eq, whose height bound is
  `B = B(H, D)`. Note 125 §1 proves such a `p` exists but gives **no effective value**;
  note 131 §2 says any larger fixed order keeps a power margin. `p` is fixed,
  orbit-dependent and ineffective.
* **The exponent `C`.** Planar (note 132 §3): `C > p + 3`. Spatial (note 178): `C > p + 4`
  (`a_space_exponent_above_p_plus_four_also_exceeds_p_plus_three`).
* **`H`-growth.** r4 Theorem B: `p >= 2H + 2`. Then `C > p + 3 >= 2H + 5` **(planar)** and
  `C > p + 4 >= 2H + 6` **(spatial)** (`the_planar_exponent_exceeds_twice_the_height_by_five`,
  `the_space_exponent_exceeds_twice_the_height_by_six`). This is the value the earlier
  `b4-r-return-later-crossing-joins` got wrong (it wrote planar `2H+4`, spatial `2H+5`).
* **Small eccentricity (note 182).** With eccentricity `R^(-1/2-delta)` the margin scales to
  order `R^(-H-1/2-delta)`, so `p >= 2H+3+2 delta`, planar `C > 2H+6+2 delta`
  (`a_smaller_eccentricity_raises_the_planar_order`), spatial `C > 2H+7+2 delta`.
* **The other inputs.** `D` enters through `B` and hence `p`; `E` through `lambda = -2E/n`;
  `L` through the outer-spin bound of r1; `d` through the floor and the inner lower bound
  `S_inf^2 >= kappa d^3/a^2`; `eta` through condition (2); masses through `m, n, f, K`. No
  dependence can lower the `H`-growth (`the_orbit_exponent_carries_all_the_orbits_data`,
  `the_clock_order_is_ineffective_in_the_notes`).

**Result of S3.** `C = C(H, D, E, L, d, eta, masses)` is orbit-dependent and **ineffective**;
`C > p + 4 > p + 3`; the proved lower bound is planar `C > 2H+5`, spatial `C > 2H+6`
(small eccentricity `2H+6+2 delta` planar). This answers r2's flag.

## 3. S4. The true `NOHIT` predicate against the reported `hit` answer

`settled_by.what_happens_to` and `any_start` report **A (hit)** when a squared distance is at
most `(near*101/100)^2`, i.e. a distance at most `near*101/100`
(`the_program_hit_threshold_is_one_percent_above_the_size`). The "give or take 1 %".

**(a) Program -> orbit.** A reported `hit` at size `near` means a true distance was at most
`near*101/100` (`a_reported_hit_is_a_true_near_pass_with_one_percent_slack`). This holds only
if the walk is sound (J7: `_no_nearer_than` misses no moment within `near`; the solver bounds
hold the true state). So a reported `hit` can **falsify** `NOHIT(near)`, but only with the 1 %
slack: the answer is sound, not exact.

**(b) Orbit -> program (the direction node R uses).** `NOHIT` at floor `d` means every true
distance exceeds `d` for all time. Run the program at size `n = d*100/101`; its threshold is
`n*101/100 = d`, so a reported hit would need a true distance at most `d`, contradicting
`NOHIT` (`a_floor_of_d_makes_the_program_silent_at_the_matching_size`). At the program's own
size `d` the floor it needs is `1.01 d`; r2's "taking `0.99 d` would be safe" is this
rescaling.

**(c) Finite prefixes.** `settled_by` returns C only when no sampled pair came within `near`
before the horizon `T`; that is a floor on `[0,T]` alone. A timeout returns nothing
(`a_finite_prefix_gives_a_floor_only_until_its_horizon`). The reported hit time is the end of
a step, hence later than the true first within-margin moment
(`every_hit_is_reported_at_the_first_sampled_moment_after_the_true_one`). So **a finite prefix
never proves `NOHIT`**; only the for-ever questions `stay`/`leaves` do, and they are separate
(J7).

**Result of S4.** A reported `hit` is a true near pass at most `1.01` times the size (sound,
given the walk); `NOHIT` at floor `d` gives silence at size `d/1.01`; silence up to a finite
horizon, or a timeout, does not give `NOHIT`. For a program-originated start fed into the
arithmetic exclusion one either rescales the size to `d/1.01` or carries the factor `1.01`
into the floor, and one needs a **for ever** verdict.

## 4. What is shown, and what is not

Shown in the program (exact): the projection identity; the axial family's axial force,
central tidal force, axial spin and axial outer direction; the monotone quantity and its
sign; the escape criterion; the integrand bounds `[0, 1/zeta^2]`; the speed formula
`v_inf^2 = 2 M I` and its bound `2 M / zeta0`; the S3 exponent arithmetic; the S4 slack
arithmetic. **No `sorry`.**

Shown by hand (J1 to J5): the isosceles reduction; the exact outer equation; the limit
`zeta' -> v_inf`; the integral identity `(f/2) v_inf^2 = W0 + B I`; openness of hyperbolic
escape; `E < 0` and `NOHIT` for the family of 1.3.

Not shown, and not claimed:

* that the isosceles family has a **non-circular** (so `e_inf > 0`) **zero-speed** escape,
  i.e. that equation `(E)` has such a solution. This is exactly the cited `H-exist`
  (Chazy/McGehee, not read). **This is the obstruction, not a `sorry`.**
* that notes 132, 178, 179, 182 are true (they are hand arguments, J8);
* that r4 Theorem B's two named steps hold
  (`j_p_has_a_zero_in_the_family`, `j_p_is_lipschitz_in_the_four_numbers`): the `H`-growth
  `p >= 2H + 2`, and so `C > 2H + 5` (planar) / `2H + 6` (spatial), is conditional on them
  ([r4-exponent-comparison](r4-exponent-comparison.md) §3, J6);
* the soundness joins of `settled_by` (J7);
* Theorem T of the sec5 leaf, conditional on FL-eq, SP, G131;
* an effective `C` or `p`;
* `(AP)` or any height bound on records (`r4`, unchanged).

## 5. Effect on node R

The later-crossing hypothesis record after S2/S3/S4:

| ID | Available? | How / why not |
| --- | --- | --- |
| `E` algebraic (degree `<= 8`); `L` rational | yes | fixed by the integrals (r2 correction 1). |
| masses positive rational; unequal for 132/178 | yes | equal case by note 179, not by note 182. |
| floor for all future time | yes, with slack | `NOHIT` gives `d`; the program join has 1 % slack (S4). |
| fixed nearest pair, one visit | yes | note 41 §1; `R` strictly increasing on the tail. |
| condition (2), `eta = e_inf/2` | yes | `r1(c)`'s inner `e_inf > 0` (r2 §3). |
| `M >= R^C` (`M = infinity` on departure) | yes | free on a departure. |
| `C > p+4 > p+3` | yes, ineffective | S3; planar `2H+5`, spatial `2H+6`. |
| `\|Proj e\| > 0` (S2) | **not needed** | the 179 route has no direction restriction; the 182 route needs it and it is not decided (the axial family, 1.5). |
| the exclusion *conclusion* (low-height records) | **no** | needs a source of approximate low-height records; `r4` `(AP)` or a height bound. |

**Conclusion.** S3 and S4 are settled. Every later-crossing *hypothesis* is available on the
note-178 + note-179 route, given the cited notes and joins. S2 is **reduced** to the exact
scalar equation `(E)`, which is the cited `H-exist` and not in the corpus; and the main route
does not need it. What remains open is the exclusion **conclusion** itself (`r4`), and the
isosceles parabolic existence `(E)`. No node closes here.

## 6. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run totum three_bodies/leaves/b4-r-return-r2-sublemmas.totum.py
uv run totum --sorries three_bodies/leaves/b4-r-return-r2-sublemmas.totum.py
```

Recorded exactly:

```text
three_bodies/leaves/b4-r-return-r2-sublemmas.totum.py: ok (21 theorems; resting 11 on assumptions)
three_bodies/leaves/b4-r-return-r2-sublemmas.totum.py: ok (21 theorems; resting 11 on assumptions)
```

`--sorries` lists **none**. The 11 "assumptions" are the `given(...)` hypotheses.
`uv run ruff check` and `uv run ruff format --check` on the program both pass (the program was
reformatted to satisfy them; no theorem or claim changed). The
general-theorem check `--sorries three_bodies/general_theorem.totum.py` was not run: no file
there was changed. No node closes.
