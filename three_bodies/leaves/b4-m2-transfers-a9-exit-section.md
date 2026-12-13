# b4-m2-transfers-a9-exit-section

Group `m2-transfers`, residuals **m2-transfers-r22** (transversal exit), **m2-transfers-r23**
(validated segment / cover / effectivity) and **m2-transfers-r24** (exit Lipschitz). Node S2 / M2 of
[LEAF_B.md](../../LEAF_B.md), in the `mechanical-sandwich` strategy. Program:
[b4-m2-transfers-a9-exit-section.chem.py](b4-m2-transfers-a9-exit-section.chem.py) (43 theorems;
3 named `sorry`s; `--sorries` lists exactly those 3; `ruff` clean).

**Status: proved-conditional. `strict_closed = false`.** The leaf repairs the exit section to the
continuous, label-free largest gap `D = max(r_12, r_13, r_23)` and **discharges** the old (H-jump)
hypothesis for that section (the jump intervals are empty, not merely uncovered). The corrected
Claim A, the transversal-exit trichotomy and the analytic implicit-function step are proved for this
same label-free `D`: at a good crossing one gap is strictly the largest, so `D` equals that gap
nearby, and each gap `r_ab = |x_a - x_b|` is real analytic off collisions. The only non-smooth
points of `D` are ties of two gaps at the maximum; on a compact window they are finitely many (J2),
or the tie is identically one analytic gap, so their section values join the finite bad set. Thus no
label hypothesis and no chamber-local proxy is needed. The fixed-binary Jacobi radius
`Phi_k = |x_k - c_ij|` is kept only as an auxiliary consistency check. The leaf proves the corrected
Claim A with the grazing case an exact polynomial test; proves the finite `(box, S)` cover with the
effective box radius `eta/L`; and
**machine-checks the whole algebraic core of the validated enclosure** (the Gronwall drift, the
width recursion and its closed form, the interval-Newton containment / halving / `-> 0`) that the
previous pass and the siblings left as hand proofs, plus the all-time-tail negative and the fold
obstruction that make D2/D3 hard. What remains is exactly three textbook analysis facts (J1-J2, J3,
J4 below), named `sorry`s. The all-time tail is **not** proved and is routed to the H / core-c5
obligation; no node is closed, and bounded diameter is never assumed.

**What changed from the previous pass.** The previous file rested on five `sorry`s, two of them
hand proofs ("the Gronwall estimate", "the Taylor-model / interval-Newton step"). Those two, and the
all-time-tail `sorry`, are now theorems: sections 7 and 8 of the program. The residual is one
*more precisely named* textbook step (J4, the API of the validated integrator) instead of an
opaque "hand proof". D3's logic ("an enclosure that excludes 0 yields a rational floor `eps`") is
also a theorem now (section 5); only the existence of the enclosure remains.

**Second repair round (this pass).** The earlier version did the analytic work on the chamber-local
`Phi_k` and left the passage from `D` to `Phi_k` open. That was a section conflation: the results
were about the old label-dependent object, not the label-free section the leaf claims to use, so r22
was not discharged for `D`. The repair is to do the analytic work on `D` itself through its active
gap (J-D) and to demote `Phi_k` to an auxiliary. With that, r22 is discharged for `D` modulo the
textbook facts J1-J3. The false sentence "the two coincide" is removed: `D - r_ij <= Phi_k <= D` and
`Phi_k` is generally strictly below the maximum, so the level sets differ. The comparison with the
sibling is corrected: its globally analytic inertia `I` still avoids the tie exclusion, so this leaf
does not supersede it.

## Sources, and what was read

