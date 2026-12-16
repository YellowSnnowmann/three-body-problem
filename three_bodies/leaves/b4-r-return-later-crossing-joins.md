# b4-r-return-later-crossing-joins

Node R (also M0). Residual `r-return-r10`. Kind: reduction. Program:
[b4-r-return-later-crossing-joins.totum.py](b4-r-return-later-crossing-joins.totum.py)
(`uv run totum` and `--sorries`: `ok (14 theorems; resting 6 on assumptions)`, no `sorry`).

This file closes the three open sub-lemmas **S2, S3, S4** that
[r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) left open
(the fourth, S1, is closed in
[r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md); S5 is the
note-179 audit). It attacks the lemma as stated, not an easier neighbour:

* **S2.** For spatial equal inner masses, `|Proj e_inf| > 0`. I prove this is **false
  in general** by the axial configuration, and show the *audited* note-179 route
  covers the spatial equal-mass case without note 182.
* **S3.** The explicit dependence of `C` and the clock order `p` on
  `H, D, E, L, d, eta, masses` and the comparison/spin floors.
* **S4.** The join between the true `NOHIT` predicate and the reported `hit` answer,
  including the 1% slack and every finite-prefix limitation.

## Status

**proved-conditional / reduced.** S2 is closed as a reduction: the general claim is
refuted, the alternative route is identified and its dependencies are named. S3 is
derived explicitly; the existence of `p` is a cited fact, and `p` is ineffective.
S4 is proved as arithmetic; the soundness of the walk rests on the hand joins of
`settled_by`. No step is a `sorry`, but several are joins made only by reading
(listed below), so this is **not** strict closure.

`status=proved` and `strict_closed=true` would require every step shown with no
`sorry`, no read-only join and no open reduction. That is false here.

## Joins made by reading, and sources

No program checks the following. The `.totum.py` checks only exact arithmetic and
symbolic cancellation; the six `given(...)` are analytic steps stated as hypotheses.

* **J1.** The dynamical preservation in S2: the rotation by `pi` about the `z`-axis is
  a symmetry of the Newton flow, so invariant initial data gives an invariant motion.
  This is uniqueness for the ODE plus symmetry. Hand join.
* **J2.** The hypothesis record of S3: notes 132 §3 ("`C > p+3`", planar), note 178
  ("`C > p+4`", space), note 131 §2 (a fixed order `p` exists), note 125 §1 (no
  effective `p`). Read; the estimates are not re-derived.
* **J3.** S4: the soundness joins of `settled_by.totum.py` — that `_one` keeps the true
  motion inside its bounds, that `_no_nearer_than` misses no moment within `near`, and
  that a reported A (the margin `near * 101/100`) is a true near pass. The file states
  these as hand joins and two `sorry`s of its own. I read the header and the relevant
  functions; I did not re-derive the interval arithmetic.
* **J4.** The transfer from later crossings to the arithmetic obstruction is
  Theorem T of
  [r2-g6-r-note179-sec5-descent-and-transfer-to-178](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md),
  conditional on its FL-eq, SP and G131. I take it as given.
* **J5.** Notes 132, 178, 179, 182 are hand proofs. Nothing here says they are right.

Sources, with read status ("read" = read in this worktree, by me).

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read |
| [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md) | read in full |
| [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) | read in full |
| [r4-exponent-comparison](r4-exponent-comparison.md) and its `.totum.py` | read |
| [b4-a-admission-later-section-constants](b4-a-admission-later-section-constants.md) | read in full |
| [r2-g6-r-note179-sec1-2-two-residues](r2-g6-r-note179-sec1-2-two-residues.md) | read in full |
| [r2-g6-r-note179-sec3-4-constant-point-powers](r2-g6-r-note179-sec3-4-constant-point-powers.md) | read in full |
| [r2-g6-r-note179-sec5-descent-and-transfer-to-178](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md) | read in full |
| `notes/179-b-axis-trace.md`, `132-b-integer-crossings.md`, `178-b-space-record.md`, `182-b-small-spin-transition.md` | read in full |
| `notes/131-b-clock-certificates.md`, `125-b-exterior-descent.md`, `41-b-matched-limits.md` | read in full |
| `three_bodies/any_start.totum.py`, `three_bodies/settled_by.totum.py` | header and the hit/`_advance` functions read |
| notes 124, 126, 127, 128, 177, 180, 181, 123, 16 | **not read.** Used only as quoted inside 125/131/132/178/179/182. Nothing rests on them beyond what those notes say. |
| Sutherland (Hasse, torsion, Chebotarev), Banach | quoted, **not read**; named inside notes 179 and the audit leaves. |

No float run is used as proof.

## 1. S2. The equal-mass spatial projection

