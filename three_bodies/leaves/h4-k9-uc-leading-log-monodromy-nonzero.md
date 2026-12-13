# h4: the leading-log monodromy is unipotent and nonzero (k9-uc, U_b)

Leaf `h4-k9-uc-leading-log-monodromy-nonzero` (serves k9-uc, the `U_b` part; the
characteristic-zero replacement for the second-digit obstruction of the
arithmetic route).
Program: [h4-k9-uc-leading-log-monodromy-nonzero.chem.py](h4-k9-uc-leading-log-monodromy-nonzero.chem.py)
(exact rational algebra; three named `sorry`s, all for the corollary, none for the lemma).

**Status: proved-conditional.** The result splits cleanly in two, and this pass
moves the boundary between them.

* **The lemma itself (Sections 1 to 7) is now proved outright.** It is the
  statement that the explicitly defined function
  `L_+(u) = kappa (log G(u) - log G(0)) H_+(u)` has, at every zero `u0` of `G`,
  unipotent local monodromy whose nilpotent part `2 pi i kappa H_+(u)` is a
  nonzero germ, for **every** `n` with `nl != 0` and with **no boundary at
  `n^2 = 1/2`**; together with the disjointness `C G - A F = 2u(CJ+AD)`,
  `AD + JC = -nl/2 != 0`, `u = 0` is not a zero of `G`, and the residue
  `rho(H_+) = Dbar nl/4 != 0`. The program's record
  `leading_log_monodromy_unipotent_nonzero` composes it from exact algebra and
  **rests on no `sorry`**.
* **The earlier draft's read join `J1` (the chart) is removed.** Sections 1 and
  2 *derive* the parabolic chart `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`,
  `aT = u+u^3/3`, the two quadratics `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`, and
  the reflection reading (the minus branch is `F(u)`, **not** `F(-u)`) from the
  zero-energy Kepler flow, verified by computation. What is left of `J1` is only
  the setup premise that the *reference* outer flow at the constant point of the
  arc is the zero-energy Kepler flow with periapsis distance one — the definition
  of the arc chart (note 128 sec 3, note 187 sec 2), not a mathematical step.
* **The exclusion of `U_b` (the corollary) still needs three reads:** the row
  identification `J2`, the term classification `J3`, and the lift / assembly
  `J4`. `J4` is the deep one: it is the census/assembly statement (`B1` of the
  k9-uc verdict), the exact open input both `U_b` routes converge on. Sections 8
  and 11 say precisely why it is irreducible for this route.

Nothing here assumes the order-ten pole, `O7`, `R7c` or `V4`, and nothing uses
the arithmetic route. This is the analytic (D-module) route: one invariant, the
local monodromy, replaces the whole per-prime filtration and removes the
`Q`-fixed quantifier — but, as Section 8 records, it does **not** remove the
assembly.

## Sources, and whether I read them

Read directly: note [128](../notes/128-b-transverse-launches.md) sec 2 to 3 (the
derivation of the parabolic chart `Y = B(1-U^2,2U)`, `V = 2aB(-U,1)/(1+U^2)`,
`K = 2a^2B^3`, `D(U)-D(U_0) = aT`, "for the other branch change `T` to `-T`");
note [187](../notes/187-b-apsidal-reflection.md) sec 1 to 2; note
[129](../notes/129-b-circular-transverse.md) (sec 4, 5, 7 used); note
[130](../notes/130-b-near-circles.md) (sec 1 to 2); leaves
[r3-k9-uc-ub-order-eight-nine-rows](r3-k9-uc-ub-order-eight-nine-rows.md),
[h4-k9-uc-ub-monodromy-nonzero](h4-k9-uc-ub-monodromy-nonzero.md),
[h4-k9-uc-full-monodromy-module](h4-k9-uc-full-monodromy-module.md),
[h4-k9-uc-a-positive-arc-variation-meromorphy](h4-k9-uc-a-positive-arc-variation-meromorphy.md),
[h4-k9-uc-degree-one-obstruction](h4-k9-uc-degree-one-obstruction.md),
[h4-k9-uc-characteristic-zero-lift](h4-k9-uc-characteristic-zero-lift.md)
(all full), [H-README.md](H-README.md), and the k9 section of
[H-ROUND3.md](H-ROUND3.md). Parts of [H-ROUND2.md](H-ROUND2.md),
[CORE-H-k9-uc.md](CORE-H-k9-uc.md), [LEAF_B.md](../../LEAF_B.md), and the
chemlean language spec.

