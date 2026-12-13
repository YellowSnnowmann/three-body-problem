# b4-m1-margin-c8: the launch chain, rate derived, Lipschitz direct, and completeness does not shrink L

Serves node `m1-margin` (residual **m1-margin-r30**) and the class-L rows of the
`t1-hypothesis-ledger`: **P1.LAUNCH**, **S2.NEXT_LAUNCH**, **M1.REENTRY_LAUNCH**. Kind:
computation. It reworks the three round-2 leaves `r2-g4-ledger-L1/L2/L3` and supersedes the v1 of
this stem.

Program: `b4-m1-margin-c8-l1-l2-l3-launch-chain.chem.py`.
Runs: **35 theorems; resting 3 on `sorry`, 28 on `given` assumptions.**
`--sorries` lists exactly three: `picard_a_priori_enclosure_gives_existence_and_inclusion`,
`lagrange_remainder_encloses_the_taylor_step`, `validated_enclosure_convergence`.

Status: **proved-conditional.** Two of the five v1 sorries are **removed** and one **precise
obstruction** is added.

1. The v1 `mean_value_inequality_on_a_convex_box` sorry is gone. The margin is **ball-Lipschitz by
   direct elementary inequalities** between two points (reverse triangle, triangle inequality,
   AM-GM, Cauchy-Schwarz), with no mean value theorem and no convexity (Part C).
2. The v1 `interval_newton_locates_the_crossing_time` sorry is gone. The forward crossing is
   chemlean's `happens` and its uniqueness is strict monotonicity (Part D).
3. A **precise obstruction** (Part E): L1's completeness needs a strict gap floor `g* > d` on the
   true image over the window, and for a launch chain that window is the excursion between two
   outward crossings. Admission certifies the **osculating** pair floor at the crossing instant,
   a quantity distinct from the current gap — it does **not** bound the excursion's future minimum gap.
   `b4-m1-margin-a2` states exactly this: its compact-phase clause `(i-c)` is "separate and is the
   S2 obligation", and it is "not implied by the launch margins". So v1's step "an admitted
   excursion has a strict gap floor `g* > d` by a2" is **unwarranted**, and the claimed shrink of
   class L to a one-step L1'+L2' is conditional on the S1/S2 excursion floor (a DR/peri input), not
   on admission. **Class L is relocated, not shrunk.**

The three remaining `sorry`s are the genuinely analytic facts. `strict_closed` is **false**.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `r2-g4-ledger-L1-validated-return-enclosure.{md,chem.py}` | **read in full.** Routine V, Theorems 1-4, and the review caveat (augmented rate "not derived"). |
| `r2-g4-ledger-L2-launch-admission-from-enclosure.{md,chem.py}` | **read in full.** Theorem 2 (point case), radius `r = w + F(|rho(c)|+w)/tau`, H-A join. |
| `r2-g4-ledger-L3-p1-launch-finite-chain.{md,chem.py}` | **read in full.** Induction Q(i); the honest "does not shrink class L". |
| `b4-m1-margin-local-07-validated-admission.{md,chem.py}` | **read in full.** Its Part 2 rate is corrected here (factor 2). |
| `b4-a-admission-launch-chain.{md,chem.py}` | **read in full.** Independent parallel: it proves the same L2 ball-Lipschitz directly (no MVT) and the L3 chain induction, and states the same completeness obstruction. Cited, not duplicated. |
| `b4-m1-margin-a2-margin-iff-bounded-diameter.md` (sections 0, 1) | **read.** Its verdict: `(i-c)` the compact-phase floor is "separate and is the S2 obligation"; not implied by the launch margins. |
| `CORE-c1-drift.md` | **read in full.** The a2 row's verdict and the "not a drift problem" synthesis. |
| `CONTINUE.md`, `LEAF_B.md`, `leaves/README.md`, `three_bodies/leaves/ROUND2.md`, `B-NONH-AUDIT.md` (section 6) | **read** for the residual, the class-L rows, the core context. |
| chemlean `docs/specs/language.md`, `orbits.md`, `sorry.md` | **read**, for `given`, `show`, `happens`, `lasts`, `repeats`, `gronwall`, and what `reaches` checks. |
| `b4-m1-margin-c10-textbook-joins-and-symmetry.md` (sections 0, 1) | **read in part.** |
| `c1-a1-launch-J-from-strict-gap-floor.md`, `s2-exit-margin-lipschitz.md` | **quoted** through the CORE-c1-drift summary and the L1/L2 leaves; not read directly here. |
| Lohner, Moore, Tucker, Makino-Berz; GMPS; FHL; Herman | **not read.** Named only as where the three textbook facts live. Nothing rests on an unread source except the three `sorry`s, which say so. |
| Float runs | **none.** Every program number is an exact rational; the one numeric line in Part B is a computed rational check, marked as evidence, and enters no theorem. |

