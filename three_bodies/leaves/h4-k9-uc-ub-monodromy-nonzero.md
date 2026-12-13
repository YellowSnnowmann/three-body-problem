# h4: the U_b monodromy obstruction is nonzero

Leaf `h4-k9-uc-ub-monodromy-nonzero` (serves k9-uc, part of U_b).
Program: [h4-k9-uc-ub-monodromy-nonzero.chem.py](h4-k9-uc-ub-monodromy-nonzero.chem.py)
(13 theorems, exact polynomial algebra and nonvanishing of fixed scalars; the
two analytic joins are named `sorry`s S1 and S2).

**Status: proved-conditional.** The exact `U_b` algebra (Propositions 1 to 6)
and the monodromy of the distinguished term (Propositions 7 and 8, Theorem 10)
are shown in full, including the simple-root, disjoint-zero and `+-i`
cases, and with no restriction on `n^2` beyond `nl != 0`. The step from that
computation to "the lifted generating identity is not a polynomial of degree
at most one in `T`" is the pair of joins S1 (the lift K5) and S2 (the term
classification K4), both read from the r3 leaf and named as `sorry`s below,
not written out here. Nothing here assumes that the order-ten pole, O7 or R7c
has vanished.

**This supersedes an earlier draft of this leaf.** The earlier draft carried
a third `sorry` (S3) and a residual `n^2 = 1/2`, both resting on the reading
"the minus branch in the `u` variable is `F(-u)`". That reading is wrong: for
the minus sign of time the quadratic is `F(u)` itself (the `s = -1` case of
`G_s(sT)`), whose zeros are disjoint from the zeros of `G`. With the correct
reading the minus branch contributes no monodromy at a zero of `G` for every
`n`, `F(u0) = -2 P1 u0 != 0` is an exact program-checked fact, S3 is
discharged, and the boundary `n^2 = 1/2` disappears. Section 0.1 records the
correction and the sources that fix the sign.

## Joins made by reading or by hand (no program checks them)

* **J1.** Note 187 sec 2 (read): the parabolic chart is
  `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`, `aT = u+u^3/3`; the two signs of time
  are `u` and `-u`; the quadratics are `G = A(1-u^2)+2Ju` (plus sign) and
  `F = C(1-u^2)-2Du` (minus sign), with `A = N.g_+`, `C = N.g_-`,
  `J = P.g_+`, `D = P.g_-` and `g_+ = (1,-i,0)/2`, `g_- = (1,i,0)/2`. Note 187
  also states the signed-time derivative: `+a/R d/du` for `G` and `-a/R d/du`
  for `F`, i.e. the minus branch is the same function of `u` evaluated at `-u`.
* **J2.** Note 187 sec 2 (read): at an exact outer apsis `w = Y.V = 0` and
  `N = Y/|Y|`, `P = V/|V|`; the descent adjoins reciprocals of `nl`, `n^2-l^2`,
  the squared projection onto the binary plane, and the tilt numerator. Their
  nonvanishing is carried to the constant point of each complex arc. In
  particular the squared projection is `N1^2+N2^2 = 1-n^2`, so on `U_b` it
  gives `N1 != 0`.
* **J3.** Note 129 sec 4 (read): the fixed tide scalar reduces to
  `Dbar = 3c alpha gamma (alpha^2-gamma^2)/4`; the inner masses satisfy
  `alpha+gamma = 1`, `alpha,gamma,c > 0`. Hence `alpha != gamma` gives
  `Dbar != 0`.
* **J4.** K1 and K2 of leaf `r3-k9-uc-ub-order-eight-nine-rows` (read): the
  leading rows at order `N(j+1)` are, for each sign, the `B0^n` of
  `G_sigma^p R^(-2p) H_sigma` with `H_sigma = C_sigma R^-3 + Dbar Y3^2 R^-5`
  (the two rows `r=1, L=p+2` and `r=3, L=p` both supply this factor); and the
  family of equations over `n` is one generating function of the signed time
  `T`, `L_sigma(T) = g (ell_sigma(sigma T) - ell_sigma(0)) H_sigma(sigma T)`,
  with `ell_sigma = log(G_sigma/R^2)`. Note 128 sec 2 says the same: "evaluate
  the `sigma` term at time `sigma T`".
