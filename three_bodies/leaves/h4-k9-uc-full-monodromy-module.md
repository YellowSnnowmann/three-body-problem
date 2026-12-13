# h4: the full monodromy module at the second p-adic digit (k9-uc, U_b)

Leaf `h4-k9-uc-full-monodromy-module` (serves k9-uc, part of U_b; the
precise replacement for the r3 leaf's K4, its `arc_variations_are_meromorphic`
sorry, and its two omitted cases `a > 0` and the arc variations).

Program: [h4-k9-uc-full-monodromy-module.chem.py](h4-k9-uc-full-monodromy-module.chem.py)
(exact rational algebra; the analytic joins are named `sorry`s).

**Status: proved-conditional.** The vector space of generating functions at the
critical second p-adic digit is constructed below (section 3), the monodromy of
each generator is computed about every zero of `G` and of `F` (section 5), the
residue of every additional logarithm coming from a time convolution is computed
and shown to be a constant independent of the germ direction (section 5.3), and
the fixed `L_+` logarithm is proved outside the span of the other generators by
the functional `Lambda = ell_i o Mon_{u0}` (section 6). The step from this to
"the lifted generating identity is not a polynomial of degree at most one in `T`"
uses the lift K5 of the r3 leaf, named as `sorry` S1. The term classification is
the r3 leaf's K4, named as `sorry` S2, and is now carried out to the monodromy
level here rather than asserting the inconvenient terms meromorphic. The boundary
`n^2 = 1/2` is not covered and is residual R1. Nothing here assumes that the
order-ten pole, `O7` or `R7c` has vanished: the obstruction lives at `N(j+1)`,
one p-adic digit down.

This leaf **supersedes** [h4-k9-uc-ub-monodromy-nonzero](h4-k9-uc-ub-monodromy-nonzero.md),
which stated the same conclusion but left the `a > 0` rows and the arc variations
as an unexamined "class 3/4" and did not compute their residues. Here they are
computed.

## Joins made by reading or by hand (no program checks them)

* **J1.** Note 187 sec 2 (**read in full**): the parabolic chart is
  `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`, `aT = u+u^3/3`; the two signs of time are
  `u` and `-u`; the quadratics are `G = A(1-u^2)+2Ju` (plus sign) and
  `F = C(1-u^2)-2Du` (minus sign), with `A = N.g_+`, `C = N.g_-`,
  `J = P.g_+`, `D = P.g_-`, `g_+ = (1,-i,0)/2`, `g_- = (1,i,0)/2`. At an exact
  outer apsis `w = Y.V = 0`, and the descent adjoins the reciprocals of `nl`,
  `n^2-l^2`, the squared projection `N1^2+N2^2 = 1-n^2` and the tilt numerator.
* **J2.** Note 129 sec 4 and 5 (**read in full**): the leading rows at order
  `N(j+1)` are, for each sign, the `B0^n` of `G_sigma^p R^(-2p) H_sigma` with
  `H_sigma = C_sigma R^-3 + Dbar Y3^2 R^-5`, `Dbar = 3c alpha gamma (alpha^2-gamma^2)/4`;
  the family over `n` is one generating function of the signed time `T`; `J = 0`
  forces `M_p/p = 0 mod p`. The `-2 log R` term of `ell = log(G_sigma/R^2)` is
  single-valued wherever `R != 0`.
* **J3.** Note 130 sec 2 (**read**): the `a > 0` rows are the time derivatives of
  `A_a = R^(2a-2)/G_sigma^a` and `B_a = B0(R^(2a-1)/G_sigma^a)`, `a >= 1`.
* **J4.** Note 129 sec 7 (**read**): the three wider-band shapes are `R/G_sigma`,
  `1/G_sigma`, `R^2/G_sigma^2`, and every remaining bracket is `-B0 = -R^-1 d/du`.
* **J5.** Note 128 sec 3 (**read**): `T'(u) = R(u)/a = (1+u^2)/a`, `a != 0`, so
  `T` is a local coordinate at every `u != +-i`; and the data-derivatives of the
  zero-energy Kepler flow are polynomial in the universal variables `u`, `T`
  (equivalently rational in `u` with poles only at `R = 0`).