| Source | Read status |
| --- | --- |
| [`s2-transversal-exit-section.md`](s2-transversal-exit-section.md) | **read in full** (Claim A false under label jumps; (H-jump); Part B trichotomy; D1/D2/D3) |
| [`s2-validated-segment-floor.md`](s2-validated-segment-floor.md) | **read in full** (Parts A-G; Forms 1 and 2; the named sorries; the honest Part-E/Gronwall remark) |
| [`r2-g3-s2-finite-cover-good-S.md`](r2-g3-s2-finite-cover-good-S.md) | **read in full** (Lemma 1, Lemma 2, the cover, the failure modes) |
| [`s2-exit-margin-lipschitz.md`](s2-exit-margin-lipschitz.md) | **read in full** (per-slot constants; the enclosure correction section 1; undefined `A(x)`; H-A) |
| [`b4-m2-transfers-continuous-validated-sections.md`](b4-m2-transfers-continuous-validated-sections.md) | **read in full** (the inertia-section sibling; its Part 5 chaining) |
| [`b4-m2-transfers-exit-margin-defined-and-lipschitz.md`](b4-m2-transfers-exit-margin-defined-and-lipschitz.md) | **read in full** (the `A` sibling; label-dependent section slot) |
| [`b4-s2-tail-exit-section-hjump.md`](b4-s2-tail-exit-section-hjump.md) | **read in full** (the relabel-invariant-section argument; jump law; the section generalisation) |
| [`b4-m2-transfers-labelled-state-and-grazing.md`](b4-m2-transfers-labelled-state-and-grazing.md) | **read in full** (a switch keeps the physical state) |
| [`b4-f-foundations-validated-tracking.md`](b4-f-foundations-validated-tracking.md) + `.chem.py` | **read in full** (the `gronwall` / `repeats` / `for_each_n` enclosure patterns reused here) |
| `LEAF_B.md` (S2, M2 rows), `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` section 7 | **read** |
| chemlean `docs/specs/language.md`, `every-case.md`, `each-n.md`, `growth.md`, `orbits.md` | **read in full** |
| Analytic flow, Weierstrass/identity theorem, analytic IFT, IVT/finite subcover, Picard-Lindelof, interval inclusion, Taylor remainder, MVT | **quoted, not read.** These are the three named `sorry`s (J1-J2, J3, J4); nothing else rests on them |
| Notes 93, 107, 108, 180 | **not read.** Nothing here rests on them |

No paper was read. No float is used in any claim. Every numbered join below is a hand proof or a
textbook fact quoted from memory; the textbook facts are named `sorry`s and each is labelled so.

## Joins made by reading (no program checks them)

* **J1.** Off collisions the three-body field is real analytic, so the flow `Phi(t,y)` is real
  analytic on its open domain, and `f(t,y) = D(Phi(t,y))` is real analytic wherever `D` is locally
  its unique largest gap (J-D).
* **J2.** A real analytic function of one variable, not identically zero, has finitely many zeros on
  a compact interval (identity theorem). A non-constant analytic `f(.,y0)` therefore has finitely
  many critical values on a window; a constant one has a single value.
* **J3.** The analytic implicit function theorem; the intermediate value theorem; a compact set has
  a finite subcover.
* **J4.** Picard-Lindelof local existence and uniqueness; the interval-inclusion theorem; Taylor's
  theorem with remainder; the mean value theorem. These are the three textbook facts that turn the
  checked enclosure algebra of sections 7-8 into a proof about the *true* orbit. They are the API of
  chemlean's own validated integrator (`reaches`).
* **J5.** Triangle inequality: for the pair centre `c_ij`, `r_ik <= (m_j/kappa) r_ij + Phi_k`, and
  the reverse; the row norms `c_ab <= sqrt 2` of the Jacobi change (as stated in
  `s2-exit-margin-lipschitz` section 2, read).
* **J-switch.** At a hysteresis switch the *physical state is unchanged* and only the assigned pair
  label changes (definition of the hybrid system, `b4-m2-transfers-labelled-state-and-grazing.md`
  section 0, read). Hence the multiset of the three gaps is unchanged across the switch.
* **J-D.** `D` is locally its unique maximising gap: if one gap strictly exceeds the other two at a
  state, then in a neighbourhood `D` equals that gap. Each gap `r_ab = |x_a - x_b|` is real analytic
  where `x_a != x_b` (off collision), so `D(Phi(t,y))` is real analytic at every time where the
  maximum is unique. The tie times (two gaps equal at the max) are zeros of an analytic difference
  `r_ab - r_cd`, hence finitely many on a compact window, or the difference is identically zero (in
  which case `D` already equals that common analytic gap); their section values join the finite bad
  set. Hand proof using J1 and J2; no program checks it. This is what lets the section be the
  label-free `D` directly, with no chamber and no transfer.

