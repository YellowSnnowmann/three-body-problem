# b4-a-admission-later-crossing-hypotheses

Node A (admission) and node R. Residual **a-admission-r15** (the later-crossing
hypotheses of notes 132 / 178 / 179 / 182). Kind: reduction, with the exact
arithmetic cores mechanised. Program:
[b4-a-admission-later-crossing-hypotheses.chem.py](b4-a-admission-later-crossing-hypotheses.chem.py)
(`uv run chemlean`: `ok (22 theorems; resting 13 on assumptions)`; `--sorries`: the
same, **no `sorry`**). Second pass.

This is the admission-side continuation of
[r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md). It proves
the actual hypotheses required at every later crossing from the start data, settles
S1 to S5, and says exactly where a step rests on note 179 or on the S2 projection.

## What this pass adds

The first pass left four open items (H-lowness, S3's ineffective `p`, S5's note-179
audit, S2's departure existence) and one imprecision. This pass makes three moves
and reports the rest as precise obstructions.

1. **The osculating eccentricity identity is proved for all `q,u`** (Part 2 of the
   program). Its limit form on a zero-speed departure is **exact**:
   `eps_inf^2 = 1 - 2|E| s_inf^2 / (n kappa^2)`. So the notes' abstract
   `eps_inf > 0` becomes an **exact inequality on the single limit `s_inf`**:
   `eps_inf > 0` iff `s_inf^2 < n kappa^2 / (2|E|)`, and `eps_inf >= eta` iff
   `s_inf^2 <= n kappa^2 (1 - eta^2) / (2|E|)`. This is new; the first pass used
   the abstract hypothesis only.
2. **A CORRECTION to the exponent.** Note 178 (space) needs `C > p+4` **strictly**
   and note 132 (plane) needs `C > p+3` strictly, so a single integer exponent is
   `C = p+5`, not `p+4`. The first pass wrote "`C = p+4`", which does not exceed
   `p+4` and so fails the spatial bound. The sibling
   [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md) carries
   the same off-by-one ("one `C >= p+4` serves both"); it needs the same fix.
3. **The axial family conserves the spin** (Part E of the program): on the equal-mass
   axial configuration `L_3 = n s_3` at every time, so `|s|` is **constant**, and the
   projection `|Proj e|` vanishes identically. This strengthens the S2 refutation:
   the axial family has constant eccentricity `eps_inf^2 = 1 + 2E(L_3/n)^2/(n kappa^2)`,
   which can be made positive, so `eps_inf > 0` and `|Proj e| = 0` coexist **on a
   family with constant positive eccentricity**, not only at a single state.

## Status

**proved-conditional / reduced.** The hypothesis record is complete and the
corrections are proved. S1 is closed by a sibling leaf (proved-conditional), S2 is
settled by showing the projection is not implied and can fail, plus the named
alternative route, S3 is derived explicitly with the corrected constant, S4 is
proved as exact arithmetic with a named soundness join, and S5 is a first audit of
note 179. No step is a `sorry`, but several are joins made only by reading (the
notes are hand proofs), so this is **not** strict closure.

`status=proved` and `strict_closed=true` would require every step shown with no
`sorry`, no read-only join and no open reduction. That is false here and is reported
false.

## Joins made by reading, and sources

No program checks the following. The `.chem.py` checks exact rational and
multiquadratic arithmetic, finite sign/root tests, and the Part-B osculating identity
by unknowns; the thirteen `given(...)` are analytic or dynamical steps stated as
hypotheses.

* **J1 (a1).** Distinct squarefree radicals are Q-linearly independent. Hand proof in
  [a1-sqrt-independence](a1-sqrt-independence.md). Used for the d-form zero test.
* **J2 (a3).** Polynomials in inverse distances are exact elements of the
  multiquadratic field K; the d-form algorithm is exact. Hand proof in
  [a3-multiquad-reduction](a3-multiquad-reduction.md).
* **J3.** Notes 41, 132, 178, 179, 182 are hand proofs; r1's joins J1 to J4 are hand
  joins. Read; not re-derived beyond the scalar cores.
* **J4 (S1).** The spin slack on a one-sided infinite leg: note 132 section 1's
  compactness argument. Closed by
  [r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md) (its own
  two `sorry`s).
* **J5 (S5).** Note 179's external inputs (Hasse's bound, the action on torsion,
  Chebotarev) are quoted, not read. Nothing here rests on their proofs; the
  dependency is named.