### 1.1 The claim, and why it is not implied

Note 182 (space) asks for the extra condition `|Proj e| >= eta`, `Proj` the projection
onto the instantaneous binary plane. By note 178 the binary axis is `s_hat = s/|s|`,
`s = q x u`, and `|Proj e|^2 = 1 - (e . s_hat)^2`. It vanishes exactly when the
outward direction `e` is parallel to the binary axis. `e_inf > 0` (r1(c)) fixes the
limit of `A`, hence of `e`; it says nothing about the direction of `e_inf` relative to
`s_inf`. So the general claim "`|Proj e_inf| > 0` for spatial equal masses" is not a
consequence of the other hypotheses. The algebraic identity is
`the_projection_vanishes_exactly_on_the_axial_direction`.

### 1.2 The axial configuration: `|Proj e| = 0` is dynamically consistent

Take equal inner masses `m1 = m2 = m`. Put the pair symmetric about the origin in the
plane `z = 0`, and the third body on the `z`-axis:

```
x1 = (-a, -b, zeta),  v1 = (-alpha, -beta, w),
x2 = ( a,  b, zeta),  v2 = ( alpha,  beta, w),
x3 = ( 0,  0, c),     v3 = (0, 0, gamma).
```

(The pair's height `zeta` is shared; the pair may drift in `z`.) Three facts, checked
symbolically in the program:

* **Force on body 3 is axial.** `x3 - x1 = (-a,-b,c-...)` and `x3 - x2 = (a,b,c-...)`
  have equal length, so with `w = 1/R^3` the net force
  `-m[ (x3-x1)/R^3 + (x3-x2)/R^3 ]` has `x`- and `y`-components `-m(-a w + a w) = 0`
  and `-m(-b w + b w) = 0`
  (`the_net_force_on_the_third_body_is_axial_in_the_axial_configuration`). So the
  third body stays on the `z`-axis.
* **The binary spin is axial.** `q = x2 - x1 = (2a,2b,0)`, `u = q' = (2p,2q,0)`, both
  in the plane `z = 0`, so `s = q x u = (0,0,4(ap-bq))` is along `z`
  (`the_binary_spin_is_axial_in_the_axial_configuration`).
* **`e` is axial.** The pair's barycentre is on the `z`-axis (by `x2 = -x1`), so
  `e = x3/|x3| = +-(0,0,1)`.

Hence `e` is parallel to `s` at every time, and `|Proj e| = 0`
(`the_axial_projection_stays_zero_for_all_time`). The configuration is invariant under
the rotation by `pi` about the `z`-axis (`x1 <-> x2`, `v1 <-> v2`, `x3, v3` fixed), so
by uniqueness of the flow the motion stays in it (J1). This is an **invariant
submanifold on which `Proj e` vanishes identically**, so nothing in the general setup
forces `|Proj e_inf| > 0`. It is exactly the "radial corner" (`rho = 0`) that note
179 §2 treats and that note 128 does not reach.

**What is and is not claimed.** I claim the parallel case is dynamically realizable as
an invariant family; I do **not** claim a *zero-speed parabolic departure*
(`R -> infinity`, `R' -> 0`, `E < 0`, `NOHIT`) actually occurs on it. Existence of
such a departure is Chazy's class, named in r1 §7 but not proved there. The point for
node R is only that the hypothesis `|Proj e_inf| > 0` cannot be assumed.

### 1.3 The proved alternative: the audited note-179 route, without note 182

Note 182's `|Proj e| >= eta` is needed only by the **182** route. Note 178 says note
179 "gives an argument to include equal masses", and note 179 states its first-leg
result for equal inner masses **in the plane and in space, with no restriction on
direction**. The three audit leaves
[r2-g6-r-note179-sec1-2-…](r2-g6-r-note179-sec1-2-two-residues.md),
[…sec3-4-…](r2-g6-r-note179-sec3-4-constant-point-powers.md),
[…sec5-…](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md) check note 179 line by
line: sections 1-2 (the trace argument, four repairs, three quoted theorems),
sections 3-4 (every coefficient re-derived; no division by `m1 - m2`; the six germs
independent for `p > 29`), and section 5 (the descent and the transfer). They find no
direction condition and no use of `|Proj e|`. So the 179 route covers the axial case
(and every direction) **without** note 182.

**Result of S2.** The claim `|Proj e_inf| > 0` is refuted in general by the axial
configuration; the note-182 spatial route has a genuine gap (its extra input is not
supplied); the note-179 route is the proved alternative, and it does not use that
input. The dependency of the alternative is Theorem T of the sec5 leaf, which is
conditional on FL-eq, SP and G131 (J4). The exact failed case is: **spatial equal
masses, `|Proj e_inf| = 0` (the axial/radial corner), under the 182 route.** Its
proved alternative is the 179 route.

## 2. S3. The explicit dependence of `C` and `p`

The exclusion of note 132/178 has the shape: for each fixed `eta, H, D` there are
`C > 1` and `R0` such that every integer-radius record `X(R)`, `R >= R0`, is farther
than `R^(-C)` from every real algebraic tuple of entry degree at most `D` and height
at most `R^H`, provided `M >= R^C` and the eccentricity condition (2). The constants
enter as follows (all from the notes, J2).

* **The clock order `p`.** `p = p(H, D, masses, E, L, d, eta)`. It is the order at
  which the truncated clock `J_p` beats the drift error, through the first-leg
  interface FL-eq, whose height bound is `B = B(H, D)`. Note 125 §1: the descent
  proves such a `p` exists but gives **no effective value** ("No effective `p` or `R0`
  is obtained"). Note 131 §2: at any order above the first working one the margin
  survives, so `p` is not minimal. So `p` is a fixed, orbit-dependent, ineffective
  number.
* **The exponent `C`.** Note 132 §3 (plane) needs `C > p + 3`; note 178 (space) needs
  `C > p + 4`; one `C >= p + 4` serves both
  (`a_space_exponent_above_p_plus_four_also_exceeds_p_plus_three`).
* **`H`-growth.** r4 Theorem B: a Lipschitz first-leg test with a zero in the family
  has margin at most of order `R^-H` at height `R^H`; compared with `error_p >= c0
  R^-((p-2)/2)` this needs `(p-2)/2 >= H`, i.e. `p >= 2H + 2`, and then
  `C > 2H + 5` (`the_orbit_exponent_exceeds_twice_the_height_by_more_than_five`).
  With note 182's `R^(-1/2-delta)` eccentricity the order rises to `p >= 2H + 3 +
  2 delta`, so `C > 2H + 6 + 2 delta`
  (`a_smaller_eccentricity_raises_the_needed_exponent`). `C` grows at least linearly
  in `H`, and faster for small eccentricity.
* **The other inputs.** `D` enters through `B` and hence `p`; `E` through the
  normalized `lambda = -2E/n` (fixed, positive) and the r1 constants `c2, c_J, V0`;
  `L` through the outer-spin bound `H` of r1 (1.1); `d` through the floor, `V0` and
  the inner lower bound `s_inf^2 >= kappa d^3/a^2`; `eta` through condition (2); the
  masses through `m, n, f, K`. The **comparison floor** (a smaller fixed rational
  floor used in the comparison theorem) and the **spin slack** enter only through `p`
  and `R0` and the r1 constants; since `lambda` is fixed and positive, the spin slack
  is strict. No dependence among these can lower the `H`-growth
  (`the_orbit_exponent_carries_all_the_orbits_data`,
  `the_clock_order_is_ineffective_in_the_notes`).

**Result of S3.** `C = C(H, D, E, L, d, eta, masses)` is orbit-dependent, not universal;
`p = p(H, D, masses, E, L, d, eta)`; `C > p + 4 > p + 3`; and the proved lower bound is
`C > 2H + 5` (plane: `2H + 4`; small eccentricity: `2H + 6 + 2 delta`). The value of
`C` is ineffective. r2's flag "I did not check how `p` depends on `H` and `D`" is now
answered: through `B = B(H,D)` and the margin comparison, growing at least linearly in
`H`.

## 3. S4. The true `NOHIT` predicate against the reported `hit` answer

`any_start.what_happens_to` and `settled_by.settled_by` report **A (hit)** when a
squared distance is at most `(near * 101/100)^2`, i.e. a distance at most
`near * 101/100` (`the_program_hit_threshold_is_one_percent_above_the_size`). The
"give or take 1%".

**(a) Soundness (program -> orbit).** A reported `hit` at size `near` means some true
distance was at most `near * 101/100`
(`a_reported_hit_is_a_true_near_pass_with_one_percent_slack`). This is true only if the
walk is sound: `_no_nearer_than` misses no moment within `near`, and the solver bounds
hold the true state. Those are the hand joins of `settled_by` (its own two `sorry`s and
its header), J3. So the program can **falsify** `NOHIT`, but only with the 1% slack: the
reported answer is not exact.

**(b) The converse used by node R (orbit -> program).** `NOHIT` at floor `d` means every
true distance is greater than `d` for all time. Run the program at size
`n = d * 100/101`; its threshold is `n * 101/100 = d`, so a reported hit would need a
true distance at most `d`, contradicting `NOHIT`. Hence the program reports no hit
(`a_floor_of_d_makes_the_program_silent_at_the_matching_size`). Equivalently, at the
program's own size `d` the floor it needs is `1.01 d`. The r2 remark "taking `0.99 d`
would be safe" is exactly this rescaling.

**(c) Finite prefixes.** `settled_by` returns C only when no sampled pair came within
`near` before the horizon `T`; that is a floor on `[0, T]` alone. `C` "says nothing
about what comes after `T`". A timeout (`budget`) returns nothing. The reported hit
time is the end of a step, so a little later than the true first within-margin moment
(`every_hit_is_reported_at_the_first_sampled_moment_after_the_true_one`); the time is
rounded down by less than `2^-64` of itself. So **a finite prefix never proves
`NOHIT`**; only the exact tree questions `stay`/`leaves` (for ever) do, and they are
separate from the run (J3).

**Result of S4.** The exact interface is: a reported `hit` is a true near pass at most
`1.01` times the size (sound, given the walk); `NOHIT` at floor `d` gives silence at size
`d/1.01`; silence up to a finite horizon, or a timeout, does **not** give `NOHIT`. For a
program-originated start that is fed into the arithmetic exclusion, one must either
rescale the size to `d/1.01` or carry the factor `1.01` into the floor, and one must
have a *for ever* verdict, not a finite run.

## 4. The later-crossing hypothesis record: available, or the failed case

The record is the table of [b4-a-admission-later-section-constants](b4-a-admission-later-section-constants.md)
§1. Status after S2/S3/S4:

| ID | Available? | How / why not |
| --- | --- | --- |
| H-field (`E` algebraic, degree <= 8) | yes | fixed by the integrals; r2 §"corrected" (1). |
| H-L (`L` rational / `|L|^2` rational) | yes | fixed by the integrals. |
| H-masses (positive rational; unequal for 132/178) | yes | equal case by note 179 (S2). |
| H-floor (positive floor for all future time) | yes, with slack | `NOHIT` gives `d`; the program join has 1% slack (S4). |
| H-visit (fixed nearest pair, one visit, one max) | yes | note 41 §1; holds on the whole tail since `R` is strictly increasing. |
| H-eta (condition (2), `eta = e_inf/2`) | yes | r1(c)'s `e_inf > 0` via r2 §3. |
| H-M (`M >= R^C`; `M = infinity` on departure) | yes | free on a departure. |
| H-C (`C > p+4 > p+3`) | yes, ineffective | S3; `C > 2H + 5`. |
| H-lowness (the exclusion conclusion) | **no** | needs a source of approximate low-height records; the notes give none (r4 §5, `(AP)`). |

**Conclusion.** Every later-crossing *hypothesis* is available, given the cited notes
and the named joins. The one thing that is **not** available is the exclusion
**conclusion** H-lowness itself: it is the open reduction r4 (`(AP)`, or a height bound
on records, or a test of a different shape). S2 removed one would-be extra input (the
182 projection); S3 made the constants explicit; S4 fixed the program-to-orbit read
join. No node closes here.

## 5. What is shown, and what is not

Shown (in the program, exact):

* `|Proj e|^2 = 1 - (e . s_hat)^2`, vanishing iff `e` parallel `s_hat`;
* the axial configuration: axial net force on body 3, axial binary spin, axial `e`, so
  `Proj e = 0`;
* the 1% slack: the threshold, the floor-to-silence rescaling `d * 100/101 -> d`, the
  soundness direction, the finite-prefix horizon, the reported-time lag;
* the exponent bookkeeping `C > p+4 > p+3`, `p >= 2H+2 => C > 2H+5`, and the
  small-eccentricity variant.

Not shown, and not claimed:

* that a zero-speed parabolic departure actually occurs on the axial configuration;
* that notes 132, 178, 179, 182 are true (they are hand proofs);
* the soundness joins of `settled_by` (hand joins / its own `sorry`s), J3;
* Theorem T of the sec5 leaf, conditional on FL-eq, SP and G131, J4;
* an effective `C` or `p`;
* `(AP)` or any height bound on records (r4).

`status`: **proved-conditional / reduced**. `strict_closed`: **false** — read-only
joins J1-J5 and the cited hand proofs remain.

## 6. Checks run

```sh
uv run totum three_bodies/leaves/b4-r-return-later-crossing-joins.totum.py
uv run totum --sorries three_bodies/leaves/b4-r-return-later-crossing-joins.totum.py
```

Recorded exactly: `ok (14 theorems; resting 6 on assumptions)` for both; **no `sorry`**.
The 6 "assumptions" are the `given(...)` hypotheses of S3/S4. The general-theorem check
`--sorries three_bodies/general_theorem.totum.py` was not run: no file there was changed.
No node closes.