## 1. The repair: a continuous, label-free exit section

In `s2-transversal-exit-section` the section is `R_far = R_{j(t)}`, the distance of the
hysteresis-assigned far body `j(t)` from the centre of mass of the other two. At a switch
`g_P = h g_Q` the label `j` jumps, so `R_far` jumps by the factor `h > 1`. For every `S` strictly
between the values before and after, the crossing is a jump crossing with no derivative; the old
Claim A excluded only the two end values. Over a long orbit the union of these open jump intervals
`J_k` can cover all of `[S1, 2 S1]`, which is why the old leaf needed the hypothesis **(H-jump)**.

The repair uses continuous, label-free section functions built from the three pairwise gaps:

    D = max(r_12, r_13, r_23)      (the largest gap; "the gap of the fixed binary" on the far region)
    g = min(r_12, r_13, r_23)      (the smallest gap; "the min of the three gaps", the near pair).

Both are functions of the physical state alone. By J-switch a switch relabels the same three
numbers, so `D` and `g` are unchanged. The program checks the symmetry
(`the_largest_gap_does_not_depend_on_the_pair_names`,
`the_smallest_gap_does_not_depend_on_the_pair_names`,
`a_switch_relabelling_keeps_both_envelopes`) and models the old jump against the unchanged envelope
(`the_old_labelled_section_jumps_where_the_envelope_does_not`).

**Lemma 1 (H-jump discharged).** A switch leaves both `D` and `g` unchanged, so the jump intervals
`J_k` of the old labelled section are empty. (H-jump) is therefore unnecessary for these sections,
not merely verified. This is the strongest form of the task's alternative ("show the jump intervals
do not cover `[S1, 2S1]`"): they are empty.

**One section, and its active gap.** `D` and `g` are continuous but only Lipschitz (a `max`/`min`
has a kink where two gaps tie). The tie is the only obstruction to smoothness: if one gap strictly
exceeds the other two at some state, then by continuity `D` equals that gap in a neighbourhood, and
each gap `r_ab = |x_a - x_b|` is real analytic where the bodies are apart (program
`the_largest_gap_is_its_unique_maximising_gap`). So the exit *derivative*, the implicit-function step
and interval Newton are carried on `D`'s **active gap** itself. The tie times are zeros of an
analytic difference `r_ab - r_cd`; by J2 they are finitely many on a compact window, unless the
difference is identically zero, in which case `D` is already the common analytic gap. Their section
values therefore join the finite bad set `B(y0)` (J-D). So `D` needs no label hypothesis, no chamber,
and no transfer.

The fixed-binary Jacobi radius

    Phi_k = |x_k - c_ij|,   c_ij = (m_i x_i + m_j x_j)/(m_i + m_j),   {i,j,k} = {1,2,3}

is kept only as an **auxiliary consistency check**, not on the proof path. It is real analytic (a
square root of a polynomial with `Phi_k >= d > 0`) but chamber-local: it needs a fixed near pair
`(i,j)`, which is exactly the label dependence being removed. Its relation to the gaps is
`Phi_k = (m_i/kappa)(x_k-x_i) + (m_j/kappa)(x_k-x_j)` componentwise, a convex combination of the two
far gaps, hence `Phi_k <= max(r_ik, r_jk) <= D` (program
`the_fixed_binary_jacobi_radius_is_a_convex_combination`,
`a_convex_combination_lies_within_the_largest_argument`), and, with `r_ik <= (m_j/kappa) r_ij + Phi_k`
and the mirror (J5), `D <= Phi_k + r_ij` (program
`the_largest_gap_is_at_most_the_far_radius_plus_the_inner_gap`). The two functions therefore satisfy
`D - r_ij <= Phi_k <= D`; because `Phi_k` is a convex combination of the two far gaps it is generally
**strictly below** their maximum, so the level sets `{D = S}` and `{Phi_k = S}` do **not** coincide.
This is precisely why the analytic work is done on `D`'s active gap and not on `Phi_k`.

## 2. Corrected Claim A: the bad section values are finite on a window

