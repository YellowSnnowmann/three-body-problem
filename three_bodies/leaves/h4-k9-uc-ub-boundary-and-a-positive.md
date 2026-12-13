# h4: boundary cases and the a > 0 rows for the U_b monodromy

Leaf `h4-k9-uc-ub-boundary-and-a-positive` (serves k9-uc, part of U_b).
Program: [h4-k9-uc-ub-boundary-and-a-positive.chem.py](h4-k9-uc-ub-boundary-and-a-positive.chem.py)
(48 theorems, exact real and complex polynomial algebra; the two analytic inputs are named
`sorry`s S1 and S2).

**Status: reduced.** The exact algebra of the extension is shown in full: the general `N2 != 0`
identity, the two collision values, the discriminants, the minus-branch value at a zero of `G`,
the `a > 0` pole orders and residues, the derivative poles at `u = +-i`, the vanishing set of
the fixed tide coefficient, the `n^2 = 1/2` resolution, and the `nl = 0` dichotomy. The step
from this algebra to "the lifted generating identity is not a polynomial of degree at most one
in `T`" is the pair of read joins S1 (row calculus K4) and S2 (lift K5).

**This pass corrects the previous version and sharpens the residual.** The previous version
named the tie set `T = {nl = 0, kappa_+ + kappa_- = 0, alpha = 0}` and asserted in prose that
`T` is empty on `Sigma` (`N1 != 0`). That assertion is **false** under the phase convention the
file itself reads (J14), and it contradicts the file's own theorem
`tie_phase_of_the_odd_layer`: under J14 the launch factor of the tie is
`tau = i^m A^(2p) + (-i)^m conj(A)^(2p)`, which for odd layer `m` equals `-2 Im(A^(2p))` and
**vanishes for real `A`** — and real `A` (`N2 = 0`) is exactly the `Sigma` launch. The
program now checks this, exhibits the concrete `Sigma` witness `A = 1`, `m = 1`, and gives an
explicit apsidal launch (`l = 0`, `n = 1/2`, `Dbar = 1`) that lies in `T` but in neither
`{Dbar = 0}` nor `{n = l = 0}`. Hence:

* the exceptional set on which the merged-log monodromy can vanish is **strictly larger** than
  the two sets the task names, and
* on `T` the merged log coefficient is **identically zero**, so the monodromy route is
  **provably silent** there — `T` is an irreducible blind spot of this route, not a gap in the
  proof of the dichotomy.

`T` lies off exact `U_b` (`nl = 0` forces `n = l = 0` there, against the tilt bound), so the
`U_b` obligation is untouched; `T` is the `nl -> 0` (`U_a`) boundary and is the k5 tie.

This leaf **extends** [h4-k9-uc-ub-monodromy-nonzero](h4-k9-uc-ub-monodromy-nonzero.md) and
[h4-k9-uc-full-monodromy-module](h4-k9-uc-full-monodromy-module.md), which proved the
obstruction for exact `U_b` (`N2 = 0`, `0 < n^2 < 1/2`). Here `N2 = 0` and `n^2 < 1/2` are
dropped, the endpoint `n^2 = 1/2` is shown not to be a boundary, the `a > 0` rows and the
derivative poles at `u = +-i` are handled, and the `nl = 0` boundary is reduced to the launch
tie `T`.

## What this pass adds over the previous version

1. **The previous "`T` empty on `Sigma`" claim is refuted (Propositions 18, 19).** Under J14
   `tau = i^m A^(2p) + (-i)^m conj(A)^(2p)`; for odd `m` this is `-2 Im(A^(2p))`, which is `0`
   for real `A` (`Sigma`, `N2 = 0`). So `T` meets `Sigma` with `N1 != 0` (`A = N1/2 != 0`).
   This is the direct reading of the previous file's own `tie_phase_of_the_odd_layer`; the prose
   of J12 contradicted it.
2. **`T` is nonempty in the apsidal family (Proposition 20).** The point `l = 0`, `n = 1/2`,
   `Dbar = 1`, `N2 = 0` has `nl = 0`, `l^2 != n^2`, `Dbar != 0`, tilt `rho^2 = 1/4 > 0`, and the
   odd-layer tie vanishes. So the exceptional set is not `{Dbar = 0} u {n = l = 0}`.
3. **The route is provably silent on `T` (Proposition 21).** On `T` the merged coefficient `M`
   is the zero polynomial, so `L_+ + L_-` is identically zero; every other second-digit term has
   zero or constant monodromy, so the total monodromy is a constant and the route cannot
   contradict "the sum is a polynomial in `T`". The residual is a **precise obstruction**, not
   an unproved lemma.

## Joins made by reading or by hand (no program checks them)

* **J1.** Note 187 sec 2 (read in full): the parabolic chart is `Y(u) = (1-u^2)N + 2uP`,
  `R = 1+u^2`, `aT = u+u^3/3`; the two signs of time are `u` and `-u`; the quadratics are
  `G = A(1-u^2)+2Ju` (plus sign) and `F = C(1-u^2)-2Du` (minus sign), with `A = N.g_+`,
  `C = N.g_-`, `J = P.g_+`, `D = P.g_-`, `g_+ = (1,-i,0)/2`, `g_- = (1,i,0)/2`. The minus
  branch is the function `F(u)`, not `F(-u)`.
