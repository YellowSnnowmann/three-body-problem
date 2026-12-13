# b4-m2-transfers-a3-jacobi-carry: the Jacobi change joins, and the carry of the margin bound to
# B_min/B_max in both charts

Serves node **M2** (a change of the nearest pair) of [LEAF_B.md](../../LEAF_B.md). Group
`m2-transfers`, strategy `mechanical-sandwich`, residual ids **m2-transfers-r4** (Jacobi carry) and
**m2-transfers-r39** (Jacobi joins). Program:
[b4-m2-transfers-a3-jacobi-carry.chem.py](b4-m2-transfers-a3-jacobi-carry.chem.py).

**Status: proved-conditional.** One named `sorry` remains: the pointwise turn sandwich `S_sand`,
quoted from the sibling leaf
[b4-m2-transfers-uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.md), whose two
calculus `sorry`s (the Taylor integral remainder and the vector mean-value inequality) are
hand-proved there and not here. The sibling
[b4-m2-transfers-a1-turn-sandwich](b4-m2-transfers-a1-turn-sandwich.md) proves the same sandwich in
the `(0.74, 1.01)` spin-route form with **no** `sorry`; the bracket needs only `c > 0` and `C`
finite, so that proved form would also serve, and this leaf's single named input is conservative
rather than forced.

## What this attempt resolves (against the previous attempt)

The previous attempt on this leaf was `proved-conditional` with **two** named `sorry`s and four
reading joins:

* `S_sigma`: `sigma_1(A) <= phi`, reduced to the real root-order step `x^2 - 3x + 1 <= 0`,
  `x >= 1` gives `x <= phi^2 = (3 + sqrt5)/2`, left as a `sorry` because "chemlean's prover is
  polynomial over the rationals and has neither a real-closed-field decision nor a square root".
  **This is now a theorem** (`the_singular_value_is_at_most_phi`). The obstruction was false:
  chemlean represents the **exact** real `sqrt 5` as a symbolic root and *does* decide the order of
  exact reals. See section 4.
* **R1** ("`A` constant, so `u.' = A u.`"): now a **computation**. The angular-momentum theorems
  obtain the primed velocities with `change(...)`, so the velocity transform is checked, not read.
  See section 3.
* **R3** (order / real-closure facts: a real square root, `x >= y > 0` and `xy = 1` give `x >= 1`,
  the root order): the part of R3 that the `sigma_1` bound needs is no longer a separate join.
  `x >= 1` is now `the_larger_gram_root_is_at_least_one` and the root-order step is
  `the_singular_value_is_at_most_phi`; both are checked. (The triangle-inequality and
  interval-intersection parts of the predecessor's R3 belong to its H2 velocity-split criterion,
  which this leaf does not repeat; they are not claimed here.) See section 4.