**Not opened directly:** notes 126, 124, 125, 127, 74, 181, 186 are quoted
through 129, 128 and 187. No outside paper is used, so nothing rests on a paper I
did not read. No float run: every program theorem is exact rational algebra; the
one identity that is not chemlean (the mod `p^2` Bell expansion) belongs to the
r3 leaf.

## Joins made by reading (no program checks them)

* **J1 (setup, read).** Note 128 sec 3 and note 187 sec 2: the *reference* outer
  flow at the constant point of an apsidal arc is the zero-energy Kepler flow
  with periapsis distance one, apsidal data `Y.V = 0`, `|Y| = 1`, and the
  circular Fourier vectors `g_+ = (1,-i,0)/2`, `g_- = (1,i,0)/2`. The chart
  formulas themselves are **derived** below (Section 1), so this is only the
  physical premise that names the object; the derivation does not read them.
* **J2 (row identification, read).** Note 129 sec 4, 7 and the r3 leaf sec
  6.1-6.2: the leading plus row's second-digit part is the generating function
  `L_+(T) = kappa_+ (log G(u(T)) - log G(0)) H_+(u(T))`, with
  `H_+ = C_+ R^-3 + Dbar Y3^2 R^-5` and `kappa_+ = g A` a product of nonzero
  factors (`g = G_+^p R^(-2p)|_{u=0} = A^p`). Used only for the identification
  of `L_+` and for `kappa_+ != 0` once `A != 0`.
* **J3 (term classification, read).** Note 129 sec 4, 5, 7 and note 130 sec 2:
  every term of the second-digit identity other than the leading logarithms is
  a rational function of `u`; a single time-convolution `int^T f dT'` with `f`
  rational; an arc variation (a data-derivative of the zero-energy Kepler
  flow); or an `a > 0` shape `R/G_sigma`, `1/G_sigma`, `R^2/G_sigma^2`,
  `R^(2a-2)/G_sigma^a`, `B_a = B0(R^(2a-1)/G_sigma^a)`, possibly as the
  coefficient of the single logarithm of `G_sigma^p R^(-2p)`. No term carries
  `(log)^2`. (The `a > 0` and arc-variation classes are computed at the
  `rho`-level in the sibling leaf
  [h4-k9-uc-a-positive-arc-variation-meromorphy](h4-k9-uc-a-positive-arc-variation-meromorphy.md)
  and agree with the treatment below.)
* **J4 (lift / K5, read).** The r3 leaf sec 6.4: the second `p`-adic digit
  lifts to characteristic zero and the sum of its generating functions is a
  single-valued function of `u` (a polynomial in `T` of degree at most one near
  `T = 0`). This is the deep input; the r3 leaf flags that its unknowns'
  `j`-independence is asserted only for the first digit.

The analytic step "a logarithm about a simple zero gains `2 pi i`" and the
pole-order computation are hand proofs in Sections 6 and 7, not joins.

## 0. Setting and the exact hypotheses

Complexify at the constant point of an algebraic arc. Let `e1, e2, k` be an
orthonormal basis with `e1, e2` in the outer plane and `k` the binary normal,
and write `N = N1 e1 + N2 e2 + n k`, `P = P1 e1 + P2 e2 + l k`, `n = k.N`,
`l = k.P`, so that

    A = N.g_+ = (N1-iN2)/2,   C = N.g_- = (N1+iN2)/2,
    J = P.g_+ = (P1-iP2)/2,   D = P.g_- = (P1+iP2)/2.                (0.1)

At an exact outer apsis `N.P = 0`. By Section 1 the quadratics are

    G(u) = A(1-u^2) + 2Ju,        F(u) = C(1-u^2) - 2Du.             (0.2)

The **exact `U_b`** hypotheses are `N2 = 0`, `l^2 = n^2`, `nl != 0`,
`N1 != 0`, `|N| = |P| = 1`, `N.P = 0`, `Dbar != 0`. The minimal hypotheses
actually used are

    (H1) N.P = 0,    (H2) A != 0,    (H3) nl != 0,    (H4) Dbar != 0,
    (H5) l^2 = n^2 (collision value, Sec 7 only),
    (H6) |N| = |P| = 1, N2 = 0 (discriminants, Sec 5 only).

On `U_b` all hold, and two are not independent:

