# h4: the monodromy module at an apsidal `U_b` launch

Leaf `h4-k9-uc-monodromy-module-construction` (serves k9-uc, the `U_b` core; the analytic /
D-module object of the strategy "U_b by complex monodromy"). Pass 6, the repair pass after the
independent verdict `sound-with-fixes`.
Program: [h4-k9-uc-monodromy-module-construction.chem.py](h4-k9-uc-monodromy-module-construction.chem.py)
(exact rational and exact complex-tuple algebra; the membership join is a named `sorry`, the
chart is read, the `T`-chart change of variable is by hand).

**Status: proved-conditional.** The leaf has two layers of different strength; pass 5 added the
scalar-ODE correction and the assembly obstruction, and pass 6 repairs the statements the verdict
flagged without changing any theorem's algebra.

* **Unconditional (Sections 2 to 7).** In the chart `aT = u+u^3/3` with `R = 1+u^2`, the
  `C(u)`-space `W = C(u){1, log G, log F, log(u-i), log(u+i)}` is a free rank-`5` differential module
  for `d/du` (hence for `d/dT`); its connection has simple poles **exactly** at
  `Sigma = Z(G) union Z(F) union {i,-i}`, six distinct points, all regular singular; there is an
  explicit monodromy representation `rho: pi_1(C minus Sigma) -> GL(5,C)`, abelian and unipotent,
  factoring through `H_1(C minus Sigma, Z) = Z^6`, with rank `m = 5` independent of the launch datum;
  and at each `p in Sigma` the local monodromy is `I + N_p`, `N_p^2 = 0`, with `N_p Phi` equal to
  `2 pi i` times the coefficient of the logarithm that branches at `p`.
* **The membership join (Sections 8 to 9).** That the apsidal generating function `Phi(T)`
  actually **lies in** `W` is the row census **J-ROW**, read from note 129 sec 4-7, note 130 sec 2,
  the r3 leaf sec 6.1-6.3 and the sibling `h4-k9-uc-second-digit-fixed-part` (H1, at `a = 0`). It
  is not re-derived here. The chart `J1` is also read; `J-LIFT` and `J-DESC` are downstream reads.

**Pass 6 applies the independent verdict's repairs** (`sound-with-fixes`, no refutation). It makes
four changes of statement, none to the theorem's content. (i) The `T`-chart statement (`J5`,
Proposition 13) now separates what the program checks — the order bound `5*3 = 15` — from the
by-hand change of variable that carries the module's singular points to `T(Sigma)`; the earlier
"Proposition 6" wording read as if regularity and "exactly" were program-checked. (ii) The `a > 0`
bookkeeping of note 129 sec 7 is reconciled with the sibling: the exponent identity `p-a >= 0` is
a bookkeeping fact under `p >= a`, **not** a closure of the `a > 0` rows, which stay open in the
`s^3` band (the shapes `1/G_sigma` have a pole and branch at `u0`). (iii) The downstream theorem
now states the band in which `J-ROW` is actually read, the `a = 0` (`s^5`) band, instead of
reading as an all-band closure. (iv) The minor slips are corrected (`R = 1+u^2` has *zeros*, not
poles, at `u = +-i`; the `rho_i` killer bound is `<= 4`, not `<= 1`; the mirror `rho_{-i}` at
`u = -i` is stated; and the chart `J1` is counted among the reads).

**What pass 5 had added.** Two things, both about the *actual* generating function rather than the
abstract module.

1. **A correction (Section 6).** The lemma's headline "the generating function satisfies a linear
   ODE with regular-singular points exactly at the zeros of `G`, the zeros of `F` and the zeros
   `R = 1+u^2`" is true of the **D-module** (the local system), whose singular locus is exactly
   `Sigma`. It is **false of the minimal scalar ODE**, which carries extra **apparent** singular
   points: for the generator `log G` the scale-block scalar equation is `y'' = sigma y'` with
   `sigma = G''/G' - G'/G = A/(Au-J) + 2(Au-J)/G`, whose fixed pole is at the **critical point**
   `Au = J` of `G`, a point where the module is regular. The two solutions there are `1` and
   `(u-J/A)^2`, both single valued, so the extra point is apparent and the monodromy argument is
   unaffected. Program `the_scale_block_connection_has_a_pole_at_the_critical_point_of_g`,
   `the_critical_point_of_g_is_not_a_zero_of_g`, `the_extra_point_of_the_scalar_ode_is_apparent`.