## Setup and conventions

Bodies `i = 1,2,3`, masses `m_i > 0`, `G = 1`, `M = m_1+m_2+m_3`, positions in `R^D`, `D = 2` or
`3`. The **augmented state** is `y = (x, v, rho)`, one `rho_ij` per pair. The **augmented field**
`F` is

    x_i' = v_i,   v_i' = sum_{j != i} m_j rho_ij^3 (x_j - x_i),   rho_ij' = -rho_ij^3 (w_ij . z_ij),

`w_ij = x_i - x_j`, `z_ij = v_i - v_j`. It is polynomial of degree 5 (`x_i'` is degree 1, `v_i'`
degree 4, `rho_ij'` degree 3+1+1 = 5), no division. The
**constraint** is `c = rho_ij^2 |w_ij|^2 - 1`; the program shows `c' = -2 rho_ij^2 (w_ij.z_ij) c`
(`the_inverse_gap_constraint_is_invariant_in_space`). So a lift that starts on `c = 0` keeps
`|w_ij|^2 = 1/rho_ij^2 > 0` and projects to a collision-free three-body solution. This is L1's
reading, used as a hypothesis.

**Norm.** The plain supremum norm on the augmented coordinates. **Box bounds** on a state box `K`:
every gap `|w_ij|` in `[d, Delta]`, hence `rho_ij` in `[1/Delta, 1/d]`; every relative speed
`|z_ij| <= V`. Every constant below is a rational function of `m_i, d, Delta, V, D`.

## Part A. What L1, L2, L3 left open, and what this version changes

- **L1.** Theorem 2 (soundness) is fine. Theorem 4 (completeness) is the named `sorry`
  `validated_enclosure_convergence`; its rate used `L_alg` for the *original* acceleration field,
  and the review caveat says the routine's own augmented rate was not derived.
- **L2.** The set `A_u` was defined but `A(x)` was undefined; the Lipschitz constant `L_j` was
  imported from `s2-exit-margin-lipschitz`, whose calculus step is a `sorry`.
- **L3.** The chain proves only "accept implies claim" (soundness). It does not shrink class L.

This version: derives the augmented rate (Part B), proves the margin ball-Lipschitz directly
(Part C, removing the imported calculus `sorry`), proves the crossing without interval-Newton
(Part D, removing that `sorry`), and gives the precise obstruction for the completeness `sorry`
(Part E).

## Part B. The augmented wrapping rate, derived (and the factor-2 correction)

**Entry bounds of the augmented interval Jacobian** (program Part 2, machine-checked). For one
pair, `rho d <= 1`:

| entry | value | bound | theorem |
|---|---|---|---|
| `d v_i'/d x_j` (`j != i`) | `m_j rho^3 I` | `m_j/d^3` | `a_mass_entry_of_the_velocity_block_is_bounded` |
| `d v_i'/d rho_ij` | `3 m_j rho^2 (x_j-x_i)` | `3 m_j Delta/d^2` | `a_velocity_to_rho_entry_is_bounded` |
| `d rho_ij'/d v_i` | `-rho^3 w_ij` | `Delta/d^3` | `a_rho_to_velocity_entry_is_bounded` |
| `d rho_ij'/d x_i` | `-rho^3 z_ij` | `V/d^3` | `a_rho_to_position_entry_is_bounded` |
| `d rho_ij'/d rho_ij` | `-3 rho^2 (w.z)` | `3 Delta V/d^2` | `the_rho_diagonal_entry_is_bounded` |