Fix a start `y0` in the open set `Omega` (negative energy, no collision) and a window `[0, T]` inside
the flow domain. Write `DD(t) := D(phi_t(y0))` for the label-free section along the orbit.

**Lemma 2 (finite bad set).** Let `B(y0)` be the union of: the values `DD(t)` at times `t` in
`[0,T]` where `DD` is locally not a single analytic gap (a tie of two gaps at the maximum), the
values `DD(t)` where `DD'(t) = 0` (grazing), and the two end values `DD(0)`, `DD(T)`. Then `B(y0)`
is finite. A tie time is a zero of an analytic difference `r_ab - r_cd`; by J2 it is isolated unless
the difference is identically zero, in which case `D` is already that common analytic gap and there
is no tie to count. Where `D` is a single gap, `DD` is real analytic (J1, J-D); if `DD'` is
identically zero then `DD` is constant and contributes one value, otherwise `DD'` has finitely many
zeros on `[0,T]` (J2), hence finitely many critical values. Add the two end values. So all but
finitely many `S` in `[S1, 2 S1]` are **good**: every `S`-crossing in the window is simple, lies in
`(0,T)`, occurs at a unique-max time (so `D` is locally one analytic gap there), and is not a
section-jump. The failure modes are excluded explicitly: **tie** (`S` equal to a tie value, in `B`);
**grazing** (`DD' = 0`, in `B`); **window end / launch on the section** (in `B`); **label jump** (none
for `D` anywhere, by Lemma 1). This is the corrected Claim A **for the label-free section `D`
itself**: it needs no (H-jump), no (H-lab) and no (H-simple).

**Grazing is an exact polynomial condition.** For the active gap `r > 0` of `D` at a good crossing,
`d_t(r^2) = 2 r r'` and `d_t(r^2) = 2 (x_a - x_b).(v_a - v_b)` is a rational polynomial in the
state. Since `r > 0`, `r' = 0` exactly when that polynomial is zero. The program checks both
directions (`grazing_of_a_far_gap_is_the_exact_polynomial_condition`,
`a_zero_polynomial_rate_is_a_grazing_exit`): a bad level is *certified*, not guessed, and the grazing
case is excluded by an exact test rather than hidden. **Kink of `D`.** Where two gaps tie at the
maximum, `D` is continuous but not differentiable; this is a kink, not a jump, no value of `S` is
crossed for free, and the tie is one more member of the finite (per window) bad set (J2, J-D). The
derivative work uses the active gap and is unaffected.

## 3. The transversal exit, the trichotomy, and the finite cover

Let `S` be good for `y0`, with an inward crossing at `t0`, and `T_out = inf{t > t0 : DD(t) = S}`.

**Lemma 3 (three-way exit).** Exactly one holds: (1) `T_out < T*`, then `DD' (T_out) > 0`
(transversal outward exit); (2) `T_out = T* = infinity` (compact tail); (3) `T_out = T* < infinity`
(collision). In case 1, `DD <= S` on the approach gives `DD'(T_out) >= 0`; goodness makes the
crossing simple and, since it is at a unique-max time, `DD` is locally the active analytic gap, so
`DD'(T_out) != 0`, hence `> 0`. The grazing exit `DD'(T_out) = 0` is excluded by the goodness of
`S`, not assumed away; without it the implicit function theorem fails. The program checks that
finitely many positive exit derivatives have a positive minimum
(`a_finite_set_of_positive_exit_derivatives_has_a_positive_minimum`).

**Lemma 4-5 (openness; finite cover).** Write `F(t,y) = D(phi_t(y))`. If `y0 in K` and `S` good,
there is an open neighbourhood `N` of `y0`, a count `m`, `eps > 0`, and real analytic crossing times
`tau_1 < ... < tau_m` on `N` with the same count / sign pattern / a `|d_t F| >= eps` bound (simple
zeros separated into small intervals; IVT + monotonicity + analytic IFT, J3). If `K` is compact with
every orbit defined on `[0,T]`, then `K` is covered by finitely many such open boxes `N_1,...,N_p`,
each with its own `S_b in [S1, 2 S1]` and bound `eps_b > 0`, and `eps = min_b eps_b > 0`. This is a
finite list of `(box, S)` pairs and answers **D2**: a single `S` good for the whole family is not
needed and generally does not exist.