* **J2.** Note 187 sec 1 and 4 (read): at an exact outer apsis `w = Y.V = 0` and `N.P = 0`;
  the descent adjoins the reciprocals of `nl`, `n^2-l^2`, the squared projection
  `N1^2+N2^2 = 1-n^2` and the tilt numerator. The order-six fixed function is
  `[A(n(1-u^2)+2lu)^2 + C(n(1-u^2)-2lu)^2]/R^5`.
* **J3.** Note 129 sec 4, 5 and 7 (read): the leading rows at order `N(j+1)` are the `B0^n` of
  `G_sigma^p R^(-2p) H_sigma` with `H_sigma = C_sigma R^-3 + Dbar Y3^2 R^-5`,
  `Dbar = 3c alpha gamma (alpha^2-gamma^2)/4`, `Y3 = n(1-u^2)+2lu`; the family over `n` is one
  generating function of the signed time `T`; `J = 0` forces `M_p/p = 0 mod p`. Sec 7 gives
  the wider-band shapes `R/G_sigma`, `1/G_sigma`, `R^2/G_sigma^2` and the statement that
  `1/G_sigma` is regular at `u = +-i` because `G_+ G_- = (R^2-Y3^2)/4` and `Y3 != 0` there.
* **J4.** Note 130 sec 2 (read): the `a > 0` rows are the time derivatives of
  `A_a = R^(2a-2)/G_sigma^a` and `B_a = B0(R^(2a-1)/G_sigma^a)`, `a >= 1`.
* **J5.** Note 128 sec 3 (read): `T'(u) = R(u)/a`, `a != 0`, so `T` is a local coordinate at
  every `u != +-i`; the data-derivatives of the zero-energy Kepler flow are polynomial in
  `u`, `T`.
* **J6.** Leaf `r3-k9-uc-ub-order-eight-nine-rows` sec 6 (read): the second-digit level, the
  term list (behind S1) and the lift K5 (its sec 6.4, behind S2).
* **J7.** Leaves `h4-k9-uc-ub-monodromy-nonzero` and `h4-k9-uc-full-monodromy-module` (read in
  full): `Mon_{u0}(L_+) = 2 pi i kappa_+ H_+(u)`, the constant residues of time convolutions
  (full-module sec 5.3), and the term classification (K4, behind S1).
* **J8.** `LEAF_B.md` line 43 (read): node H is "High angular momentum, **unequal pair**". So
  `Dbar = 0` (equal inner masses) is outside node H.
* **J9.** Note 186 sec 1 (read): the family assumes `1-(k1.N)^2 >= mu` and `1-(k2.N)^2 >= mu`;
  since `{N, P, N x P}` is orthonormal at an apsis, `1-(k1.k2)^2 = (k1.N)^2+(k1.P)^2 = n^2+l^2
  = rho^2`. So `rho^2 >= mu > 0`; exact polar alignment `n = l = 0` is excluded before any core.
* **J10.** Leaf `h77-degenerate-apsidal-cases` sec 0, 3 and 5 (read): `U_a` is `nl -> 0`, and
  the missing input there was recorded as the quantitative independence `A'` of two
  near-coincident quadratics. This pass replaces that with the explicit tie condition.
* **J11.** Textbook complex analysis (standard, named): analytic continuation of `log` about a
  simple zero adds `2 pi i`; monodromy is additive over sums; a product of nonzero complex
  numbers is nonzero; a nonzero polynomial of degree `<= 4` is not a nonzero constant times
  `R^5` of degree `10`; a nonconstant analytic germ is not the zero germ.
* **J12.** Leaves `r3-k5-tie-single-convention-derivation` (sec 4, 5, 6) and
  `r3-k5-tie-pole-comparison-on-G-eq-F` (read): the `s = -1` row differs from the `s = +1` row
  by a unit phase `q`, and the sum of the two signed rows carries the factor `1 + q (-1)^N`. So
  the tie set of Proposition 17 is the k5 tie. **This pass does not use the previous version's
  inference "on `Sigma` `q = 1`, `N = 0`, so `T` is empty": the direct J14 computation below
  gives the tie sum, and the program shows it vanishes on `Sigma` for odd layers.**
* **J13.** Leaf `h77-degenerate-apsidal-cases` sec 7 and the Sigma leaf (read): `Sigma` is
  `{Y.V = 0, nl = 0, symmetric inner phase}`, a time-reversal symmetry set where ties between
  the plus and minus branches are forced.
* **J14 (the phase convention, read and only quoted).** `kappa_sigma = (-1/(sigma i))^m
  (e.g_sigma)^p (G_sigma(0))^p` (`m` the layer index of note 129 (4), not the tilt). On the
  launch `e = N` and `e.g_sigma = N.g_sigma = G_sigma(0)`, so `kappa_sigma = (-1/(sigma i))^m
  G_sigma(0)^(2p)`. Read from note 129 (4), notes `h4-k9-uc-ub-monodromy-nonzero` sec 2 and
  `h4-k9-uc-full-monodromy-module` sec 3. The placement of `(-1/(sigma i))^m` is the unchecked
  phase convention flagged as residual R2 there and here. The **qualitative** monodromy route
  uses only `kappa_sigma != 0`; only the **launch form** of the tie (Propositions 18 to 20) uses
  J14. The previous version used J14 too, and drew the opposite conclusion about `Sigma`.