Each bound is division-free: `(m rho^3)^2 d^6 <= m^2` from `rho d <= 1`; the coupling uses
`|w|^2 <= Delta^2`; the diagonal uses the Lagrange identity `(w.z)^2 <= |w|^2|z|^2`
(`the_dot_product_square_is_at_most_its_norm_product`, proved by completing the square) and
`(w.z)^2 <= Delta^2 V^2` (`the_dot_product_square_is_at_most_Delta_squared_V_squared`).

**Row sums, with the factor 2.** The `v_i` row (coordinate `alpha`) has `-S_i I` at `x_i` and
`m_j rho_ij^3 I` at each `x_j`, where `S_i = sum_{j!=i} m_j rho_ij^3`. Summing absolute values over
the `x` columns gives `S_i + sum_{j != i} m_j rho_ij^3 = 2 S_i`, because **both signs are counted**.
This factor 2 is the correction: `b4-m1-margin-local-07` writes the mass term as `(M-m_i)/d^3`,
which is only `S_i`, so its `Lambda_v` is not an upper bound. Adding the `rho` coupling gives, for
the worst body,

    Lambda_v = 2 (M - m_min)/d^3 + 3 (M - m_min) Delta/d^2  <=  2 M/d^3 + 3 M Delta/d^2,

proved as `the_velocity_row_sum_is_twice_the_mass_over_d_cubed_plus_the_coupling`. The `rho_ij'`
row has two position entries `rho^3 z` and two velocity entries `rho^3 w`, plus the diagonal. With
`|z|_1 <= 2V`, `|w|_1 <= 2Delta` (`D <= 3`), `2 rho^3(|z|_1+|w|_1) <= 4(V+Delta)/d^3`
(`the_rho_row_position_velocity_coupling_is_bounded`), so

    Lambda_rho = 4 (V + Delta)/d^3 + 3 Delta V/d^2.

The `x_i'` row is the identity on `v`, row sum 1. Therefore

    L_F := max( 1,  2 M/d^3 + 3 M Delta/d^2,  4 (V+Delta)/d^3 + 3 Delta V/d^2 )

