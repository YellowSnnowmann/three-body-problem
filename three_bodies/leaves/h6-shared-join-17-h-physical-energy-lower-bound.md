# h6-shared-join-17-h-physical-energy-lower-bound: the physical outer energy is at least -K/R_phys

Shared join **h-physical-energy-lower-bound** (an exact algebraic fact about the exterior chart,
not a chemlean rule). It closes, once, the read step that
[h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) uses at section 3,
test (L), and that its program takes as a hypothesis: `B_phys >= -K/R_phys` gives
`-rho B_phys/p^2 <= rho K xi_ph`. The same sentence appears verbatim in
[h4-k4-cnew-map-h4-two-ends](h4-k4-cnew-map-h4-two-ends.md) section 7. No consumer statement
changes; the inequality is unchanged and is now derived rather than read.

**Status: proved. No analysis base, no `sorry`, no join made only by reading, no open reduction,
no missing case.** Every step is exact algebra or the single real fact `|zeta|^2 >= 0` (a squared
length is not negative), and the companion program checks all of it. The proof is **not**
strictly closed only because [H-CLOSURE](H-CLOSURE.md) also requires an independent second-agent
check of the argument, which this single-agent pass did not perform (section H). Unlike the
`h-cauchy`, `h-ode` and `h-weierstrass` shared joins, there is no analytic or topological base
barring closure: the only inputs are definitions plus a square.

## The shared statement

Let `p > 0`, `K > 0`, `rho > 0`. Let `Y` be the physical outer position of the third body
relative to the pair centre and `V` its physical velocity, so the physical outer radius is
`R_phys = |Y| > 0`. The physical outer Kepler energy is

    B_phys := |V|^2/2 - K/R_phys                                              (note 95 sec 1).

Let the exterior chart of note 185 section 2 describe this **same physical outer state** by

    xi_ph := 1/(p^2 R_phys),        zeta_ph := V/p,        N := Y/R_phys.

(The chart relabels the one physical outer state by its inverse radius and its scaled velocity;
it does not move the state. See
[h4-k4-cnew-exterior-chart-identification](h4-k4-cnew-exterior-chart-identification.md)
section 7.1, where `xi` and `zeta` are the inverse radius and the scaled velocity of the one
physical outer state. This file does not depend on that leaf; section A derives everything from
the definitions.)

**SJ (physical energy lower bound).**

1. **(Chart identity.)** `B_phys = p^2 (|zeta_ph|^2/2 - K xi_ph)`.
2. **(Lower bound.)** `B_phys >= -K/R_phys = -K xi_ph p^2`.
3. **(Weighted form.)** `-rho B_phys/p^2 <= rho K xi_ph`.
4. **(Sharpness.)** `|zeta_ph| = 0` is exactly equality in (2) and (3); if `|zeta_ph| != 0`
   both inequalities are strict.

No hypothesis links `d` to `p` and none is introduced: the statement is about one physical outer
state and holds for every `p > 0`, `K > 0`, `rho > 0`, `R_phys > 0`.

## Proof

### A. The chart identity

`B_phys = |V|^2/2 - K/R_phys` by the definition above. Substitute `V = p zeta_ph` and
`R_phys = 1/(p^2 xi_ph)` (the second is `xi_ph p^2 R_phys = 1`, the definition of `xi_ph`):

    B_phys = |p zeta_ph|^2/2 - K p^2 xi_ph
           = p^2 |zeta_ph|^2/2 - K xi_ph p^2
           = p^2 (|zeta_ph|^2/2 - K xi_ph).

Both substitutions are exact; the middle line uses `|p zeta|^2 = p^2 |zeta|^2` for `p > 0`, and
the last factors out `p^2`. This is theorem
`the_exterior_chart_energy_is_p_squared_times_the_xi_form`, whose two claims are
`p^2 (|zeta|^2/2 - K xi) = B` and `K xi p^2 = K/R` under `xi p^2 R = 1`.

### B. The lower bound

`|zeta_ph|^2 >= 0` because it is the squared Euclidean length of the real velocity vector
`zeta_ph = V/p`. Hence `|zeta_ph|^2/2 - K xi_ph >= -K xi_ph`. Multiplying by `p^2 > 0` and using
A,

    B_phys = p^2 (|zeta_ph|^2/2 - K xi_ph) >= -K xi_ph p^2 = -K/R_phys.

The equality `K xi_ph p^2 = K/R_phys` is A again (it is `xi_ph p^2 R_phys = 1`). This is theorem
`the_physical_energy_is_at_least_minus_k_over_r`, and the equivalent form
`B_phys >= -K xi_ph p^2` is `the_lower_bound_reads_as_minus_k_xi_p_squared`.