* **J5 (K5 of the r3 leaf, read at sec 6.4; named `sorry` S1).** The second
  `p`-adic digit lifts to characteristic zero: a null solution of the first
  digit is subtracted, and the resulting identity says that the sum of the
  second-digit generating functions equals a polynomial in `T` of degree at
  most one near `T=0`.
* **J6 (K4 of the r3 leaf, read at sec 6.3; named `sorry` S2).** Term
  classification of the same second-digit equation: every term is a rational
  function of `u`, a leading `p`-part carrying a single logarithm, a single
  time-convolution, or an arc variation, as listed in Lemma 9 below.
* **J7.** Note 128 sec 3 (read): `T'(u) = R(u)/a = (1+u^2)/a` with `a != 0`,
  so `T` is a local coordinate at every `u != +-i`.
* **J8.** K3 of the r3 leaf (read): on `U_b`, `A = C = N1/2`; this is the
  weight convention of h77 join 3, whose launch phase was not checked.

Sources read in this pass: notes 187 (in full), 129 (in full), 128 (sections 1
to 3), 130 (sections 1 to 2); leaves `r3-k9-uc-ub-order-eight-nine-rows`
(sections 6.1 to 6.5 and 8), `r2-g6b-ub-seventh-pole-nonvanishing` (sections 1
to 4), `h77-degenerate-apsidal-cases` (sections 0 to 3), `H-ROUND3.md`,
`H-README.md`, `H-ROUND2.md`, and `LEAF_B.md` sections H/H6/H7.
Quoted only, nothing resting on them: notes 74, 127, 181 (taken through 129
and 187) and note 186 (taken through 187 and the r3 leaf). No outside source.
No float run; the program is exact rational algebra, and section 8 of the r3
leaf is the exact sympy check of the one identity that is not chemlean.

## 0. Notation and the exact U_b hypotheses

Complexified at the constant point of an algebraic arc. Write `e1, e2, k` for
an orthonormal basis with `e1, e2` in the outer plane and `k` the binary
normal, and let

    N = N1 e1 + N2 e2 + n k,        P = P1 e1 + P2 e2 + l k,
    n = k.N,        l = k.P,        A = (N1-iN2)/2,   C = (N1+iN2)/2,
    J = (P1-iP2)/2, D = (P1+iP2)/2.

The hypotheses used below (the exact `U_b` of the r3 leaf, sec 7):

    (Ub1)  N2 = 0,  l^2 = n^2,  nl != 0,
    (Ub2)  N.N = P.P = 1,  N.P = 0,
    (Ub3)  N1 != 0,
    (Ub4)  Dbar != 0.

`(Ub1)` is the definition of exact `U_b`; `(Ub2)` is the apsis `w = 0`
(with `N^2 = P^2 = 1` at the constant point); `(Ub3)` is the adjoined squared
projection of J2; `(Ub4)` is `alpha != gamma` by J3. None of these uses O7,
R7c, V4 or the order-ten pole.

### 0.1 Why the minus branch is `F(u)`, not `F(-u)`

For sign `sigma`, `J4` evaluates the whole term at time `sigma T`, and the
quadratic that carries the tide is `G_sigma = Y.g_sigma`. Along the parabolic
flow `T` is odd in `u` (`aT = u+u^3/3`), so time `sigma T` is the parameter
`sigma u`, and `G_sigma(sigma u) = Y(sigma u).g_sigma`. For `sigma = -1`,

    Y(-u) = (1-u^2)N - 2uP,   G_-(-u) = (1-u^2)(N.g_-) - 2u(P.g_-)
                                        = C(1-u^2) - 2Du = F(u).