**Effectivity (D3), and the precise obstruction.** Two quantitative pieces.

1. **Box radius.** The section is Lipschitz in the state: `D` is `max` of the three gaps, each
   `c_ab`-Lipschitz with `c_ab <= sqrt 2` (J5), so `D` is Lipschitz with a constant `L_D` (`sqrt 2`
   sharp, `2` a valid loose value). Suppose at the centre the section value is `2 eta` from `S`; a
   box of radius `delta = eta / L`, with `L` the Lipschitz bound along the flow on the window
   (`L = L_D e^{L_field T}`), keeps the section on the same side of `S` and no crossing is created
   or destroyed. The program checks both signs (`a_box_of_radius_eta_over_L_keeps_the_section_above`
   / `_below`, `the_box_radius_is_the_margin_over_the_lipschitz_bound`). This holds at the kink of
   `D`: the mean value inequality needs only Lipschitz, not differentiability.
2. **Rational lower bound on the exit derivative.** `eps_b` from the cover is *existence only*. To
   certify that `S_b` is good for the box one needs a **rational** `|DD'| >= eps > 0` at the actual
   crossings. `DD'` at a crossing is a specific real number (the orbit is not rational), so the only
   exact route is a validated enclosure of the orbit up to the crossing, giving a rational interval
   `[lo, hi]` for `DD'`. **The logic of this step is now a theorem** (section 5 of the program,
   `a_rational_enclosure_that_excludes_zero_gives_a_positive_floor` and its mirror): if `lo > 0`
   (or `hi < 0`) the enclosure excludes `0` and yields the rational floor `eps = lo` (or `-hi`). What
   remains is only that such an enclosure *exists* for the orbit -- the validated segment, section 7,
   whose algebra is checked and whose textbook input is J4. **This is the exact D3 residual.**

**Why compactness alone cannot close D3 (the fold model).** The obstruction is a model
`g(t,y) = t^2 + y` at level `S = 0`. For `y > 0` there is **no** crossing (`g = t^2 + y > 0` for all
`t`), while at the fold `y = 0` the crossing `t = 0` is grazing (`g_t = 2t = 0`). On any box
`[t-h, t+h]` the derivative ranges over `[-2h, 2h]`, which **contains `0` for every `h > 0`**: no
rational enclosure of `g_t` on a fold box excludes `0`, and no `eps > 0` bounds `|g_t|` there. Hence
near a fold the box must shrink *below* the fold or the level `S` must move; the cover's `eps` is a
function of the box, not of the compactness data. The program checks both facts
(`a_fold_leaves_the_box_with_no_crossing`, `a_fold_box_straddles_a_zero_crossing_derivative`).

## 4. The validated enclosure, machine-checked (the previous hand proofs, now theorems)

The previous pass and `b4-m2-transfers-continuous-validated-sections` left the convergence of the
validated segment and the interval-Newton step as `sorry`s. Their *algebraic* content is now checked
by `gronwall`, `repeats`, `for_each_n`, and `show` (section 7 of the program), following
`b4-f-foundations-validated-tracking`.

* **Gronwall drift** (`two_orbits_drift_by_at_most_the_gronwall_factor`): two nearby trajectories of
  one field drift by the factor `E` plus the additive term `W`; this is how a validated width grows
  with the start width and the local error.
* **The width recursion** (`the_width_recursion_has_the_geometric_closed_form`): one step gives
  `w_{k+1} = A w_k + b`; the closed form `w_k <= w_0 A^k + b (A^k - 1)/(A - 1)` holds.
* **A plain box never converges** (`the_plain_interval_factor_is_never_below_the_linear_growth`):
  `(1+a)^n >= 1 + n a` (Bernoulli), so `(1 + L h)^N >= 1 + L T0 >= 1`; this is why the mean-value
  form / preconditioning is needed, not merely convenient.
* **The preconditioned recursion** (`the_guard_makes_the_preconditioned_recursion_geometric`): under
  the guard `w <= rho` the recursion `(1 + K h w) w + b` meets the geometric one with
  `A = 1 + K h rho`; the wrapping term `K h w` is what a plain box leaves uncontrolled.