Sources read in this pass: notes 187 (full), 129 (full), 130 (sec 2), 128 (sec 3), 186
(sec 1); leaves `r3-k9-uc-ub-order-eight-nine-rows` (sec 6), `h4-k9-uc-ub-monodromy-nonzero`
(full), `h4-k9-uc-full-monodromy-module` (full), `h4-k9-uc-degree-one-obstruction` (full),
`h4-k9-uc-leading-log-monodromy-nonzero` (full), `h77-degenerate-apsidal-cases` (sec 0 to 7),
`r3-k9-uc-ub-v4-outer-bracket-rule` (sec 4), `r3-k5-tie-single-convention-derivation` (sec 4
to 6), `r3-k5-tie-pole-comparison-on-G-eq-F`, `CORE-H-k9-uc.md`; `LEAF_B.md` sections H/H6/H7,
`H-README.md`, `H-ROUND3.md` (k9). Quoted only, nothing resting on them: notes 74, 127, 181;
the equal-mass leaves `c2-m1-b1`, `c2-m1-b5` (headers only). No outside source. No float run;
the program is exact rational algebra.

## 0. The lemma

Complexify at the constant point of an algebraic arc. Let `e1, e2, k` be an orthonormal basis
with `e1, e2` in the outer plane and `k` the binary normal, and write `N = N1 e1 + N2 e2 + n k`,
`P = P1 e1 + P2 e2 + l k`, `n = k.N`, `l = k.P`, `A = (N1-iN2)/2`, `C = (N1+iN2)/2`,
`J = (P1-iP2)/2`, `D = (P1+iP2)/2`.

**Two letters carry two meanings, as in the notes.** (i) `a` is the chart constant of
`aT = u+u^3/3` (notes 128, 187), always nonzero (J5); separately, `a > 0` is the *row index*
of note 130's higher rows (`A_a`, `B_a`), handled in Section 5. (ii) the layer index (the
exponent `m` of `B0^m`, the order index `j+1`) is written `m`; it is **not** the tilt `n = k.N`.
The hypotheses used below are

    (H1)  N.N = P.P = 1,  N.P = 0  (the apsis,  w = Y.V = 0),
    (H2)  nl != 0,
    (H3)  Dbar != 0  (unequal inner masses),
    (H4)  rho^2 = n^2 + l^2 >= mu > 0   and   1 - n^2 >= mu > 0
          (the two tilt bounds of note 186 (2); J2 adjoins the reciprocal of the squared
          projection `1 - n^2`).  Both halves are needed: `1 - n^2 >= mu` gives
          `|A|^2 = (1 - n^2)/4 >= mu/4 > 0`, so `A != 0` also in the `nl = 0` case, and
          excludes `n = +-1` (where `A = C = 0` and the chart degenerates).

No `N2 = 0` and no upper bound on `n^2` beyond `1 - n^2 >= mu` is used. The claim is that on
this set the monodromy of the fixed tide logarithm is nonzero, so the second-digit identity
fails; the exceptional set where it can vanish is exactly `{Dbar = 0} u {n = l = 0} u T` with
`T` the tie set of Proposition 17.

## 1. The general chart: `A F - C G = nl u`, for every `N2`

**Proposition 1 (program `a_f_minus_c_g_is_nl_u`).** With `N.P = 0`, `A F - C G = nl u`.
Proof. `C G - A F = 2u(CJ + AD)`, and `AD + JC = -nl/2`, so `A F - C G = nl u`. No `N2 = 0` is
used. QED.

**Proposition 2 (program `a_and_c_are_nonzero_given_nl`).** Under (H1), (H2), both `A` and `C`
are nonzero. Proof. `|A|^2 = (N1^2+N2^2)/4 = (1-n^2)/4`. If it were zero then `n^2 = 1`, so
`N = n k`; then `N.P = nl = 0`, against (H2). The same for `C`. QED.

**Proposition 3 (programs `g_parts_at_i_and_minus_i`, `g_at_i_zero_forces_nl_zero`, ...).**
Under (H1), (H2) neither `G` nor `F` vanishes at `u = +-i`. Proof. `G(i) = (N1+P2) +
i(P1-N2)`, `G(-i) = (N1-P2) - i(N2+P1)`. `G(i) = 0` means `N1 = -P2`, `N2 = P1`, so
`N.P = nl = 0`, against (H2); `G(-i) = 0` means `N1 = P2`, `N2 = -P1`, so `N.P = nl = 0`. The
same with `C, D` gives `F(i)`, `F(-i)` nonzero. QED.

**Proposition 4 (programs `four_a_squared_plus_j_squared_is_g_of_i_times_g_of_minus_i`,
`discriminants_are_nonzero_given_nl`).** Under (H1), (H2) both quadratics have two simple
zeros. Proof. `G(i) = 2(A+iJ)`, `G(-i) = 2(A-iJ)`, so the discriminant of `G` is `4(A^2+J^2) =
G(i)G(-i)`, of squared modulus `|G(i)|^2 |G(-i)|^2 > 0` by Proposition 3. Likewise
`4(C^2+D^2) = F(i)F(-i)`. QED.