What is **not** resolved: `S_sand`, the pointwise turn sandwich, which is another leaf's calculus
(the uniform-turn-sandwich's two named calculus `sorry`s); the sibling a1-turn-sandwich proves the
same sandwich with no `sorry`, so this leaf's single named input is conservative rather than forced.
Also two definitional joins R2, R4 (chemlean has no vector type and no spectral-value name). No
theorem was weakened; the bound `phi` is the sharp one.

This leaf **supersedes** the reading joins of [s2-jacobi-change-map](s2-jacobi-change-map.md) and the
hand joins R1-R4 of [b4-m2-transfers-jacobi-chart-and-energy](b4-m2-transfers-jacobi-chart-and-energy.md)
for the parts recorded here (R1, the `sigma_1`-bound part of R3, and the `sigma_1` bound are now
checked). It does not repeat that leaf's velocity-split criterion H2, which the carry does not need.

Nothing here proves bounded diameter, and it never calls H proved.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [s2-jacobi-change-map](s2-jacobi-change-map.md) and its `.chem.py` | **read in full.** Its three reading joins (polarisation, `L' = L`, the `sigma_1` bound) are the object of this leaf; its constants are re-derived, not quoted. |
| [b4-m2-transfers-jacobi-chart-and-energy](b4-m2-transfers-jacobi-chart-and-energy.md) and its `.chem.py` | **read in full.** The energy split and margin identity in both charts are re-derived; this leaf adds the `B_min/B_max` join and discharges the old R1/R3. Its H2 (velocity split) is not used. |
| [b4-m2-transfers-a1-turn-sandwich](b4-m2-transfers-a1-turn-sandwich.md) and its `.chem.py` | **read** (header, sources, joins, setup). Its header reads "Status: proved ... no sorry" and `--sorries` lists nothing; it proves the self-contained spin-route sandwich `0.74 w <= u <= 1.01 w` by mechanising the Taylor integral remainder as a sum-of-squares inequality. Since the bracket of section 6 needs only `c > 0` and `C` finite, this proved form would also serve; this leaf instead quotes the sharper uniform-route constants as its one named input `S_sand` (next row). |
| [b4-m2-transfers-uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.md) and its `.chem.py` | **read** (header, sources, joins). The apocentre-route sandwich `(275/686, 345/343)` with **two** calculus `sorry`s. This is the source of this leaf's `S_sand`. The sibling a2-pairchange-sandwich also derives the same form itself. |
| [b4-m2-transfers-a2-pairchange-sandwich](b4-m2-transfers-a2-pairchange-sandwich.md) | **read** (header, sources, joins). Its program is `sorry`-free and it does **not** take the pointwise sandwich as input; it re-derives the same sandwich (elementary and sharp forms) and the same indexing `c B_min <= u_n R_n <= C B_max`, confirming the interface this leaf exports. |
| [m2-turn-margin-formula](m2-turn-margin-formula.md) | **read by the predecessor leaf, not re-read here.** Its formula (F) is the exact turn identity behind `S_sand`; this leaf uses only the quoted sandwich constants. |
| [m2-band-transfer](m2-band-transfer.md) | **read by the predecessor leaf, not re-read here.** Its crossing state (A) with `u_ij > 0`, `u_ik < 0` is respected: no sign of `u_ik - u_ij` is asserted here. |
| Note 107 (handover gate), notes 41, 92, 108; Whittaker, Szebehely, GMPS | **not read.** Nothing here rests on them. |
| chemlean language spec, `docs/specs/language.md` | **read in full** (to use `sqrt`, `change`, `given`, `show`). |
| Taylor's formula, the mean-value inequality | textbook, recalled; **hand-proved in the siblings, not read from a text.** They are exactly the content of `S_sand`, not re-proved here. |

No float run is used in any claim. `G = 1` in the program (restore `G` by multiplying every `B` by
`G`; the min/max pair and the sandwich ratios are unchanged). Every `B` is `B_f = G m_f (M - m_f)`.

## Joins made by reading

Joins that no program checks. Both are definitional: chemlean has no vector type and no name for a
singular value. Neither is an unproved mathematical claim.

| Join | What it is | Where |
| --- | --- | --- |
| **R2** | The space cross product `L = n(q x q.) + f(Y x Y.)` is the **vector** whose `x`-, `y`-, `z`-components are the three scalar identities the program checks. Two vectors with equal Cartesian components are equal. chemlean has no tuple/vector type, so the assembly is stated, not checked. | section 3 |
| **R4** | `sigma_1(A)` is the square root of the larger eigenvalue `x` of `A^T A`; equivalently `\|\|A (x) I_d\|\|_2 = sigma_1(A)` (a tensor with the identity does not change the norm). This is the definition of the singular value. The program works with `x = sigma_1^2` directly. | section 4 |

Both are the same two joins the predecessor leaf listed as R2 and R4. The predecessor's R1 (constant
map, velocities) and R3 (order/real-closure) are now **checked** and are not joins any more.

## 1. Setting, the change map, and the determinant

Masses `m_i, m_j, m_k > 0`, `kappa = m_i + m_j`, `kappa' = m_i + m_k`, `M = m_i + m_j + m_k`. Two
charts share the body `i`:

    (ij; k):  q  = x_j - x_i,   Y  = x_k - (m_i x_i + m_j x_j)/kappa;
    (ik; j):  q' = x_k - x_i,   Y' = x_j - (m_i x_i + m_k x_k)/kappa'.

Both are differences of positions, so a shift of the origin changes nothing; the centre of mass is
used only for the energy split (section 5). The three gaps are `r_ij = |q|`, `r_ik = |q'|`,
`r_jk = |x_k - x_j|`.

**Claim.** `q' = Y + (m_j/kappa) q` and `Y' = (m_i M/(kappa kappa')) q - (m_k/kappa') Y`.

