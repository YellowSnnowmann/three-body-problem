# P1 certified prefix: a verified enclosure of a finite stretch of orbit

Status: **gap** (after adversarial review). Soundness of `CERT` is
proved-conditional on named textbook theorems (the `sorry`s of the chem
file) and on a correct directed-rounding implementation. Completeness of
`CERT` is only a hand sketch (the Gronwall step is not shown for the
interval algorithm itself). Completeness of `HIT` is **not claimed**.
Review fixes: Picard inclusion needs `eps + h F <= rho` (not `h F <= rho`),
the gap loss in a box is `2 sqrt(3) (rho + eps)`, a periapse count is a
count of radial periods and not of angular revolutions, and the claimed
`delta^{3/2}` / d-independent step-size statements are unproved.

## Joins made by reading (no program checks these)

1. The scalar bounds of the chem file are used one pair at a time, as
   bounds on the vector quantities (`|x_j - x_i| / r^3 = 1 / r^2`).
2. `T = E + U` with `T >= 0` is the energy law (textbook, derived by
   hand). The velocity is taken in the centre-of-mass frame. The centre
   moves with a constant exact rational velocity.
3. The spatial Kustaanheimo-Stiefel algebra is checked in the program
   (`spatial_kustaanheimo_stiefel_identities`: the map and its radius,
   the KS equation with the tide, the invariants `ell` and `c0`, the
   energy, and the lift into KS). Read for it: the chain rule for
   `dt = r ds`, that the tide is not differentiated, that a rate 0
   keeps a value, and that its letters are the pair's. The planar
   Levi-Civita algebra is checked in `s2-validated-segment-floor.totum.py`.
   That file was written by another leaf and is used as is.