**Proposition 5 (program `f_at_root_of_g_is_nl_u0_over_a`).** Let `u0` be a zero of `G`. Under
(H1), (H2), `F(u0) = nl u0 / A != 0`. Proof. By Proposition 1, `A F(u0) = nl u0`; `A != 0`
(Proposition 2), `nl != 0` (H2), and `u0 != 0` because `G(0) = A != 0`. QED. **Corollary 6.**
`G` and `F` have no common zero when `nl != 0`.

So, for every `N2` and every `n^2`, the plus quadratic has simple zeros away from `+-i` and
from the zeros of the minus quadratic, and the minus logarithm is analytic at every zero `u0`
of `G`, with monodromy `0` there.

## 2. The fixed tide coefficient and the monodromy

**Proposition 7 (program `fixed_tide_coefficient_is_dbar_times_n_plus_il_squared`).**
`N_+(u) = C_+ R^2 + Dbar Y3^2` has `u`-coefficient `4 nl Dbar != 0` for every `C_+`; and

    ell_i(H_+) = lim_{u->i} (u-i)^5 H_+(u) = Dbar (n+il)^2 / (8i),   H_+ = N_+/R^5.

Proof. `R^2` is even and the odd part of `Y3^2` is `4nl(u-u^3)`, so the `u`-coefficient of
`N_+` is `4nlDbar`, nonzero by (H2), (H3). At `u = i`, `R = 0`, so `C_+ R^-3` contributes
nothing to the `(u-i)^-5` coefficient; `Y3(i) = 2(n+il)`, and `(2i)^-5 = -i/32` gives
`ell_i(H_+) = 4(n+il)^2 Dbar (-i/32) = Dbar(n+il)^2/(8i)`. QED.

**Proposition 8 (monodromy; J7, J11).** Let `u0` be a zero of `G`. The plus term
`L_+(T) = kappa_+ (log G(u(T)) - log G(0)) H_+(u(T))` has monodromy `Mon_{u0}(L_+) =
2 pi i kappa_+ H_+(u)`, a nonzero analytic germ at `u0`; `kappa_+ != 0` (J14, Proposition 2).
`T` is a local coordinate at `u0` (J5). The minus term has monodromy `0` at `u0` when
`nl != 0` (Proposition 5). QED.

## 3. The boundary `n^2 -> 1/2` is not a boundary

On exact `U_b` (`l^2 = n^2`, `N2 = 0`) one has `n^2 + l^2 <= 1`, so `n^2 <= 1/2` (program
`on_u_b_the_band_caps_n_squared_at_one_half`). The endpoint `n^2 = 1/2` is where `P2 = 0` on
`U_b`. The earlier draft of [h4-k9-uc-full-monodromy-module](h4-k9-uc-full-monodromy-module.md)
recorded this endpoint as residual R1, on the reading `F(-u) = G(u)`. That reading uses the
wrong reflection: the minus-branch quadratic is `F(u)` (J1), and by Proposition 5
`F(u0) = nl u0 / A != 0` at a zero `u0` of `G`, for every `n^2` including `1/2` (program
`n_squared_half_does_not_reintroduce_a_shared_zero`). So `n^2 = 1/2` is covered, and R1 of
[h4-k9-uc-degree-one-obstruction](h4-k9-uc-degree-one-obstruction.md) is withdrawn.

## 4. The boundary `nl = 0`: the dichotomy

For `nl != 0`, however small, Propositions 1 to 8 hold with no uniform lower bound on `|nl|`:
`nl` enters only as a nonzero factor. So the approach `nl -> 0` is covered as long as
`nl != 0`. The exact case `nl = 0` is the new content.

### 4.1 The two quadratics merge, and both logs branch

**Proposition 9 (programs `nl_zero_makes_a_root_of_g_a_root_of_f`,
`a_nonzero_and_a_f_zero_force_f_zero`).** At `nl = 0`, Proposition 1 reads `A F = C G`. At a
zero `u0` of `G`, `A F(u0) = C G(u0) = 0`; with `A != 0` (under (H4), `|A|^2 = (1-n^2)/4 >=
mu/4 > 0`, which covers `n = 0` and excludes `n = +-1`), this gives `F(u0) = 0`. So `u0` is a
common zero of `F` and `G`, and both `log G` and `log F` branch at `u0` (the case Corollary 6
excludes for `nl != 0`). At `u0`, `log F - log F(0) = log G - log G(0)` because `F = (C/A) G`
and `F(0) = C = (C/A) A`. QED.

### 4.2 The merged-log coefficient and its numerator

At `nl = 0` the two branching logarithms share the coefficient `log G - log G(0)`, so the
leading second-digit generating function carries **one** logarithm with coefficient

    kappa_+ H_+ + kappa_- H_- = M(u)/R(u)^5,
    M(u) = alpha R^2 + Dbar (kappa_+ Y3_+^2 + kappa_- Y3_-^2),
    alpha = kappa_+ s_+ + kappa_- s_-,