*Proof.* `kappa (x_k - x_i) = kappa Y + m_j q` after expanding and cancelling, and, clearing
`kappa kappa'`, `kappa kappa' Y' = m_i M q - m_k (kappa Y)`, a polynomial identity in `x_i, x_j, x_k`
(checked: `q_prime_is_Y_plus_the_q_part`, `Y_prime_is_the_stated_combination`). [] So
`(q', Y') = A (q, Y)` with

    A = [[a, 1], [b, -c]],   a = m_j/kappa,  b = m_i M/(kappa kappa'),  c = m_k/kappa',

the same `A` on each Cartesian component, i.e. `A (x) I_d` on `R^d x R^d`, `d = 2, 3`.

**Determinant.** `det A = -a c - b = -(m_j m_k + m_i M)/(kappa kappa') = -1`, because
`m_i M + m_j m_k = (m_i+m_j)(m_i+m_k) = kappa kappa'` (checked: `the_two_products_agree`,
`the_determinant_is_minus_one`). So `A` is invertible with rational entries; `A^{-1} = [[c,1],[b,-a]]`,
the same change with `j` and `k` swapped. The third gap: `r_jk = |Y - (m_i/kappa) q|` (checked:
`the_third_gap_formula`).

## 2. The metric, and the polarisation join (discharged)

Let `n = m_i m_j/kappa`, `f = kappa m_k/M`, `n' = m_i m_k/kappa'`, `f' = kappa' m_j/M`, and
`W = diag(n, f)`, `W' = diag(n', f')`.

**Entrywise.** `A^T W' A = W`: `n' a^2 + f' b^2 = n`, `n' a - f' b c = 0`, `n' + f' c^2 = f`
(checked: `the_weights_satisfy_the_matrix_identity`).

**Vector form (the polarisation join).** For `q, Y` in `R^d`, with `q'_alpha = Y_alpha + a q_alpha`
and `Y'_alpha = b q_alpha - c Y_alpha`,

    n |q|^2 + f |Y|^2 = n' |q'|^2 + f' |Y'|^2.

*Proof.* This is the scalar identity summed over the components. The program does not read a
polarisation argument: it checks the **summed** statement as one polynomial identity in the
components, for two components (checked: `the_metric_in_the_plane`) and three components (checked:
`the_metric_in_space`). [] This is the first of the three `s2-jacobi-change-map` joins, now a
computation.

Two exact consequences, both immediate from `A^T W' A = W` with `A` constant:

- **Weighted norm carried exactly.** `|A u|_{W'}^2 = u^T A^T W' A u = u^T W u = |u|_W^2`, so an
  enclosure of weighted width `w` maps to one of weighted width exactly `w` (no loss). Same for
  `A^{-1}`. This is the "weighted norm `n|q|^2 + f|Y|^2` carried exactly" of the task.
- **Kinetic energy.** `2T = n|q.|^2 + f|Y.|^2 = n'|q'.|^2 + f'|Y'.|^2`, since velocities map by `A`
  (section 3).

## 3. Conservation of angular momentum (the `L' = L` join, discharged; and R1)

`L = n (q x q.) + f (Y x Y.) = sum_{alpha,beta} W_{alpha beta} u_alpha x u._beta`, `u = (q, Y)`,
`W` diagonal. The map sends `u' = A u`; the **velocity** `u.' = A u.` is now a computation, not a
reading: the program defines the primed positions `q' = Y + a q`, `Y' = b q - c Y`, gives the source
positions `q, Y` the rates `q., Y.`, and takes the primed velocities as `change(q')`, `change(Y')`.
For the linear map this is exactly `u.' = A u.`, and it is checked here (old join R1, discharged).

**Plane.** `L` is the scalar `n (q_x q._y - q_y q._x) + f (Y_x Y._y - Y_y Y._x)`, the `z`-component.
Substituting the primed positions and their `change`-derivatives and combining against `W'` gives
`L' = L` (checked: `angular_momentum_in_the_plane`).

**Space.** The vector `L` has components on the coordinate pairs `(y,z)`, `(z,x)`, `(x,y)`; all three
are checked (`angular_momentum_in_space_component_x`, `..._y`, and the plane theorem for `z`). The
assembly of the vector from its coordinates is R2. [] This is the second `s2-jacobi-change-map` join,
now checked in the plane and in all three space components, with the velocity transform included.

## 4. The operator norm: `sigma_1 <= phi`, mechanised (the old `sorry` `S_sigma` is gone)

Let `x = sigma_1(A)^2` and `y = sigma_2(A)^2` be the eigenvalues of `A^T A` (R4), so `x >= y > 0`.

- **Gram invariants.** `A^T A` has trace `F^2 = 1 + a^2 + b^2 + c^2` and determinant `(det A)^2 = 1`
  (checked for a general 2x2 matrix, then `det A = -1`: `the_characteristic_polynomial_of_the_gram_matrix`).
  So `x + y = F^2` and `x y = 1`. The adjugate `adj(A)` has the same Gram invariants, so
  `sigma_1(A^{-1}) = sigma_1(A)` (checked: `the_adjugate_has_the_same_gram_invariants`).
- **`F^2 <= 3`.** `a^2 + b^2 + c^2 <= 2` for all positive masses (checked:
  `the_frobenius_square_is_at_most_three`), so `F^2 <= 3`.
- **The reciprocal quadratic.** From `x y = 1`, `x + y = F^2 <= 3`, `x > 0`, `y > 0`, the program
  proves `x^2 - 3x + 1 <= 0` (`the_gram_roots_satisfy_the_reciprocal_quadratic`).
- **`x >= 1`.** `x` is the **larger** root, so `x >= y > 0` with `x y = 1` gives `x >= 1` (checked:
  `the_larger_gram_root_is_at_least_one`). This records that the larger root is at least one; the
  root-order theorem below takes `x >= y` directly and does not call it, so the two are independent
  checked facts, not a chained step.
- **The root-order step (was `S_sigma`, now a theorem).**
  `x^2 - 3x + 1 <= 0` is `(2x - 3)^2 <= 5`; with the exact real `sqrt 5` this gives
  `2x - 3 <= sqrt 5`, hence `x <= (3 + sqrt 5)/2 = phi^2` and `sqrt(x) <= phi = (1 + sqrt 5)/2`
  (checked: `the_singular_value_is_at_most_phi`).

  **How `sqrt 5` is expressed.** chemlean's prover carries roots of polynomials as exact reals: an
  `Unknown` root has a `square` and is known not below zero, and the prover decides the order of such
  exact reals. The program builds the *constant* root `ROOT5 = sqrt((z - z) + 5)` (the argument is
  the constant `5`, since `z - z = 0`), and then `show(sqrt(x) <= (1 + ROOT5)/2)` is decided from
  `x >= y > 0`, `x y = 1`, `x + y = F^2 <= 3`. No new proof rule was added; this uses the prover's
  shipped root rule, which the prover's own docstring lists among the trusted rules. The previous
  attempt's claim that "chemlean's prover is polynomial over the rationals and has neither a
  real-closed-field decision nor a square root" was **wrong**: the root makes it an exact-real order
  decision, which the prover performs.

  **Non-vacuity (negative control).** The same goal with a false bound fails with an explicit
  counterexample: `show(sqrt(x) <= (1 + ROOT5)/4)` reports
  `'1/4 + 1/4 sqrt(5) - sqrt(x) >= 0' does not hold in every case: it fails for x = 2, ...`. So the
  pass is not vacuous.

**Euclidean width grows by at most `phi`.** A state enclosure in the chart `(ij;k)` is carried by the
exact linear map `A (x) I_d` to `(ik;j)`. In the Euclidean norm the image of a ball of radius `w` is a
ball of radius `sigma_1(A) w <= phi w` (R4 + `the_singular_value_is_at_most_phi`). In the weighted
norm the width is exactly preserved (section 2). This is the third `s2-jacobi-change-map` join, now
mechanised up to the definitional join R4.

**A note on the direct route, and why it is not used.** The same bound is the quadratic-form
inequality `|A u|^2 <= phi^2 |u|^2` for all `u`, equivalent to `phi^2 I - A^T A` positive
semidefinite. Proving that four-variable inequality in chemlean did **not** finish inside two
minutes (the search is combinatorial), so it is recorded as a route not taken, not as a claim. The
trace and determinant conditions of that route are small and would be checked, but turning
"psd" into "operator norm `<= phi`" is the same spectral fact as R4. The eigenvalue route above is
instant and is the one used.

## 5. The Jacobi energy split in both charts, and the exact margin identity

**Kinetic split.** `(1/2) sum_l m_l |v_l|^2 = (mu/2)|rho.|^2 + (nu/2)|R.|^2 + (M/2)|V.|^2`, one
Cartesian component, in chart `(ik;j)` (`the_kinetic_energy_splits_chart_ik_j`) and in chart `(ij;k)`
(`the_kinetic_energy_splits_chart_ij_k`). The vector statement is the sum of the components (R2).

**Potential and split.** With `G = 1`, `P = m_i m_k/r_ik + U_j`, `U_j = m_i m_j/r_ij + m_j m_k/r_jk`
(chart `(ik;j)`), and `E_pair = T_pair - m_i m_k/r_ik`:

    E - (E_pair + T_far - U_j) = T_total - T_pair - T_far,

an identity in the speeds and masses (`the_energy_split_residual_chart_ik_j`); the same with labels
`j, k` swapped for chart `(ij;k)` (`the_energy_split_residual_chart_ij_k`). The residual is
`(M/2)|V|^2`, so with `V = 0` the right side is `0`: the kinetic split `T_total = T_pair + T_far` is
then derived from `V = 0` inside each com-frame theorem, not assumed as a separate hypothesis.

**Claim (transfer state).** In chart `(ik;j)`:

    E = E_ik + T_j - U_j,   i.e.   E_ik = E - T_j + U_j,                                (H1)

the exact energy equality at the transfer state (`the_energy_split_in_com_frame_chart_ik_j`); in
chart `(ij;k)`, `E = E_ij + T_k - U_k` (`the_energy_split_in_com_frame_chart_ij_k`). []

**Margin identity.** With `u := E_pair - E = U_far - T_far` (checked:
`the_margin_identity_in_both_charts`): `u_ik = U_j - T_j` in chart `(ik;j)` and `u_ij = U_k - T_k` in
chart `(ij;k)`. One split, read twice. This is exact at every state, not only at turns; at a turn of
the far body the motion term vanishes and `u` specialises to the turn formula of
[m2-turn-margin-formula](m2-turn-margin-formula.md).

## 6. Joining the margin to the `B_min/B_max` bounds in both charts

This is the part the task adds beyond the predecessor
[b4-m2-transfers-jacobi-chart-and-energy](b4-m2-transfers-jacobi-chart-and-energy.md).

**Far-body constant, same in either chart.** With `B_f = G m_f (M - m_f)`:

    chart (ij;k):  B_k = G m_k (m_i + m_j) = G m_k (M - m_k);
    chart (ik;j):  B_j = G m_j (m_i + m_k) = G m_j (M - m_j);
    chart (jk;i):  B_i = G m_i (m_j + m_k) = G m_i (M - m_i).

So the **same three numbers** `{B_i, B_j, B_k}` serve every chart (checked:
`the_far_body_constant_is_the_far_mass_times_the_pair_mass`). The `B` in the chart `(ij;k)` sandwich
is `B_k`, and the `B` in the chart `(ik;j)` sandwich is `B_j`; both are two of these three. This is
the exact point that lets one number pair cross the change: the constant in the far-body formula
`u = U_far - T_far` of section 5 is a mass-only function of the far body, and the far body is `k`
before and `j` after, two members of the same set.

**Pointwise turn sandwich (`S_sand`, the one named `sorry`).** At every turn beyond `S1`, in the
chart of the far body `f`:

    c B_f/R <= u <= C B_f/R,      c = 275/686,  C = 345/343,                         (SW)

the sandwich of [b4-m2-transfers-a1-turn-sandwich](b4-m2-transfers-a1-turn-sandwich.md) /
[b4-m2-transfers-uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.md). There are two
routes to it, and this leaf checks the arithmetic of both:

- **Spin route (a1), `(0.74, 1.01)`.** The exact turn formula (F) with the far kinetic term
  `0 <= Mv <= B_f/(4R)` and the tide `|tau| <= B_f/(100R)` gives `0.74 B_f/R <= u <= 1.01 B_f/R`
  (checked: `the_sandwich_constants_from_the_motion_and_tide_bounds`). The two bounds are proved in
  a1 with no `sorry`.
- **Apocentre route (uniform), `(275/686, 345/343)`.** The same formula with `Mv <= B_f/(2R) + push`,
  `push <= 32 B_f/(343R)`, `tau >= -2 B_f/(343R)` gives the lower `275/686`; with `Mv >= 0` and
  `tau <= 2 B_f/(343R)` gives the upper `345/343` (checked:
  `the_uniform_sandwich_constants_from_the_apocentre_bounds`). Those four motion/push/tide bounds are
  the uniform leaf's calculus, reduced there to two named `sorry`s (the Taylor integral remainder and
  the vector mean-value inequality).