* **J6 (K3 of the r3 leaf, read).** On `U_b`, `A = C = N1/2 != 0` (the weight
  convention of h77 join 3, whose launch phase was not checked).
* **J7 (K1, K2 of the r3 leaf, read).** The levels: the leading layer at order
  `N(j+1) = N(j)+3` is at valuation `-(j+1)`; the second p-adic digit at the same
  `t`-degree holds the p-parts of the leading rows, the rational second digits,
  the first digits of the valuation `-j` rows, and the arc variations.

Sources read: notes 187 (full), 129 (full), 128 sec 1-3, 130 sec 1-2; leaves
`r3-k9-uc-ub-order-eight-nine-rows` (sec 6.1-6.5), `r3-k9-uc-ub-order-ten-row-J5`
(sec 1-9), `h4-k9-uc-ub-monodromy-nonzero` (full), `h77-degenerate-apsidal-cases`
(sec 0-3), `H-README.md`, `H-ROUND2.md` (G6b), `H-ROUND3.md` (k9), `CONTINUE.md`.
Quoted only, nothing resting on them through this leaf: notes 74, 127, 181, 186.
No outside source. No float run; the program is exact rational algebra.

## 1. Setting and exact hypotheses

Complexify at the constant point of an algebraic arc. Let `e1, e2, k` be an
orthonormal basis with `e1, e2` in the outer plane and `k` the binary normal, and
write `N = N1 e1 + N2 e2 + n k`, `P = P1 e1 + P2 e2 + l k`, `n = k.N`, `l = k.P`,
`A = (N1-iN2)/2`, `C = (N1+iN2)/2`, `J = (P1-iP2)/2`, `D = (P1+iP2)/2`. The exact
`U_b` hypotheses are

    (Ub1)  N2 = 0,  l^2 = n^2,  nl != 0,
    (Ub2)  N.N = P.P = 1,  N.P = 0,
    (Ub3)  N1 != 0,
    (Ub4)  Dbar != 0.

`(Ub1)` is the definition of exact `U_b`; `(Ub2)` is the apsis; `(Ub3)` is the
adjoined squared projection `N1^2+N2^2 = 1-n^2` (so `N1 != 0`); `(Ub4)` is
`alpha != gamma`. None uses `O7`, `R7c`, V4 or the order-ten pole.

**Proposition 1 (the exact `U_b` algebra; program-checked).**
`A = C = N1/2 != 0`; `P1 = -nl/N1 != 0`; `nl = +-n^2 != 0`; both `G` and `F`
have two simple zeros, none at `u = +-i`, and no common zero; and for every shift
`C_+`,
`N_+(u) = C_+ R^2 + Dbar Y3(u)^2` has `u`-coefficient `4 nl Dbar != 0`, so `H_+ = N_+/R^5`
is nonconstant, and `ell_i(H_+) = Dbar nl/4 != 0`, where `ell_i(phi) = lim_{u->i} (u-i)^5 phi(u)`.

Proof. The linear-algebra identities are the r3-leaf Propositions 1-6 and are
reproduced as theorems in the program (`quadratics_meet_only_outside_nl`,
`a_common_zero_of_g_and_f_forces_nl_zero`, `p2_squared_on_ub`,
`n1_is_nonzero_inside_the_band`, `dbar_is_positive_when_alpha_exceeds_gamma`,
`dbar_is_negative_when_gamma_exceeds_alpha`, `plus_collision_coefficient`,
`ub_collision_coefficient_is_nl_over_four`). The last display is the exact
vanishing/nonvanishing check `y3_squared_r_minus_five_is_not_in_the_span_of_one_and_r_minus_three`
together with `plus_collision_coefficient`: at `u = i`, `Y3(i) = 2(n+il)`, its
square is `(4(n^2-l^2), 8nl)`, `(2i)^-5 = (0,-1/32)`, so the `(u-i)^-5`
coefficient of `Y3^2 R^-5` is `(nl/4, -(n^2-l^2)/8)`, which on `U_b`
(`l^2 = n^2`) is `(nl/4, 0)`, nonzero. QED.