2. **The precise obstruction (Sections 7 to 9).** The functional `ell_i` that reads the monodromy
   value is **blind to every germ of pole order at most four at `u = i`**, hence to *every*
   unknown second-digit scalar: `ell_i(a_G) = kappa_+ ell_i(H_+) = kappa_+ Dbar nl/4 != 0` for every
   value of the unknowns, where `a_G` is the `log G` coefficient. So the whole content of the read
   join is an **assembly** statement -- that the `n`-indexed second-digit equations are the Taylor
   coefficients of *one* function with *finitely many*, `n`-free scalars -- and nothing else of the
   analytic route rests on the values of the unknowns. The module construction is a closed fact
   about `W` and cannot decide the assembly (a model in Section 9). Program
   `ell_i_kills_every_germ_of_pole_order_at_most_four`,
   `a_free_amplitude_per_order_absorbs_every_order`,
   `the_module_construction_cannot_decide_the_assembly`.

Pass 5 **sharpened** the previous attempt: it separates the exactly-proved finite vocabulary
`(P1a)` from the exactly-open `n`-freeness `(P1b)`, shows the invariant value depends only on `(P1a)`
and not on `(P1b)`'s scalars, and exhibits the assembly as the one input the module route cannot
reach. It does **not** prove `(P1b)`; the leaf remains conditional, and strict closure is false.

## Lemma, exactly

> Let `A` be an exact `U_b` algebraic arc (Section 1), complexified at its constant point, in the
> chart `aT = u+u^3/3`, `R = 1+u^2`, `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`. Then
> **(a)** `Phi(T)` lies in the rank-`5` module `W` and so satisfies a linear first-order system
> (the module `W`) whose only singular points are the images of `Z(G)`, `Z(F)`, `{+-i}`, all
> regular singular; the minimal scalar ODE may carry extra apparent points (Section 6);
> **(b)** there is a monodromy representation `rho: pi_1(C minus Sigma) -> GL(5,C)`, `m = 5`
> independent of the launch datum; and
> **(c)** at each finite singular point the local monodromy is `I + N_p`, `N_p^2 = 0`, and the
> nilpotent part is `2 pi i` times the logarithm coefficient.
> **(b)** and **(c)** are shown unconditionally below; **(a)**'s argument and its singular locus are
> shown for the **module** `W` unconditionally, and the membership of the actual `Phi` in `W` is the
> read join J-ROW. The scalar ODE annihilating an element of `W` carries in addition apparent
> singular points (Section 6), so "exactly" holds for the system, not the scalar equation.

## Joins made by reading or by hand (no program checks them)

* **J1 (chart, read).** Note 187 sec 2 (read in full): `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`,
  `aT = u+u^3/3`; the two signs of time are `u` and `-u`; the quadratics are `G = A(1-u^2)+2Ju`
  (plus, `g_+`) and `F = C(1-u^2)-2Du` (minus, `g_-`), with `A = N.g_+`, `C = N.g_-`, `J = P.g_+`,
  `D = P.g_-`, `g_+ = (1,-i,0)/2`, `g_- = (1,i,0)/2`; `N.P = 0` at an exact outer apsis. The minus
  branch is the function `F(u)`, **not** `F(-u)`.
* **J-ROW (read).** The apsidal generating function `Phi(T)` is a `C(u)`-combination of
  `1, log G, log F, log(u-i), log(u+i)`. Read from note 129 sec 4-7, note 130 sec 2,
  `r3-k9-uc-ub-order-eight-nine-rows` sec 6.1-6.3, and H1 of `h4-k9-uc-second-digit-fixed-part`.
  Not re-derived; its content is split into `(P1a)` (proved) and `(P1b)` (open) in Section 9.
* **J-LIFT (read, downstream).** The second `p`-adic digit lifts to characteristic zero and the
  sum of its generating functions is **single valued** in the chart (a polynomial in `T` of degree
  at most one near `T = 0`). Read from `r3-k9-uc-ub-order-eight-nine-rows` sec 6.4 and
  `h4-k9-uc-characteristic-zero-lift`. **Not used by the construction**; used only by the
  downstream contradiction (Section 10).
* **J-DESC (read, downstream).** The height descent to rational launches: note 128 sec 6, note 129
  sec 6. Not used here.
* **J2 (by hand).** About a simple zero `u0` of `G`, one counterclockwise loop adds `2 pi i` to
  `log G` and leaves `log F`, `log(u-i)`, `log(u+i)` unchanged, because `F(u0) != 0` and
  `u0 != +-i` (Proposition 4). Symmetrically at a zero of `F`.