So the minus branch is `F(u)` (note 187's `F = C(1-u^2)-2Du`), and its
`R`-normalised logarithm is `log(F(u)/R(u)^2)`. Note 187 sec 2 states the same
directly: the signed-time derivative is `-a/R d/du` for `F`, whose two zeros
are disjoint from those of `G`. The two quadratics are therefore
`G = A(1-u^2)+2Ju` and `F = C(1-u^2)-2Du`, both functions of `u`, with no
further reflection.

The earlier draft instead read the minus branch as `F(-u)`. At `F(-u0)=0`,
`F(-u) = C(1-u^2)+2Du = G_-(u)`, and `G_-(u0) = 0` becomes the condition
`P2 = 0`, i.e. `n^2 = 1/2`. That is an artefact of the extra reflection: the
correct object `F(u)` never vanishes at `u0`, because `F(u0) = -2P1 u0` and
`P1 u0 != 0` (Proposition 8). This is the one correction of substance over the
earlier draft.

## 1. The exact U_b algebra (program-checked)

**Proposition 1.** `A = C = N1/2 != 0`.
Proof. `(Ub1)` gives `N2 = 0`, so `A = C = N1/2`; `(Ub3)` gives `N1 != 0`. QED.

**Proposition 2.** `P1 = -nl/N1 != 0`, `J+D = P1`, `J-D = -iP2`.
Proof. `N.P = N1P1 + N2P2 + nl = N1P1 + nl = 0` by `(Ub1,Ub2)`, so
`P1 = -nl/N1`, both factors nonzero. `J+D = (P1-iP2)/2 + (P1+iP2)/2 = P1` and
`J-D = (P1-iP2)/2 - (P1+iP2)/2 = -iP2`, immediately from the definitions. QED.

**Proposition 3.** `nl = +-n^2 != 0`.
Proof. `l^2 = n^2` gives `l = +-n`; so `nl = +-n^2`, nonzero by `(Ub1)`. QED.

**Proposition 4 (no repeated roots; zeros away from `+-i`).** Both `G` and
`F` have two distinct zeros each, and none of these zeros is `u = +-i`.

Proof. Put `s = 1-u^2`. The discriminant of `G = A s + 2Ju` is
`4(A^2+J^2)`. Using `N1^2 - P2^2 = P1^2` (from `N1^2+n^2 = 1`,
`P1^2+P2^2+l^2 = 1`, `l^2 = n^2`), and `A = N1/2`, `J = (P1-iP2)/2`,

    A^2+J^2 = (N1^2 + P1^2 - P2^2)/4 - i P1P2/2
            = (2P1^2)/4 - i P1P2/2
            = P1 (P1-iP2)/2 = P1 J.                              (4.1)

`P1 != 0` by Proposition 2; `J != 0` because `J = (P1-iP2)/2` has nonzero
first component `P1/2`. Hence `A^2+J^2 = P1 J != 0` and the discriminant is
nonzero: `G` has two simple zeros. Also `G(i) = 2A+2Ji = 2(A+iJ)` and
`G(-i) = 2(A-iJ)`, and `(A+iJ)(A-iJ) = A^2+J^2 != 0`, so neither factor
vanishes: the zeros of `G` avoid `+-i`. The same computation with
`C = N1/2`, `D = (P1+iP2)/2` gives `C^2+D^2 = P1 D` (use `N1^2-P2^2 = P1^2`
again), and `P1 != 0`, `D != 0` because `D` has first component `P1/2`; hence
`C^2+D^2 != 0`. Also `F(i) = 2(C-iD)`, `F(-i) = 2(C+iD)` with
`(C-iD)(C+iD) = C^2+D^2 != 0`, so the zeros of `F` avoid `+-i`. QED.

**Proposition 5 (disjoint zeros).** `G` and `F` have no common zero.
Proof. `G - F = 2u(J+D) = 2uP1` by Proposition 2, together with `A = C`. A
common zero would give `u = 0` (as `P1 != 0`), but `G(0) = A != 0`.
Equivalently `AD+JC = -nl/2 != 0`. QED. The program proves
`G_minus_F_is_two_u_p1`.

**Proposition 6 (the numerator is fixed nonzero).** For every scalar `C_+`
define

    N_+(u) = C_+ R^2 + Dbar Y3^2,   Y3(u) = n(1-u^2)+2lu,   R = 1+u^2,
    H_+(u) = N_+(u)/R^5.

Then
(i) the coefficient of `u` in `N_+` is `4 nl Dbar != 0`, independent of `C_+`;
(ii) `N_+` is not a constant multiple of `R^5`, so `H_+` is nonconstant;
(iii) the functional `ell(phi) = lim_{u->i} (u-i)^5 phi(u)` satisfies

    ell(H_+) = N_+(i)/(2i)^5 = (8 Dbar nl i)/(32 i) = Dbar nl/4 != 0.   (6.1)

Proof. Expand `Y3^2 = n^2(1-u^2)^2 + 4nl u(1-u^2) + 4l^2u^2`; its odd part
is `4nl(u-u^3)`, and `R^2 = 1+2u^2+u^4` is even, so the odd part of `N_+` is
`4nlDbar(u-u^3)`. Its `u`-coefficient is `4nlDbar`, and `nl != 0`, `Dbar != 0`
(Propositions 3 and (Ub4)) make it nonzero. This proves (i) and already shows
`N_+ != 0`, whatever `C_+` is. `R^5` is even, so a constant multiple of it is
even; `N_+` is not, since its odd part does not vanish. This proves (ii). At
`u = i`, `R(i)=0`, so `C_+R(i)^2 = 0`, and `Y3(i) = 2(n+li)`, hence
`N_+(i) = 4Dbar(n+li)^2`. By Proposition 3, `(n+li)^2 = n^2-l^2+2nli = 2nli`,
so `N_+(i) = 8Dbar nl i != 0`. Also `R^5 = (u-i)^5(u+i)^5` and `(2i)^5 = 32i`,
giving (6.1). QED. The program proves the polynomial identities and the
nonvanishing of `4nlDbar` and `Dbar nl/4`.

## 2. Monodromy of the distinguished logarithm

Let `u0` be a zero of `G`. By Proposition 4 it is simple and `u0 != +-i`
(and `u0 != 0`, since `G(0) = A != 0`). Choose a small positively oriented loop
about `u0` avoiding `+-i` and the zeros of `F`. The leading-row `p`-part of J4
is the generating function

    L_+(T) = kappa_+ (log G(u(T)) - log G(0)) H_+(u(T)),             (2.1)

up to the nonzero time rescaling of note 129 and a nonzero constant `kappa_+`.
The constant is a product of nonzero factors: `G_+^p R^(-2p)` at `u=0` equals
`A^p != 0` (Proposition 1), the weight `(e.g_+)^p = A^p != 0`, and the
prefactor `(-1/i)^n != 0`. The `-2 log R` inside `log(G/R^2)` is
single-valued at `u0`, because `R(u0) != 0`; it contributes no monodromy at
`u0`. This is the term the task writes `gA(log G - log G(0))H_+`.

**Proposition 7.** The monodromy operator of `L_+` around `u0` is

    Mon_{u0}(L_+) = 2 pi i kappa_+ H_+(u),                          (2.2)

a nonzero analytic germ at any base point near `u0`. In particular `L_+` is
not single-valued.

Proof. Near its simple zero, `log G(u) = log(u-u0) + analytic`; analytic
continuation once around `u0` replaces it by `log G + 2 pi i`. `H_+(u)` is
analytic at `u0` (Propositions 4 and 6: `u0 != +-i`). Therefore the change of
`L_+` is `2 pi i kappa_+ H_+(u)`. This is nonzero as a germ because
`kappa_+ != 0` and `H_+` is not the zero function (Proposition 6). If the zero
of `G` were multiple, the same computation gives `2 pi i m` with `m >= 1`,
still nonzero and still nonconstant; the extra zeros do not occur on exact
`U_b` (Proposition 4), but the conclusion is robust to them. QED.

The time map is a local coordinate at `u0`: by J7, `T'(u0) = R(u0)/a != 0`.
A small loop in `u` around `u0` therefore maps to a small loop in `T` around
`T(u0)`, and (2.2) is also the monodromy of `L_+` as a function of `T`. This
is why the statement is about `T`, not only about `u`.

**Proposition 8 (the minus branch is analytic at `u0`).** On exact `U_b` the
minus-branch logarithm is `log F(u(T))` (Section 0.1), and
`F(u0) = -2 P1 u0 != 0`. Hence `log F(u(T))` is single-valued near `u0` and
its monodromy at `u0` is zero, for every `n` with `nl != 0`.

Proof. By Proposition 5, `F(u) = G(u) - 2P1 u`; at `u0`, `F(u0) = -2P1 u0`.
`P1 != 0` (Proposition 2) and `u0 != 0` (`G(0) = A != 0`), so `F(u0) != 0`.
Then `log F` is analytic at `u0`. QED. The program proves
`f_at_root_of_g_is_minus_two_p1_u0` and `f_at_root_of_g_is_nonzero`.

There is no exceptional `n`. The earlier draft's condition `P2 != 0`, i.e.
`n^2 < 1/2`, is not needed: it belonged to the misread `F(-u)` of Section 0.1.
The range of the theorem is therefore all of exact `U_b`.

## 3. The full monodromy module at u0

The lifted identity of J5 is a sum of generating functions equal to a
polynomial `P(T)`, `deg P <= 1`, near `T=0`. Since `T = T(u)` is a polynomial,
`P(T(u))` is single-valued (entire) in `u`. Analytic continuation of the
identity around `T(u0)` therefore forces the total monodromy of the left side
to vanish. We compute the monodromy of each class of term at `u0`.

**Lemma 9 (term classification; J6, named `sorry` S2).** Every term of the
second-digit generating identity is of one of the following forms, and has the
stated monodromy at `u0`.

1. A rational function of `u`. Single-valued, monodromy `0`.
2. The leading-row `p`-part (2.1) for the plus sign, with monodromy (2.2), and
   the analogous minus-sign part `kappa_-(log F(u)-log F(0))H_-(u)`, whose
   monodromy at `u0` is `0` by Proposition 8.
3. A single time-convolution `int^T f(u(T')) dT'` with `f` rational in `u`.
   Its monodromy at `u0` is `2 pi i Res_{u=u0}(f(u) R(u)/a)`, a constant in
   `u`.
4. A data-derivative (arc variation) of the outer Kepler flow. By J1 the outer
   Kepler flow at zero energy is polynomial in `u` and `T`, hence also
   single-valued at `u0`; monodromy `0`.

No term is a product of two logarithms at this digit: the `p`-expansion of
`G^p R^(-2p)` is linear in `log(G/R^2)` mod `p^2` (the r3 leaf, sec 6.1).

Class 3 is where the task's warning bites. An `a > 0` row is not meromorphic
at `u0`: it carries a factor `1/G_sigma^a` (note 129 sec 7) and has a pole
there. That pole is harmless for monodromy. If the row is a primitive
(`int^T f`) of a rational function, its monodromy is a residue, hence a
constant in `u`, and it cannot cancel a function direction. Only if an `a > 0`
row were a *product* `(rational) . log G_sigma` directly (not a primitive)
would its monodromy be a nonzero rational function; the row calculus of note
129 sec 7 gives these rows as `B0`-iterates of a rational function times the
single factor `G_sigma^p R^(-2p)`, so the only logarithm is the one inside
`B0^m(G_sigma^p R^(-2p)) = p G_sigma^p R^(-2p) B0^m(log(G_sigma/R^2))`
mod `p^2` (r3 leaf sec 6.1), i.e. it multiplies a rational function and
integrates to a constant. This is exactly the statement of class 3, and it is
part of the `sorry` S2, not re-derived here; the r3 leaf flags `a > 0` itself
as not covered at section 6.3 item 3.

**Theorem 10.** On exact `U_b`, if the lift S1 and the classification S2
hold, then the lifted identity of J5 cannot hold. More precisely, its total
monodromy around `T(u0)` is

    Mon_{T(u0)}(sum) = 2 pi i kappa_+ H_+(u) + 2 pi i K,            (3.1)

with `K` a constant (the sum of the convolution residues of Lemma 9.3), and
this is not the zero germ.

Proof. By Lemma 9, the only function-valued monodromy comes from class 2. The
plus sign gives `2 pi i kappa_+ H_+(u)` by Proposition 7; the minus sign gives
nothing at `u0` by Proposition 8, for every `n`. Classes 1 and 4 give zero;
class 3 gives the constant `2 pi i K`. This is (3.1). Apply the functional
`ell` of Proposition 6. It annihilates constants, so

    ell(Mon) = 2 pi i kappa_+ ell(H_+) = 2 pi i kappa_+ Dbar nl/4 != 0.  (3.2)

`kappa_+`, `Dbar` and `nl` are nonzero (Section 2, (Ub4), Proposition 3).
Therefore `Mon != 0`. But a polynomial in `T` has zero monodromy around any
loop, so the identity would force `Mon = 0`. Contradiction. QED.

**Remark on the range.** The monodromy input of this leaf (Propositions 6 to
8, and the function direction of (3.1)) is valid for **all** of exact `U_b`
with `nl != 0`; no restriction on `n^2` is used. The final exclusion of
Theorem 10 inherits its range only from the lift S1, which the r3 leaf states
for `0 < n^2 < 1/2`. If S1 holds without that restriction, so does Theorem 10.
The earlier draft's restriction to `0 < n^2 < 1/2` came from the (wrong) minus
branch and is not needed for the monodromy.

**Corollary 11.** The second-digit obstruction of the r3 leaf at order
`N(j+1)` on `U_b` does not rest on O7, R7c, V4 or the order-ten pole, and it
does not rest on the meromorphy of the `a > 0` rows: their logarithms
integrate to constant residues and cannot cancel `H_+`.

## 4. Degenerate cases

* **Repeated root of `G` or `F`.** On exact `U_b` neither occurs
  (Proposition 4: `A^2+J^2 = P1J != 0` and `C^2+D^2 = P1D != 0`). If the
  hypotheses were widened so that a double root existed, Proposition 7 with
  `m = 2` would give `4 pi i kappa_+ H_+`, still nonzero and still
  nonconstant, so the obstruction would survive. The program checks the
  discriminant identities; the identifications `A+iJ = G(i)/2` and
  `C-iD = F(i)/2` are by hand.
* **A zero of `G` at `u = +-i`.** Excluded by Proposition 4:
  `G(+-i) = 2(A +- iJ) != 0` and `F(+-i) = 2(C -+ iD) != 0`. This matters
  twice: `R(u0) != 0` makes `H_+` analytic at `u0`, and `T'(u0) != 0` makes
  the loop in `T` honest.
* **A common zero of `G` and `F`.** Excluded by Proposition 5. Without it the
  two logarithms would branch at the same `u0`.
* **`Dbar = 0`.** Excluded by `alpha != gamma` (J3). Equal inner masses kill
  the logarithm coefficient, as the r3 leaf already notes.
* **`nl = 0`.** Excluded by `(Ub1)`; it is case (a) of h77, not this leaf.
* **`N1 = 0`.** Excluded by the adjoined squared projection (J2, `(Ub3)`).
* **`n^2 = 1/2` (`P2 = 0`).** Covered. This is not a boundary for this leaf:
  the monodromy argument uses only `P1 != 0` and `u0 != 0` (Proposition 8), and
  `H_+` is nonzero for every `C_+` (Proposition 6). The earlier draft's
  `F(-u) = G(u)` at `P2 = 0` is a statement about the wrong reflection
  (Section 0.1).

**No residual.** The earlier draft's R1 (the boundary `n^2 = 1/2`) is
withdrawn, being an artefact of the misread minus branch.

## 5. Status and what is left

Shown in full here, with no `sorry` in the program for them:

* Propositions 1 to 6, including simple roots and the disjointness and `+-i`
  exclusions, for every `C_+`.
* Proposition 7, the nonzero monodromy of the distinguished logarithm.
* Proposition 8, the vanishing monodromy of the minus branch at `u0` for every
  `n` (the correction over the earlier draft).
* Theorem 10, given Lemma 9, S1 and S2.

Named `sorry`s (the joins S1 and S2, not shown here):

* **S1.** K5: the second-digit lift to characteristic zero and the
  "polynomial of degree at most one in `T`" conclusion. Read in the r3 leaf,
  not written out.
* **S2.** Lemma 9: the term classification (rational, leading logarithms,
  single convolutions, arc variations). This is the full monodromy module
  computation; it replaces the r3 leaf's assertion that the `a>0` and arc
  terms are meromorphic by the weaker, checked statement that their
  monodromies are constant or zero. It still rests on the row calculus of note
  129 sections 4 and 7, which was read.

Residuals:

* **R2.** The sign and exact power in `kappa_+` are not computed; the proof
  only uses `kappa_+ != 0`. The phase convention of the weights (J8) is
  inherited from h77 join 3 and was not checked.
* **R3.** The term classification S2 is read from note 129's row calculus, not
  re-derived. In particular the `a > 0` rows' monodromy being constant rather
  than a rational function (Lemma 9, class 3) is a reading of note 129 sec 7.

Strict closure: **no.** The exact algebra, the monodromy of the distinguished
term, and the minus branch are complete; the lift S1, the term classification
S2, and a second-agent check of the whole argument are missing. This is
conditional progress, not closure.

## 6. Checks

Exact runs on this file, on branch `h-polar-leaves`:

```text
$ uv run chemlean three_bodies/leaves/h4-k9-uc-ub-monodromy-nonzero.chem.py
three_bodies/leaves/h4-k9-uc-ub-monodromy-nonzero.chem.py: not finished
(13 theorems; resting 1 on sorry, 11 on assumptions)   [exit 0]

$ uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-ub-monodromy-nonzero.chem.py
three_bodies/leaves/h4-k9-uc-ub-monodromy-nonzero.chem.py: not finished
(13 theorems; resting 1 on sorry, 11 on assumptions)
  ...:249: theorem 'ub_monodromy_obstruction'
    to show: S1 (K5): the second p-adic digit lifts to characteristic zero and its
    generating sum is a polynomial in T of degree at most one near T = 0
    (r3-k9-uc-ub-order-eight-nine-rows sec 6.4, read not written)
  ...:254: theorem 'ub_monodromy_obstruction'
    to show: S2 (K4 module): every other term of the second-digit generating identity is
    rational in u, a single time-convolution, or a data-derivative polynomial in u and T,
    so its monodromy at a zero u0 of G is zero or a constant; the a>0 rows have poles in
    1/G_sigma but their time integrals have constant residues (note 129 sec 4 and sec 7, read)
```

The `11 on assumptions` are the `given` blocks, which are the `U_b` relations
`(Ub1)` to `(Ub4)` and the exact algebraic side conditions; they are the
hypotheses of the exact theorems, not hidden steps. The program was formatted
with `ruff format`; `ruff check` on this file reports only the pre-existing
`E741` for the mathematical variable `l`, which is repo-wide and belongs to
the final judge. No file outside this leaf's `.md` and `.chem.py` was written;
no round-1/2/3 leaf was edited; nothing was committed.