### C. The weighted form

`-rho/p^2 < 0` since `rho > 0` and `p > 0`. Multiplying B by this negative number reverses the
inequality:

    -rho B_phys/p^2 <= -rho (-K xi_ph p^2)/p^2 = rho K xi_ph.

This is the shared inequality of the task. The one-line theorem `the_shared_lower_bound` states
it directly from the chart form and the definition `xi_ph p^2 R_phys = 1`, with nothing else
assumed; `the_weighted_lower_bound` isolates the sign step (it takes B, hence
`B >= -K xi p^2`, as its hypothesis, which is B).

### D. Sharpness

If `zeta_ph != 0` then `|zeta_ph|^2 > 0`, so `|zeta_ph|^2/2 - K xi_ph > -K xi_ph` and, after
multiplying by `p^2 > 0`, `B_phys > -K/R_phys`. Hence (2) and therefore (3) are equalities
exactly when `zeta_ph = 0`, i.e. when the outer velocity vanishes. This is theorem
`the_bound_is_an_equality_only_at_rest`; the exact sample `p = K = R = xi = 1`
(`the_bound_is_sharp_at_zero_velocity`) shows `B = -1 = -K/R` at `zeta = 0` and
`B = -1/2 > -1` at `zeta = 1`. This is the honest sense in which the bound is sharp: it is not
improvable by a constant, since the kinetic term is genuinely zero at rest.

## E. The consumer's instance, checked

**h4-k4-cnew-traverse-end-energy-tests** (h4-k4-cnew-traverse-end-energy-tests.md), section 3,
test (L), reads: "Take a physical point with `rho K xi_ph <= d` (`xi_ph = 1/(p^2 R_phys)`). There
`-rho B_phys/p^2 <= rho K xi_ph <= d` since `B_phys >= -K/R_phys = -K xi_ph p^2` (note 185
section 2)." Its program `low_end_test_at_a_remote_point` then uses `D <= rho K xp + A x^3` as a
hypothesis and does not derive the middle inequality. The instance is exactly SJ with the
consumer's names: `xp = xi_ph`, `P = p^2`, and `D := -rho B_phys/p^2`. Substituting:

* `B_phys >= -K xi_ph p^2` is SJ(2) with `xi_ph = xp`;
* dividing by `p^2` and multiplying by `rho > 0` gives SJ(3), `-rho B_phys/p^2 <= rho K xp`;
* the consumer's `rho K xp <= d` then gives `-rho B_phys/p^2 <= d` as it writes.

The composition `D <= -rho B_phys/P + A x^3` and `-rho B_phys/P <= rho K xp` imply
`D <= rho K xp + A x^3` is theorem `the_consumer_low_end_uses_the_bound`. Nothing in the
consumer's statement is weakened and no hypothesis is added: the bound it needs is SJ(3) verbatim.

**Related use, not a task consumer.** [h4-k4-cnew-map-h4-two-ends](h4-k4-cnew-map-h4-two-ends.md)
section 7 (L) states the identical sentence: "`-rho B_phys/p^2 <= rho K xi_ph <= d` (because
`B_phys >= -K/R_phys = -K xi_ph p^2`)". I read it; SJ covers that instance too. It is not in the
task's consumer list and is not claimed as one. The same lower bound is also what note 185
section 6 invokes ("`B_physical >= -K/R_physical` imply `t <= C_1 xi_ph`"), which I read as the
source of the statement, not as a consumer.

## F. What is a definition and what is not

The proof uses exactly three inputs and no claim of any other leaf or note:

1. **The outer energy definition** `B = |V|^2/2 - K/R`, with `R = |Y|` (note 95 section 1). This
   defines `B`; it is not an assertion about dynamics. Section 1 of note 95 writes
   `ε = |u|^2/2 - 1/r`, `B = |V|^2/2 - K/R` with `r = |q|`, `R = |Y|`, `u, V` the respective
   velocities.
2. **The exterior chart definitions** `xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p` (note 185
   section 2). Their only use is `xi_ph p^2 R_phys = 1` and `V = p zeta_ph`. These name the
   same outer state; section 7.1 of the exterior-chart-identification leaf records the exterior
   chart as the polar form of the scaled outer position (its proved part 3a), and section 6
   of that leaf already records `B = p^2(|zeta|^2/2 - K xi)` as an exact program check. This file
   re-derives that identity from the two definitions, so it does not depend on that leaf.
3. **`|zeta_ph|^2 >= 0`.** The squared length of a real vector. This is the only inequality in
   the proof; `chemlean` searches over squares and proves it as `p^2 zeta^2/2 >= 0` (the theorem
   passes with only the definitional `xi p^2 R = 1` given).