The bracket in section 6 quotes (SW) with the apocentre constants. It needs only `c > 0` and `C`
finite, so the spin-route `(0.74, 1.01)` pair would serve equally: `0.74 > 275/686` gives a stronger
lower side, and `1.01 > 345/343` gives a marginally weaker upper side. This leaf keeps the tighter
uniform upper bound rather than switch to the proved spin pair, so the named `S_sand` is conservative
rather than forced. Every number in either pair is exact; no float is used.

**The `B_min/B_max` bracket in both charts.** Put `B_min = min(B_i, B_j, B_k)`, `B_max =
max(B_i, B_j, B_k)`. From (SW) at a turn of chart `(ij;k)` and of chart `(ik;j)`, and
`B_min <= B_j, B_k <= B_max`:

    c B_min <= u_A R_A <= C B_max,       (incoming pair {i,j}, far k)
    c B_min <= u_B R_B <= C B_max.       (outgoing pair {i,k}, far j)

Both margins are bounded by the **same** number pair `(c B_min, C B_max)` (checked:
`the_B_min_B_max_pair_bounds_both_charts`). This is the common margin bound the task asks for: one
pair for the incoming and the outgoing pair, fixed by the masses alone, independent of the chart and
of which pair is the inner one.

**H-free upper side.** Without any calculus, `u = m_k m_i/d_i + m_k m_j/d_j - T` with `T >= 0` and
`d_i, d_j >= R - r > 0` gives `u <= B_k/(R - r)` (checked
`the_upper_margin_bound_without_calculus`). This is the `F5` upper side used for the diameter
direction; it needs neither tide nor motion estimates.