is an upper bound on the induced supremum norm of the augmented interval Jacobian on `K`, hence a
Lipschitz constant of `F` there (Part C's direct argument supplies the last step). Under a general
`G` every acceleration scales by `G`.

**The rate, not its square root.** In the plain supremum norm the Lipschitz constant *is* the row
sum `Lambda_F`; a step of length `h` multiplies a box width by at most `1 + h Lambda_F`, and after
`T/h` steps the width is at most `e^{Lambda_F T}` times its start. L1's `sqrt(Lambda)` belongs to
its *weighted* norm `max(L|dx|, |dv|)` where `L^2 = Lambda`; that sqrt is a norm artefact and does
not appear in the plain-norm rate. `the_width_obeys_gronwall_with_the_augmented_rate` checks, through
chemlean's `gronwall`, the drift step `g' <= L_F g + C => g(t) <= e^{L_F t} g(0) + (C/L_F)(e^{L_F t}-1)`
that turns the per-step Taylor inflow `C h^p` into a bound on the true orbit.

**Evidence, not proof, for the correction (computed, exact rational).** At the equilateral
configuration with all gaps 1, masses `(0.7, 1.3, 2.1)`, `d = Delta = 1`, the true max-norm `v`-row
sum is `17` for body 0, `14` for body 1, `10` for body 2. The sibling's
`(M-m_i)(1/d^3 + 3 Delta/d^2)` gives `68/5 = 13.6`, `56/5 = 11.2`, `8` — **below** the truth for
every body. The factor-2 bound gives `17` for all bodies (with `M - m_min`). So the sibling's
rate cannot be used as an upper bound. (v1's "13.85" figure is not the max-norm row sum and is
dropped; this check is reproducible and enters no theorem.)

## Part C. The margin is ball-Lipschitz, proved directly (no mean value theorem)

This removes the v1 `mean_value_inequality_on_a_convex_box` sorry. The slots are
`j_0 = E_pair - E - theta_E` with `E_pair = n|v|^2/2 - k/|r|`, `j_ab = |r_ab x v_ab|^2/(2 kappa_ab) -
theta_ab`, and `j_R = dist(|Y|, Sigma_A) - theta_R`. `E` and the thresholds are fixed constants, so
each slot differs between `z` and `z'` by the same function as the quantity named. Every bound is a
difference inequality between two points of the ball, with no derivative and no convexity.

- **E_pair slot.** `|Delta E_pair| <= n V |dv| + (k/d^2)|dr|`.
  - kinetic: `| |v|^2 - |v'|^2 | <= 2 V |v-v'|` (reverse triangle for squares, `|v|,|v'| <= V`),
    then scale by `n/2` (`the_kinetic_half_of_the_pair_energy_is_lipschitz`);
  - potential: `|1/|r| - 1/|r'|| = ||r'|-|r||/(|r||r'|) <= |r-r'|/d^2` (reverse triangle,
    `|r|,|r'| >= d`), then scale by `k` (`the_potential_half_of_the_pair_energy_is_lipschitz`);
  - triangle inequality adds the halves (`the_triangle_inequality_combines_two_slot_bounds`).
- **Floor slot.** `|Delta |r x v|^2| <= 2 Delta V |r'xv' - rxv|`
  (`the_floor_slot_reduces_to_the_cross_product_difference`). Bilinearity
  `r'xv' - rxv = dr x v + r x dv + dr x dv`, two-term Cauchy-Schwarz
  (`the_two_term_cauchy_schwarz`) and AM-GM
  (`the_product_of_the_two_parts_is_at_most_half_the_sum_of_squares`) give
  `|r'xv'-rxv| <= c sqrt(Delta^2+V^2) dz + (c^2/2) wball dz`, and
  `the_floor_lipschitz_constant_assembles` gives `|Delta G| <= L_floor dz` with
  `L_floor = 2 Delta V (c sqrt(Delta^2+V^2) + (c^2/2) wball)`, divided by `2 kappa_ab`.
- **R slot.** `L_R = 1` (`the_R_slot_is_one_lipschitz`), and a lower bound on every slot is one on
  the margin (`a_lower_bound_on_every_slot_is_a_lower_bound_on_the_margin`).

Every step is an elementary inequality between values at `z` and `z'`; the program checks the
reverse-triangle, speed-square, inverse-distance, triangle-combination, AM-GM, Cauchy-Schwarz and
floor-assembly steps exactly. The only hand step is the vector assembly (`|dr| <= c s1`,
`|dv| <= c s2`, `|r x dv| <= |r||dv|`), the definition of the norm and of the cross product. The
route is the same as the independent `b4-a-admission-launch-chain`; here it replaces the imported
Lipschitz `sorry` of this stem.

**The admission test.** Let `c` be an exact rational centre, `w >= 0` an enclosure radius, `tau > 0`,
`F >= 0` a speed bound, and `r = w + F(|rho(c)| + w)/tau` (the crossing-time radius,
`the_crossing_radius_carries_the_flown_term`). If `mu(c) - L_j r >= u' > 0`, then the crossing state
`z*` in `B(c,r)` is admitted: `mu(z*) >= mu(c) - L_j r >= u'` and `rho(z*) = 0`
(`a_centre_margin_beyond_the_inflated_loss_is_admission`). This is a finite exact rational test.
`A(x)` is now defined, and its Lipschitz constant is explicit and, apart from the vector assembly,
proved.

## Part D. The crossing without interval-Newton

The v1 `interval_newton_locates_the_crossing_time` sorry is removed. Let `g = rho o z = |Y| - S`,
`C^1` on the window with `g' = Y.V/|Y| >= tau > 0`. From `g0 < 0`, chemlean's `happens` gives the
forward crossing `g >= 0` (`the_crossing_is_reached_when_the_section_function_rises`); strict
monotonicity `g2 - g1 >= tau(t2 - t1)` with `tau > 0` makes the zero unique
(`a_strictly_rising_section_function_has_at_most_one_zero`). The two-sided intermediate value
theorem is the textbook fact now folded into the completeness `sorry`, not a separate one.

## Part E. The finite chain, and the precise obstruction: completeness does not shrink class L

**The chain (soundness).** A **witness** is `k >= 1`, times `0 = t_0 < ... < t_k` as validated
intervals `T_i` with `sup T_{i-1} < inf T_i`, and boxes `B_0 = {x}, ..., B_k`. The chain is checked
by L1 soundness on each step plus the admission test at each `B_i`.

**Claim (P1.LAUNCH, soundness).** If the routine accepts the witness for the exact rational `x`,
then for every `i <= k`: `X` on `[0,t_i]` lies in the union of the step tubes; `X(t_i) in B_i`;
`B_i` is admitted; and the outward crossings of `X` on `[0,t_i]` are exactly `t_1..t_i`. Induction
on `i`; the only use of exactness is `B_0 = {x}`. The bookkeeping is machine-checked:
`a_chain_of_launches_takes_at_least_n_tau0` (one launch per step, time `>= n tau0`) and
`a_chain_length_is_not_bounded_by_the_time_it_reaches`. The induction Q(i) itself is a hand step;
the flow and crossings are not modelled in chemlean.

**The obstruction (this is new over v1).** L1 completeness (recognition) needs a horizon `T` and a
strict gap floor `g* > d` for the **true image on the window**. For a launch chain the window is the
**excursion** between two consecutive outward crossings. Admission at a launch certifies three
slots:

- `j_0 = E_pair - E - theta_E >= u > 0` — the energy/turn margin at the crossing instant;
- `j_ab = (osculating pair floor) - d >= u > 0` — the osculating pericentre lower bound at the
  crossing instant;
- `j_R >= u > 0`.

**None of these bounds the excursion's future minimum gap.** `H`-box bounds the **current** gap
`|r_ab| >= d` on the small ball; the pair floor bounds the **osculating** pericentre; the actual
orbit is perturbed by the third body, and its minimum gap over the excursion is a separate dynamical
quantity. `b4-m1-margin-a2` says exactly this. Its equivalence `(i)_S <=> (ii)` splits into three
pieces, and its own verdict is: **"Theorem C (the strict floor) is the compact-phase clause `(i-c)`,
which is separate and is the S2 obligation"**, and (CORE-c1-drift, a2 row) **"the compact-phase
floor is not implied by the launch margins."**

An exact rational witness supports the local part: a bound Kepler pair with pericentre `q = 1/2`,
apocentre `Q = 3/2`, `kappa = 1`, `h^2 = 3/4`, `d = 1` has current gap `Q = 3/2 >= d` (so `H`-box
holds) but pair floor `h^2/(2 kappa) = 3/8 < d`, so the floor slot is `-5/8 < 0 <= u'`
(`the_obstruction_state_is_a_bound_kepler_pair`, `the_gap_hypothesis_does_not_bound_the_pair_floor`).
So `H`-box does not bound the pair floor.

**Consequence.** v1's Part D step — "an admitted excursion has a positive turn margin at both ends,
so by the turn sandwich (`b4-m1-margin-a2`) its compact phase has a strict gap floor `g* > d`" — is
**unwarranted**: it uses the direction a2 explicitly does not give. Therefore the claimed shrink of
class L to a one-step L1'+L2' is **conditional on the S1/S2 excursion floor** (the DR/peri input,
a named `sorry` of `b4-m1-margin-a2` / `local-05`), not on admission. Precisely:

- **Finite prefixes.** P1.LAUNCH and each finite prefix of S2.NEXT_LAUNCH / M1.REENTRY_LAUNCH
  reduce to **three** one-step statements: L1' (sound enclosure + recognition, whose rate is the
  derived `L_F` but whose **hypothesis is the excursion floor**), L2' (the admission test of
  Part C), and **E** (the excursion gap floor `g* > d`, i.e. the S1/S2 obligation). v1 claimed only
  L1'+L2'; the third is not removable.