## 2. The second-digit generating identity

By J2/J7 the family of second-digit equations over `n` is one identity in the
signed time `T`: a sum of generating functions

    Sum_{rows alpha} c_alpha Phi_alpha(T)  =  P(T),     deg P <= 1,        (I)

near `T = 0` (J5 makes `T` a local coordinate away from `u = +-i`, so (I) is a
germ of analytic function of `u` by analytic continuation, the r3 leaf sec 6.2).
The scalars `c_alpha` are some fixed (`Dbar`, `M_p`, ...) and some unknown
(`C_sigma`, the `r = 3` scalars, the `a > 0` scalars, arc data). The right side
is a polynomial in `T` of degree at most one; therefore `Mon_{u0}(P(T)) = 0` for
every base point `u0`, because `P` is single-valued in `u`.

## 3. The vector space of generating functions, and the fixed logarithm

Split the sum in (I) into the **fixed leading logarithm** and the rest.

Write `Phi_+` for the `p`-part of the plus leading rows (J2, J4):
`Phi_+(T) = kappa_+ (log G(u(T)) - log G(0)) H_+(u(T))`, and `Phi_-` for the
mirror with `F`. Here `kappa_+` is the product of the nonzero prefactors
`(-1/i)^n`, the weight `(e.g_+)^p = A^p`, and the launch value
`G_+^p R^(-2p) = A^p` at `u = 0` (J2, J4, J6), with `A = N1/2 != 0`; hence
`kappa_+ != 0`. Define

    L_+ := Phi_+  =  the fixed L_+ logarithm,   L_- := Phi_-.

Every other term of (I) is one of the four classes

    (V1)  an unknown-scalar row: its generating function is rational in u with poles
          only at R = 0 (5.1), or a single time convolution of such a rational
          function (5.3), times the row's fixed p-integral scalar;
    (V2)  a rational second digit of a leading row (J7, r3 sec 6.3 item 2);
    (V3)  an a > 0 row: a time derivative of A_a, B_a, R/G_sigma, 1/G_sigma,
          R^2/G_sigma^2 (J3, J4), possibly inside a time convolution;
    (V4)  an arc variation: a data-derivative of the zero-energy Kepler flow,
          polynomial in the universal variables u, T (J5).

Let `V` be the span over the coefficient field of the generating functions
`Phi_alpha` occurring in classes (V1)-(V4). This is the **monodromy module** of
the task: the space of all "unknown" directions at the second digit. The claim is

    L_+  is not in  V.                                                   (T)

## 4. The monodromy operator and the functional `Lambda`

Let `u0` be a zero of `G`. By Proposition 1 it is simple and `u0 != +-i`, and
`u0` is not a zero of `F`. Let `Mon_{u0}` send a (possibly multivalued) germ at
`u0` to its change under one counterclockwise loop about `u0`; it is linear over
the coefficient field. Let `ell_i(phi) = lim_{u->i} (u-i)^5 phi(u)` be the
functional of section 1 and set

    Lambda = ell_i o Mon_{u0}.

`Lambda` is linear. We compute it on `L_+` and on every generator of `V`.

## 5. The monodromy of each generator, with residues

### 5.1 Rational terms (V1, V2) and arc variations (V4)

A rational function of `u` with poles only at `R = 0` is single-valued at `u0`
(`R(u0) != 0`), so `Mon_{u0} = 0`, hence `Lambda = 0`. The rational second digits
(V2) are of this kind. An arc variation (V4) is polynomial in `u` and `T`; by J5,
`T(u)` is analytic at `u0`, so the composition is analytic at `u0`, again
`Lambda = 0`. **No arc variation or second digit contributes a logarithm at `u0`.**
This discharges the r3 leaf's sorry `arc_variations_are_meromorphic` at the
monodromy level: the claim is not that arc variations are meromorphic (they may
have poles at `R = 0`), but that their monodromy about `u0` is zero.