* **J6 (S4).** The soundness of `settled_by` (interval arithmetic, its own two
  `sorry`s) is a hand join. The arithmetic of the 1% threshold is checked here.
* **J7 (S3).** `p` (the clock order) is ineffective in note 131 section 3 ("the bound
  is unknown"); note 125 is **not read**. Only the relation of `C` to `p` is checked.
* **J8 (Part C).** The outer relative energy of a zero-speed departure tends to
  zero (its kinetic part because `|V| -> 0`, its potential part because
  `R -> infinity` with `q` bounded), so the total energy `E` equals the limiting
  inner energy `n h_inf`, i.e. the limiting specific energy is `h_inf = E/n`.
  Standard; the limit's existence is note 41 section 2.
* **J9 (S2).** The axial family is invariant: the rotation by `pi` about the `z`-axis
  is a symmetry of the Newton flow and its fixed set is exactly the family (pair
  mirror-symmetric in `z = 0`, third body on the axis), so by uniqueness the motion
  stays in it. The program checks only the algebraic relations at one time
  (`s` axial, `h_3 = 0`, `L_3 = n s_3`).

Sources, with read status ("read" = read in this worktree, by me).

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read |
| [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) | read in full |
| [b4-a-admission-later-section-constants](b4-a-admission-later-section-constants.md) (sibling, r15 + r31) | read in full |
| [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md) (sibling, S2/S3/S4) | read in full |
| [r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md) (S1) | read in full |
| [b4-r-return-equal-mass-transfer](b4-r-return-equal-mass-transfer.md) (S5 audit) | read in full |
| [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md) | read in full |
| notes 132, 178, 179, 182 | read in full |
| notes 41, 131 | read in full |
| notes 125, 126, 177, 180, 181 | **not read.** Used only as quoted inside 132/178/179/182. |
| [r4-exponent-comparison](r4-exponent-comparison.md) | **not read.** Its Theorem B is quoted through the sibling `b4-r-return-later-crossing-joins` §2. |
| Sutherland (Hasse, torsion, Chebotarev), Banach | quoted, **not read**; named inside note 179 and the audit leaves. |
| `three_bodies/settled_by.chem.py`, `three_bodies/any_start.chem.py` | header and the hit/`_advance` functions read |

No float run is used as proof.

## Setting and notation

As in note 41 section 1 and r1. `G = 1`, positive rational masses, centre frame.
Jacobi variables `q,u` (inner pair), `Y,V` (outer), `R = |Y|`, `v = R'`,
`e = Y/R` (outer direction; write `e_out`), `s = q x u` (inner spin), `h = Y x V`,
`m = m1+m2`, `kappa = m`, `A = u x s - kappa q/r`, `eps = |A|/kappa` (inner
eccentricity, called `e` in r1; the two `e`s are distinguished by `e_out` and `eps`),
`n = m1 m2/m` the inner reduced mass, `M` the peak radius (`M = infinity` on a
zero-speed departure). The record at integer `R` is `X = (q,u)` in the frame of note
132 (`e_out`, `Je_out`) or note 178 (`e_out`, the projection of `L`). The start is
exact: rational positions and velocities, so `q_ij = |x_i - x_j|^2` is rational and
`r_ij = sqrt(q_ij)`.

## Part 1. The hypothesis record at every later crossing

| ID | Hypothesis | Where it comes from at later crossings |
| --- | --- | --- |
| H-field | `E` algebraic, in a multiquadratic field of degree at most 8 | fixed by the integrals; proved from the start (Part 2). |
| H-L | `L` rational (plane) or rational vector with `|L|^2` rational (space); `a = sqrt(max(0,|L|^2 - n^2 S_3^2))` algebraic | fixed by the integrals; proved from the start (Part 3). |
| H-masses | positive rational masses, `G = 1`; inner pair **unequal** for 132/178 | fixed; equal case by note 179 (Part 7). |
| H-floor | a positive distance floor respected for all future time | NOHIT gives `d`; a property of the true orbit (Part 4). |
| H-visit | a fixed strictly nearest pair, one visit, `R > S`, one maximum | note 41 section 1; holds on the whole tail since `R` strictly increases from `R = S` (Part 4). |
| H-eta | `|u x (q x u)/m - q/|q|| >= eta` (condition (2)), i.e. `eps >= eta` | supplied by `eps_inf > 0` via note 41's `O(R^(-3/2))` approach; `eps_inf` is the exact function of `s_inf` in Part 4, with `eta = eps_inf/2`. |
| H-M | `M >= R^C`; on a departure `M = infinity` | free on a departure (Part 4). |
| H-C | `C > p+3` (plane), `C > p+4` (space), `p` = clock order of note 131 | `C = C(H,D,E,L,eta,d,masses)`, orbit-dependent and ineffective; integer `C = p+5` (Part 5). |
| H-lowness | the record is at distance `> R^(-C)` from every real algebraic tuple of degree `<= D`, height `<= R^H` | the notes' conclusion; the exact algebraic record is excluded outright, the approximate one needs r4 (Part 6). |

Every row is available from the start data except H-lowness, the open reduction r4.

## Part 2. `E` is algebraic, not rational (H-field)

`E = T - sum m_i m_j / r_ij`, with `T` rational and each `r_ij = sqrt(q_ij)`,
`q_ij` rational. Each `1/r_ij` is a rational multiple of a single `sqrt(s_ij)`
(`s_ij` the squarefree part of `q_ij`), so `E` lies in `Q(sqrt q_12, sqrt q_13,
sqrt q_23)`, a tower of three quadratic steps of degree at most `2^3 = 8`.
Program: `three_square_roots_span_a_field_of_degree_at_most_eight`.

**The r2 statement's `E` rational is false.** Masses `1,1,1` at `(0,0),(1,0),(0,1)`,
zero velocity: `r_12 = r_13 = 1`, `r_23 = sqrt 2`, so `E = -(2 + 1/sqrt 2)`, i.e.
`E = -2 - (1/2) sqrt 2` in the d-form (class 2 coefficient `-1/2`, nonzero).
Programs: `the_legendre_energy_d_form_is_minus_two_minus_half_sqrt_two`,
`the_legendre_energy_satisfies_two_x_squared_plus_eight_x_plus_seven`,
`the_legendre_energy_has_no_rational_root`. `E` satisfies `2 x^2 + 8 x + 7 = 0`
with no rational root and discriminant `8`. The d-form zero test is J1, J2.

## Part 3. `L` and the frame square (H-L)

For rational data `L = n (q x u) + f (Y x V)` is rational, so `|L|^2` is rational.
The frame component `S_3 = (q x u) . (Y/R)` has square `((q x u) . Y)^2 / (Y . Y)`, a
quotient of rationals. So `a^2 = |L|^2 - n^2 S_3^2` is rational and
`a = sqrt(max(0,a^2))` is algebraic of degree at most 2. Program:
`the_frame_square_a_squared_is_rational_for_rational_start_data` (ring identities).
In the plane `L` is rational and `|L|` is a square root of a rational.

## Part 4. The dynamical hypotheses, and the exact `eps_inf`

**H-floor.** NOHIT says no two bodies ever come within the hit size `d`; as a
hypothesis on the true orbit this is exactly the floor `d` respected for all future
time. Not a verdict of any program; the program join is S4 (Part 7).

**H-visit.** Take `S` as in note 41 section 1. Once `R > S` the other two distances
exceed `R - a > a`, so exactly one pair has gap `< a` and it is the same pair while
`R > S`. Since `v > 0` and `v' <= -1/(2R^2) < 0`, `R` strictly increases from the
first time it reaches `S`. So the tail is one visit with one fixed strictly nearest
pair, and each integer `R >= S` is crossed exactly once. (Reading of note 41 section
1; the strict increase is r1's F2, J3.)

**H-eta, made exact.** Write `eps = |A|/kappa` for the inner **eccentricity**
(r1's `e`); the hypothesis is `eps_inf = |A_inf|/kappa > 0`. Let
`h = |u|^2/2 - kappa/r` be the inner **specific energy** (the program's Part B
names it `h`). The **osculating identity**

```
|A|^2 = kappa^2 + 2 h |s|^2
```

holds at every time (program: `the_osculating_eccentricity_identity`, proved for
all `q,u` by unknowns). At the limit of a zero-speed departure the outer relative
energy tends to zero, so the limiting specific energy is `h_inf = E/n` (J8) and the
limiting spin is `s_inf = lim s`. Dividing the identity by `kappa^2` at the limit,
`eps_inf^2 = |A_inf|^2/kappa^2`, gives

```
eps_inf^2 = 1 + 2 (E/n) s_inf^2 / kappa^2 = 1 - (2|E|/(n kappa^2)) s_inf^2.   (N1)
```

The eccentricity `eps_inf` and the specific energy `h_inf = E/n` are different
quantities. The first pass wrote the identity with `eps` standing for both, which
is false under `eps = |A|/kappa`; this pass keeps them apart.

This is exact. Consequences, proved in the program:

* `eps_inf > 0` iff `s_inf^2 < n kappa^2 / (2|E|)`
  (`a_bound_on_the_limiting_spin_gives_a_positive_limiting_eccentricity` for the
  forward direction, `a_positive_limiting_eccentricity_gives_a_bound_on_the_limiting_spin`
  for the converse).
* `eps_inf >= eta` (with `0 < eta <= 1`) iff
  `s_inf^2 <= n kappa^2 (1 - eta^2) / (2|E|)`
  (`the_eta_condition_is_a_bound_on_the_limiting_spin` for the forward direction,
  `a_limiting_eccentricity_above_eta_gives_a_bound_on_the_limiting_spin` for the
  converse).
* The circular limit `eps_inf = 0` is exactly the equality
  `s_inf^2 = n kappa^2 / (2|E|)`.

So H-eta is no longer an abstract hypothesis: it is an exact inequality on one limit
of the orbit, with the fixed data `E, n, kappa` on the right. The limit step is J8.
Note 41 section 2 gives `|A(R) - A_inf| <= 256 a^2 V0 / R^(3/2)`, hence
`|eps(R) - eps_inf| <= c R^(-3/2)`; for `R >= R_e` with `c R^(-3/2) <= eps_inf/2`
this gives `eps(R) >= eps_inf/2`, so condition (2) holds at **every** integer
`R >= R_e` with `eta = eps_inf/2`. The positivity of the threshold is the forward
direction proved above
(`a_bound_on_the_limiting_spin_gives_a_positive_limiting_eccentricity`); the
`O(R^(-3/2))` rate is r1(c), J3, and the halving `eps(R) >= eps_inf/2` is the hand
join of [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md)
section 3 (also [r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md)
part (v)).

**H-M.** On a zero-speed departure `M = infinity`, so `M >= R^C` holds for every `C`
and `R`. Reading of note 132.

## Part 5. `C` and the clock order `p` (S3), corrected

Note 132 section 3 (plane) needs `C > p+3`; note 178 (space) needs `C > p+4`. Both
are **strict**. A single real `C > p+4` serves both; a single integer exponent is
`C = p+5`. Program:
`a_single_integer_exponent_above_p_plus_four_serves_plane_and_space` (from
`p+5 <= C` it shows `p+3 < C` and `p+4 < C`).

**This corrects the first pass and the sibling.** The first pass wrote "`C = p+4`"
and its program only proved `p+3 < C` from `p+4 <= C`; `C = p+4` does **not** satisfy
`C > p+4`, so it fails the spatial bound. The sibling
[b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md) section 2
says "one `C >= p+4` serves both" and its program
`a_space_exponent_above_p_plus_four_also_exceeds_p_plus_three` has the same gap. The
corrected statements are `C > p+4` (real) and `C = p+5` (integer); the conclusion
`C > 2H+5` is unaffected (indeed `C > 2H+6` with the corrected constant).

The clock order is `p = p(H, D, masses, E, L, d, eta)`. Note 131 section 2 proves a
fixed order `p` exists with a power margin, and that every larger fixed order keeps
one. Note 131 section 3 shows the number of attempted orders is bounded independently
of input size "even though the bound is unknown". So `p` is fixed, orbit-dependent and
**ineffective**, and so is `C`. The sibling derives from r4 Theorem B (which I did
**not** read) the sharpening `p >= 2H+2`, hence `C > 2H+6` in space. Program:
`the_height_bound_forces_a_larger_clock_order_and_exponent`.

**Result of S3 (precise obstruction).** `C` is determined by the orbit data but is not
*effectively computable*: it is fixed only up to the ineffective `p`. The notes supply
no effective bound on `p`, hence none on `C`. This is the exact obstruction to the
lemma's "`C` computable from the orbit data"; it is not a defect of the record but of
the notes' clock descent.

## Part 6. H-lowness and the exact record

The notes' conclusion is a lower bound `> R^(-C)` on the distance from `X(R)` to every
*low-height* algebraic tuple. An **exact** algebraic record of degree `<= D` and height
`<= R^H` is at distance `0 <= R^(-C)`, so it is excluded outright for any `H` (no
separate `C > H` is needed). The exclusion of an **approximate** record needs a source
of algebraic records within `R^(-C)` of `X(R)`; the notes give none ("the argument
gives no guarantee of records of this quality"). That source is r4. **Precise
obstruction:** this is the one row of the record not available from the start, and no
leaf supplies the source.

## Part 7. S1, S2, S4, S5

### S1. Spin slack on a one-sided infinite leg

Closed by [r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md)
(proved-conditional, its own two `sorry`s: the r1 tail import and one calculus step).
That leaf replaces note 132 section 1's compactness argument by a direct effective
argument: on the leg `R` is nondecreasing, so the tail integrals of `s` and `A` are
bounded by `R(t)^(-3/2)`, giving `sigma^2 > (16/25) kappa d` for `R >= R0`.

The original compactness argument is also sound. Suppose crossings have `R_k ->
infinity` and `|s(t_k)| -> 0`. The inner data `(q,u)` stay in the compact set
`{d <= r <= a, |u| <= V0}`, so pass to a convergent subsequence. On any fixed forward
window `[0,T]` the outer body stays within `o(1)` of its initial position, so the tide
`U` tends to `0` uniformly and `E_in -> E < 0`. By continuous dependence the shifted
inner motions converge to a Kepler solution with energy `E < 0` and angular momentum
`s* = 0`, which respects the floor `r >= d` on `[0,T]`. A zero-angular-momentum,
negative-energy Kepler motion is radial and falls to `r = 0` in finite time,
contradicting the floor for `T` large. The program checks the displayed coefficient:
with `r <= a` and tide `q.U/r <= kappa/(2a^2)`, the inner radial acceleration obeys
`-kappa/r^2 + q.U/r <= -kappa/(2a^2) < 0`. Program:
`zero_spin_and_the_energy_bound_make_the_inner_radial_acceleration_negative`.

### S2. The projection `|Proj e_inf|` in the equal-mass spatial case

Note 182 (space) asks for `|Proj e| >= eta`, `e = Y/R` the **outward direction** (not
the inner eccentricity `eps`). `Proj` is the projection onto the instantaneous binary
plane, whose normal is `s_hat = s/|s|`. Then `|Proj e|^2 = 1 - (e . s_hat)^2`, which
vanishes exactly when the outward direction is parallel to the binary spin axis.
Programs: `the_projected_norm_squared_is_one_minus_the_cosine_squared`,
`an_axial_outer_direction_vanishes_the_projection`.

`eps_inf > 0` fixes the limit of `A` (the inner eccentricity), not the direction of
`e_out` relative to `s`. The two conditions are independent on the state data: equal
inner masses `m1 = m2 = 1`, `q = (1,0,0)`, `u = (0,1,0)` have inner specific
energy `h = -3/2` and inner eccentricity with `eps^2 = 1/4 > 0` (so `eps = 1/2`),
spin along `(0,0,1)`, and outward direction `(0,0,1)` parallel to
it, so `Proj e = 0`. Program:
`positive_inner_eccentricity_with_an_axial_outer_direction`. So `eps_inf > 0` does not
imply `|Proj e_inf| > 0`.

**The strengthened refutation (new).** On the equal-mass axial family (the pair
symmetric about the origin in `z = 0`, the third body on the `z`-axis, J9) `q,u` stay
in `z = 0` so `s = (0,0,s_3)`, and `Y` is axial so `h = Y x V` has zero third
component, hence `L_3 = n s_3` at every time. Hence the spin
magnitude `|s| = |L_3|/n` is **constant**, and by (N1) the eccentricity
`eps_inf^2 = 1 + 2E (L_3/n)^2 / (n kappa^2)` is constant. Choosing `E < 0` and
`L_3 != 0` small makes `eps_inf > 0` while `Proj e = 0` identically. Program:
`the_axial_family_conserves_the_third_component_of_the_spin`. So the projection
condition is not implied by the remaining hypotheses **even on a family of constant
positive eccentricity**; the note-182 spatial route has a genuine gap.

**The proved alternative.** Note 178 says note 179 "gives an argument to include equal
masses", and note 179 states its first-leg result for equal inner masses in the plane
and in space, with no restriction on direction. That route does not use `|Proj e|`. So
the equal-mass spatial case is covered through note 179 (S5), not through S2. Result of
S2: `|Proj e_inf| > 0` is not implied and can fail; the note-182 spatial route is not
available; the note-179 route is the alternative, conditional on S5.

### S4. The true NOHIT predicate against the reported `hit` answer

`settled_by` reports a hit when a squared distance is at most `(near * 101/100)^2`,
i.e. a distance at most `near * 101/100` (the "give or take 1%"). Any true approach
`y <= d` is below `1.01 d`, so the A test has no false negatives. Program:
`a_true_approach_below_d_is_below_the_one_percent_threshold`. Conversely, at nominal
size `near = d * 100/101` the program's threshold is `near * 101/100 = d`, so a
reported hit would need a true distance at most `d`, contradicting NOHIT at floor `d`;
a program run at size `d` must be read as a floor `1.01 d`, or run at `d/1.01`.
Program: `rescaling_the_nominal_size_makes_the_program_threshold_exactly_d`.

Two limits. (i) The C verdict is a floor only on `[0,T]` and says nothing after `T`; a
budget timeout returns nothing. A finite prefix never proves NOHIT; only the exact tree
questions `stay`/`leaves` do. Program:
`a_finite_prefix_does_not_prove_the_floor_for_all_time`. (ii) The soundness of the walk
(`_one` keeps the true motion inside its bounds, `_no_nearer_than` misses no moment) is
a hand join of `settled_by` (its own two `sorry`s), J6.

### S5. Audit of note 179

I read note 179 in full. It is a proposed hand proof that the first-leg test extends to
**equal** inner masses, plane and space, with no restriction on direction: section 1 (a
value and a derivative of an elliptic-curve trace cannot both be prescribed; uses
Hasse's bound, Frobenius on torsion, Chebotarev); section 2 (the two residues and the
isotropic case); section 3 (the constant point forces `m S(xi) = 3 K xi^2`); section 4
(separating the powers excludes the arc); section 5 (the descent). Verdict: coherent,
and by reading it uses no direction condition and no `|Proj e|`.

Two named dependencies. (i) The three external theorems are **quoted, not read** (the
note says so itself: "I did not check their proofs"). (ii) The transfer "the arithmetic
obstruction on later crossings in note 178 applies to every choice of pair" is a join:
note 179 gives the first-leg statement, note 178's later-crossing argument applies it at
the section. The sibling [b4-r-return-equal-mass-transfer](b4-r-return-equal-mass-transfer.md)
audits the same chain (its J1 to J7 and the three audit leaves) to the same
proved-conditional verdict with the same external-input caveat. Note 179 does not treat
variable masses approaching equality; fixing the masses first matters. This is a first
audit, not a second-agent sound check.

## Result

Let the start be exact, `E < 0` (algebraic, in a multiquadratic field of degree `<= 8`,
and not rational), `L` rational (plane) or a rational vector with `|L|^2` rational
(space), NOHIT with floor `d`, with a zero-speed departure and `eps_inf > 0`.

* **The record is exactly stated** (Part 1) and every row is available from the start
  data except H-lowness.
* **Proved from the start:** H-field (E algebraic, degree `<= 8`, not rational); H-L
  (`L` rational, `a^2` rational); H-floor (NOHIT); H-visit (note 41 section 1); H-eta,
  now as the exact inequality (N1) on `s_inf` with `eta = eps_inf/2`; H-M (`M =
  infinity` on a departure); H-C (`C > p+4` strict, integer `C = p+5`, orbit-dependent
  and ineffective, `C > 2H+6`).
* **Named dependencies:** S1 closed by a sibling leaf (conditional on r1's tail facts);
  S2 (`|Proj e_inf| > 0`) is not implied and can fail, and the equal-mass spatial case
  rests on note 179 (S5), conditional on three unread external theorems; S4 is exact
  arithmetic plus the `settled_by` soundness join; H-lowness needs r4.
* **The corrections** (E algebraic not rational; `C > p+4` strict so integer `C = p+5`;
  equal-mass space via 179, not via `|Proj e|`) are proved or named.

## What is not shown

* That notes 132, 178, 179, 182 are true (hand proofs; note 179's external inputs
  unread).
* An effective `C` or `p` (S3).
* `|Proj e_inf| > 0` in general (S2; not implied, can fail), and the existence of a
  zero-speed parabolic departure on the axial family (only the invariant family and its
  constant spin are shown).
* H-lowness itself: the exclusion needs a source of approximate low-height records
  (r4).
* The soundness joins of `settled_by` (J6); the note 179 audit is a first reading.
* Any node closure. No node closes here.

## Checks

```sh
uv run ruff check three_bodies/leaves/b4-a-admission-later-crossing-hypotheses.chem.py
uv run ruff format --check three_bodies/leaves/b4-a-admission-later-crossing-hypotheses.chem.py
uv run chemlean three_bodies/leaves/b4-a-admission-later-crossing-hypotheses.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-later-crossing-hypotheses.chem.py
```

Recorded exactly: ruff `All checks passed!`; `1 file already formatted`;
`ok (22 theorems; resting 13 on assumptions)` for both chemlean runs, **no `sorry`**.
The 13 "assumptions" are the `given(...)` hypotheses of the conditional theorems. The
general-theorem check `--sorries three_bodies/general_theorem.chem.py` was not run: no
file there was changed. No float run was used.

## Open items

1. **H-lowness (r4).** A source of approximate low-height records at some integer `R`,
   or a height bound on records, or a test of a different shape.
2. **S5.** A second-agent sound check of note 179 sections 1 to 5 and a reading of the
   three Sutherland theorems it quotes.
3. **S3.** An effective `p` (hence `C`), or a proof that none is needed downstream.
4. **S2.** Whether a zero-speed parabolic departure with `|Proj e_inf| = 0` actually
   occurs on the axial family (the family and its constant spin are shown; no departure
   is constructed), and the sub-threshold circular limit `eps_inf = 0`, which by (N1)
   is the exact equality `s_inf^2 = n kappa^2/(2|E|)`.