* `A = C = N1/2 != 0` follows from `N2 = 0`, (H1) and (H3): the apsis reads
  `N1 P1 + nl = 0`, so `N1 = 0` would give `nl = 0`, contrary to (H3). Hence
  `N1 != 0` and `A != 0` are **automatic**; the adjoined squared projection is
  redundant given `nl != 0`. Program `n1_is_nonzero_on_ub`.
* `nl = +-n^2 != 0` since `l^2 = n^2`.

**None of (H1) to (H6) mentions `n^2 - 1/2`, `P2`, or any bound on `n^2` other
than the automatic `n^2 <= 1/2` from `|N| = |P| = 1` with `l^2 = n^2`.**

## 1. The chart, derived (this replaces the read `J1`)

### 1.1 The zero-energy Kepler flow in the apsidal chart

Let the reference outer motion be the zero-energy Kepler flow of a unit mass in
the field of a point of mass `K`, i.e. `d^2Y/dT^2 = -K Y/R^3`, `R = |Y|`, with
the constant point of the arc at `T = 0`, `|Y(0)| = 1`, `Y(0).V(0) = 0` (the
outer apsis), and `V(0)^2 = 2K` (zero energy). Put `N = Y(0)`, `P = V(0)/|V(0)|`;
the apsis gives `N.P = 0` and the normalization gives `|N| = |P| = 1`. Define

    Y(u) = (1-u^2) N + 2u P,   R(u) = 1+u^2,   V(u) = (2a/R)(-u, 1),
    aT = u + u^3/3,            a^2 = K/2.                            (1.1)

Direct differentiation of (1.1) (hand calculus; chemlean has no derivative
operator) gives `dY/dT = (2a/R)(-u,1) = V` and `dV/du = (2a/R^2)(u^2-1,-2u)`,
using `du/dT = a/R` from `aT = u+u^3/3`; the program then checks the resulting
polynomial identities, with `R = 1+u^2`:

* `|Y|^2 = (1-u^2)^2 + 4u^2 = R^2` (`chart_radius_squared`), so `R = 1+u^2`; the
  velocity components `V = (2a/R)(-u,1)`, `dV/du = (2a/R^2)(u^2-1,-2u)`
  (`chart_velocity_from_the_clock`);
* `dV/dT = (dV/du)(du/dT) = -(2a^2/R^3) Y = -K Y/R^3`
  (`chart_acceleration_is_kepler`, using `K = 2a^2`), so `Y` solves the
  Kepler equation;
* at `u = 0`: `Y = N` (`|Y| = 1`), `V = 2a P`, hence `Y.V = 4a(N.P) = 0` and
  `|V|^2 = 4a^2 = 2K` (`chart_data_at_the_constant_point`,
  `zero_energy_gives_k_equals_two_a_squared`).

So (1.1) is *the* zero-energy Kepler flow through the apsidal data, and
`Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`, `aT = u+u^3/3`. This agrees with the
general chart of note 128 sec 3 (`Y = B(1-U^2,2U)`, `R = B(1+U^2)`,
`K = 2a^2B^3`, `D(U)-D(U_0) = aT`) at `B = 1`, `U_0 = 0`, `D = U+U^3/3`, and it
is the only thing the earlier draft read as `J1`.

### 1.2 The two branches and the reflection

`aT = u+u^3/3` is odd, so time `-T` is the parameter `-u`
(`the_two_signs_of_time_are_u_and_minus_u`). The `sigma = -1` term is the tide
`G_-(sigma T) = Y(-u).g_-`, and

    Y(-u) = (1-u^2) N - 2u P  =>  G_-(-u) = C(1-u^2) - 2Du = F(u),     (1.2)

with `C = N.g_-`, `D = P.g_-` (`minus_branch_is_f_of_u_not_f_of_minus_u`). So the
minus branch, as a function of `u`, is `F(u)` and **not** `F(-u)`; the reflected
object `F(-u) = C(1-u^2)+2Du` differs from it by `4Du`, which is nonzero at a
zero of `G` (there `u0 != 0`, and `D != 0` on `U_b`). This is the reading that
removes the `n^2 = 1/2` boundary, and it now rests on the derivation (1.1)-(1.2),
not on a quoted convention. It agrees with
[h4-k9-uc-ub-monodromy-nonzero](h4-k9-uc-ub-monodromy-nonzero.md) sec 0.1 and
[h4-k9-uc-a-positive-arc-variation-meromorphy](h4-k9-uc-a-positive-arc-variation-meromorphy.md)
N2, and withdraws the stale residual R1 of
[h4-k9-uc-full-monodromy-module](h4-k9-uc-full-monodromy-module.md) sec 8.