### 5.2 The leading logarithms (L_+, L_-)

Near its simple zero, `log G(u) = log(u-u0) + analytic`, so analytic continuation
once about `u0` adds `2 pi i`. The `-2 log R` inside `ell` is single-valued at
`u0` because `R(u0) != 0` (J2). Hence

    Mon_{u0}(L_+) = 2 pi i kappa_+ H_+(u),        Mon_{u0}(L_-) = 0,        (5.1)

the second because `F` has no zero at `u0` (Proposition 1). By Proposition 1,

    Lambda(L_+) = 2 pi i kappa_+ ell_i(H_+) = 2 pi i kappa_+ Dbar nl/4  !=  0.  (5.2)

### 5.3 Time convolutions: the residues are constants

A time convolution is `Psi(T) = int_0^T f(u(T')) dT'` with `f` a rational function
of `u` (the integrand behind a Duhamel / `Z_0`-bracket term, r3 sec 6.3 item 3
and the `F3` row). Substituting `dT' = R(u')/a du'` (J5),

    Psi(u) = int^u f(u') R(u')/a du'.

If `f R/a` has a simple pole at `u0` with residue `rho`, then near `u0`
`Psi = rho log(u-u0) + analytic` and

    Mon_{u0}(Psi) = 2 pi i rho,          Lambda(Psi) = 2 pi i rho ell_i(1) = 0.  (5.3)

If `f R/a` has no pole at `u0`, or a pole of order `>= 2`, then `Psi` is analytic
or rational at `u0` and `Mon_{u0}(Psi) = 0`. So **every time convolution has
monodromy a constant (zero or `2 pi i rho`), killed by `ell_i`**: its logarithm,
when it has one, has a constant coefficient `rho`, which is independent of the
germ direction `H_+(u)`. This is the "compute the residues and prove independence"
step: the residue is a number, not a function of `u`, whereas `ell_i(H_+) != 0`.

### 5.4 The `1/G_sigma` factors and the `a > 0` shapes

By J3/J4 the `a > 0` shapes are, at the zero `u0` of `G`,

    A_a = R^(2a-2)/G^a   (pole order a),      B_a = B0(R^(2a-1)/G^a)   (pole order a+1),
    R/G_sigma (order 1),   1/G_sigma (order 1),   R^2/G_sigma^2 (order 2),

since `R(u0) != 0` and `G` has a simple zero there, while `B0 = R^-1 d/du` raises
the order by one (J4). Two cases.

* **As functions** (`f(u(T))`): the shape is single-valued at `u0` (it has a
  pole, not a branch point), so `Mon_{u0} = 0`.