with `H_sigma = s_sigma R^-3 + Dbar Y3_sigma^2 R^-5`, `Y3_+ = n(1-u^2)+2lu`,
`Y3_- = n(1-u^2)-2lu` (J3, J7, S1). The total monodromy germ at `u0` is
`Mon = 2 pi i (M(u)/R(u)^5 + K)`, `K` the constant part (Section 5).

**Proposition 10 (programs `monodromy_numerator_coefficient_identities`,
`at_nl_zero_only_the_even_coefficients_remain`).** `M(u) = c4 u^4 + c3 u^3 + c2 u^2 + c1 u +
c0` with

    c4 = c0 = Dbar n^2 (kappa_+ + kappa_-) + alpha,
    c2      = 2 (Dbar (kappa_+ + kappa_-) (2 l^2 - n^2) + alpha),
    c3      = -c1 = -4 Dbar l n (kappa_+ - kappa_-).

So `c1` and `c3` carry the factor `n l` and vanish at `nl = 0`.

Proof. Expand `alpha(1+u^2)^2` and `Dbar(kappa_+(n(1-u^2)+2lu)^2 + kappa_-(n(1-u^2)-2lu)^2)`
and collect powers of `u`; the program checks the identity, `c0 = c4` and `c3 = -c1`. QED.

### 4.3 The dichotomy: the route closes unless the launch tie holds

**Proposition 11 (programs `zero_numerator_forces_zero_tie_sum`,
`tie_sum_zero_reduces_numerator_to_alpha_r_squared`, `l_zero_case_square_difference_is_nonzero`,
`n_zero_case_square_difference_is_nonzero`, `y3_square_difference_of_signed_third_components`).**
At `nl = 0` with `Dbar != 0` and the adjoined `n^2 - l^2 != 0` (J2):

* **(11a)** `M = 0` forces `kappa_+ + kappa_- = 0`.
* **(11b)** if `kappa_+ + kappa_- = 0` then `M = alpha R^2`.
* **(11c)** hence `M = 0` iff both `kappa_+ + kappa_- = 0` and `alpha = 0`.

Proof. At `nl = 0`, `M` is even and the odd coefficients `c1, c3` vanish (Proposition 10).
Compute

    c4 - c2/2 = 2 Dbar (kappa_+ + kappa_-)(n^2 - l^2).                 (11.1)

If `M = 0` then `c4 = c2 = 0`, so `2 Dbar (kappa_+ + kappa_-)(n^2 - l^2) = 0`; the program
derives this and, with `Dbar (n^2 - l^2) != 0` (the adjoined reciprocal), concludes
`kappa_+ + kappa_- = 0`. This is (11a). The adjoined `n^2 != l^2` is legitimate: on `nl = 0`
with `rho^2 > 0` the two cases `l = 0` (`n != 0`) and `n = 0` (`l != 0`) both give `n^2 - l^2
!= 0` (programs listed), and in general the descent adjoins the reciprocal of `n^2 - l^2`
(J2). If `kappa_+ + kappa_- = 0` then `c4 = alpha` and `c2 = 2 alpha`, i.e., `M = alpha(1+u^2)^2
= alpha R^2`; the program checks the two coefficient identities, and `Y3_+^2 - Y3_-^2 =
8nl u(1-u^2) = 0` at `nl = 0` removes the `Y3` tie. This is (11b), and `M = 0` iff
`alpha = 0` follows. This is (11c). QED.

**Proposition 12 (program `total_monodromy_vanishes_only_on_the_two_ties`).** Under S1, if
`Mon = 0` as a germ then `M(u)/R^5 + K = 0`, i.e., `M(u) = -K R(u)^5`. The left side has degree
`<= 4` and the right side degree `10`, so `M = 0` and `K = 0` (J11); then Proposition 11 gives
both ties. Contrapositive: if **not** both ties hold, then `M != 0` (as a polynomial), so
`Mon != 0` as a germ, and the second-digit identity fails.

So the `nl = 0` boundary is closed by the monodromy route except on the tie set
`T = {kappa_+ + kappa_- = 0, kappa_+ s_+ + kappa_- s_- = 0}`. On `T`, `M = 0` and the
monodromy reduces to the constant `2 pi i K`.

## 5. The `a > 0` rows and the derivative poles at `u = +-i`

The monodromy of a time convolution is a residue, hence a constant in `u`, and so cannot
cancel the function direction `M/R^5` (J7; full-module sec 5.3). At a shared zero `u0` of `G`
and `F` the order-one shapes `1/G_sigma` and `R/G_sigma` have a simple pole, so their
convolution residues at `u0` are generally nonzero; they land in `K`. This section computes them.

**Proposition 13 (programs `a_positive_first_row_residue_at_u0_is_nonzero`,
`g_prime_square_at_a_root_is_the_discriminant`, `a_positive_shapes_pole_orders_at_u0`).**
At a simple zero `u0` of `G` (Proposition 4):

* `A_a = R^(2a-2)/G^a` has pole order `a`; `B_a = B0(R^(2a-1)/G^a)` has order `a+1`; the
  wider-band shapes `R/G_sigma`, `1/G_sigma`, `R^2/G_sigma^2` have orders `1, 1, 2`.