* **Interval Newton** (`the_interval_newton_operator_contains_the_root_right` / `_left`,
  `the_interval_newton_point_lies_left_when_the_residual_is_positive` / `..._right_...`,
  `the_interval_newton_width_halves_at_every_step`,
  `the_interval_newton_width_tends_to_zero`): with the mean value theorem (J4) the operator `N(X)`
  contains the root; the one-sided Newton point lies on the root side of the midpoint `c` (the
  stronger claim that the whole interval `N(X) cap X` lies in one half is **not** proved and is not
  used); the widths halve under the invariant `w * 2^k <= 1` (normalised width); and, **given that
  invariant** (it is the `each` list of `for_each_n`, an assumption, not a row-existence claim), no
  positive `eps` is a floor (Archimedes). This is the first-exit enclosure of the exit time and
  state, of width tending to zero on the segment.

**What this is not.** It is not a proof about the *true* orbit by itself: the joining step is J4
(Picard, interval inclusion, Taylor remainder). For a *concrete* box, chemlean's `reaches` supplies a
machine-checkable certificate of exactly this shape (a Taylor model with an error tube); for a
general symbolic lemma such as this one it cannot be instantiated. So the enclosure is *reduced* to
J4 plus a concrete numerical certificate, not closed by the algebra alone.

## 5. The all-time tail: the per-window growth, and the contraction that would be needed

**The negative (now a theorem).** The mean value form over a window multiplies the state-box width by
at least `A >= 2` (the factor `e^{L T0}` with `L T0 >= log 2`). Then `w_k = tw0 * count` with
`count = A^k`, `tw0 > 0`. For each bound `tC > 0` there is a step with `tw0*count >= 2 tC`
(Archimedes), and there `tw >= 2 tC > tC`: the width **exceeds** the bound. So no fixed `tC` bounds
all the widths, i.e. **the full-state Gronwall chain cannot certify the all-time tail**
(`a_large_step_makes_the_width_exceed_any_bound`). This is the task's "the enclosure-width chain
grows and is unbounded", as an exact algebraic implication -- the previous pass stated it as a
`sorry`.

**The positive alternative.** If the section return map contracts, `|DP| <= rho < 1`, the widths
keep the invariant `w * ccount <= w_0` with `ccount = rho^{-k}` passing every number. Given that
invariant, for each `eps > 0` a large enough step gives `w <= eps`
(`a_contraction_below_one_would_drive_the_width_to_zero`). So a contraction `rho < 1` **does**
certify the tail -- and supplying `rho < 1` (or the equivalent diameter bound) is exactly the
H / core-c5 obligation. This leaf never calls H proved.

## 6. The admission function `A` and the uniform exit-margin bound (r24)

Fix the admitted data: masses, hit distance `d`, section constants `S_1 < S_hi`, thresholds
`theta_E, theta_ab, theta_D`. Let `Sigma_A = [S_1, S_hi]`, a **fixed, state-independent** set (the
repair also removes the old label-dependence of the section slot).

**Definition (explicit `A`).** For a state `z = (q, Y, u, V)` in Jacobi variables of the fixed
labelling `(i,j;k)`, with `E` the orbit energy and pair data `n_ab, k_ab, kappa_ab`:

    j_E(z)      = E_ij(z) - E - theta_E,       E_ij = (1/2) n_ij |u|^2 - k_ij/|q|
    j_f^{ab}(z) = |r_ab x v_ab|^2 / (2 kappa_ab) - theta_ab      (ab in {ij, ik, jk})
    j_D(z)      = dist(D(z), Sigma_A) - theta_D                   D = largest gap
    A(z)        = min( j_E(z), j_f^{ij}(z), j_f^{ik}(z), j_f^{jk}(z), j_D(z) ).

Admission of a launch is `A(z) > 0`. The program checks `A > 0` iff every slot is positive and that
one non-positive slot makes `A <= 0` (`a_positive_margin_is_every_slot_positive`,
`a_nonpositive_slot_makes_the_margin_nonpositive`).