## 7. The carry interface, and what is *not* proved

**Assembly (conditional).** Feeding `S_sand` and the bracket into the exact margin identity of
section 5 gives one number pair controlling the margin through the change:

    S_sand  ⟹  c B_min <= u_A R_A, u_B R_B <= C B_max,

with `u_A = U_k - T_k`, `u_B = U_j - T_j` the exact margins of section 5 (checked:
`the_common_margin_pair_carries_across_the_change`; it calls `S_sand` and the bracket). The identity
`u = U_far - T_far` is what makes the object bounded by the sandwich the same object in both charts.

**What the carry does not do.** It does not prove that a positive margin is carried along an orbit.
That needs the orbit history between the two turns (the compact stretch), which is H's and
`r2-g3-s2`'s question, not a state bound. It does not use the note-107 gate: the gate bounds `E_jk`
from above and cannot bound `u_ik` from below, as [m2-band-transfer](m2-band-transfer.md) showed. It
does not force the sign across a change:

**Crossing identity, no sign.** On `r_ij = r_ik = p`, with `u_ij = U_k - T_k` and `u_ik = U_j - T_j`,

    u_ij - u_ik = m_i (m_k - m_j)/p - (T_k - T_j),                                   (X)

checked (`the_crossing_identity`). The right side has no forced sign; [m2-band-transfer](m2-band-transfer.md)
has a gate state with `u_ij > 0` and `u_ik < 0`. So no theorem may conclude `u_ik >= 0` from (X) and
the bracket. The bracket controls *magnitudes* `u R`, not the change of sign of `u`.