* **J3 (by hand).** The functional `rho_i(psi) = lim_{u->i}(u-i)^5 psi(u)` kills every germ of
  pole order at most **four** at `u = i` (the `a > 0` shapes and single time convolutions have
  pole order at most one, well inside this), and reads `rho_i(H_+) = Dbar nl/4`. The mirror
  `rho_{-i}(psi) = lim_{u->-i}(u+i)^5 psi(u)` reads `rho_{-i}(H_-) = -Dbar nl/4`; both are by hand.
  Prop 8 of `h4-k9-uc-leading-log-monodromy-nonzero`.
* **J4 (read).** The `a > 0` log coefficient has pole order at most one at `u = +-i`, uniformly in
  `a`, and arc variations enter the second digit through their rational first digit: `S1`-`S4` of
  `h4-k9-uc-a-positive-arc-variation-meromorphy`.
* **J5 (by hand).** In the `T`-chart `d/dT = (a/R) d/du`; away from `R = 0`, `T` is a local
  biholomorphism, so the **module's** singular locus is `T(Sigma)` and each point stays regular
  singular. At `u = +-i`, `T'(+-i) = 0`, `T''(+-i) = +-2i/a != 0`, so `T-T(+-i) ~ (i/a)(u-+i)^2`
  and `log(u-+i) = (1/2)log(T-T(+-i)) + analytic`, again regular singular. This change of variable
  is not program-checked; the program checks only the order bound `5*3 = 15`.

## Sources, with read or quoted status

The full reads below were made in the pass-5 attack; the pass-6 repair re-read the two sibling
sections it depends on (`h4-k9-uc-second-digit-fixed-part` sec 8, `h4-k9-uc-leading-log-monodromy-
nonzero` sec 1.2 and 8) and the `h4-k9-uc-degree-one-obstruction` `(P1a)` statement. No source is
claimed read in pass 6 that was not opened.

| Source | Status |
| --- | --- |
| Note 187 (sections 1-5) | **read in full (pass 5)** |
| Note 129 (sections 1-7) | **read in full (pass 5)** |
| `r3-k9-uc-ub-order-eight-nine-rows` (sec 6.1-6.5) | **read (pass 5)** |
| `h4-k9-uc-leading-log-monodromy-nonzero` (sec 0-11) | **read in full (pass 5)**; sec 1.2, 8 re-read in pass 6 |
| `h4-k9-uc-full-monodromy-module` (sec 0-10) | **read in full (pass 5)** |
| `h4-k9-uc-characteristic-zero-lift` (sec 0-9) | **read in full (pass 5)** |
| `h4-k9-uc-degree-one-obstruction` (sec 0-10) | **read in full (pass 5)**; `(P1a)` re-read in pass 6 |
| `h4-k9-uc-a-positive-arc-variation-meromorphy` (sec 0-10) | **read in full (pass 5)** |
| `h4-k9-uc-second-digit-fixed-part` (sec 8) | **read in pass 6** |
| `CORE-H-k9-uc.md` (the k9-uc verdict B1, B3) | **read (pass 5)** |
| `H-README.md`, `H-ROUND2.md` (G6b), `H-ROUND3.md` (k9), `LEAF_B.md` (H/H6/H7) | read |
| notes 74, 126, 127, 128, 130, 181 | note 126 sec 1 and note 128 sec 1-3 read; the rest **quoted only** |
| Fuchs / regular-singular-point theory | **not used**; the representation is built by hand, the `T`-chart change (J5) by hand |

No outside paper is used, so nothing rests on a paper that was only quoted. No float run: every
program computation is exact rational or exact complex-tuple algebra.

## 1. Setting and exact hypotheses

Complexify at the constant point of an algebraic arc of the apsidal family of note 187. Let
`e1,e2,k` be an orthonormal basis with `e1,e2` in the outer plane and `k` the binary normal, and
write `N = N1 e1 + N2 e2 + n k`, `P = P1 e1 + P2 e2 + l k`, `n = k.N`, `l = k.P`,
`A = (N1-iN2)/2`, `C = (N1+iN2)/2`, `J = (P1-iP2)/2`, `D = (P1+iP2)/2`. The exact `U_b`
hypotheses are

    (Ub1)  N2 = 0,  l^2 = n^2,  nl != 0,
    (Ub2)  N.N = P.P = 1,  N.P = 0,
    (Ub3)  A != 0,  N1 != 0,  (automatic from Ub1, Ub2; see below)
    (Ub4)  Dbar = 3 c alpha gamma (alpha^2 - gamma^2)/4 != 0   (alpha != gamma).