* **Inside a time convolution** (`int^u f R/a du'`): the integrand `f R/a` has
  the same order as `f` (since `R/a` is analytic and nonzero at `u0`), so it has a
  simple pole exactly for `A_1 = 1/G_sigma`, `R/G_sigma`, `1/G_sigma`, with
  residues

      Res_{u0}(R/(a G)) = R(u0)/(a G'(u0)) != 0,
      Res_{u0}(R^2/(a G)) = R(u0)^2/(a G'(u0)) != 0;

  all other `a > 0` shapes have order `>= 2` and residue `0`. By (5.3) the
  monodromy is a nonzero constant, killed by `ell_i`.

So **the `a > 0` rows contribute at most constant monodromy at `u0`**, whether
they occur as functions or under a convolution. They are not meromorphic (they
have poles at `u0`), but their monodromy is constant, so `Lambda = 0`. This is the
first of the two cases the r3 leaf's K4 omitted, closed.

### 5.5 The `a > 0` shapes at the collision `u = +-i`

At `u = i`, `R` has a simple zero and `G(+i) = 2(A+iJ) != 0` (Proposition 1).
Hence `A_a = R^(2a-2)/G^a` has order `2a-2 >= 0` (regular), `B_a` has order
`2a-3` (a simple pole only for `a = 1`), and the wider shapes have orders
`1, 0, 2`. Thus every `a > 0` shape has pole order at most `1` at `u = +-i`, so
`ell_i(a > 0 shape) = 0`. (Program: `a_positive_shapes_have_at_most_a_simple_pole_at_the_collision`.)
This is used only if an `a > 0` shape were to appear with a logarithm coefficient;
by 5.4 it does not, but the bound covers that reading too.

### 5.6 No product of two logarithms

The `p`-expansion of `G_sigma^p R^(-2p)` is `exp(p ell) = 1 + p ell + O(p^2)`
(r3 sec 6.1), so modulo `p^2` at most one factor `ell = log(G_sigma/R^2)` occurs.
Therefore no term of (I) carries `(log)^2`, and `Mon_{u0}` of every term is
`2 pi i` times a single log-coefficient. In particular there is no `log^2` term to
produce a second independent function direction.

## 6. Main theorem: `L_+` is not in `V`

**Theorem (T).** On exact `U_b` with `0 < n^2 < 1/2`, the fixed logarithm `L_+`
is not in the span `V` of the unknown-scalar rows, the second digits, the `a > 0`
rows and the arc variations.

Proof. By 5.1-5.6 every generator `Phi_alpha` of `V` satisfies `Lambda(Phi_alpha) = 0`,
because either `Mon_{u0}(Phi_alpha) = 0` (rational, arc variation, `a > 0` as
function) or `Mon_{u0}(Phi_alpha)` is a constant (time convolution, `a > 0` under a
convolution), and `ell_i` kills every constant. Hence `Lambda(V) = 0`. By (5.2),
`Lambda(L_+) = 2 pi i kappa_+ Dbar nl/4 != 0`. A linear functional vanishing on `V`
cannot vanish on `L_+` unless `L_+ in V`; since it does not, `L_+ notin V`. QED.

**Remark (the `r = 3` summand).** The leading row (4) of note 129 carries the
combined coefficient `H_sigma = C_sigma R^-3 + Dbar Y3^2 R^-5`, whose unknown part
`C_sigma R^-3` is the `r = 3` row. If one separates that summand and puts the
resulting logarithm into `V`, the conclusion is unchanged: its monodromy is
`2 pi i C_sigma R^-3`, a rational germ with a pole of order only three at `u = i`,
so `ell_i(2 pi i C_sigma R^-3) = 0` and `Lambda(V) = 0` still holds, while
`Lambda(L_+) = 2 pi i kappa_+ Dbar nl/4` survives from the fixed part
`Dbar Y3^2 R^-5` (pole order five, program `plus_collision_coefficient`). So
either reading of the taxonomy gives (T): the fixed `L_+` logarithm is outside `V`.
This is why the statement is robust to whether `C_sigma R^-3` counts as an
unknown-scalar row or as part of `L_+`.

**Corollary (order-nine obstruction).** The identity (I) cannot hold. Its left
side equals the sum of `L_+ + L_-` and the generators of `V` (with their scalars);
by (5.1)-(5.3), `Lambda` of the whole left side is `2 pi i kappa_+ Dbar nl/4 != 0`,
while `Lambda(P(T)) = 0`. Hence `J = 0` fails at order `N(j+1)`, second p-adic
digit, on the open part of `U_b` with `0 < n^2 < 1/2`. This rests on J1-J7 and the
named `sorry`s S1 (the lift K5) and S2 (the term classification K4); it does not
rest on `O7`, `R7c`, V4 or the order-ten pole.

## 7. The monodromy about a zero of `F`

The same computation at a zero `v0` of `F`: by Proposition 1, `v0` is simple,
`v0 != +-i`, and `G(v0) != 0`. The reflection `u -> -u` exchanges the two
branches and the two quadratics (`F(u) = G`-shape of the minus branch, J1), so
`Mon_{v0}(L_-) = 2 pi i kappa_- H_-(u)` and `Mon_{v0}(L_+) = 0`. The functional
`ell_{-i}(phi) = lim_{u->-i} (u+i)^5 phi(u)` plays the role of `ell_i`, and
`ell_{-i}(H_-) = Dbar nl'/4 != 0` with `nl' = +-n^2`. Every generator of `V` again
has zero or constant monodromy at `v0`. So the obstruction holds at every zero of
`G` and of `F`; the plus branch alone already forces it.

## 8. Degenerate cases and residuals

* **Repeated root of `G` or `F`.** Excluded on exact `U_b` (Proposition 1). If
  widened, a zero of multiplicity `m` gives `2 pi i m kappa_+ H_+(u)`, still
  nonzero and nonconstant, so the obstruction survives.
* **Zero of `G` at `u = +-i`.** Excluded (Proposition 1): it is exactly what makes
  `H_+` analytic at `u0` and `T'(u0) != 0` (J5) an honest local coordinate.
* **Common zero of `G` and `F`.** Excluded: `G - F = 2uP1`, `P1 != 0`, `G(0) = A != 0`.
* **`Dbar = 0`** (equal inner masses) and **`nl = 0`** (coplanar / `h77` case (a))
  and **`N1 = 0`**: excluded by `(Ub4)`, `(Ub1)`, `(Ub3)`.

**Residuals.**

* **R1. The boundary `n^2 = 1/2`.** Here `P2 = 0` and `F(-u) = G(u)` identically,
  so the two branches share the branch point `u0`; the two logarithms combine
  (h4-k9-uc-ub-monodromy-nonzero sec 4). Whether the combined fixed part survives
  `ell_i` depends on the relative sign of `kappa_+`, `kappa_-`, which is not
  decided here. The theorem is stated for `0 < n^2 < 1/2`. A genuine open case.
* **R2. The sign and exact power in `kappa_+`** are not computed; only
  `kappa_+ != 0` is used. The phase convention (J6) is inherited from h77 join 3
  and was not checked.

## 9. Named `sorry`s

* **S1.** K5 of the r3 leaf (sec 6.4, read): the second p-adic digit lifts to
  characteristic zero, and the sum of the second-digit generating functions is a
  polynomial in `T` of degree at most one near `T = 0`. Named sorry
  `second_digit_levels_and_term_list` in the program. Read, not written out.
* **S2.** K4 of the r3 leaf (sec 6.3, read): the term classification (V1)-(V4),
  namely that every term is rational, a leading logarithm, a time convolution, or
  an arc variation, with no product of two logarithms (5.6). Named sorry
  `a_positive_rows_are_the_noted_shapes`. Read from note 129 sec 4, 5, 7 and
  note 130 sec 2. This is the load-bearing classification; if it is wrong, `V`
  could contain a term with a nonconstant monodromy germ, and `Lambda(V) = 0`
  would fail.
* **S3.** The arc-variation chart (J5, note 128 sec 3): the data-derivatives of
  the zero-energy Kepler flow are polynomial in `u` and `T`. Read; only its
  monodromy consequence (5.1) is used.

Residuals R1, R2 are not `sorry`s but open cases stated above.

## 10. Checks

Run on this file only, on branch `h-polar-leaves`:

```text
$ uv run chemlean three_bodies/leaves/h4-k9-uc-full-monodromy-module.chem.py
... not finished (18 theorems; resting 3 on sorry, 9 on assumptions)   [exit 0]

$ uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-full-monodromy-module.chem.py
  ...: second_digit_levels_and_term_list   (S1, K5 lift, read)
  ...: a_positive_rows_are_the_noted_shapes (S2, K4 classification, read)
  ...: fixed_logarithm_is_not_in_the_unknown_span  (rests on the two above)
... not finished (18 theorems; resting 3 on sorry, 9 on assumptions)
```

The `9 on assumptions` are the `given` blocks, which are the `U_b` relations
`(Ub1)`-`(Ub4)`; they are the hypotheses of the exact theorems, not hidden steps.
Ruff was not required by the task; the program was formatted. No file outside this
leaf's `.md` and `.chem.py` was written; no round-1/2/3 leaf or note was edited;
nothing was committed.