## 2. The two quadratics

With `g_+ = (1,-i,0)/2`, `g_- = (1,i,0)/2` (the circular Fourier vectors, `J1`),
the plus branch gives `G(u) = Y(u).g_+ = A(1-u^2)+2Ju` and the minus branch
`F(u) = C(1-u^2)-2Du`, where `A, C, J, D` are (0.1). The program checks the
general difference `G - F = (A-C)(1-u^2) + 2u(J+D)`
(`g_of_u_and_f_of_u_are_the_two_branch_quadratics`), which on `U_b` (`A = C`,
`J+D = P1`) is `2uP1`.

## 3. The general disjointness identity

**Proposition 1.** `C G(u) - A F(u) = 2u(CJ + AD)` for all `A, C, J, D, u`,
with no hypothesis. Proof: expand (0.2); the `(1-u^2)` terms cancel and the
rest is `2CJu + 2ADu`. Integer coefficients, so valid over `C`; it does not
assume `A = C` or `N2 = 0`. Program `general_disjointness_identity`. QED.

**Proposition 2.** On `U_b`, `CJ + AD = -nl/2`. Proof: with (0.1), twice
`CJ + AD` is `(N1P1 + N2P2) + i(N2P1 - N1P2) + (N1P1 + N2P2) - i(N2P1 - N1P2)`
over four, i.e. `(N1P1 + N2P2)/2 = (N.P - nl)/2 = -nl/2` by (H1). Program
`cross_term_equals_minus_nl_over_two`; equivalently the r3 leaf's
`cross_term_is_minus_n_l_over_two`. QED.

## 4. Disjoint zeros, and `F(u0) != 0`

**Proposition 3 (disjoint zeros).** If `nl != 0` and `A != 0`, then `G` and
`F` have no common zero.

Proof. Suppose `G(u0) = F(u0) = 0`. In Proposition 1 both left terms vanish, so
`0 = 2u0(CJ + AD) = -u0 nl` (Proposition 2). Since `nl != 0`, `u0 = 0`. But
`G(0) = A != 0`, contradiction. Program `a_common_zero_forces_nl_zero`,
`cross_term_is_nonzero`, `g_at_zero_is_a`. QED.

**Proposition 4.** At every zero `u0` of `G`, `u0 != 0` and
`F(u0) = u0 nl / A = -2 P1 u0 != 0`.

Proof. `u0 != 0` because `G(0) = A != 0` (program
`u0_is_nonzero_at_a_root_of_g`). At `u0`, Proposition 1 with `G(u0) = 0` gives
`-A F(u0) = 2u0(CJ+AD) = -u0 nl`, so `A F(u0) = u0 nl` and `F(u0) = u0 nl/A`
(program `f_at_root_of_g_equals_u0_nl_over_a`). On `U_b`, `A = C`, so
`G - F = 2u(J+D) = 2uP1` and `F(u0) = -2 P1 u0`; the two forms agree because
`A = N1/2` and `P1 = -nl/N1` give `-2 P1 = nl/A`. Its numerator is a product of
nonzero factors `u0`, `nl`, `A` (program `f_at_root_of_g_is_nonzero`,
`f_at_root_of_g_is_minus_two_p1_u0`, `p1_equals_minus_nl_over_n1`). QED.

**This is the step that removes the half-band.** The logarithm `log F(u)` of
the minus branch is analytic at every zero of `G`, for every `n` with
`nl != 0`: only the product `nl` enters, never `n^2` alone and never `P2`. No
condition `n^2 != 1/2` is needed.

## 5. Simple zeros away from `u = +-i`

**Proposition 5.** On `U_b`, `G` and `F` each have two distinct zeros, none
equal to `+-i`; hence `R(u0) != 0` and `T'(u0) != 0` at every zero, where
`T'(u) = R(u)/a` (differentiate `aT = u + u^3/3`), `a != 0`.

Proof. On `U_b`, `N2 = 0`, so `A = C = N1/2`, and `|N| = |P| = 1`, `l^2 = n^2`
give `N1^2 = 1 - n^2 = P1^2 + P2^2`. The discriminant of `G` is `4(A^2+J^2)`
and

    A^2 + J^2 = (N1^2 + P1^2 - P2^2)/4 - i P1P2/2 = 2P1^2/4 - i P1P2/2
              = P1(P1-iP2)/2 = P1 J != 0,                          (5.1)