4. Picard-Lindelof and Gronwall are used as textbook theorems. They are
   named `sorry`s here. The interval Newton step (step 3) is a call since
   2026-12-17, in `p1-certified-prefix-crossing-time.totum.py`: it calls
   section 3 of `b4-f-foundations-validated-tracking` (checked algebra)
   and that leaf's J2 (interval inclusion), J4 (mean value theorem) and
   J5 (intermediate value theorem), which are named `sorry`s there. Read
   for it: that the letters of step 3 are those of the called theorems,
   and that the box `J` is symmetric about its midpoint (that leaf's H3).
5. An implementation must compute with outward rounding or exact
   rationals. That the code does so is not checked by any program here.
   No code is written for this leaf.

## Sources and read status

* Moore, *Interval Analysis* (1966), and Lohner's AWA enclosure
  method: **quoted from memory, not read.** Nothing rests on them. The
  proofs below are self-contained from Picard-Lindelof and Gronwall.
* Levi-Civita and KS regularisation: textbook, **not read.**
* Note 16 section 5 (enumerate rational times, tighten enclosures):
  **read** in part (sections 1 to 3 of
  `three_bodies/notes/16-b-radial-graph.md`). Section 5 was not needed.
* `three_bodies/general_theorem.totum.py`, parts 1 and 3, and
  `LEAF_B.md`: **read.** `three_bodies/b_shoot.py` **read** (header).
  It does no integration. Its use is float evidence only.
* Related checked leaf: `s2-validated-segment-floor.totum.py` (read).

## 1. The statement as given is ill-posed in four places

1. **"The exact rational start of `what_is_left_is_open`."** That
   theorem fixes no start. It is a `sorry` over every exact start with
   energy 0 or below. The lemma must be stated for each such start, and
   the data are inputs to the procedure.
2. **"The first S0 crossing is reached after finitely many inner
   revolutions."** No finite check can promise a crossing occurs. A
   stable orbit never crosses a large `S0`. So the procedure is given
   `T`, and the count is a count on `[0, T]`.
3. **"Min of all three pair distances > d over [0, T]."** True or
   false for the given start. The procedure can only prove it if the
   true minimum is above `d` by a margin that precision can resolve.
   A trajectory whose minimum is exactly `d` can never be certified.
4. **"Inner revolution"** needs a definition when the inner pair
   changes. Section 3 defines it as a counted event that the enclosure
   can certify.

## 2. The corrected statement

**Data.** Rational masses `m_i > 0`, rational `G > 0`, rational
positions and velocities (up to three space dimensions), a rational hit
distance `d > 0`, a rational `S0 > 0`, a time `T` (rational), a choice
of far body `k`. Write `R_k = |x_k - c_ij|`, where `c_ij` is the centre
of mass of the other two. Section: `R_k = S0`.

**Procedure `P1(data, T)`.** It returns one of three results.

* `HIT(t)` : an exact start with some gap `<= d`, or an enclosure
  that shows a gap `<= d` at some time (see 4.5). Then there is a real
  time `t* <= T` with a gap `<= d`.
* `FAIL` : no claim at all.
* `CERT(T, ...)` : a list of boxes `B_0, ..., B_N` with
  times `0 = t_0 < ... < t_N = T` such that
  1. (floor) the true orbit exists on `[0, T]` and every gap satisfies
     `r_ij(t) > d` on `[0, T]`,
  2. (crossings) there is a finite list of closed time intervals
     `J_1, ..., J_K`, pairwise disjoint, each containing exactly one
     time at which `R_k - S0` changes sign from negative to positive
     with `R_k' > 0`, and no other outward crossing, every inward
     transversal root of `R_k - S0` lies in a listed closed interval
     `I_1, ..., I_L` (also disjoint, one root each). Also listed are boxes that
     enclose time, `R_k'` and the full state (inner state in Jacobi
     coordinates and inner spin) at each crossing,
  3. (count) the number of periapse passes of each pair on `[0, T]`
     before each `J_i` is an exact integer `n_ij`.

It asserts nothing for `t > T`.

**Theorem (soundness, proved-conditional).** Every `CERT` is correct.

**Theorem (completeness under a margin, proved-conditional).** If the
true orbit has all gaps `>= d + delta` on `[0, T]` for some rational
`delta > 0`, and every sign change of `R_k - S0` and every periapse of
every pair on `[0, T]` is transversal (`R_k' != 0`, resp. `r_ij'' > 0`),
then `P1` with enough order, small enough steps and fine enough
rounding returns `CERT`. If the orbit has a gap `<= d`, then
`P1` never returns `CERT` (this is soundness). Whether `P1` then returns
`HIT` rather than running or failing is **not claimed and not proved**:
near a collision the enclosures blow up, and a `HIT` needs the Picard
test with every gap range inside `(0, d)`.

The first is a theorem about every run. The second says what a run can
be expected to deliver. Neither says anything beyond `T`.

## 3. The procedure in plain words

State `x = (q_i, v_i)`, 18 numbers in 3D (the centre of mass is
removed first, exactly). Equations: `x_i'' = sum_j G m_j (x_j - x_i)
/ r_ij^3`.

**Step 0, exact start.** Compute all `r_ij(0)^2` in rationals. If one
is `<= d^2` report `HIT(0)`. Compute the sign of `R_k(0) - S0`
exactly: `R_k^2 - S0^2` is rational. If it is `0`, decide the sign of
`R_k'(0)` (`= (Y.V) / R`) exactly. If `0` too, report `FAIL`.

**Step 1, one validated step (Picard).** Given an enclosure box `X_n`
of the state at `t_n`, choose `h` and a rough box `B`. Check
`X_n + [0, h] f(B) subseteq B` in interval arithmetic with outward
rounding, and `r_ij(B) > d` on every pair (the floor test for the step;
`r_ij(B)` is the interval range of the distance, from the interval
subtraction of components). If the test passes, then by Picard-Lindelof
there is a unique solution on `[t_n, t_n + h]` for every start in
`X_n`, and it stays in `B`. All gaps stay `> d` on that step. Refine
by a Taylor expansion of order `p` with the remainder computed on `B`
(mean-value form, or a Taylor model to curb the wrapping effect).
This gives `X_{n+1}`. If the test fails, shrink `h` and retry. If `h`
falls below a preset floor, report `FAIL`.

**Step 2, regularisation near a close pass.** The floor test is
sound with no regularisation. A regularisation only keeps `h` large
near a small gap. When some gap `r_ij` is smaller than a preset
`rho_reg` (a rational, larger than `d`), change to the pair's
regularised variables for as long as it stays small:

* planar, Levi-Civita `q = w^2`, `dt = |w|^2 dtau` (checked algebra in
  `s2-validated-segment-floor.totum.py`);
* spatial, KS `q = L(u) u` with `dt = r dtau` (checked algebra in
  `spatial_kustaanheimo_stiefel_identities`; the chain rule is read).

The regularised equations are polynomial. The enclosure is a box in
`(w, omega, epsilon, ...)` plus the fictitious time `tau`. The
physical time `t(tau)` is integrated as a further variable and is
enclosed too. The physical gap is `r = |w|^2`, so the floor test
`r > d` is on `|w|^2 > d`. The invariant `c0 = 0` (energy constraint,
checked: `the_energy_constraint_is_conserved`) is checked on the start
box and may be used to cut the box. Because the regularised field has
no singularity at `w = 0`, the step size does not shrink as a gap
`r -> 0`. This is the only role of regularisation: *step count
independent of `d`*. Switch back to Cartesian when the pair gap exceeds
`2 * rho_reg`. The two charts overlap, and the transfer is an exact
map on boxes.

**Step 3, crossings.** At each step let `g(t) = R_k(t)^2 - S0^2` and
`g' = 2 R R'`. On a step box compute the interval ranges of `g` and
`g'`. If `g > 0` or `g < 0` on the whole step: no crossing. If
`g'` is `> 0` on the whole step and `g(t_n) < 0 < g(t_{n+1})` by
enclosure: exactly one root in the step, an outward crossing. Isolate
the time with the interval Newton operator: `N(J) = m(J) - g(m(J))
/ G'(J)`, where `G'` is the interval enclosure of `g'` on `J`. If `N(J)
subseteq int J`, there is one root in `J` (existence and uniqueness).
Iterate to shrink `J`; also enclose the state at the crossing by
`X(J)`. If the range of `g'` straddles `0` while `g` straddles `0`,
shrink `h` or report `FAIL` (tangency cannot be certified).
An inward transversal root (with `g' < 0` on the step) is recorded too:
it ends the stretch `R_k > S0` and makes the next outward crossing
a new one.

**Step 4, periapse count.** For each pair, the same procedure on
`rho_ij = r_ij^2` with `rho' = 2 q.v`, `rho'' = 2 (|v|^2 + q.a)`. A
periapse is a root of `rho'` with `rho'' > 0` (enclosed), found
exactly as in Step 3. Counting periapses of a pair counts its radial periods (the
number of local minima of `r_ij`). This is **not** the number of angular
revolutions: with apsidal precession the two differ, and an angular
count would need a certified angle enclosure, which is not given. The
radial count is well defined without a choice of angle. If a
step has both `rho'` and `rho''` straddling `0`, report `FAIL`.
An *inner revolution* (in the radial sense above) of the pair of the section at a
crossing is the number of periapses of that pair on `[0, t_cross]`.
A pair-change is not a failure: counts are kept per pair.

**Step 5, end.** Stop at `t_N = T` (the last step is truncated).

## 4. Proofs

### 4.1 Soundness of the floor

Take a step. The Picard test `X_n + [0,h] f(B) subseteq B` with the true
state `x(t_n) in X_n` gives the solution in `B` on `[t_n, t_n + h]`,
by Picard-Lindelof (existence, uniqueness, and that it cannot leave `B`
since the map `x -> x(t_n) + int f(x)` sends continuous curves in `B`
into `B`; Schauder or Picard iteration from a constant curve in `B`
gives a fixed point inside `B`). This is the named sorry
`validated_step_existence_and_inclusion`. Since the interval range of
every gap over `B` is above `d` (the check `a_gap_that_enclosure...`
checked on scalars), the true gap on the step is above `d`. Induction
on `n` with `x(0) in X_0` exact. So the floor holds on `[0, T]`. The run ends after finitely many steps because every step has `h >= h_floor`
(Step 1 reports `FAIL` below it), so there are at most `T / h_floor + 1` steps.

### 4.2 Soundness of crossings

By Step 3 each reported interval `J` contains a root of `g` with
`g' > 0` on the step, so the sign change is from negative to positive
and the root is unique on the step (checked scalar:
`transversal_crossing_is_unique_when_the_derivative_is_positive`).
Steps with `g` of constant sign have no root. Steps are a finite cover
of `[0,T]`. So the list is complete and has no repeats. Steps on
which neither case applies cause `FAIL`. A crossing exactly at a step
endpoint is covered by an overlap rule: the roots of two adjacent
steps are compared as intervals and merged if they overlap and the
`g'` enclosure is positive on both. A crossing at `t = 0` is decided
in Step 0.

### 4.3 Soundness of the count

The same argument with `rho'` for the list of periapses: at a root
of `rho'` the sign of `rho''` decides min or max. Roots with `rho'' > 0`
are minima, and between consecutive roots `rho'` has constant sign.
The count is the number of such minima before `J_i`. It is finite
since the number of steps is finite and each step has at most one
root of `rho'` (when `rho''` of one sign is certified on the step).
If a step cannot be certified to have at most one root, the run
fails. This makes the count **finite and exactly counted** with no
assumption beyond the run completing.

### 4.4 The finite step count under the margin hypothesis

Suppose the true orbit has gaps `>= d + delta` on `[0, T]`, in the
centre frame. By `the_potential_is_bounded_while_all_gaps_are_at_least_d`
and `the_kinetic_energy_is_bounded_on_the_floor`, with `d` replaced by
`d + delta`,

    T_kin <= E + P / (d + delta),   P = sum of G m_i m_j,

so each speed is at most `V = sqrt(2 (E + P/(d+delta)) / m_min)` (a
rational upper bound). Let `X_n` be a box of component radius
`eps <= delta / 32` around the true state, and `B` the box of component
radius `rho = delta / 16` around the same centre. Every point of `B` is
within `rho + eps <= delta/16 + delta/32` per component of the true
state, so per body within `sqrt(3)(rho + eps)` in the Euclidean norm, and
each gap changes by at most `2 sqrt(3) (rho + eps) < 0.33 delta`. So gaps
in `B` are `> d + delta/2`, speeds at most `V + rho + eps <= V + delta/8`,
and each acceleration is at most `A' := M / (d + delta/2)^2` (`M` the sum
of the other two masses; by `one_pull_is_at_most_mass_over_gap_squared`
and `the_acceleration_bound_is_the_sum_of_the_pulls`). So `|f| <= F := V +
delta/8 + A'` on `B` (componentwise). The Picard test needs
`X_n + [0, h] f(B)` inside `B`, which holds when `eps + h F <= rho`
(checked scalar: `a_box_that_Picard_maps_into_itself_needs_eps_plus_h_F_at_most_rho`),
i.e. `h <= h* := (rho - eps) / F`, and `rho - eps >= delta/32`. This `h*`
depends only on `(m, d, delta, E)`. The number of steps is `< T / h* + 1`
(checked scalar: `the_count_of_steps_is_finite_and_explicit`). A shorter
closing step is no problem.

Regularisation is not used in this count. The earlier claim that it gives
a step size independent of `d`, or an improvement from `delta^{3/2}`, is
**unproved and withdrawn**: no bound for the regularised field is derived
here. Soundness does not need it.

### 4.5 Completeness (hand proof, `sorry` on width)

Let `eps_n` be the width of `X_n`. A Taylor step of order `p` from a box
of width `eps_n` gives `eps_{n+1} <= exp(L h) eps_n + C h^{p+1}` where
`L` is the Lipschitz constant of `f` on `B` (the mean-value form, with
`L <= 6 M / (d + delta/2)^3` from the gap bound) and `C` the bound of
the `p+1`-st Taylor coefficient on `B`, which is finite since `f` is
analytic on the floor region. Over `N <= T / h* + 1` steps,
Gronwall gives

    eps_N <= exp(L T) (eps_0 + C h^p T) -> 0

as `h -> 0` at fixed `p` and rounding `eps_0 -> 0` (letting `p -> infinity`
at fixed `h` needs `h` below the radius of convergence, not shown). This
bounds the *true* propagation of an initial box. That the enclosure
actually computed by an interval or Taylor-model algorithm has width of
this order (no extra overestimation beyond a function of `L T`) is
**not shown**; it is the content of the `sorry` and is a gap, not a
hand proof.
In exact rationals `eps_0 = 0`; with rounding to `k` bits,
`eps_0 = O(2^-k)`. Pick parameters with `eps_N <= delta / 32`.
Then every step passes (4.4), so `CERT` is returned. For crossings the
transversality hypothesis gives `g' >= c > 0` on a neighbourhood of
each root; with `eps_N` small enough the enclosure of `g'` stays
positive on the step that contains the root and the Newton operator
contracts. Away from roots `|g| >= c' > 0` on a compact set, so `g` has
a certified sign when `eps_N` is small. The count is the same for the
periapses. This is `enclosure_width_tends_to_zero_as_precision_grows`.
It is a hand proof. The wrapping effect is why a plain interval box
(order 0) may not do. A Taylor model or a parallelepiped (Lohner) box is
needed to avoid a bound `exp(L T) 2^n` blow up. The `exp(LT)` bound is
the price for the method used, and can be huge. **Completeness is
therefore a statement about the existence of parameters, not about
running time.**

### 4.6 Why `HIT` is sound and what it is not

If an enclosure step has `r_ij(B) < d` for a pair on the whole step
interval, the true gap is `< d`. If the step box only partly crosses
`d` the run does not report hit. It halves `h` and retries. A tangent
touch at exactly `d` is never decided. Equal to `d` is a zero-measure
case that no finite precision resolves, and it must be settled by the
exact algebra of the energy, as in the F-branch.

## 5. What this leaf gives to P2 and P3

* An exact finite past `[0, T]` with floor `> d`, and a certified
  count of passes.
* An enclosure `X(J_i)` of the crossing state. It is never an exact
  state, so it **cannot by itself prove equality** at the critical
  speed (P2). It can only supply brackets. This is as LEAF_B.md says.
* It says nothing about the future. In particular `CERT` never implies
  that the orbit stays safe for `t > T`.

## 6. Float evidence, kept apart

`b_shoot.py` brackets speeds with a sampler supplied from outside.
Any number from a float integration is a guess. None is used here. No
run was made, so no number in this file comes from a run.

## 7. What is left

Named `sorry`s (all textbook, none a research problem):

1. `validated_step_existence_and_inclusion` (Picard-Lindelof on a box).
2. `enclosure_width_tends_to_zero_as_precision_grows` (Gronwall).

`interval_newton_isolates_the_crossing_time` was the third. Since
2026-12-17 it is a call, in `p1-certified-prefix-crossing-time.totum.py`
(join 4 above). It is a program of its own because
`b4-f-foundations-validated-tracking` uses this one (for the KS
identities), and two programs cannot use each other. It rests on J2, J4
and J5 of that leaf, which node F1 already lists, so no open step is new.

`spatial_kustaanheimo_stiefel_identities` (KS algebra, spatial) was a
`sorry` and is now checked (2026-12-16).

Not done here: a code implementation. A float run of such code would
be a guess until outward rounding is shown. Whether the transversality
and margin hypotheses of section 2 hold for a given start is checked by
the procedure itself (it fails otherwise). They are not assumed for the
open `sorry` on all starts. Whether `P1` reaches a crossing of `S0` at
all is exactly the content of P, and is not claimed.