**Hypotheses on the convex compact launch set `K`** (centre `c`, radius `w = sqrt(sum h_i^2)`):
**H-box** (`d <= |r_ab| <= Delta := S_hi + c_0`); **H-vel** (`|v_ab| <= V_ab`, given by `H <= 0` on
`K` as `V_ab^2 <= 4P/(m_min d)`, program `the_velocity_ceiling_from_the_energy_sign`); **H-label is
not needed** for the section, because the section is the global `D` and names no far body. (The
auxiliary `Phi_k`, if it were used on a fixed chamber, would need the far body fixed on `K`; the
proof path does not use it.)

**Lemma 6 (per-slot Lipschitz constants).** On `K`, with `c_ab <= sqrt 2`, `L_E = c_ab sqrt(n_ab^2
V_ab^2 + k_ab^2/d^4)`, `L_f = c_ab Delta V_ab sqrt(Delta^2 + V_ab^2)/kappa_ab`, and the section slot
`L_D = 2` (`dist(., Sigma_A)` is 1-Lipschitz, program
`the_distance_to_a_fixed_interval_is_one_lipschitz`; `D` Lipschitz, program
`the_section_slot_is_lipschitz_with_the_largest_gap`). These are the gradients of
`s2-exit-margin-lipschitz` section 4 with the new label-free section slot. The section constant here
is `2`, larger than the label-dependent `1`, because `D` is a max of three gaps -- but it is
label-free and `A` is a single formula on the whole state space.

**Lemma 7 (minimum and one-launch implication).** `A = min` of slots with constants `L_a` is
Lipschitz with `Lip_j = max_a L_a`. Let `mu_low <= A(c)` be a proved lower bound at the centre. If
`mu_low > Lip_j w` then for every `z in K`, `A(z) >= A(c) - Lip_j|z-c| >= mu_low - Lip_j w > 0`. The
program checks this (`the_one_launch_implication`). This is a **uniform** bound over the convex
compact launch set `K`: one rational margin at one exact point gives the margin on the whole
enclosure, with the exact loss `Lip_j w` and no hidden constant. The constant is an algebraic
function of `1/d`, `Delta`, `1/m_min` and the masses -- no dynamical input.

## 7. What is proved, what is not, and the named sorries

**Proved (hand proof on J1-J5 and J-D; the algebra machine-checked).**

* Lemma 1: the label-free sections `D`, `g` have no jump; the old jump intervals are empty;
  (H-jump) discharged (r22).
* Lemma 2: the corrected Claim A **for the label-free section `D` itself** (r22). At a good crossing
  one gap is strictly the largest, so `D` equals that gap nearby and is real analytic (J-D); grazing
  is the exact polynomial condition; tie, window-end and launch-on-section cases are excluded
  explicitly; the jump intervals are empty (Lemma 1). No transfer and no label hypothesis is used.
  Modulo the textbook facts J1-J3 this discharges r22 for `D`.
* Lemma 3: the transversal exit trichotomy, `DD'(T_out) > 0` on the finite exit.
* Lemma 4-5: the finite `(box, S)` cover with a uniform `eps > 0`, and the effective box radius
  `delta = eta/L` (D2); the D3 **logic** (rational enclosure excluding `0` yields `eps`) checked, the
  D3 **existence** reduced to the validated enclosure (r23).
* Section 4: the validated-enclosure algebra (Gronwall, width recursion, preconditioning guard,
  interval-Newton containment / halving / `-> 0`) -- machine-checked (r23).
* Section 5: the all-time-tail negative, machine-checked; the contraction criterion that would close
  the tail, and its routing to H.
* Section 6: the explicit `A`, the per-slot Lipschitz constants with the label-free section slot, and
  the uniform one-launch bound `A(z) >= mu_low - Lip_j w` (r24).
* Section 3: the fold obstruction that makes D2/D3 hard, machine-checked.

**Named sorries (`--sorries` lists exactly these three).**

* `analytic_flow_and_isolated_zeros` -- J1, J2: analytic flow; finitely many critical values on a
  window (identity theorem). Textbook, not read.
* `implicit_function_and_compactness_for_the_cover` -- J3: analytic IFT; IVT; finite subcover.
  Textbook, not read.