- **Boundary.** Even given the floor, the marginal admitted launch with floor exactly `d`
  (`delta = 0`) is the grazing case `g* = d`, which L1 says **no** gap-floor certificate recognises
  (class E). So recognition is not total even over admitted starts.
- **The infinite case is not L.** For an orbit with infinitely many trips, no finite `k` covers
  them; one margin for *all* trips is class **K**, and `m1o-no-summable-shortcut` shows a sum of
  per-trip bounds does not close it.

So class L is **relocated** to the S1/S2 excursion floor, not shrunk to a mechanical step. This
matches the independent `b4-a-admission-launch-chain` section 5, which locates the same missing
input (its COMP = the S1 excursion floor).

## Part F. What is shown, what is not

**Shown in the program (35 theorems).** Part 1 constraint identity. The five augmented-Jacobian
entry bounds. The factor-2 `v`-row sum and the `rho`-row coupling. The Lagrange identity in space.
The direct ball-Lipschitz bounds for the E_pair slot (kinetic, potential, triangle), the floor slot
(reverse triangle, AM-GM, Cauchy-Schwarz, assembly) and the R slot, and the min-combination. The
Gronwall drift step. The admission-box inequality and the crossing-time radius identity. The
crossing by `happens` and its uniqueness by monotonicity. The chain bookkeeping and the no-time-bound
example. The obstruction witness (Kepler pair: gap above `d`, floor below `d`).