`(Ub2)` is the apsis `Y.V = 0`; `(Ub1)` is exact `U_b`; `(Ub4)` is unequal inner masses. On
`(Ub2)`, `N1 P1 + nl = 0` reads `N1 P1 + nl = 0`, so `N1 = 0` would force `nl = 0`, contrary to
`(Ub1)`; hence `N1 != 0`, and with `N2 = 0` then `A = C = N1/2 != 0`. Also `l^2 = n^2` gives
`nl = +-n^2 != 0`. Nothing uses `O7`, `R7c`, `V4`, the order-ten pole, or any bound on `n^2`.

## 2. The two quadratics: simple, disjoint zeros away from `+-i`

**Proposition 1 (general disjointness).** `C G(u) - A F(u) = 2u(CJ + AD)`, no hypothesis.
Program `general_disjointness_identity`. **Proposition 2.** On `U_b`, `CJ + AD = -nl/2 != 0`.
Program `cross_term_equals_minus_nl_over_two`. **Proposition 3.** `G` and `F` share no zero
(else `u0 = 0`, but `G(0) = A != 0`). Program `a_common_zero_forces_nl_zero`. **Proposition 4.**
At every zero `u0` of `G`, `u0 != 0` and `A F(u0) = u0 nl != 0`, so `F(u0) != 0`. Program
`f_at_root_of_g_is_nonzero`. This removes the half-band: only the product `nl` enters.
**Proposition 5.** On `U_b`, `G` and `F` each have two distinct zeros, none at `u = +-i`; hence
`R(u0) != 0` and `T'(u0) = R(u0)/a != 0`. Programs `discriminant_equals_p1_j`,
`zeros_avoid_the_collisions`, `p1_equals_minus_nl_over_n1`. Simplicity fixes the local monodromy
at `2 pi i`, not `2 pi i m`; a multiple zero gives `m >= 1`, still nonzero.

## 3. The fixed density and the residue functional

**Proposition 6.** `H_+(u) = (C_+ R^2 + Dbar Y3(u)^2)/R^5`, `Y3(u) = n(1-u^2)+2lu`; its numerator
has odd part `4 Dbar nl (u-u^3)`, so its `u`-coefficient `4 Dbar nl != 0` is independent of `C_+`.
Program `h_plus_is_nonzero_for_every_unknown_scalar`. **Proposition 7.** `rho_i(H_+) = Dbar nl/4 != 0`
(`Y3(i)^2 = (0,8nl)`, `(2i)^-5 = (0,-1/32)`); `rho_i(H_-) = -Dbar nl/4`. Programs
`collision_value_of_h_plus`, `collision_value_of_h_minus`. **Proposition 8.** `rho_i` kills
constants and every `a > 0` shape (pole order at most one at `u = i`). **J3**, by hand.

## 4. The `D`-module `W`, its dimension, and its singular locus

**Proposition 9.** `nabla = d/du` acts by `nabla(1) = 0`, `nabla(log G) = G'/G`,
`nabla(log F) = F'/F`, `nabla(log(u-i)) = 1/(u-i)`, `nabla(log(u+i)) = 1/(u+i)`; every coefficient
lies in `C(u)`, so `W` is closed under `nabla` and under `nabla_{d/dT} = (a/R) nabla`.
**Proposition 10.** The monodromy characters of `1, log G, log F, log(u-i), log(u+i)` about the four
kinds of singular point are `(0,0,0,0), (1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1)`; the four
nonzero ones are a basis of `C^4`, so the five generators are `C(u)`-independent and `dim W = 5`,
independent of the launch datum. Program `the_five_directions_are_independent`.
**Proposition 11.** The connection coefficients `G'/G`, `F'/F`, `1/(u+-i)` have simple poles
**exactly** at `Z(G)`, `Z(F)`, `{+-i}`; by Propositions 3 and 5 that set `Sigma` is six distinct
points, every point regular singular. Program
`the_singular_locus_is_the_zeros_of_g_and_f_and_the_collisions`. `Sigma` is the singular locus of
the **module** (the local system).

## 5. The monodromy representation, built by hand

Analytic continuation along a loop `gamma` sends `1 -> 1`, `log G -> log G + 2 pi i w_G`,
`log F -> log F + 2 pi i w_F`, `log(u-i) -> log(u-i) + 2 pi i w_i`,
`log(u+i) -> log(u+i) + 2 pi i w_{-i}`, where `w_G, w_F, w_i, w_{-i}` are the windings about the
two zeros of `G`, the two zeros of `F`, `i`, `-i`. So, in the basis `f_0,...,f_4`,

    rho(gamma) = I + N_loop,   N_loop v = (2 pi i (w_G v_1 + w_F v_2 + w_i v_3 + w_{-i} v_4), 0,0,0,0).