## 8. What is checked, what is joined, what is `sorry`, and status

Checked by the program, exact arithmetic, no `sorry` (the "checked" column is the program; 32 theorems):

| Section | Theorems |
| --- | --- |
| 1, change map and determinant | `the_two_products_agree`, `q_prime_is_Y_plus_the_q_part`, `Y_prime_is_the_stated_combination`, `the_third_gap_formula`, `the_determinant_is_minus_one` |
| 2, metric and polarisation | `the_weights_satisfy_the_matrix_identity`, `the_metric_in_the_plane`, `the_metric_in_space` |
| 3, angular momentum (with `change`) | `angular_momentum_in_the_plane`, `angular_momentum_in_space_component_x/y` |
| 4, operator norm (S_sigma discharged) | `the_characteristic_polynomial_of_the_gram_matrix`, `the_adjugate_has_the_same_gram_invariants`, `the_frobenius_square_is_at_most_three`, `the_gram_roots_satisfy_the_reciprocal_quadratic`, `the_larger_gram_root_is_at_least_one`, `the_singular_value_is_at_most_phi` |
| 5, energy split and margin | `the_kinetic_energy_splits_chart_ik_j`, `..._chart_ij_k`, `the_energy_split_residual_chart_ik_j`, `..._chart_ij_k`, `the_energy_split_in_com_frame_chart_ik_j`, `..._chart_ij_k`, `the_margin_identity_in_both_charts` |
| 6, `B_min/B_max` join | `the_far_body_constant_is_the_far_mass_times_the_pair_mass`, `the_B_min_B_max_pair_bounds_both_charts`, `the_upper_margin_bound_without_calculus`, `the_sandwich_constants_from_the_motion_and_tide_bounds`, `the_uniform_sandwich_constants_from_the_apocentre_bounds` |
| 7, carry and crossing | `the_crossing_identity`, `the_common_margin_pair_carries_across_the_change` (rests on `S_sand`) |