* The time convolution of the order-one shape `1/G` has monodromy
  `2 pi i Res_{u0}(R/(a G)) = 2 pi i R(u0)/(a G'(u0))`, and that of `R/G` has monodromy
  `2 pi i Res_{u0}(R^2/(a G)) = 2 pi i R(u0)^2/(a G'(u0))`. Both are nonzero constants by
  (H2) (`R(u0) != 0`) and the simple root (`G'(u0) != 0`). Every shape has a constant residue;
  the order-two shape `R^2/G^2` may have residue zero or a nonzero constant, and either way it
  lands in `K`.

Proof. `R(u0) != 0` (Proposition 3), so `A_a` has order `a`. `B_a = A_a' + (2u/R) A_a`, so its
order is `a+1`. For the residues: `dT' = R(u')/a du'` (J5), so the monodromy of `int^T f dT'`
at `u0` is `2 pi i` times the residue of `f R/a`, which is a number (a residue), independent of
the germ direction `u`. For `f = 1/G` the integrand `R/(a G)` has a simple pole with residue
`R(u0)/(a G'(u0))`; for `f = R/G` the integrand `R^2/(a G)` has residue `R(u0)^2/(a G'(u0))`;
both are nonzero products (the program checks the nonvanishing). `G'(u0)^2 = 4(A^2+J^2) != 0`
at a root `u0` (program; Proposition 4), which is `u0` simple. Every other shape has a pole of
order `>= 2` at `u0`, whose `(u-u0)^{-1}` coefficient is still a constant. QED.