**Proposition 12.** `rho` is a homomorphism `pi_1(C minus Sigma) -> GL(5,C)` depending only on the
winding vector, hence factoring through `H_1(C minus Sigma, Z) = Z^6`; its image is abelian and
unipotent, `N_loop^2 = 0`, and for distinct `p, q in Sigma` the local nilpotents satisfy
`N_p N_q = N_q N_p = 0`. The rank `m = 5` is datum-free (Proposition 10). Programs
`the_local_monodromy_is_unipotent_with_nonzero_nilpotent_part`,
`the_monodromy_group_is_abelian_and_unipotent`, `the_representation_factors_through_h1`.

## 6. The `T`-chart, the module's singular locus, and the scalar-ODE correction

**Proposition 13 (the module in the `T`-chart: order checked, change of variable by hand).**
`d/dT = (a/R) d/du`. The program proves only the order bound: an element of the five-dimensional
`C(u)`-module `W` satisfies an ODE of order at most `5` over `C(u)`, and `u` has degree `3` over
`C(T)` (from `aT = u+u^3/3`), so `W` has `C(T)`-dimension at most `5*3 = 15` and the ODE in `T`
has order at most `15`. Program `the_t_ode_order_is_at_most_fifteen` checks `5*3 = 15`; it does
**not** check the singular locus. The latter is the hand change of variable **J5**: away from
`R = 0`, `T` is a local biholomorphism (`T' = R/a != 0`), so the **module's** singular locus in the
`T`-chart is the image `T(Sigma)`, and each point stays regular singular; at `u = +-i`, `T'(+-i) = 0`
and `T''(+-i) = +-2i/a != 0`, so `T = T(+-i) + (i/a)(u-+i)^2 + ...`,
`log(u-+i) = (1/2) log(T-T(+-i)) + analytic`, and `T(+-i)` is again regular singular. "Exactly"
and "regular" here rest on J5, not on a program theorem.

**Proposition 14 (correction: the scalar ODE is not regular only at `T(Sigma)`).** The minimal
scalar ODE satisfied by a generator of `W` need **not** have `T(Sigma)` as its whole singular
locus: it may carry extra **apparent** singular points (trivial local monodromy). For the generator
`log G` the relevant block is `C(u){1, log G}` with connection `d/du(1) = 0`,
`d/du(log G) = G'/G`; the scalar equation is `y'' = sigma y'` with
`sigma = G''/G' - G'/G = A/(A u - J) + 2(A u - J)/G`. The second summand is regular at the
**critical point** `A u = J` of `G` (numerator zero, denominator `G != 0`), but the first is a
simple pole there, so `T(Z(G')) = T(J/A)` is a regular-singular point of the scalar ODE -- a point
where the module is **regular**. Its exponents are `0` and `2`: the two solutions are `1` and
`(u - J/A)^2`, both single valued, so the point is apparent and the monodromy argument is
unaffected. On `U_b`, `A G(J/A) = A^2+J^2 = P1 J != 0` (Proposition 5), and `R(J/A) = 1+(J/A)^2 =
(A^2+J^2)/A^2 = P1 J/A^2 != 0` so `J/A != +-i`; hence `Z(G')` is neither a zero of `G` nor a
collision point. Programs `the_scale_block_connection_has_a_pole_at_the_critical_point_of_g`,
`the_critical_point_of_g_is_not_a_zero_of_g`, `the_extra_point_of_the_scalar_ode_is_apparent`.

So the lemma's "regular-singular points exactly at `Z(G)`, `Z(F)`, `{+-i}`" holds for the **D-module
/ first-order system** and fails for the **minimal scalar ODE**, which has at least the apparent
points `T(Z(G'))`, `T(Z(F'))`; the correction only refines the statement, it does not change any
monodromy.

## 7. The logarithm is the nilpotent part; and the value is scalar-blind

**Proposition 15.** At a zero `u0` of `G`, the local monodromy of any `Phi in W` is `I + N_{u0}`
with `N_{u0} Phi = 2 pi i a_G(u)`, where `a_G` is the `C(u)` coefficient of `log G`; likewise at a
zero of `F`, at `i`, at `-i`, and `N_p^2 = 0`. Program
`the_local_monodromy_is_unipotent_with_nonzero_nilpotent_part`. This is conclusion (c), and it is
unconditional given J-ROW.