**Named `sorry`s (three, analytic, not read).**
`picard_a_priori_enclosure_gives_existence_and_inclusion`;
`lagrange_remainder_encloses_the_taylor_step`;
`validated_enclosure_convergence` (with the derived `L_F`; the constant `C` is not derived, and
Part E shows its hypothesis is not supplied by admission). For a **concrete** box the first two are
supplied machine-checked by chemlean's `reaches` rule (Taylor models + Lohner + outward rounding,
`docs/specs/orbits.md`); the general symbolic completeness stays named.

**Hand joins (no program checks them).** The summation and the max in `Lambda_F`, and the
plain-sup-norm statement that the Lipschitz constant is the row sum; the reading that a lift on the
constraint is the true three-body flow (L1's); the vector assembly of the ball-Lipschitz bounds and
of `|z(t)-z'| <= F|t-t'|`; the definition of `Acc_u` and `A(x)`; the chain induction Q(i); the
`E_hi` energy slot. These are shared with `b4-a-admission-launch-chain`, cited, not re-claimed.

**Not shown.** The three analytic facts; the constant `C`; chain completeness (T3); that `B_k` is
the last outward crossing (nodes Z/K/P); the excursion gap floor `g* > d` (the S1/S2 obligation,
node S1 / DR); any decision of a rational start's fate; the infinite-trip margin (class K, H fleet).
No H dependency in this leaf's interface: the inputs are the one-step enclosure (L1), the admission
test (L2), and now the excursion floor (E). `strict_closed = false`.

## Checks

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-c8-l1-l2-l3-launch-chain.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-c8-l1-l2-l3-launch-chain.chem.py
uv run ruff check three_bodies/leaves/b4-m1-margin-c8-l1-l2-l3-launch-chain.chem.py
```

Exact results on this branch:

```text
uv run chemlean FILE:
  FILE: not finished (35 theorems; resting 3 on sorry, 28 on assumptions)

uv run chemlean --sorries FILE:
  theorem 'picard_a_priori_enclosure_gives_existence_and_inclusion'
  theorem 'lagrange_remainder_encloses_the_taylor_step'
  theorem 'validated_enclosure_convergence'

uv run ruff check FILE: All checks passed!
uv run ruff format --check FILE: 1 file already formatted
```

Markdown length: under 500 lines. Only the two owned files were written; nothing else was touched;
nothing was committed.