**Corollary 14.** Every `a > 0` row has monodromy zero or a constant at `u0`, so
`Lambda = ell_i o Mon_{u0}` kills it (the full-module leaf's `Lambda`): a row is never a
function-valued germ, only a constant added to `K`.

**Proposition 15 (programs `r_has_simple_zeros_at_the_collision`,
`derivative_poles_read_at_most_a_simple_pole`).**
`R = 1+u^2` has simple zeros at `u = +-i` (`R'(+-i) = +-2i != 0`). So `dT/du = R/a` vanishes to
order one there and the inverse `u(T)` has an order-two branch point at `T(+-i)`; the
T-derivative `d/dT = (a/R) d/du` is singular there. Nevertheless at `u = +-i` the `a > 0` rows
have pole order at most one. `G_sigma(+-i) != 0` (under (H4) and (H2), `G_+ G_- = (R^2-Y3^2)/4`
and `|G_+ G_-(i)| = (n^2+l^2)^2 > 0`, program
`g_plus_times_g_minus_at_i_is_minus_n_plus_il_squared`), so near `u = +-i` the only singularity
is the simple zero of `R`, and a shape `R^alpha/g(u)` with `g(+-i) != 0` has vanishing order
`alpha` for `alpha >= 0` and pole order `-alpha` for `alpha < 0`. The `a > 0` rows:
`A_a = R^{2a-2}/G_sigma^a` has `R`-exponent `2a-2 >= 0` (no pole); `B_a =
B0(R^{2a-1}/G_sigma^a) = R^{-1} d/du(R^{2a-1}/G_sigma^a)` has `R`-exponent `2a-3`, so pole
order `max(0, 3-2a) <= 1` (a simple pole only for `a = 1`). The wider-band shapes
`R/G_sigma`, `1/G_sigma`, `R^2/G_sigma^2` have `R`-exponents `1, 0, 2` (a simple zero, regular,
a double zero, no pole). So the pole order at `u = +-i` is at most one, below the order five
that `ell_i` reads; the killing by `ell_i` is the elementary hand step `(u-i)^5 (u-i)^{-k} ->
0` for `k <= 4` (J11). The exponent arithmetic is a program-checked symbolic proof in `a`: the
program takes `a >= 1` as a hypothesis and `show`s `2a-2 >= 0` and `2a-3 >= -1`.

## 6. The exceptional set: the two named sets, and `T`

**Proposition 16 (program
`fixed_tide_coefficient_vanishes_exactly_on_equal_masses_or_coplanar`).** Under (H1), (H2), the
fifth-order functional `ell_i(H_+) = Dbar(n+il)^2/(8i)` vanishes exactly when `Dbar = 0` (equal
inner masses) or `n = l = 0` (coplanar / polar alignment). Both named sets are outside the
obligation: `Dbar = 0` is `alpha = gamma`, and node H is "High angular momentum, **unequal
pair**" (J8), so it belongs to the equal-mass branch of M1 (the leaves `c2-m1-b1`, `c2-m1-b5`),
not to k9; `n = l = 0` violates the tilt bound `rho^2 = n^2 + l^2 >= mu > 0` of note 186 (2)
(J9), so it is outside the H6/H7 family before any core is reached. This is what the task asks
to prove for the two named sets, and it holds.

**Proposition 17 (program `total_monodromy_vanishes_only_on_the_two_ties`).** On the `nl = 0`
locus the merged log coefficient `M` vanishes exactly on the tie set

    T = { nl = 0,  kappa_+ + kappa_- = 0,  kappa_+ s_+ + kappa_- s_- = 0 }.

On `T`, `M` is the zero polynomial, so `L_+ + L_-` is identically zero (Section 4.2); the
monodromy is the constant `2 pi i K`. `T` needs `nl = 0` (a limit not attained on exact `U_b`,
Section 6.2) and is the k5 tie (J12).

### 6.1 The exact remaining exceptional set, and it is nonempty

**Proposition 18 (programs `tie_sum_at_odd_layer_is_minus_twice_the_imaginary_part`,
`tie_sum_at_even_layer_is_minus_twice_the_real_part`, conditional on J14).** Under J14 the tie
sum is `tau = kappa_+ + kappa_- = i^m A^(2p) + (-i)^m conj(A)^(2p)`, a real number. For odd
layer `m` it is `-2 Im(A^(2p))`; for even layer `m` it is `-2 Re(A^(2p))`. Hence
`kappa_+ + kappa_- = 0` is one real equation on the launch: `Im(A^(2p)) = 0` (odd `m`),
`Re(A^(2p)) = 0` (even `m`).

Proof. `C = conj(A)` for real launch data, and `conj(i^m A^(2p)) = (-i)^m conj(A)^(2p)`, so
`tau = 2 Re(i^m A^(2p))`. Write `A^(2p) = P + iQ`; with `cos = cos(m pi/2)`, `sin = sin(m pi/2)`,
`2 Re(i^m A^(2p)) = 2P cos - 2Q sin`. For odd `m`, `cos = 0`, `sin = (-1)^((m-1)/2)`, giving
`-2(-1)^((m-1)/2) Im(A^(2p))`; for even `m`, `sin = 0`, `cos = (-1)^(m/2)`, giving
`2(-1)^(m/2) Re(A^(2p))`. The program checks the sign and imaginary part for `m = 1, 2`; the
pattern repeats for every prime `p`. QED.

**Proposition 19 (programs `a_real_launch_makes_the_odd_layer_tie_vanish`,
`sigma_odd_layer_tie_vanishes_concretely`).** A `Sigma` launch has `N2 = 0` (J13), so
`A = N1/2` is **real** and `Im(A^(2p)) = 0`; hence `tau = 0` for every **odd** layer `m`. So
`T` meets `Sigma` for odd layers, and it does so with `N1 != 0` (`A != 0`). The concrete
witness `A = 1`, `m = 1` gives `i + (-i) = 0`. **This refutes the previous version's prose
claim that `T` is empty on `Sigma` (`N1 != 0`); the previous version's own theorem
`tie_phase_of_the_odd_layer` already gave `tau = -2 Im(A^2)`, which vanishes for real `A`.**

**Proposition 20 (program
`the_exceptional_set_is_not_only_equal_masses_and_polar_alignment`).** The apsidal point
`l = 0`, `n = 1/2`, `Dbar = 1`, `N2 = 0` (so `A` real, an odd-layer launch) has

    nl = 0,   l^2 = 0 != n^2 = 1/4,   Dbar = 1 != 0,   rho^2 = n^2 + l^2 = 1/4 > 0,

and the odd-layer tie vanishes. It is a genuine launch of the family (H1) to (H4): `N = (sqrt(3)/2,
0, 1/2)`, `P = (0, 1, 0)` are orthonormal with `N.P = 0`, `n = 1/2`, `l = 0`. Hence `T` is
**nonempty** and `T` is contained in **neither** `{Dbar = 0}` nor `{n = l = 0}`. So the
exceptional set on which the monodromy route can fail is **strictly larger** than the two sets
the task names:

    E = {Dbar = 0} u {n = l = 0} u T.

### 6.2 The route is provably silent on `T`

**Proposition 21.** On `T`, the monodromy route cannot contradict the second-digit identity.

Proof. On `T`, `M` is the zero polynomial (Proposition 11c), so `kappa_+ H_+ + kappa_- H_- = M/R^5
= 0` as a function, hence `L_+ + L_- = (log G - log G(0)) M/R^5 = 0` identically (Section 4.2).
Every other second-digit term has monodromy zero (rational, arc variation, `a > 0` as a
function) or a constant (a time convolution, an `a > 0` shape under a convolution)
(Corollary 14, S1/S2). So the total monodromy of the second-digit sum is a **constant**, while
the right side is a polynomial in `T` with monodromy `0`; the route can only conclude `K = 0`,
which it cannot evaluate. There is no nonconstant monodromy germ to contradict. QED.

**Consequence for the parent.** `T` lies off exact `U_b`: on `U_b`, `l^2 = n^2`, so `nl = 0`
forces `n = l = 0`, violating the tilt bound (H4, J9); hence under (H4) the `nl = 0` boundary of
`U_b` is empty and `|nl| = n^2 >= mu` holds automatically. So the `U_b` monodromy obstruction is
**complete on exact `U_b`** for every `N2` and every `n^2` (including `1/2`), resting only on S1
and S2 — the parent H772/H773/H774 pole comparison may use it; and the exceptional set `E` the
route leaves open is `T`, which lies in the separate `nl -> 0` (`U_a`) region and is exactly the
k5 tie (J12). Any parent claim asserting the full H6/H7 apsidal family is covered off
`{Dbar = 0} u {n = l = 0}` must add `T`. So the task's "the exceptional set is contained in the
cases handled by the other cores" is true for `{Dbar = 0}` (equal-mass branch) and `{n = l = 0}`
(tilt), but the **exact** remaining exceptional set is the nonempty `T`, the k5 tie.

## 7. Status, named sorries, residuals

Shown in full here, with no `sorry` in the program for them:

* Propositions 1 to 5 (the `N2`-free identity, nonzero `A, C`, the collision values, simple
  roots, `F(u0) = nl u0 / A != 0`), and Corollary 6.
* Proposition 7 (the fixed tide coefficient and `ell_i(H_+)`).
* Propositions 9 to 12 (the merge, the coefficient identities, the dichotomy (11)).
* Propositions 13 to 15 and Corollary 14 (the `a > 0` pole orders and residues, the simple
  zeros of `R`, `1/G_sigma` regularity).
* Propositions 16 and 17 (the two named sets, the vanishing set of `M`).
* Propositions 18 to 20 (the tie is a real launch equation, it meets `Sigma`, and `T` is
  nonempty) — the algebra is program-checked; the identification `tau = i^m A^(2p) +
  (-i)^m conj(A)^(2p)` rests on join J14.
* Proposition 21 (the route is silent on `T`), given S1/S2.

Named `sorry`s (the joins S1 and S2, not shown here):

* **S1.** K4, the row calculus: the second-digit generating identity, assembled over the layer
  index `m`, is the sum of the two signed leading logs `kappa_sigma (log G_sigma -
  log G_sigma(0)) H_sigma` with `H_sigma = s_sigma R^-3 + Dbar Y3_sigma^2 R^-5`, plus terms
  whose monodromy at a zero `u0` of `G` is zero or a constant. Read from note 129 sec 4, 5, 7;
  note 130 sec 2; `r3-k9-uc-ub-order-eight-nine-rows` sec 6.3; not re-derived. The constant `K`
  of Section 4.2 lives in this join.
* **S2.** K5, the lift: `J = 0` forces one characteristic-zero generating identity
  `sum_i c_i phi_i(T) = P(T)` with `deg P <= 1`, so the total monodromy of the left side about
  every finite point is zero. Read from note 129 sec 5; `r3` sec 6.4;
  `h4-k9-uc-characteristic-zero-lift` Lemmas C, D; not written.

Residuals (open cases, not `sorry`s):

* **R1. The tie set `T` (`nl = 0`, `kappa_+ + kappa_- = 0`, `kappa_+ s_+ + kappa_- s_- = 0`).**
  The sharpened form of h77's `U_a`, and **nonempty** (Propositions 19, 20). Its launch factor
  is one real equation (Proposition 18, J14); the second is the k5 tie-cancellation (J12). It
  does not meet exact `U_b` under the tilt bound (Section 6.2); the monodromy route is silent
  here (Proposition 21), so closing it needs the k5 pole comparison, not this route.
* **R2. The phase convention J14.** The prefactors `kappa_sigma` (hence the explicit tie form)
  were read, not re-derived; only the qualitative "the tie is a real codimension-one launch
  condition" uses them. The monodromy route itself (Propositions 8, 12, 13) uses only
  `kappa_sigma != 0`. The previous version used J14 to draw the opposite `Sigma` conclusion.
* **R3. Second-agent check.** None has been done. Strict closure is **no**.

## 8. Checks

Run on this file only, on branch `h-polar-leaves`:

```text
$ uv run chemlean three_bodies/leaves/h4-k9-uc-ub-boundary-and-a-positive.chem.py
nl=0 boundary: ... exceptional set = {Dbar = 0} u {n = l = 0} u T, T = {nl = 0,
kappa_+ + kappa_- = 0, alpha = 0}; T is NONEMPTY (odd layer, real launch A = conj(A)),
so the exceptional set is strictly larger than the two sets the task names; on T the
merged log is identically zero and the monodromy route is silent
three_bodies/leaves/h4-k9-uc-ub-boundary-and-a-positive.chem.py: not finished
(48 theorems; resting 1 on sorry, 37 on assumptions)   [exit 0]

$ uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-ub-boundary-and-a-positive.chem.py
  ...:905: theorem 'boundary_and_a_positive_extension'
    to show: S1 (row calculus K4): ... (note 129 sec 4, 5, 7; note 130 sec 2;
    r3-k9-uc-ub-order-eight-nine-rows sec 6.3; read, not re-derived)
  ...:913: theorem 'boundary_and_a_positive_extension'
    to show: S2 (lift K5): J = 0 forces one characteristic-zero generating identity
    sum_i c_i phi_i(T) = P(T) with deg P <= 1, ... (note 129 sec 5; r3 sec 6.4;
    h4-k9-uc-characteristic-zero-lift Lemmas C, D; read not written)

$ uv run ruff format --check ... -> 1 file already formatted
$ uv run ruff check ...         -> 46 errors: 27 x E741 (the mathematical variable l)
    and 19 x SIM300 (pre-existing example lists); no new class.  Final judge.
```

The `37 on assumptions` are the `given` blocks — the exact chart relations, the `nl != 0` /
`nl = 0` hypotheses, the exponent hypothesis `a >= 1` of the two `a > 0` bookkeeping lemmas,
and the explicit launch point of Proposition 20. They are the hypotheses of the exact theorems,
not hidden steps. No file outside this leaf's `.md` and `.chem.py` was written; no round-1/2/3
leaf and no note was edited; nothing was committed.