* `picard_interval_inclusion_and_taylor_remainder` -- J4: Picard-Lindelof; interval inclusion;
  Taylor remainder; MVT. The API of `reaches`; textbook, not read.

**Not proved and not claimed.**

* A bound on the number of boxes or steps as a function of the data. The cover is a finite object;
  its size is not computed.
* That `D` is real analytic at a tie of two gaps at the maximum: at such a time `D` has a kink, not
  a derivative, and the tie is excluded from the good set rather than differentiated. The sibling
  `b4-m2-transfers-continuous-validated-sections` avoids this exclusion by taking the inertia `I`,
  which is globally analytic and label-free; it rejects `D = max` there because it is only
  Lipschitz. This leaf does not use `I`; it handles the finite tie set explicitly (J-D). The
  sibling's globally analytic choice remains cleaner where one is wanted; this leaf's `D` is an
  alternative that pays with a finite per-window tie exclusion.
* That a rational `eps_b` exists for any particular box beyond its reduction to the validated
  enclosure (D3 stays reduced, not closed). The fold model shows this cannot come from compactness.
* Any all-time tail, invariant circle, or contraction of the section return map.
* That `A > 0` holds for any specific rational start: the one-launch implication is conditional on
  `mu_low > Lip_j w` at that start and on H-box and H-vel (H-label is not needed by the section).
* Any iteration of the loss `Lip_j w` over many switches. The sum of independent error bounds can
  diverge; that is the separate switch-history obligation (core c1).

## 8. Relationship to the sibling leaves, and the H interface

* This leaf **offers an alternative to the section choice** of
  `b4-m2-transfers-continuous-validated-sections` (the inertia `I`) and of
  `b4-m2-transfers-exit-margin-defined-and-lipschitz` (whose section slot was label-dependent). The
  gap envelope `D` is label-free and, at a good crossing, locally the active analytic gap; its only
  non-smooth points are the ties of two gaps at the maximum, finitely many per window and excluded
  from the good set (J-D). The sibling's `I` is globally analytic and label-free and needs no tie
  exclusion; so this leaf does **not** supersede `I`. It agrees with the sibling's finite-cover and
  chaining conclusions and adds the explicit tie and fold handling, the machine-checked enclosure
  core, and the label-free section slot in `A`.
* `b4-s2-tail-exit-section-hjump` states the same H-jump discharge with the relabel-invariant
  criterion; no conflict.
* **H interface.** This leaf has no H dependency and calls no H result proved. Where an outside-H M2
  claim needs an all-time bound inside the polar band, the exact interface is the contraction factor
  `rho < 1` of the section return map (or the equivalent diameter bound) plus the all-time spin/gap
  floor. Given `rho < 1`, the criterion of section 5 above closes the tail; the finite engine here is
  what it consumes. The H leaves `h-*`, `r3-*`, `h4-*`, `CORE-H-*` are not touched.

**No node is closed.** `strict_closed = false`: three load-bearing textbook analysis facts are
unproved here, D3 stays reduced to the validated enclosure (now with its existence as the only gap),
and the all-time tail is open. r22 is discharged for the label-free section `D` modulo J1-J3, not
strictly closed. The finite segment is exactly what a finite certificate for the compact phase
(Strategy 2) needs; the deep content, bounded diameter, is not proved and is never assumed.

## 9. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-a9-exit-section.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-a9-exit-section.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-a9-exit-section.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-a9-exit-section.chem.py
```

`chemlean` reports:

    b4-m2-transfers-a9: label-free D/g section; box eta/L; D3 enclosure; Gronwall + interval
    Newton core; tail needs a contraction (3 sorries)
    three_bodies/leaves/b4-m2-transfers-a9-exit-section.chem.py: not finished
    (43 theorems; resting 3 on sorry, 36 on assumptions)

`--sorries` lists exactly the three named in section 7; the 36 "on assumptions" are theorems stated
under their `given` hypotheses (how a conditional identity is written), not gaps. `ruff check` and
`ruff format --check` pass. Full checks (`ruff` repo-wide, `pytest`, `--sorries` on
`general_theorem.chem.py`) belong to the final judge and were not run here; no file there changed.
Only the two assigned files were written; no old leaf, other worktree, or chemlean file was edited;
nothing was committed.