using `N1^2 = P1^2+P2^2` and `J = (P1-iP2)/2 != 0`. Since `N.P = 0` reads
`N1P1 + nl = 0`, `P1 = -nl/N1 != 0` (program `p1_equals_minus_nl_over_n1`;
program `discriminant_equals_p1_j`,
`discriminant_is_nonzero_when_p1_is_nonzero`,
`discriminant_real_part_identity`). The same computation gives
`C^2+D^2 = P1 D != 0`. At `u = i`, `G(i) = 2(A + iJ) = (N1+P2) + iP1` has
imaginary part `P1 != 0`; at `u = -i`, `G(-i) = 2(A - iJ) = (N1+P2) - iP1` has
imaginary part `-P1 != 0`, so no zero of `G` is at `+-i` (programs
`g_does_not_vanish_at_i`, `r_vanishes_at_i`, `r_zero_at_i_is_simple`). QED.

Simplicity matters only to fix the monodromy at `2 pi i` rather than `2 pi i m`;
a multiple zero would give `m >= 1`, still nonzero, so the contradiction is
robust to it.

## 6. The leading logarithm and its local monodromy (the lemma, proved)

Let `u0` be a zero of `G`; by Proposition 5 it is simple and `u0 != +-i`. For
any nonzero constant `kappa` put

    L(u) = kappa (log G(u) - log G(0)) H_+(u),    H_+(u) = N_+(u)/R^5,
    N_+(u) = C_+ R^2 + Dbar Y3(u)^2,   Y3(u) = n(1-u^2) + 2lu.       (6.1)

`H_+` and `log R` are analytic at `u0` (`R(u0) != 0`); `log G` has the local
form `log(u-u0) + analytic` because `u0` is simple. Analytic continuation once
counterclockwise about `u0` (a small loop avoiding `+-i` and the zeros of `F`,
disjoint by Proposition 3) therefore replaces

    L  |-->  L + 2 pi i kappa H_+(u).                                (6.2)

The minus logarithm is analytic at `u0` (Proposition 4), so `Mon_{u0}(L_-) = 0`.

**Proposition 6 (the lemma).** On the module `C(u)·1 + C(u)·log G` over the
field of rational functions of `u`, the local monodromy about `u0` is the
unipotent operator `T_+` with `T_+(1) = 1`, `T_+(log G) = log G + 2 pi i`; its
nilpotent part is the nonzero constant `2 pi i` times the projection onto the
`log G` direction. Its value on `L` is the germ

    T_+(L) - L = 2 pi i kappa H_+(u),                                (6.3)