Named `sorry` (1): `S_pointwise_turn_sandwich_both_charts`, the pointwise turn sandwich (SW),
quoted from the uniform-turn-sandwich's apocentre route (two calculus `sorry`s there). It is the
only input this leaf does not prove; the sibling a1-turn-sandwich proves the same sandwich with no
`sorry`. The old `S_sigma` is gone.

Joined by reading (R2, R4): the space cross-product assembly (no vector type in chemlean) and the
singular-value characterisation (definition of `sigma_1`). Both are definitional. The predecessor's
R1 and the `sigma_1`-bound part of its R3 are now checked (the rest of its R3 serves its H2, which
this leaf does not repeat).

**Status: proved-conditional; `strict_closed = false`.** The two algebraic joins of
`s2-jacobi-change-map` (polarisation, `L' = L`) are computations, and its third (the `sigma_1`
bound) is a theorem by exact-real order -- the old `S_sigma` `sorry` is discharged. R1 is a
computation (the velocity transform via `change`) and the `sigma_1`-bound part of R3 is discharged.
The energy split and margin identity are re-derived in both charts, and the margin is joined to the
same `B_min/B_max` pair in both charts. What keeps the leaf conditional is one factual input,
`S_sand` (the turn sandwich), quoted from the uniform leaf (two calculus `sorry`s there; the a1 leaf
proves the same sandwich with no `sorry`); and the two definitional joins R2, R4. Node M2 is not
closed: the orbit-level carry is open and is not this leaf's claim.

## 9. Interface to the rest of the tree

Where another leaf needs the Jacobi carry of a change of the nearest pair, it should use these exact
finite objects: (i) the change map `A` of section 1 with `sigma_1(A) <= phi` (section 4, a theorem)
for Euclidean enclosure transport, and `A^T W' A = W` (section 2) for exact weighted transport;
(ii) the exact margin `u_f = U_far - T_far` of section 5 in the chart of the current inner pair;
(iii) the common `B_min/B_max` bracket of section 6, `c B_min <= u R <= C B_max`, the same pair in
every chart; (iv) the crossing identity (X) of section 7 with no sign. The all-time carry and the
reachability of a sign-changing switch state are left to the H fleet and to `r2-g3-s2`; only the
exact interface is fixed here.

## 10. Checks

~~~sh
uv run chemlean three_bodies/leaves/b4-m2-transfers-a3-jacobi-carry.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-a3-jacobi-carry.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-a3-jacobi-carry.chem.py
~~~

Exact result. The first prints the `@main` line and
`not finished (32 theorems; resting 2 on sorry, 24 on assumptions)`. `--sorries` lists exactly one
theorem: `S_pointwise_turn_sandwich_both_charts` (waiting for it:
`the_common_margin_pair_carries_across_the_change`). `ruff check` on the file passes. No float is
used in any claim. `pytest` and `--sorries` on `general_theorem.chem.py` belong to the final judge.