Nothing analytic, topological or asymptotic is used. There is no `d` and no limit `p -> 0`; the
identity holds at every `p > 0`. There is no float: the sample theorem uses exact rationals.

## G. Sources actually read

* [Note 185](../notes/185-b-shrinking-band.md) sections 2 and 6, the cited passages. **Read.**
  Section 2: "Use the exterior chart of note 52 with `ξ = 1/(p²R)`, `N = Y/R`, `ζ = V/p`", the
  normal form (1), `D(t) = −ρ B_physical/p² + O(p⁴ξ³)` (2), and "`B ≥ −K/R`". Section 6: "Write
  `ξ_ph = 1/(p² R_physical)`", "`(2)` and `B_physical ≥ −K/R_physical` imply `t ≤ C₁ ξ_ph`
  everywhere". I did **not** read the whole note; I read these two sections (and the statement
  lines of section 1) directly. Nothing rests on the unread parts.
* [Note 95](../notes/95-b-forced-pair.md) section 1. **Read.** The definitions
  `R = |Y|`, `B = |V|^2/2 - K/R`, and line 128's "use `B ≥ −K/R` and `r ≥ 1`".
* [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md): **read in
  full**, all sections 1 to 8, including section 3 test (L) and its "Joins made by reading"
  entry "`-rho B_phys/p^2 <= rho K xi_ph` from `B_phys >= -K/R_phys`: note 185 sections 2 and 6.
  Read." Its program `h4-k4-cnew-traverse-end-energy-tests.chem.py`: **read** the header and the
  theorem `low_end_test_at_a_remote_point`, where `D <= rho K xp + A x^3` is a hypothesis.
* [h4-k4-cnew-exterior-chart-identification](h4-k4-cnew-exterior-chart-identification.md):
  **read in full**, for section 6's `B = p^2(|zeta|^2/2 - K xi)` and section 7.1's statement
  that the exterior chart relabels the outer state. It is context, not a premise.
* [h4-k4-cnew-map-h4-two-ends](h4-k4-cnew-map-h4-two-ends.md): **read** the head and section 7
  (L) (the related use above); not used as a premise.
* [H-CLOSURE](H-CLOSURE.md): **read**, sections 1 and 5, for the strict-closure rule (a second
  agent must check).
* chemlean's `docs/specs/language.md` and `docs/specs/every-case.md` (the editable checkout):
  **read**, before writing the program.

No outside paper or textbook. No float run.

## H. Joins made by reading (none beyond definitions) and the exact blocker

* **No claim of another leaf or note is a premise.** Items 1 and 2 of section F are definitions
  of the objects (`B`, `xi`, `zeta`); item 3 is a square. The chart identity SJ(1) is re-derived
  here from those definitions and program-checked; it is not imported from the
  exterior-chart-identification leaf.
* **No `sorry`.** The companion program lists none; `--sorries` prints the program line and no
  sorry entry.
* **No open reduction.** The inequality is not reduced to any other obligation.
* **The exact blocker to `strict_closed`:** [H-CLOSURE](H-CLOSURE.md) requires an independent
  second-agent check of the argument. This pass is a single agent, so it cannot certify its own
  proof, exactly as the other shared-join files record. There is **no** analysis base and **no**
  read join to bar closure; a second agent reading sections A-D and running the program is the
  whole remaining obligation. The honest status is `proved` with `strict_closed = false`.

## I. Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-17-h-physical-energy-lower-bound.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-17-h-physical-energy-lower-bound.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-17-h-physical-energy-lower-bound.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-17-h-physical-energy-lower-bound.chem.py

Exact outputs:

    h6-shared-join-17-h-physical-energy-lower-bound.chem.py: ok (8 theorems; resting 7 on assumptions)
    h6-shared-join-17-h-physical-energy-lower-bound.chem.py: ok (8 theorems; resting 7 on assumptions)
    All checks passed!
    1 file already formatted

The first two lines are `chemlean` and `chemlean --sorries`; both exit `0`, and `--sorries` lists
no sorry. The "resting on assumptions" are the `with given(...)` hypotheses: the definitional
`xi p^2 R = 1` in six theorems, and the sign step's hypothesis `B >= -K xi p^2` in
`the_weighted_lower_bound`, which is SJ(2). The main theorem `the_shared_lower_bound` rests only
on the definition. The one theorem resting on nothing, `the_bound_is_sharp_at_zero_velocity`, is
a sample in exact rationals; no theorem is vacuous, and none checks an `0 == 0`-type identity.

`--sorries` on `general_theorem.chem.py` was **not** run: this leaf edits no file that program
imports, and full-repo checks belong to the final judge. No commit was made, no other file was
edited, and chemlean was not touched.
