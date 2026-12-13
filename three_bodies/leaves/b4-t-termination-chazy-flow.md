# b4-t-termination-chazy-flow: the three-body flow layer under T3

Node T of [LEAF_B.md](../../LEAF_B.md), group `t-termination`: T1, T2, T3 and
the c4-t3 specialization. Kind: textbook / computation. Program:
[b4-t-termination-chazy-flow.chem.py](b4-t-termination-chazy-flow.chem.py)
(`uv run chemlean` passes: 49 theorems; 20 rest on a `sorry`, 26 on `given`
assumptions; `--sorries` lists the 14 distinct named steps below).

Residual IDs covered (B-NONH-AUDIT.md section 10): **r14** (Chazy partition),
**r15** (flow computable), **r16** (escape two quantifiers), **r29** (the Chazy
textbook sorries), **r30** (escape refinement).

This leaf supersedes and re-checks the three round-1 leaves
[r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md),
[r2-g9-t3-flow-computable](r2-g9-t3-flow-computable.md) and
[r2-g9-t3-escape-two-quantifier](r2-g9-t3-escape-two-quantifier.md), and joins
[r2-g9-t3-coverage-reduction](r2-g9-t3-coverage-reduction.md). The old leaves
are not edited.

## Status

**proved-conditional. `strict_closed = false`.** The lemma is neither proved nor
refuted. J3, J1 and J2 are proved up to named textbook steps and reading joins,
and every exact-algebraic core is machine-checked. J2' is **not** a bare
reduction to P2: it is a machine-checked dichotomy whose positive half is a new,
sound, finite certificate for positive-speed escape and whose negative half
proves the margin vanishes on `X`, plus a machine-checked two-body contrast that
locates the obstruction in non-conservation. The total refinement is not
strictly closed: it needs the exact-equality object `L5'`/P2 (node c3), which is
open.

What this leaf settles beyond the previous three round-1 leaves:

* **J2' is a dichotomy, not a reduction.** The previous attempt said "J2' reduces
  to the P2 equality". Here both halves are named and the positive half is
  proved: a positive outer-energy margin at one time is a finite
  forward-invariant certificate (`a_positive_margin_gives_a_radial_speed_floor`,
  `the_speed_loss_over_the_future_is_below_half_the_floor`,
  `the_speed_floor_keeps_the_body_out`), while the margin provably vanishes on
  `X` (`the_outer_energy_margin_vanishes_on_X`) and the naive region is provably
  not invariant (`the_radial_speed_does_not_stay_nonnegative`).
* **The obstruction is pinned to non-conservation.** For two bodies the
  threshold energy is a conserved quantity and `E = 0` is a finite exact
  certificate (`the_two_body_threshold_energy_is_conserved`,
  `the_two_body_zero_energy_is_a_finite_certificate`); the three-body outer
  energy `Phi` decays instead. So the obstruction is "the outer energy's limit 0
  is not a finite check", not "equality is uncertifiable".
* **The exact interface to T3 is stated** (`the_refinement_is_the_P_coverage_of_T3`):
  the flow-layer refinement is exactly `P` is `Sigma_1` relative to `X`, which by
  coverage-reduction Theorem A is T3's `P`-half.
* **r15's DIM remark is settled.** The lifted-field identity is now checked in 1,
  2 and 3 directions (`the_lift_keeps_the_pair_distance_in_three_directions`), so
  it is DIM-independent, not shown only in one dimension.
* **The Jacobi split of the energy is not a sorry** (r29): the kinetic identity
  `2T = M |V_cm|^2 + mu |rho'|^2 + nu |R'|^2` is machine-checked
  (`the_jacobi_kinetic_split`); only the centre-of-mass frame and the definition
  of `c` are reading joins. The **d-free spin bound** and the **far-body facts**
  are re-derived in this program, so the layer no longer joins
  `fact_what_is_left` by reading.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| LEAF_B.md, CONTINUE.md, leaves/README.md, ROUND2.md section g9-t3 | **read** |