**Proposition 16 (scalar-blindness of the value).** By J-ROW and J3, `a_G(u) = kappa_+ H_+(u) +
R(u)`, where `R` collects the `log G` coefficients of every other term: the `a > 0` second digits
`ell * shape_a` contribute `shape_a` (pole order at most one at `u = i`, J4), time convolutions
contribute constants, and rational terms contribute zero. Hence
`rho_i(a_G) = kappa_+ rho_i(H_+) + rho_i(R) = kappa_+ Dbar nl/4 + 0 != 0`, **for every value of the
unknown second-digit scalars** `C_+`, the `a > 0` scalars and the convolution residues. The
functional `rho_i` samples only the order-five pole at `u = i` and is blind to every germ of pole
order at most four there, whatever its coefficient. Program
`ell_i_kills_every_germ_of_pole_order_at_most_four`. Only `kappa_+ != 0` is used, not its value;
`kappa_+ = g A` with `g = A^p != 0`.

So the whole read join J-LIFT/J-ROW contributes to the monodromy value **only** through the fixed
leading term `kappa_+ H_+`; the unknowns never enter it.

## 8. The exact obstruction: `(P1a)` proved, `(P1b)` open

Write J-ROW as the two conjuncts of the row census.

* **`(P1a)` finite vocabulary.** The second-digit row types are a fixed finite set and each
  contributes, at index `n`, the `n`-th Taylor coefficient of one fixed function. **Proved** in the
  sibling `h4-k9-uc-degree-one-obstruction` `(P1a)`: the surviving-row budget
  `2r+b+3a+2(L-p+b+a)+3 loss+d <= 6` (note 129 sec 2) contains no `j` and no `p`, its solutions are
  a fixed finite set, and the family `{B0^n psi}_n` is the Taylor series of the single function
  `psi(u(T))`.
* **`(P1b)` `n`-freeness.** The scalar attached to a surviving shape is the same at every `n`.
  **Open.**

The `a > 0` rows are a **separate** open part of J-ROW, not covered by `(P1a)`/`(P1b)` above. In
the `s^3` band of note 129 sec 7 the rows carry the shapes `R/G_sigma`, `1/G_sigma`,
`R^2/G_sigma^2`; a time convolution of `1/G_sigma` against `R du` has a simple pole at `u0` and
integrates to `log(u-u0)` with an unknown coefficient (sibling `h4-k9-uc-second-digit-fixed-part`
sec 8). So at `a > 0` the module at `u0` can carry unknown-coefficient logarithms and `J-ROW` is
open there. This is consistent with Section 6: the exponent identity `p-a >= 0` is a bookkeeping
fact only under `p >= a`, and does not settle the `s^3` rows.

**Proposition 17.** `(P1a) and (P1b)` imply J-ROW (hence membership `Phi in W`). *Proof.* With
`(P1a)` there are finitely many fixed shapes `psi_i`; with `(P1b)` the scalars `a_i` are `n`-free.
Then `Phi(T) = sum_i a_i psi_i(u(T))`, and every `psi_i` is rational in `u` or a fixed logarithm
(`log G`, `log F`, or a `log(u+-i)` from a convolution residue) times a rational function; all lie
in `W`. A finite `C`-combination of elements of `W` is in `W`. QED. Program
`the_generating_function_lies_in_the_module` is the read join; the two conjuncts are tracked here.

**Proposition 18 (`(P1b)` is the whole content, and a model shows it is not free).** With a free
amplitude per order the second-digit system `E_n = kappa l_n + a(n) r_n` (`r_n != 0`) is solvable at
every order, so `(P1a)` alone is not enough. But `(P1b)` is not a consequence of any **closed fact
about `W`**: the module construction establishes only `n`-free statements -- the connection, the
rank, the representation -- and the sequence `{E_n}` can carry `n`-dependent amplitudes while every
`W`-statement stays true. Program `a_free_amplitude_per_order_absorbs_every_order`,
`the_module_construction_cannot_decide_the_assembly`. QED.

**The precise obstruction.** The module construction is unconditional and establishes exactly the
closed facts (b) and (c). The lemma's tie to the apsidal identity is membership `Phi in W`, which is
`(P1a) and (P1b)`: `(P1a)` is proved; `(P1b)` -- the assembly of the `n`-indexed equations into one
function with finitely many `n`-free scalars -- is the single open statement **B1** of the k9-uc
verdict, the convergence point of both `U_b` routes. The D-module route replaces the per-prime
filtration and the `Q`-fixed quantifier by the module, but it does **not** prove `(P1b)`, and
Section 7 shows the invariant value does not need it: only the existence of the single function
`Phi` does.