which is nonzero as a germ at `u0` whenever `H_+ != 0` (in particular under the
lemma's hypotheses `Dbar != 0`, `nl != 0`, Proposition 7), because `kappa != 0`
and `H_+` has poles only at `u = +-i`, away from `u0`. This is the lemma, proved:
it is about the explicit function (6.1) and rests on the derived chart (Section
1) and Propositions 5 and 7 only. Program
`leading_log_monodromy_unipotent_nonzero`, which composes it and rests on no
`sorry`. QED.

The physical coefficient is `kappa = kappa_+ = g A != 0` (`J2`), and the program
uses the value only through `kappa_+ != 0` (which holds once `A != 0`); the
statement (6.3) is true for every nonzero `kappa`, so the lemma does not depend
on the row calculus.

## 7. The density is nonzero, and the functional `rho`

**Proposition 7 (the density is nonzero).** For every scalar `C_+`, `N_+` has
odd part `4 nl Dbar (u - u^3)`; hence its `u`-coefficient is `4 nl Dbar`,
independent of `C_+`. Consequently `H_+ != 0` whenever `Dbar nl != 0` (the odd
part is nonzero). When `Dbar = 0`, `H_+ = C_+ R^{-3}`, nonzero exactly when
`C_+ != 0`. Proof: `R^2` is even; the odd part of
`Y3^2 = n^2(1-u^2)^2 + 4nl u(1-u^2) + 4l^2 u^2` is `4nl(u-u^3)`. Programs
`odd_part_of_y3_squared_plus_c_r_squared`,
`fixed_u_coefficient_of_h_plus_numerator`,
`fixed_u_coefficient_is_nonzero`. QED.

**Proposition 8 (shape-killing and residue).** Define the linear functional
`rho(psi) = lim_{u->i}(u-i)^5 psi(u)` on rational functions `psi` (the
coefficient of `(u-i)^{-5}` at `u = i`). Then

(i) `R = (u-i)(u+i)` and its zero at `u = i` is simple (`R'(i) = 2i != 0`;
program `r_zero_at_i_is_simple`);
(ii) on `U_b`, `G(i) = 2(A + iJ) = (N1+P2, P1) != 0` since `N2 = 0` and
`P1 != 0`, and likewise `F(-i) = 2(C + iD) = (N1-P2, P1) != 0` (programs
`g_does_not_vanish_at_i`, `r_vanishes_at_i`);
(iii) every `a > 0` shape has pole order at most one at `u = i`, so
`rho(shape) = 0`: with `w = u - i`, `R^m = w^m(2i+w)^m` vanishes at `u = i` for
`m >= 1`, while `G_sigma(i) != 0` by (ii), so `R^m/G_sigma^a` is regular; so is
`1/G_sigma^a`; and `B_a = B0(R^(2a-1)/G_sigma^a)`, with `B0 = R^{-1} d/du`, has
order `2a-3 >= -1`, a simple pole only at `a = 1`. In every case the order is
above `-5`, so the coefficient of `(u-i)^{-5}` is `0` (programs
`a_positive_shape_pole_order_is_at_most_one`, `r_power_shape_vanishes_at_i`);
(iv) the density is the unique survivor: `rho(H_+) = Dbar nl/4 != 0`. At
`u = i` the `C_+ R^2` term contributes nothing; `Y3(i) = 2(n+li)` has square
`(4(n^2-l^2), 8nl) = (0, 8nl)` on `l^2 = n^2`; `(2i)^{-5} = (0, -1/32)`, so
the coefficient is `(nl/4, 0)` (program `collision_value_of_h_plus`). QED.

Thus `rho` annihilates constants, every `a > 0` shape and every `R`-power
shape, and reads exactly the fixed density `H_+` at its fifth-order pole.

## 8. The corollary, and the precise obstruction

The lemma (Section 6) gives, for the physical leading term, the monodromy
increment `2 pi i kappa_+ H_+(u)` about a zero `u0` of `G`, nonzero by
Proposition 7 and 8(iv). To turn it into "`U_b` is excluded" one needs the
second-digit identity to be a *single-valued* function of `u`, so that its total
monodromy about `u0` must vanish. That is exactly the read `J4`:

    Sum_alpha c_alpha Phi_alpha(u) = P(T(u)),   deg_T P <= 1,   T(u) = (u+u^3/3)/a.   (8.1)

Given (8.1) and the term classification `J3`, the total monodromy is
`2 pi i kappa_+ H_+(u)` plus terms whose `rho` is zero (rational terms; time
convolutions, whose monodromy is a constant residue; arc variations, single
valued at `u0`; and `a > 0` shapes, killed by Proposition 8(iii) whether they
appear as functions or as logarithm coefficients). Applying `rho`,

    rho(Mon_{u0}(Sum)) = 2 pi i kappa_+ Dbar nl/4 + 0 != 0,           (8.2)

since `kappa_+ != 0` (`J2`, with `A != 0` automatic), `Dbar != 0` (H4),
`nl != 0` (H3). But (8.1) forces `Mon_{u0}(Sum) = 0`. Contradiction. Program
`ub_second_digit_identity_fails_for_all_n_with_nl_nonzero`.

**Why `J4` is the obstruction and is not removed by the analysis.** The
contradiction needs (8.1): without it there is no single-valued object whose
monodromy must vanish, and (8.1) is not a by-product of the local lemma. It is
the assembly: the `n`-indexed second-digit equations `E_n = 0` must be the Taylor
coefficients at `T = 0` of one fixed analytic function with finitely many fixed
scalars. Two things must hold: the row vocabulary is finite (`P1a`, true — the
budget `2r+b+3a+2(L-p+b+a)+3loss+d <= 6` contains no `j` and no `p`), and the
scalar on each surviving row is the same at every `n` (`P1b`, the open core).
With a free amplitude *per order* every order is solvable (the degree-one leaf's
model), so no finite list of orders obstructs on its own. By
[h4-k9-uc-degree-one-obstruction](h4-k9-uc-degree-one-obstruction.md) Prop. 10,
`(P1a) + (P1b)` is *equivalent* to the char-zero lift `K5` of
[h4-k9-uc-characteristic-zero-lift](h4-k9-uc-characteristic-zero-lift.md); the
D-module structure supplies the *monodromy* (regular singular points at the zeros
of `G`, `F` and `u = +-i`) but not the *assembly*. So the analytic invariant
replaces the per-prime filtration and the `Q`-fixed quantifier, but it does
**not** remove the lift. This leaf does not prove `J4`; it records it as the one
load-bearing read of the corollary.

## 9. No boundary at `n^2 = 1/2`

* Proposition 1 has no hypotheses.
* Proposition 2 uses (H1) and (0.1) only.
* Propositions 3 and 4 use (H1), (H3), (H2) through the product `nl`.
* Proposition 5 uses (H6) (`N2 = 0`, `l^2 = n^2`, `|N| = |P| = 1`), (H1) and the
  product `nl` (via `P1 = -nl/N1`); it gives `P1 != 0` and `P1^2 = N1^2 - P2^2`,
  never a value of `P2` and never `n^2 - 1/2`.
* Proposition 8(iv) uses `l^2 = n^2` only to collapse `(n+li)^2` to `2nli`.

At `n^2 = 1/2` on `U_b`: `N1^2 = l^2 = P1^2 = 1/2`, `P2 = 0`, `P1 = +-1/sqrt 2
!= 0`, `J = D = P1/2 != 0`, the discriminants `4P1J`, `4P1D` are nonzero, and
`Dbar nl/4 != 0`. Every proposition holds. The apparent special identity at the
half band is `F(-u) = G(u)` (there `A = C`, `D = J`), a statement about the
**wrong reflection**: by Section 1.2 the physical minus branch is `F(u)`, and
since `F(u0) = u0 nl/A != 0` the two logarithms never share the branch point.
**The earlier draft's residual `R1` (a boundary at `n^2 = 1/2`) is withdrawn, on
the derived chart.**

## 10. Degenerate cases

* **Repeated zero of `G`, `F`.** Excluded on `U_b` (Proposition 5). If widened,
  a zero of multiplicity `m >= 1` gives `2 pi i m kappa H_+`, still nonzero and
  nonconstant; the contradiction survives.
* **Zero of `G` or `F` at `u = +-i`.** Excluded (Proposition 5): it is what
  makes `R(u0) != 0` (so `H_+` is analytic at `u0` and `T` a local coordinate)
  and `G(i) != 0` (so the shapes are killed, Proposition 8(ii,iii)).
* **Common zero of `G`, `F`.** Excluded by Proposition 3, using `CJ + AD = -nl/2 != 0` and `G(0) = A`; uses neither `A = C` nor `N2 = 0`.
* **`A = 0`, i.e. `N1 = 0`.** Excluded by `nl != 0` and the apsis (Section 0): not an independent hypothesis.
* **`Dbar = 0`** (equal inner masses). Excluded by (H4); it kills the
  `u`-coefficient `4 nl Dbar` and `rho(H_+)`. The density `H_+` itself can still
  be nonzero (Proposition 7, `C_+ != 0`), but then `rho` cannot detect it.
* **`nl = 0`** (coplanar launches, `n = l = 0`, or `|nl| -> 0`). Excluded by (H3);
  a genuine separate case (U_a, h77 case (a)), not covered here.
* **`n^2 = 1/2`.** Covered; see Section 9. Not a boundary.
* **`C_+` arbitrary.** Proposition 7 holds for every `C_+`; the `u`-coefficient `4 nl Dbar` and `rho(H_+)` do not depend on it.
* **`H_+(u0) = 0`.** Possible, and harmless: the increment `2 pi i kappa H_+(u)`
  is a nonzero germ because `H_+` is a nonzero rational function (Proposition 7),
  so a zero at the point `u0` only makes it a germ vanishing there.
* **`a > 0` rows and arc variations.** These belong to the *corollary*, not the
  lemma. `rho` kills them (Proposition 8(iii)); their monodromy-level treatment
  is in the sibling
  [h4-k9-uc-a-positive-arc-variation-meromorphy](h4-k9-uc-a-positive-arc-variation-meromorphy.md),
  whose residual `R-conv` and read `S4` are inherited, not re-derived here.

## 11. Status, sorries and residuals

Shown in full (exact algebra in chemlean, plus the hand analytic step of Section
6 and the hand pole-order argument of Section 7(iii)):

* the chart and its Kepler verification, and the reflection (Section 1);
* Proposition 1, the general identity `C G - A F = 2u(CJ+AD)`;
* Proposition 2, `CJ + AD = -nl/2`, and the automatics `N1 != 0`, `A != 0`;
* Propositions 3 and 4, disjoint zeros and `F(u0) = u0 nl/A = -2 P1 u0 != 0`,
  for every `n` with `nl != 0`;
* Proposition 5, simple zeros away from `+-i`;
* Proposition 6, the lemma: the unipotent monodromy and the nonzero nilpotent
  part, for every nonzero `kappa` and every `C_+`;
* Proposition 7 and Proposition 8, the density and the residue
  `rho(H_+) = Dbar nl/4 != 0` and the shape-killing `rho(shape) = 0`.

Named `sorry`s (all three for the corollary, none for the lemma):

* **S1 = J2.** The row identification: `L_+ = kappa_+(log G - log G(0))H_+` with
  `kappa_+ = g A != 0`. Note 129 sec 4/7 and the r3 leaf sec 6.1-6.2. Program
  `residue_identification_is_the_read_row_calculus`.
* **S2 = J3.** The term classification (Section 8), stated here at the `rho`
  level, but resting on the row list of note 129 sec 4/5/7 and note 130 sec 2.
  Program `other_terms_are_killed_by_rho`.
* **S3 = J4.** The lift (K5) and the single-valuedness (8.1). The r3 leaf sec
  6.4. Program `second_digit_sum_is_single_valued`.

Residuals:

* **R1 (= B1 of the k9-uc verdict).** `J4` is not derived: the lift needs the
  `j`-independence of the second-digit unknowns (the census/assembly, `P1b`),
  which note 129 asserts only for the first digit. This is the convergence point
  of both `U_b` routes and the one genuinely deep input; nothing here proves it.
* **R2.** The sign and exact power in `kappa_+` are not computed; only `kappa_+ != 0` and `kappa_+ = g A` (J2) are used.
* **R3.** `J3` is read from note 129's row calculus; the `a > 0` and arc-variation
  classes are inherited from the sibling leaf, with its `S4` and `R-conv` open.
* **R4.** No second agent has checked this argument end to end, so
  `strict_closed` is false. Degenerate cases still open for the parent: `nl -> 0`
  (U_a), `U_c`, near-coincident quadratics, exact spin tracking, distance floor
  on the surviving bounded set.

**Strict closure: no.** The lemma itself (Sections 1 to 7) is now a complete
proof with no `sorry`: the chart is derived, the algebra is exact, and the only
analysis is the elementary local monodromy of `log G` and the fifth-order-pole
computation. But the *corollary* (the exclusion of `U_b`) rests on the three read
joins `J2`, `J3`, `J4`, and `J4` is the acknowledged deep blocker (`B1`). The
leaf is conditional progress, not closure.

## 12. Checks

Exact runs on this file, on branch `h-polar-leaves`:

```text
$ uv run chemlean three_bodies/leaves/h4-k9-uc-leading-log-monodromy-nonzero.chem.py
chart: R = 1+u^2, V = 2aR^-1(-u,1), d^2Y/dT^2 = -(2a^2/R^3)Y, K = 2a^2
minus branch is F(u), not F(-u): F(-u) - F(u) = 4Du
disjoint zeros: C G - A F = 2u(CJ + AD), AD + JC = -nl/2
F at a zero of G: u0 nl/A = -2 P1 u0, nonzero for every n with nl != 0
residue: rho(H_+) = Dbar nl/4 != 0;  rho(every a>0 shape) = 0
leading log nilpotent part: 2 pi i kappa_+ H_+, nonzero (local lemma, no sorry)
...: not finished (38 theorems; resting 4 on sorry, 22 on assumptions)   [exit 0]

$ uv run chemlean --sorries <same file>
...: not finished (38 theorems; resting 4 on sorry, 22 on assumptions)   [exit 0]
  ...: theorem 'residue_identification_is_the_read_row_calculus'      (J2, read)
  ...: theorem 'other_terms_are_killed_by_rho'                        (J3, read)
  ...: theorem 'second_digit_sum_is_single_valued'                    (J4 = K5, read)
  each waiting for: theorem 'ub_second_digit_identity_fails_for_all_n_with_nl_nonzero'
```

The record `leading_log_monodromy_unipotent_nonzero` (the lemma) rests on **no**
`sorry`: it is not among the three listed, and it is composed only of exact
algebra. The `22 on assumptions` are the `given` blocks (the apsis and `U_b`
relations and exact side conditions), the hypotheses of the exact theorems, not
hidden steps. `ruff format --check` is clean; `ruff check` reports only `E741`
(the mathematical variable `l`, repo-wide in the leaf programs). No file outside
this leaf's `.md` and `.chem.py` was written; no round-1/2/3 leaf or note was
edited; nothing was committed.