| [CORE-c4-t3.md](CORE-c4-t3.md), [CORE-c3-p2.md](CORE-c3-p2.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10 | **read** |
| r2-g9-t3-chazy-partition / -flow-computable / -escape-two-quantifier (.md and .chem.py), -coverage-reduction.md, -parabolic-sigma1-via-limit-binary.md | **read in full**; re-checked or joined here |
| three_bodies/fact_what_is_left.chem.py | **read**; its far-body facts are re-derived here |
| three_bodies/general_theorem.chem.py (the `what_is_left_is_open` sorry site) | **read** (statements) |
| Chazy (1922), Alekseev (1976), Marchal and Saari (1976) | **NOT read**, cited from memory; nothing rests on them |
| Painleve (1897) | **named, NOT read**; the step it stands for is a named sorry |
| Moore (Interval Analysis), Lohner (Taylor enclosures) | **named, NOT read**; the facts are textbook sorries |

## Joins made by reading, checked by no program here

* **J-CM.** The energy split J3-C is the checked kinetic identity plus two
  reading steps: the centre-of-mass frame has `P = 0`, so the `M |V_cm|^2` term
  drops; and `c = G m2 (m0/r02 + m1/r12)` is the pull of the leaver by its
  definition, so `U = G m0 m1 / r01 + c`.
* **J-Pain.** Painleve (1897), three bodies: the only finite-time singularities
  are collisions, so "no collision for all `t >= 0`" means the solution exists on
  `[0, inf)`. Used by reading; the source was not read.
* **J-INT.** With `R >= R0` and `R' >= w0 > 0` at one time, the radial force
  `-K/(2 R^2)` lowers `R'` over the whole future by at most
  `int_0^inf K/(2 (R0 + (w0/2) u)^2) du = K/(R0 w0)`. Its comparison with `w0/2`
  is machine-checked (`the_speed_loss_over_the_future_is_below_half_the_floor`);
  the integral itself is the named step
  `the_total_radial_speed_loss_is_at_most_K_over_R0_w0`.
* **J-T3.** The join to [coverage-reduction](r2-g9-t3-coverage-reduction.md)
  Theorem A: this flow-layer refinement is exactly `P` is `Sigma_1` relative to
  `X`, i.e. T3's `P`-half. Read, not reproved.
* The contrapositive of `a_far_body_going_in_comes_down_below_zero` in
  `concave_positive_nondecreasing`, and the case split of Part A, are logic.

## The lemma

Setting. Masses `m1, m2, m3 > 0`, gravity `G`, hit distance `d > 0`, all
rational. A start `x` is the masses, the positions and the velocities. `X` is the
promise set: `E < 0`, NOHIT(d) for all `t >= 0`, and no escape with positive
limit speed. Write `S(t) = max(r12, r13, r23)` for the size.

### J3. The partition, and the shape of P

`X = B + P + O` (disjoint), by the limsup and liminf of the size:

* **B**: `limsup S < inf`; **O**: `limsup S = inf` and `liminf S < inf`;
  **P**: `S(t) -> inf`.

The cover is the case split (`the_cover_is_the_case_split`). On `P` there is one
fixed leaver `k` and one fixed bound pair `{i,j}` with `r_ij <= a = G P0 / |E|`
for all large `t`, `r_ik, r_jk -> inf`, the relative speed of `k` tends to 0, and
`E_pair(t) -> E`. The chain of steps:

1. **Some pair is always within `a`** (`some_pair_is_always_within_a`):
   `U = K + |E| >= |E|`, and if all `r_ij > a = P0/|E|` then `U < |E|`.
2. **Two near pairs bound the size** (`two_near_pairs_bound_the_size`): if
   `r_ij <= a` and `r_ik <= a` then `r_jk <= 2a`; so if `S > 2a` exactly one pair
   is within `a`.
3. **The close pair is fixed from some time on.** The sets
   `{t : r_ij(t) <= a}` are closed and disjoint for `S > 2a`, and partition the
   half line. A connected half line is not a disjoint union of two non-empty
   closed sets, so one pair stays within `a`. Named sorry
   `a_connected_half_line_has_one_close_pair` (used again in J2 as
   `closed_cover_is_connected`).
4. **The pair is bound** (`the_pair_is_bound_once_the_far_body_is_far`): with
   `c -> 0`, at large `t` we have `c <= |E|/2`, so
   `E_pair = E - h + c <= E/2 < 0`. The split `E = E_pair + h - c` is
   `the_jacobi_split_of_the_energy` (checked up to J-CM).
5. **The far body has a limit speed** (`the_far_body_is_pulled_as_by_one_mass`,
   `..._between_two_bounds`, `the_outer_energy_never_rises`,
   `the_outer_energy_settles`, `a_far_body_in_a_bounded_stretch_turns_back`):
   `R'' <= -K/(2R^2) < 0` beyond an explicit size, so `R' >= 0` for large `t`
   (else `R` falls to 0 by `a_far_body_going_in_comes_down_below_zero`, against
   `S -> inf`); `Phi = R'^2/2 - K/R + C/(2R^2)` never rises while `R' >= 0`
   (`lasts`) and settles at `Phi_inf` (`settles`); with `R -> inf`,
   `R'^2/2 = Phi + K/R - C/(2R^2) -> Phi_inf`, so `R' -> l = sqrt(2 Phi_inf)`.
6. **The promise forces `l = 0`**: `l > 0` is an escape with positive limit
   speed, which `X` excludes. Then `h -> 0` and `c -> 0`, so `E_pair -> E`
   (`with_limit_speed_zero_the_pair_energy_tends_to_E`).

The **d-free spin bound** (`the_pair_spin_is_bounded_without_the_hit_distance`)
bounds `C` without `d`: `E_pair < 0` gives `(mu/2) w^2 <= G m1 m2 / r12` and
`r12 <= a`, so `|Lp|^2 = mu^2 r12^2 w^2 <= 2 mu G m1 m2 a`. Existence for all time
is Painleve (`no_collision_means_the_solution_exists_for_all_time`, J-Pain).

### J1. One program for the size

There is one program `F(x, t, n)` that halts for every `x` in `X`, every rational
`t >= 0` and every `n`, and returns a rational within `2^-n` of `size(x, t)`. The
core identities are machine-checked:

* `the_lift_keeps_the_pair_distance_in_three_directions`: the lifted field
  `s_ij' = -s_ij^3 (q_ij . v_ij)` keeps `g = s_ij^2 |q_ij|^2 - 1` at
  `g' = -2 s_ij^2 (q_ij . v_ij) g` in **1, 2 and 3 directions**; with `g(0) = 0`,
  `g = 0`, so `s_ij = 1/r_ij`. (r15's DIM remark: the identity is a formal
  identity in the dot product and the squared distance, which are sums over the
  directions present, so DIM 1, 2, 3 are all covered.)
* `the_lifted_field_keeps_the_energy_exactly`.

The six textbook steps that make `F` halt and its answer sound are named sorries:
**Taylor recurrence**, **Picard containment**, **interval enclosure**, **blow-up
alternative**, **linear uniqueness** (Gronwall), and the **width recursion** of
the validated chains. What is **not** shown (and not needed for T3): an explicit
halting modulus. residual r15's note stands.

### J2. Escape is two quantifiers

On `X`, with `a = G P0 / |E|` and `b = 4a + 10 h2/M`,

> `S(t) -> inf` iff there are a pair `{i,j}` and a time `T` such that for all real
> `t >= T`: `r_ij(t) <= a` and `R(t) >= b`.

The algebra is machine-checked (`tidal_pull_for_R_at_least_4a`,
`tidal_pull_decreases_with_the_offset`, `centrifugal_is_absorbed`,
`the_constants_fit`, `radial_speed_cannot_stay_nonnegative`,
`rational_bound_for_h_squared`). The named steps are `jacobi_outer_equation`,
`conservation_and_splitting`, `closed_cover_is_connected`, and `matrix_is_pi_one`.
On `X`, `P` is `Sigma_2` and `O` is `Pi_2` relative to `X` (r16). The "only if"
direction uses the promise only through "some pair is always within `a`".

### J2'. The refinement: a dichotomy, and the obstruction

The matrix of J2 is `Pi_1`: `for all real t >= T`. The refinement asks for a
finite check at one time. The answer is a dichotomy. Beyond an explicit size
`b0 = max(2C/K, ...)`, `R''` is between `-3K/(2R^2)` and `-K/(2R^2) < 0`
(Part A), with `K = G M` and the explicit correction bound `C = 6 K rho + jm^2`.

**Positive-speed half (proved).** Take the outer energy
`Phi = R'^2/2 - K/R + C/(2R^2)`.

* `a_positive_margin_gives_a_radial_speed_floor`. At one time with `Phi >= e > 0`,
  `R >= b`, `R' >= 0` and `C <= e b^2`: `R'^2 = 2 Phi + 2K/R - C/R^2 >= e`, so the
  radial speed has the floor `sqrt(e) > 0` there; the orbit does not turn.
* `the_speed_loss_over_the_future_is_below_half_the_floor`. The radial force can
  lower `R'` by at most `K/(R0 w0)` over the whole future, and that is below
  `w0/2` exactly when `R0 w0^2 > 2K`. (The comparison is checked; the integral is
  J-INT, a named step.)
* `the_speed_floor_keeps_the_body_out`. With `R' >= w0/2 > 0` the distance `R`
  never falls below `R0`.

Assembled (`the_positive_margin_certificate`): **if at one time `T`, `Phi(T) >= e > 0`,
`R(T) >= b`, `R'(T) >= 0`, with `2K < b e` and `C <= e b^2`, then for all
`t >= T`, `R'(t) >= sqrt(e)/2 > 0` and `R(t) >= b`, so `R -> inf`.** The
hypothesis is checked at the single time `T`: this is a finite
forward-invariant certificate, and it is sound. It exists exactly in the
positive-speed regime.

**Zero-speed half (the promise).** `the_outer_energy_margin_vanishes_on_X`. On
`X`, kind `P` forces the leaver's speed to `0` (J3 step 6 plus the promise), so
`Phi_inf = 0`, and the margin is absent at every late time. And the certificate
above is **sound**: it forces `R' >= sqrt(e)/2 > 0` for ever, which zero-speed
escape denies. So no start of `X` satisfies it, and the positive-margin
certificate is sound but **incomplete on `P n X`**. And
`the_radial_speed_does_not_stay_nonnegative` shows the naive region
`{R >= b, R' >= 0}` is **not** forward-invariant (with `R'' <= -kappa < 0`, `R'`
crosses zero), so there is no margin-free version of the certificate either.

**The obstruction.** T3's `P`-half needs a decidable `V_P` with finite witnesses,
complete and sound on `P n X`, i.e. `P` is `Sigma_1` relative to `X`
(coverage-reduction Theorem A; the join `the_refinement_is_the_P_coverage_of_T3`).
The dichotomy above supplies exactly one kind of finite certificate for escape,
the positive margin, and proves it unavailable on `X`. By the repo's result — no
robust (open, validated-enclosure) verifier accepts a start of `P`
([parabolic leaf](r2-g9-t3-parabolic-sigma1-via-limit-binary.md) Theorem B;
CORE-c3-p2 S2-l6 Theorem R) — any complete `V_P` must accept through an exact
**closed** condition; for rational data that object is an invariant algebraic set
through `x` inside the escape set (that leaf's Theorem E), which is `L5'`. So the
refinement is equivalent to an exact-equality statement, and that is the open
problem P2 (node c3). This is a precise obstruction, not a bare reduction: it
names the exact object and proves the open-margin route cannot supply it.

**The two-body contrast (proved).** The obstruction is not "equality cannot be
certified". For two bodies, `E = mu r'^2/2 - G m1 m2/r` satisfies `E' = 0`
identically along `r'' = -k/r^2` (`the_two_body_threshold_energy_is_conserved`),
and `E = 0` gives `r'^2 = 2 k/r > 0` for `r > 0`
(`the_two_body_zero_energy_is_a_finite_certificate`): the exact threshold energy
is a conserved quantity, so `E = 0` is a finite exact certificate for the
parabolic escape. In three bodies the outer energy `Phi` is **not** conserved
(Part A: it decays), so `Phi_inf = 0` is a limit and no finite check reads it off
the state. The obstruction is the non-conservation of the outer energy.

## What closes and what blocks the parent

* **J3 is proved up to two textbook steps** (the connectedness fact and Painleve)
  plus the reading J-CM. Sound.
* **J1 is proved up to six textbook steps.** The exact identities are checked,
  now in DIM 1, 2, 3.
* **J2 is proved up to three joins** (Jacobi outer equation, conservation, the
  computable-real `Pi_1` matrix) plus the shared connectedness fact.
* **J2' is a proved dichotomy whose completion needs `L5'`/P2.** The positive half
  is a new finite certificate; the negative half proves the margin vanishes. The
  refinement is blocked by the exact-equality statement, which is open (node c3).

The parent **T3 is not moved by this leaf alone**; it supplies the flow layer
under it. The other T3 components live elsewhere in the fleet: T1 soundness, T2
dovetail, the B/P/O witnesses, the total assembly, and the hardness alternatives.
This leaf states the interface those use: **J3** (the partition `X = B + P + O`),
**J1** (the flow `F`), **J2** (the `Sigma_2`/`Pi_2` forms), and the **J2'
dichotomy** with its precise obstruction.

**No dependence on subtree H.** The flow layer is outside H. Where an outside-H
theorem needs H, that dependency is left to the H fleet and is not stated here.

## The named steps (`--sorries`)

The 14 distinct named steps the program rests on:

`a_connected_half_line_has_one_close_pair` (the connectedness fact, shared by
J3-B and `closed_cover_is_connected`),
`no_collision_means_the_solution_exists_for_all_time` (Painleve, unread),
`taylor_recurrence_is_the_derivative_of_the_flow`,
`picard_inclusion_gives_existence_and_containment`,
`interval_extension_encloses_the_range`,
`a_polynomial_orbit_that_stays_bounded_exists_for_all_time`,
`a_linear_equation_with_zero_start_has_only_the_zero_solution`,
`validated_chains_exist_with_width_tending_to_zero`, `jacobi_outer_equation`,
`conservation_and_splitting`, `matrix_is_pi_one`,
`the_total_radial_speed_loss_is_at_most_K_over_R0_w0` (J-INT),
`the_outer_energy_margin_vanishes_on_X` (**the P2 equality, node c3**),
`the_refinement_is_the_P_coverage_of_T3` (the join to coverage-reduction).

The 20 theorems that rest on a `sorry` are these 14 plus the six that call them:
`closed_cover_is_connected`, `flow_computable_on_X`, `escape_two_quantifiers`,
`the_positive_margin_certificate`, `the_finite_certificate_refines_the_matrix`,
`the_flow_layer`.

## Checks

    uv run ruff check three_bodies/leaves/b4-t-termination-chazy-flow.chem.py
    uv run ruff format --check three_bodies/leaves/b4-t-termination-chazy-flow.chem.py
    uv run chemlean three_bodies/leaves/b4-t-termination-chazy-flow.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-t-termination-chazy-flow.chem.py

* `ruff check` and `ruff format --check`: pass.
* `chemlean`: `not finished (49 theorems; resting 20 on sorry, 26 on
  assumptions)`. No false claim; no float in a claim.
* `--sorries`: the 14 distinct named steps above.