## 9. Downstream: the contradiction given J-ROW and J-LIFT

**Theorem (a = 0, `s^5` band).** On exact `U_b` with `nl != 0` in the `a = 0` (`s^5`) band, where
J-ROW is actually read, given J-ROW and J-LIFT, `J = 0` fails at the second `p`-adic digit. In the
`a > 0` (`s^3`) band J-ROW's `a > 0` part is open (Section 8, sibling sec 8), so the theorem is
**not** claimed there. The conditional statement "given J-ROW and J-LIFT" is valid for any band
where those hypotheses hold; the band clause records where J-ROW has been read.

*Proof.* Suppose `J = 0`. By J-LIFT `Phi` is single valued in the chart; by J-ROW `Phi in W`. Let
`u0` be a zero of `G`. Analytic continuation once about `u0` returns `Phi` to itself, so
`N_{u0} Phi = 0`; by Proposition 15 this is `2 pi i a_G(u)`, so `a_G(u) = 0`. But by Proposition 16,
`rho_i(a_G) = kappa_+ Dbar nl/4 != 0` while `rho_i(0) = 0`, a contradiction. QED. Equivalently, the
fixed functional `Lambda = rho_i o N_{u0}` sends a single-valued `Phi` to `0` and sends the term
`kappa_+ (log G - log G(0)) H_+` to `2 pi i kappa_+ Dbar nl/4 != 0`. This theorem is downstream of
the lemma and is the same contradiction as `h4-k9-uc-leading-log-monodromy-nonzero` sec 8 and
`h4-k9-uc-degree-one-obstruction` Theorem 7; the present leaf contributes the module, the
representation, the nilpotent identification, the scalar-ODE correction and the obstruction
formulation.

## 10. Degenerate cases

* **`n^2 = 1/2` (`P2 = 0`).** Covered: only `nl != 0`, `F(u0) = u0 nl/A != 0` and `rho_i(H_+) != 0`
  are used; the minus branch is `F(u)`, not `F(-u)` (Proposition 4).
* **Repeated zero of `G` or `F`.** Excluded on exact `U_b` (Proposition 5). If widened, a zero of
  multiplicity `m` gives `2 pi i m kappa_+ H_+`, still nonzero; the module is unchanged.
* **Zero of `G` or `F` at `u = +-i`.** Excluded (Proposition 5): it makes `H_+` analytic at `u0`,
  `T'(u0) != 0`, and `G(i) != 0`.
* **Common zero of `G` and `F`.** Excluded (Proposition 3).
* **The critical point `A u = J` of `G`.** Not a zero of `G` (`A^2+J^2 = P1 J != 0`, Proposition 14);
  it is an apparent singular point of the scalar ODE, not a branch point of `W` and not on `Sigma`,
  so it changes nothing.
* **`Dbar = 0` (equal inner masses).** Then `rho_i(H_+) = 0`; excluded by `(Ub4)`.
* **`nl = 0` (coplanar / low spin).** Excluded by `(Ub1)`; the `U_a` case, not this leaf.
* **`N1 = 0`.** Automatic exclusion (`U_b`); not independent (Section 1).
* **Coincident `T`-images of `Sigma`.** The local system on the `u`-plane is the invariant object;
  the module, the representation and the nilpotent identification are unaffected.
* **`a > 0` rows in the `s^3` band.** **Open.** The shapes `R/G_sigma`, `1/G_sigma`,
  `R^2/G_sigma^2` are not rational: `1/G_sigma` has a pole at `u0` and branches there with an
  unknown coefficient (sibling `h4-k9-uc-second-digit-fixed-part` sec 8). They are not covered by
  the `(P1a)`/`(P1b)` split and not by the exponent identity of the program (which holds only for
  `p >= a`). This is the `a > 0` part of J-ROW recorded as open in Section 8.
* **`U_c`.** Not addressed by this leaf.

## 11. Named `sorry`s, residuals, strict closure

Named `sorry`s in the program:

* **S-ROW = `the_generating_function_lies_in_the_module`.** J-ROW, the row census (`Phi in W`);
  read (note 129 sec 4-7, note 130 sec 2, r3 sec 6.3, sibling H1 at `a = 0`). At `a = 0` its
  conjunct `(P1a)` is proved in the sibling and `(P1b)` is open (Section 8); its `a > 0` (`s^3`)
  part is separately open (R1').
* **S-LIFT = `the_second_digit_sum_is_single_valued_in_the_chart`.** J-LIFT, the lift and single
  valuedness; read. **Downstream of this lemma.**
* **S-DESC = `the_descent_to_rational_starts_is_read`.** J-DESC, the height descent; read, used only
  for the transfer to the rational family. **Not in this lemma's chain.**

Residuals (open cases, not hidden by a `sorry`):

* **R1 (= B1 of the k9-uc verdict).** `(P1b)`, the assembly / `n`-freeness, is the one input the
  lemma consumes and the one thing the module construction cannot decide (Section 8). It is open.
* **R1' (`a > 0` rows).** J-ROW's `a > 0` part in the `s^3` band is a **second** open part of
  J-ROW, separate from `(P1b)`: the shapes `1/G_sigma` have a pole and branch at `u0` with unknown
  coefficients (Section 8, sibling sec 8). The theorem is therefore only available in the `a = 0`
  (`s^5`) band.
* **R2.** The phase convention `A = C = N1/2` (h77 join 3) was not checked against its source; only
  `A != 0` and `kappa_+ != 0` are used.
* **R3.** The exact sign and power in `kappa_+` are not computed; only `kappa_+ != 0`.
* **R4.** No second agent has checked the whole argument end to end.

**Strict closure: no.** Sections 2 to 7 (the exact `U_b` algebra, the rank-`5` module, the module's
singular locus, the scalar-ODE correction, the explicit abelian unipotent representation, the
datum-independent rank, and the scalar-blind log / nilpotent identification) are shown with no
`sorry` and no read join; the `T`-chart change of variable is the by-hand join J5, and the chart
`J1` is read. But the identification of the actual apsidal generating function with an element of
`W` is the read join J-ROW, whose `n`-freeness conjunct `(P1b)` (open core B1) and whose `a > 0`
(`s^3`) part (R1') are both open, and no second agent has checked the argument. So the lemma is
conditional progress; it does **not** close k9-uc.

## 12. Checks

Run on this leaf only, on branch `h-polar-leaves`:

```text
$ uv run chemlean three_bodies/leaves/h4-k9-uc-monodromy-module-construction.chem.py
module: W = C(u){1, log G, log F, log(u-i), log(u+i)}, dim 5, datum-free
singular locus: zeros of G, zeros of F, u = +-i (six points, all regular singular)
scalar ODE correction: an extra apparent point at the critical point A u = J of G
local monodromy at u0: I + N, N^2 = 0, N != 0, nilpotent part 2 pi i kappa_+ H_+(u)
representation: rho: pi_1(C minus Sigma) -> GL(5, C), abelian unipotent, through H_1
obstruction: ell_i is scalar-blind; what remains is the assembly (P1b), not decidable by W
T-plane ODE order <= 15; right side single valued (J-LIFT)
...: not finished (32 theorems; resting 4 on sorry, 25 on assumptions)   [exit 0]

$ uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-monodromy-module-construction.chem.py
  ...: the_generating_function_lies_in_the_module            (S-ROW, census, read)
  ...: the_second_digit_sum_is_single_valued_in_the_chart    (S-LIFT, lift, read; downstream)
  ...: the_descent_to_rational_starts_is_read               (S-DESC, descent, read; outside)
  ...: theorem 'ub_monodromy_module_obstruction' waits on S-ROW and S-LIFT
... not finished (32 theorems; resting 4 on sorry, 25 on assumptions)   [exit 0]
```

The `25 on assumptions` are the `given` blocks: the `U_b` relations `(Ub1)`-`(Ub4)`, the nonzero
denominators and the exact examples; hypotheses of exact theorems, not hidden steps. Every program
theorem that is checked passes; none is false. The program theorems verify the scalar-ODE correction
(`the_scale_block_connection_has_a_pole_at_the_critical_point_of_g`,
`the_critical_point_of_g_is_not_a_zero_of_g`,
`the_extra_point_of_the_scalar_ode_is_apparent`), the scalar-blindness of `rho_i`
(`ell_i_kills_every_germ_of_pole_order_at_most_four`) and the assembly models
(`a_free_amplitude_per_order_absorbs_every_order`,
`the_module_construction_cannot_decide_the_assembly`). The repair pass changed only statements and
docstrings, not any theorem's algebra, so the counts are unchanged (32 theorems; resting 4 on
`sorry`, 25 on assumptions). `ruff format --check` passes; `ruff check` reports only the repo-wide
`E741` for the mathematical variable `l` (8 occurrences, pre-existing). Full-repo ruff, pytest and
`--sorries` on `general_theorem.chem.py` belong to the final judge. No file outside this leaf's
`.md` and `.chem.py` was written; no round-1/2/3 leaf, note, chemlean or other worktree was touched;
nothing was committed.
