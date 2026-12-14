# m1-extract-h42-area-density-and-crossing: mechanical micro-ledger

Date: 2026-12-14. Extract step of the mechanical micro-ledger round for child
`h42-area-density-and-crossing` under parent `H4` of [`LEAF_B.md`](../LEAF_B.md). Sources read: the
child leaf [`h42-area-density-and-crossing.md`](h42-area-density-and-crossing.md), its program
[`h42-area-density-and-crossing.chem.py`](h42-area-density-and-crossing.chem.py), and the one
directly linked dependency needed to understand the blockers,
[`h42-exact-reduced-return.md`](h42-exact-reduced-return.md) (its J3 is the child's J3). This file
is read-only over every existing leaf and program: no existing file is edited and no proof program
is written. It extracts only obligations that current chemlean could check as exact algebra, order,
substitution, or quotient/remainder steps. Nothing here closes `H42`, `H4` or `H`; no row is a
self-declared strict closure.

## The exact remaining claim of child H42

The child is `proved, conditional on joins J1 to J7`. Its corrected statement has two parts.

- **(A) Density.** On the invariant graph `M`, restricted to the working band,
  `omega|_M = 2 pi p^2 (1 + e) dt ^ dlambda` with `|e| <= p^m` for any prescribed `m`, uniformly;
  so `omega|_M` is nowhere zero with one fixed sign, and in the `(lambda, r)` chart the density
  has one sign.
- **(B) Crossing.** Let `f` be the map of `M` and `Sigma_a = T x (-a, a)` in the `(lambda, r)`
  chart of J6. If `gamma` is a continuous Jordan curve in `T x [-1, 1]` that is not
  null-homologous, then `gamma` meets `f(gamma)`.

Sections 2 to 6 carry the hand proof: the pairing on the section (s.2), the graph expansion and
error bookkeeping (s.2), the change to `(lambda, r)` (s.2), embedding and homotopy (s.4), the
smooth Stokes contradiction (s.5), and the continuous reduction (s.6). This ledger decomposes that
whole statement, then drops every piece an elementary rule cannot reach.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose one step is finite algebra, order, substitution, or
quotient/remainder, provable by current chemlean (`show`, `given`, `exact`). No row imports A06
(FTC/integrals), A15 (symbolic trigonometry), wave-integral composition, a cited source, a
read-only join, external analysis, or numerical evidence. No row assumes its own conclusion as a
hypothesis; a bound that appears as an antecedent is the child's own declared structure or
smallness, not the target. A `sqrt` appears only as an exact positive root taken as an antecedent
(none is needed here). The Darboux split `omega = dI^dl + omega_w`, the coordinate relation
`dt^dlambda = s dr^dlambda`, and the boundary relation `(eps_1 + eps_2) k = 0` enter only as the
exact antecedents of an elementary implication; the joins that produce them are dropped.

Notation: `C = 2 pi`; `p^2` the small parameter's square; `dI^dl(a,b) = a_I b_l - a_l b_I`;
`e_t = (p^2, 0, d_t W)`, `e_l = (0, C, d_lambda W)`, `e_z = (0, 0, d_z W)` in the
`(I, l, w)` splitting; `E_t = e_t + (d_t h) e_z`, `E_l = e_l + (d_lambda h) e_z`.

## 1. Case coverage

Every case of the child's claim is assigned eligible rows or entered in section 4. No case is
omitted. `k = 0` is not a case of the claim: the statement is conditional on `gamma` not being
null-homologous.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | s.1 correction 1: curves live on `M`, not the 6-D section | scope, not a scalar claim (D-SCOPE) |
| C02 | s.1 correction 2: images stay in `\|r\| < 2` | E10; the strip choice is scope (D-SCOPE) |
| C03 | s.1 correction 3: `f` an embedding homotopic to the identity | E06, E07, E08, E09; integer D10; assembly D11; homotopy D13 |
| C04 | s.2 pairing on the section, main term `dI^dl(e_t,e_l) = 2 pi p^2` | E01, E02, E14, E15 |
| C05 | s.2 expansion on the graph by bilinearity | E03 |
| C06 | s.2 error bookkeeping (three powers of `p^(-c)`; `n, J >= 5c+6+m`) | D08, D09; concrete smallness E04, E05 |
| C07 | s.2 `omega(e_t,e_l) = 2 pi p^2 (1+e)`, `\|e\| <= p^m`, sign kept | E04, E05 |
| C08 | s.2 uniform on the band | D08 + D01; no eligible row (uniformity is a join) |
| C09 | s.2 change to `(lambda, r)`: density nonzero, one sign | E11; sign of `dt/dr` D06 |
| C10 | s.4 injectivity of `f` | E06, E07; D10, D11 |
| C11 | s.4 images stay in `Sigma_2` | E10 |
| C12 | s.4 `f_* = id` on `H_1` (homotopic to identity) | D13 |
| C13 | s.5 disjoint essential curves cobound an annulus | D15 |
| C14 | s.5 boundary signs give `eps_2 = -eps_1` | E12; the homology relation D16 |
| C15 | s.5 Stokes and exactness `int_gamma theta = int_delta theta` | D17 (Stokes D22, J3 D03) |
| C16 | s.5 positivity of `int_A omega` | D18 |
| C17 | s.6 distance positive, uniform continuity, choice of `eta` | D19 |
| C18 | s.6 scalar distance margin `eps - eta - eps/3 > 0` | E13 |
| C19 | s.6 polygon, splitting at crossings, essential component, rounding | D20 |
| C20 | s.6 conclusion of (B) for continuous curves | D24 |
| C21 | joins J1 to J7 | D01 to D07 |
| C22 | s.7 J8, Herman, twist, Diophantine (belongs to H43) | D21 |
| C23 | textbook topology (Jordan-Schoenflies, Stokes, general position) | D15, D17, D20, D22 |
| C24 | numerical or float evidence | none used (D23) |
| C25 | "for `p` small and any fixed `d`"; prescribed `m` | `p` small in E04, E05; `d`, `m` are scope (D-SCOPE) |
| C26 | null-homologous curve (`k = 0`) | not claimed; no obligation |
| C27 | (A) as a whole | assembled from E01 to E05, E11, E14, E15; conclusion D24 |

## 2. Eligible obligations

Each row is one self-contained implication. `Route` names the child's chemlean theorem when it
already exists; otherwise the row is a new elementary implication of the same kind.

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| H42-E01 | `C = 2 pi`; `e_t = (p^2, 0)`, `e_l = (0, C)` in the `(I, l)` components | `dI^dl(e_t, e_l) = C p^2 = 2 pi p^2` | evaluate the `2x2` determinant `p^2 C - 0*0` and commute the product | `show`; polynomial identity. Already `inner_pairing_of_d_t_and_d_lambda` |
| H42-E02 | `e_z = (0, 0, d_z W)` has zero `I` and `l` components; `e_t = (p^2, 0, d_t W)`, `e_l = (0, C, d_lambda W)`; `dI^dl(a,b) = a_I b_l - a_l b_I` | `dI^dl(e_z, e_l) = 0` and `dI^dl(e_t, e_z) = 0` | each determinant has a zero column from the z-vector's zero `I`, `l` entries | `show`; finite evaluation |
| H42-E14 | `omega = dI^dl + omega_w`; `omega(e_t, e_l) = 2 pi p^2` (E01); `d_t W`, `d_lambda W` are the z-parts of `e_t`, `e_l` | `omega(e_t, e_l) = 2 pi p^2 + omega_w(d_t W, d_lambda W)` | distribute the bilinear form over the sum; substitute E01 and the z-parts | `show`; additivity |
| H42-E15 | `omega = dI^dl + omega_w`; `dI^dl` vanishes on any pair with a z-vector (E02) | `omega(e_z,e_l)=omega_w(d_zW,d_lambda W)`, `omega(e_t,e_z)=omega_w(d_tW,d_zW)`, `omega(e_z,e_z')=omega_w(d_zW,d_z'W)` | drop the vanishing `dI^dl` term from each pair and evaluate `omega_w` on the z-parts | `show`; finite bilinear evaluation |
| H42-E03 | antisymmetric form on `(t,l,z1,z2)` with `W_tl=A`, `W_tz1=C1`, `W_tz2=C2`, `W_z1l=B1`, `W_z2l=B2`, `W_z1z2=D`, `W[j][i]=-W[i][j]`; `u=(1,0,a1,a2)`, `v=(0,1,b1,b2)` | `W(u,v) = A + b1 C1 + b2 C2 + a1 B1 + a2 B2 + (a1 b2 - a2 b1) D` | substitute `u, v` and collect the sixteen terms, using antisymmetry to kill the diagonal | `show`; polynomial identity. Already `graph_pairing_expands_by_bilinearity` |
| H42-E04 | `main > 0`, `err <= main/10`, `-err <= main/10` | `main + err > 0` and `main + err <= 11 main / 10` | add `main` to `-main/10 <= err`; add the upper bound | `show`; order. Already `a_small_error_keeps_the_density_positive` |
| H42-E05 | `0 < s <= 1/100`, `0 <= K <= 10`, `s = p^2` | `K s^2 <= s/10` | `K s^2 <= 10 s^2 <= s/10` since `s <= 1/100` | `show`; order. Already `an_error_of_order_p_to_the_four_is_a_small_fraction_of_p_squared` |
| H42-E06 | `m >= 0`, `n >= 0`, `m <= 1/2`, `0 <= e <= 1/4`, `n <= e (m+n)` | `3n <= m` and `m + n < 1` | `4n <= m+n` gives `3n <= m`; then `n <= m/3 <= 1/6`, so `m+n <= 2/3 < 1` | `show`; order. Already `a_near_shear_does_not_identify_two_points_when_the_difference_is_small` |
| H42-E07 | `m >= 0`, `n >= 0`, `0 <= e <= 1/4`, `n = m`, `n <= e (m+n)` | `n <= 0` | `n <= e * 2n <= n/2`, hence `n/2 <= 0` | `show`; order. Already `when_the_first_coordinates_agree_the_second_agree_too` |
| H42-E08 | `a, b` real; `M2 = [[1,1],[a,b]]`; `a = phi_l`, `b = 1 + phi_r` | `det M2 = 1 + phi_r - phi_l` | expand the `2x2` determinant `1*b - 1*a` | `show`; polynomial identity |
| H42-E09 | `\|phi_r\| <= 1/4`, `\|phi_l\| <= 1/4`, `det = 1 + phi_r - phi_l` | `det >= 1/2` | `phi_r >= -1/4` and `-phi_l >= -1/4`, so `det >= 1 - 1/4 - 1/4` | `show`; order |
| H42-E10 | `\|r\| <= 3/2`, `\|phi\| <= 1/4` | `\|r + phi\| < 2` | `\|r + phi\| <= 3/2 + 1/4 = 7/4 < 2` | `show`; triangle inequality and order |
| H42-E11 | `rho != 0`, `s != 0`, `c = rho s` (the coefficient of `omega` in `(lambda, r)` after `dt^dlambda = s dr^dlambda`) | `c != 0` | a product of two nonzero reals is nonzero | `show`; field (no zero divisors) |
| H42-E12 | `k != 0`, `(eps_1 + eps_2) k = 0`, `eps_1, eps_2` real | `eps_2 = -eps_1` | a nonzero product over a field has a zero factor, so `eps_1 + eps_2 = 0`; subtract `eps_1` | `show`; field |
| H42-E13 | `eps > 0`, `eta < eps/3`, `D >= eps - eta - eps/3` | `D > 0` | `eps - eta - eps/3 > eps - eps/3 - eps/3 = eps/3 > 0` | `show`; order |

## 3. Already machine-checked, not open obligations

The child's `.chem.py` already closes H42-E01, H42-E03, H42-E04, H42-E05, H42-E06 and H42-E07 as
the theorems `inner_pairing_of_d_t_and_d_lambda`, `graph_pairing_expands_by_bilinearity`,
`a_small_error_keeps_the_density_positive`,
`an_error_of_order_p_to_the_four_is_a_small_fraction_of_p_squared`,
`a_near_shear_does_not_identify_two_points_when_the_difference_is_small`, and
`when_the_first_coordinates_agree_the_second_agree_too`. The remaining eligible rows (H42-E02,
H42-E08 to H42-E15) are elementary implications of the same kind, not yet written as programs.
None is an open dynamical or topological claim.

The four child theorems that rest on `sorry` are all dropped below: `integer_of_size_below_one_
is_zero` (D10), `essential_curves_that_do_not_meet_cobound_an_annulus` (D15), `the_area_of_that_
annulus_is_zero_by_stokes_and_positive_by_density` (D17, D18; it also calls E01), and
`a_continuous_essential_curve_has_a_smooth_essential_curve_nearby` (D20).

## 4. Dropped pieces, with reasons

- **D01. J1, the Darboux split and the chart `(I, l, w)`.** The coordinates on the band, the form
  `omega = dI^dl + omega_w`, and the `p^(-c)` bounds on `omega_w`. A read-only join from note 183;
  the child does not re-derive it and no program checks it. Ineligible.
- **D02. J2, which functions see `l`, and the `l`-derivative bound.** `L`, `theta_g`, `sigma`
  independent of `l`; `d_l R = O(p^n)`; and `d_lambda W = -2 pi F_w^{-1} d_l F`. A read-only
  join plus the implicit-function theorem (external analysis). Ineligible.
- **D03. J3, exactness of the return on loops.** `int_Phi(c) theta = int_c theta`, carried as a
  hypothesis from `h42-exact-reduced-return`. That leaf proves it only by using a continuous real
  lift and a homotopy period argument. A read-only join here. Ineligible.
- **D04. J4, the section as a graph over `(l, I)`.** Six constraint functions, the invertible
  `6x6` block `d_w F` with inverse `p^(-c)`, and the bounds on `d_z W`, `d_t W`. A read-only join
  plus the implicit-function theorem. Ineligible.
- **D05. J5, the invariant graph.** `M = {z = h(t, lambda)}` is `C^5` with `|d_lambda h| <= K p^J`
  and `|d_t h| <= p^(-c)`. A read-only join from note 184. Ineligible.
- **D06. J6, the shear form and the sign of `dr/dt`.** `f(lambda, r) = (lambda + gamma_0 + r, r +
  phi)` with `C^1` norm of `phi` at most `1/4`, and `dr/dt` of one fixed sign, never zero. A
  read-only join from note 184. Ineligible.
- **D07. J7, the powers do not depend on the order.** `c` in J1 and J4 is fixed, not growing with
  `n` or `J`. A read-only join; the child says it is the join most worth a second look. Ineligible.
- **D08. Exponent bookkeeping with symbolic orders.** The choice `n, J >= 5c + 6 + m` and the
  reduction of each error term to `K p^m`, including "three powers of `p^(-c)` per `omega_w`
  term". The exponents are symbolic integers `n, J, c, m`; the orders are read inputs (D07) and
  the constant `c` is a join (D01, D04). This is an asymptotic selection, not finite rational
  algebra with fixed exponents. Ineligible. E04 and E05 keep only the concrete smallness steps.
- **D09. The graph error-term bounds `K p^(n-3c)`, `K p^(J-3c)`, `K p^(n-4c)`, `K p^(J-4c)`.** These
  are the actual bounds on `omega(E_t,E_l)`; they follow from J1, J2, J4, J5 together with the
  implicit differentiation (D02, D04) and the exponent budget (D08). External and read. Ineligible.
- **D10. `integer_of_size_below_one_is_zero`.** An integer `k` with `|k| < 1` is `0`. Needs an
  integer type and an integrality principle; chemlean has no integers, so the child names it
  `sorry`. Not finite rational algebra. Ineligible.
- **D11. Injectivity assembly `f(x) = f(y) => x = y`.** Uses E06, E07 and the integer step D10 in
  one chain. The chain cannot close without D10, so the whole injectivity is ineligible even though
  its scalar inequalities E06 and E07 are eligible on their own.
- **D12. "The derivative has determinant `>= 1/2`, so `f` is a smooth embedding."** The scalar
  determinant bound is eligible (E08, E09), but the passage from a nonzero Jacobian to a smooth
  embedding is the inverse-function/immersion theorem, external analysis. Ineligible.
- **D13. Homotopic to the identity, `f_* = id` on `H_1`.** The first coordinate lifts to
  `lambda~ + gamma_0 + r`, so the degree on a loop is unchanged and the class of `f(c)` equals
  that of `c`. Degree theory and `H_1` of the annulus, cited from memory. Ineligible.
- **D14. Scope corrections of section 1.** Curves live on `M` not on the 6-D section; images stay
  in `|r| < 2`; the map must be an embedding homotopic to the identity. These make the statement
  well posed; they are not scalar implications and produce no obligation. Recorded, not eligible.
- **D15. Jordan-Schoenflies and the cobounding annulus.** `essential_curves_that_do_not_meet_
  cobound_an_annulus`: two disjoint smooth simple essential curves in the punctured sphere bound a
  compact annulus with boundary `+-(gamma - delta)`. Cited textbook topology; chemlean has no
  curves. Ineligible.
- **D16. The boundary chain is null and equals `(eps_1 + eps_2) k`.** That the boundary of `A` is
  `eps_1 gamma + eps_2 delta` and is null in `H_1(Sigma_2)` is a homology computation. The pure
  field consequence `eps_2 = -eps_1` from `(eps_1 + eps_2) k = 0`, `k != 0` is eligible as E12;
  the derivation of the relation is not.
- **D17. Stokes on `A` and the exactness comparison.** `int_A omega = eps (int_gamma theta -
  int_delta theta)` by Stokes' theorem (cited), and the right side is `0` by J3 (D03). Stokes and
  the integral over a surface are external analysis; J3 is a read join. Ineligible.
- **D18. Positivity of `int_A omega`.** "`omega|_M` has one sign and `A` has an open interior, so
  the integral is not zero." Integration of a positive differential form over a surface with
  interior; external analysis. Ineligible.
- **D19. The smooth-to-continuous reduction's metric inputs.** `eps = dist(gamma, f(gamma)) > 0`,
  uniform continuity of `f`, the choice `eta < min(eps/3, 1/4)`, and the neighbourhoods `V`,
  `f(V)`. Metric and continuity analysis. Ineligible.
- **D20. Polygon, splitting, essential component, rounding.**
  `a_continuous_essential_curve_has_a_smooth_essential_curve_nearby`: general-position polygon in
  `V`, split at crossings with `[P] = [P_1] + [P_2]`, keep a simple component of nonzero class,
  round corners. Cited textbook topology (general position, additivity of homology). Ineligible.
- **D21. J8, Herman's intersection property, twist, Diophantine `gamma_0`.** The cited theorem in
  Lazzarini-Sauzin is quoted only, not read; the applicability to a strip is unchecked; twist and
  Diophantine conditions are `H43`, not `H42`. Ineligible.
- **D22. Cited mathematical sources.** Lazzarini-Sauzin (statement only quoted), Arnold
  (Poincare-Cartan, not re-read), Stokes, Jordan-Schoenflies, simplicial approximation. A paper
  that was only quoted supports nothing. Ineligible.
- **D23. Numerical or float evidence.** The child uses none; a float run would be a guess, not a
  proof. No row rests on a number. Ineligible by rule if any were introduced.
- **D24. The final conclusions (A) and (B).** The density value `2 pi p^2 (1 + O(p^m))` uniformly,
  and "every essential Jordan curve meets its image". These are the open conclusions the eligible
  rows only feed. Taking either as a hypothesis would assume the conclusion. Ineligible as an
  obligation.
- **D25. The Kepler rate identification.** `d/dlambda = 2 pi I^3` times the Kepler field and
  `dI = p^2 dt`. A dynamical reading of the Kepler field from notes 52 and 184. Ineligible.

## 5. What the eligible rows give, and what they do not

- They give the **mechanical skeleton** of H42: the pairing of `d_t` and `d_lambda` and the
  vanishing of `dI^dl` on the z-vectors (E01, E02, E14, E15); the graph bilinear expansion (E03);
  the concrete smallness steps that keep the density positive and bounded (E04, E05); the
  near-shear scalar inequalities of injectivity (E06, E07); the `2x2` determinant and its lower
  bound (E08, E09); the strip-image bound (E10); the nonzero density in `(lambda, r)` (E11); the
  field sign step of the boundary (E12); and the continuous-case scalar margin (E13).
- They do **not** prove H42. The missing inputs are the seven joins J1 to J7 (D01 to D07), the
  symbolic exponent budget and error bounds (D08, D09), the integer and injectivity assembly (D10,
  D11), and all the topology and analysis of sections 4 to 6 (D12, D13, D15 to D20). No eligible
  row establishes that the graph `M` exists, that the return map on it has the shear form, that the
  density actually pairs to `2 pi p^2`, or that curves cross.
- **No strict closure.** `strict_closed` is not asserted. H42 remains `proved, conditional on J1
  to J7`, and the eligible rows are only the mechanical part, recorded so a reviewer can see
  exactly what is left.
