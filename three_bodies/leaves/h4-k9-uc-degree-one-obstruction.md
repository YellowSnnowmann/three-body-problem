# h4: the degree-one obstruction (k9-uc, U_b) — escalation pass 4, repair round 2

Leaf `h4-k9-uc-degree-one-obstruction` (serves k9-uc, the `U_b` core; kind: impossibility).
Program: [h4-k9-uc-degree-one-obstruction.chem.py](h4-k9-uc-degree-one-obstruction.chem.py)
(30 theorems, exact rational and exact complex-tuple algebra; three named `sorry`s S1, S2, S3).

**Status: reduced, and this leaf is exactly a reduction.** The *conditional* lemma — `(P1) and
(P2) imply J = 0 fails on the arc` — is proved in full as Theorem 9. `(P2)` splits into a part
proved here, `(P2a)`, and a part imported as the named shared `sorry` S3, `(P2b)`. `(P1)`, the
**assembly**, is open (S1); `(P1a)` is proved here, `(P1b)` is the whole remaining gap. So this
leaf does **not** prove that `J = 0` forces the generating function to be a polynomial in `T`;
that sentence is `(P1)`, and it is not asserted as fact anywhere below. What the leaf adds is the
**U_b collapse**: the first digit is provably consistent on `U_b`, so the obstruction is
irreducibly a *second-digit* statement.

Repair round 2 corrects the pass-4 overclaims without changing the lemma:

* **`(P2)` is not sorry-free.** The nonconstancy of the plus log coefficient, `(P2a)`, is proved
  here and census-free. The statement that every non-leading second-digit term has zero monodromy
  about `u0`, `(P2b)`, is the shared class-C closure, a named `sorry` in
  `h4-k9-uc-second-digit-logarithm-obstruction` section 6 (its `non_leading_terms_are_single_
  valued_at_u0`); it is imported here as **S3**, not re-proved and not called sorry-free.
* **The hypothesis is widened, not narrowed.** Pass 4 stated `0 < n^2 < 1/2` while section 7
  "withdrew" the boundary `n^2 = 1/2`. That risked dropping a case. The hinge uses only
  `l^2 = n^2`, `nl != 0`, `N1 != 0` and `Dbar != 0`; the lemma is now stated for `0 < n^2`, so
  `n^2 = 1/2` is **included**, and no upper bound is used.
* **Notation.** The coefficient of `Y3^2 R^-5` is `Dbar` (note 129 section 4), never the chart's
  unrelated `D = P.g_-`. Pass 4 used `D` for both.
* **The degree bound.** "Degree at most one" is not assumed; the hinge uses single-valuedness,
  which is weaker as a hypothesis (a stronger theorem). A polynomial in `T` of any finite degree
  pulls back to a polynomial in `u` (Lemma 6), so the degree-`<= 1` reading is a special case.

## 1. Sources, and whether I read them

Read in full in pass 4, as recorded there: note [129](../notes/129-b-circular-transverse.md)
(sections 1 to 7); note [126](../notes/126-b-four-derivatives.md) (section 1, the recursion
`chi = delta^-1((1-M)H + {Z,chi})` and the residue); note [128](../notes/128-b-transverse-launches.md)
(sections 2 to 5); leaves
[h4-k9-uc-leading-log-monodromy-nonzero](h4-k9-uc-leading-log-monodromy-nonzero.md),
[h4-k9-uc-characteristic-zero-lift](h4-k9-uc-characteristic-zero-lift.md),
[r3-k9-uc-ub-order-eight-nine-rows](r3-k9-uc-ub-order-eight-nine-rows.md),
[r2-g6b-ub-seventh-pole-nonvanishing](r2-g6b-ub-seventh-pole-nonvanishing.md),
[CORE-H-k9-uc](CORE-H-k9-uc.md), [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md),
[H-ROUND3.md](H-ROUND3.md).

**Re-read in this repair round:** note 129 sections 4 and 5 (the row form (4) and the first-digit
function (5)); note [187](../notes/187-b-apsidal-reflection.md) section 2 (the chart, `D = P.g_-`,
and `AD+JC = -nl/2`); note 126 section 1; note 128 section 2 (the assembly template); and
[h4-k9-uc-second-digit-logarithm-obstruction](h4-k9-uc-second-digit-logarithm-obstruction.md)
sections 1 to 8 and 11 to 13, which is where `(P2b)` and the named class-C `sorry` S3 live, and
whose Proposition 1 is the Bell identity.

Quoted only through the leaves above; nothing rests on them through this leaf: notes 74, 124, 125,
127, 130, 181, 185, 186. No outside paper. No float run: every number here is exact.

## 2. Joins made by reading or by hand (no program checks them)

* **J1 (chart, read).** Note 187 section 2 and note 129 section 5: `R = 1+u^2`, `aT = u+u^3/3`,
  `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`, `A = N.g_+`, `C = N.g_-`, `J = P.g_+`, `D = P.g_-`.
  Here `D = P.g_-` is the chart coefficient of `F`; it is a different object from the row
  coefficient `Dbar = 3 c alpha gamma (alpha^2-gamma^2)/4` of note 129 section 4 and of the
  sibling leaf, which multiplies `Y3^2 R^-5`. This leaf writes `Dbar` for the latter everywhere.
  The two time signs are the parameters `u` and `-u`, so the minus branch at time `-T` has
  parameter `-u`, third component `Y3(-u)`, and quadratic `F(u)`.
* **J2 (row forms, read; `sorry` S2).** Note 129 section 4, formula (4): at order `N` the second
  `p`-adic digit of the leading row is the `p`-part of `B0^j(C_sigma R^-3 + Dbar Y3^2 R^-5)` with
  `C_sigma, Dbar` fixed arc data, and it is the only carrier of `log(G_sigma/R^2)`. The full
  second-digit list also has rational second digits, single time convolutions, arc variations,
  and `a > 0` shapes (note 129 sections 4, 5, 7); at `a = 0` the `a > 0` shapes are absent (R1).
* **J3 (the lift / census, read; `sorry` S1, open).** `h4-k9-uc-characteristic-zero-lift` Lemmas A
  to D and sorries S1a/S1b, r3 section 6.4: `J = 0` supplies a mod-`p` solution at infinitely many
  primes; the linear system over the number field `K` has finitely many unknowns (`(P1a)` and
  `(P1b)`); the nested nonempty solution sets stabilize; one `K`-solution serves every `n`, giving
  the analytic identity `sum_i u_i phi_i(T) = P(T)`.
* **J4 (assembly template, read).** Note 128 section 2: when second-digit shapes solve a fixed
  finite-dimensional linear ODE with finitely many initial values, the unknowns are manifestly
  `j`-free.
* **J5 (analytic continuation and monodromy, hand).** Identity theorem, uniqueness of analytic
  continuation, additivity of monodromy over sums, and the log coefficient at a simple zero (one
  counterclockwise loop about `u0` adds `2 pi i` to `log G`).
* **J6 (a product of two nonzero numbers is nonzero, hand).** Used to read `F(u0) = -2 P1 u0 != 0`
  and `u0 nl/A != 0`.
* **J7 (class-C closure, read; imported `sorry` S3).** At `a = 0` every **non-leading** second-digit
  term lies in the class `C` of rational functions of `u` with poles only at `u = +-i`, plus
  rational coefficients times `log(u -+ i)`; a loop about `u0 != +-i` winds around neither, so its
  monodromy about `u0` is zero. The closure lemmas (`B0` preserves `C`; the Poisson brackets with
  `Z0`, the inner mean `M`, the inner `delta^-1` and the outer Kepler `delta^-1` preserve `C`; arc
  variations are data derivatives) are written in the sibling leaf; the bookkeeping induction over
  `chi = delta^-1[(1-M)H1 + {Z0,chi}]` is **not** written out there or here. This is its named
  `sorry` `non_leading_terms_are_single_valued_at_u0`, imported as S3.
* **J8 (Bell and Leibniz, hand).** Faà di Bruno gives the `p`-part of `B0^m(G^p R^(-2p))` as
  `p G^p R^(-2p) B0^m(log(G/R^2))` modulo `p^2`; Proposition 5 below proves this, and the sibling
  leaf proves the same as its Proposition 1.

## 3. The lemma, exactly

Let `A` be an exact `U_b` algebraic arc at `a = 0`, with `N2 = 0`, `l^2 = n^2`, `nl != 0`,
`0 < n^2`, `N1 != 0`, `Dbar != 0`, complexified at its constant point. (These are the `U_b` core
hypotheses; the upper bound `n^2 < 1/2` of the usual `U_b` definition is not used, so `n^2 = 1/2`
is included.) Let `u0` be a nonzero simple zero of `G`, and let
`L_+(u) = kappa_+ (log G(u) - log G(0)) H_+(u)`, `H_+(u) = (C_+ R^2 + Dbar Y3(u)^2)/R^5`, be the
leading plus logarithm (`kappa_+ != 0` a fixed product of nonzero factors).

> **Lemma (degree-one obstruction, conditional).** Assume
> **(P1) the assembly:** the second-digit equations `E_n` over all indices `n` are the derivatives
> at `T = 0` of one analytic function `S(T) = sum_i a_i phi_i(T)` of finitely many fixed functions
> with fixed (`n`-free) scalars `a_i`; and
> **(P2) the log coefficient:** the coefficient of `log(u-u0)` in `S`, computed from the row forms
> J2 and the class-C closure J7, is a nonconstant germ at `u0`.
> Then `J = 0` is impossible on `A`.

Since `J = 0` makes each `E_n = 0`, `(P1)` forces `S = 0` near `T = 0`. The "degree `<= 1`"
reading of the task is the case where the generating function is a polynomial in `T` of degree at
most one; Lemma 6 shows any polynomial in `T` pulls back to an entire function of `u`, and the
hinge needs only single-valuedness, so the degree bound is never used. This leaf does not assert
`(P1)` or `(P2)` unconditionally: `(P1)` is open (S1), and `(P2)` is Theorem 9's input, established
as `(P2a)` + `(P2b)` below, the second of which is the imported S3.

## 4. The first digit on U_b: the collapse

**Proposition 1 (reflection identity).** With `Y3(u) = n(1-u^2) + 2lu`,
`Y3(u)^2 + Y3(-u)^2 = 2 n^2 (1-u^2)^2 + 8 l^2 u^2`, and
`Y3(u)^2 + Y3(-u)^2 - 2 n^2 R(u)^2 = 8 u^2 (l^2 - n^2)`. On `U_b` (`l^2 = n^2`) this is
`Y3(u)^2 + Y3(-u)^2 = 2 n^2 R(u)^2`. The program checks both identities.

*Proof.* The cross terms `+- 4 n l u (1-u^2)` cancel, leaving `2 n^2 (1-u^2)^2 + 8 l^2 u^2`. Since
`R^2 = (1+u^2)^2 = (1-u^2)^2 + 4u^2`, the difference is `2 n^2[(1-u^2)^2 - (1+u^2)^2] + 8 l^2 u^2 =
-8 n^2 u^2 + 8 l^2 u^2 = 8 u^2 (l^2 - n^2)`. QED.

**Proposition 2 (the collapse).** On `U_b` the weights are equal, `alpha_+ = alpha_- = A`. The
first-digit generating function of note 129 section 5,
`Phi(u) = alpha_+[C_+ R^-3 + Dbar Y3(u)^2 R^-5] + alpha_-[C_- R^-3 + Dbar Y3(-u)^2 R^-5]`, satisfies

```
Phi(u) R^5 = A [ (C_+ + C_-) + 2 Dbar n^2 ] R(u)^2 ,
```

i.e. `Phi(u) = A[(C_+ + C_-) + 2 Dbar n^2] R(u)^-3`: a **multiple of `R^-3`**, with no logarithm.
(`Dbar` is note 129's row coefficient, not the chart's `D` of J1.)

*Proof.* `Phi R^5 = A(C_+ + C_-) R^2 + A Dbar (Y3(u)^2 + Y3(-u)^2)`. By Proposition 1 the second
term is `A Dbar · 2 n^2 R^2`. Adding, `Phi R^5 = A[(C_+ + C_-) + 2 Dbar n^2] R^2`. QED.

**Proposition 3 (the order-five pole).** Near `u = i`, `R = (u-i)(u+i)` with `R'(i) = 2i != 0`
and `R^-5 -> (2i)^-5 (u-i)^-5`. In exact complex pairs `Y3(i)^2 = (4(n^2-l^2), 8nl)` and
`Y3(-i)^2 = (4(n^2-l^2), -8nl)`, so the coefficient of `(u-i)^-5` in `Phi` is

```
Dbar ( (alpha_+ - alpha_-) nl/4 ,  -(alpha_+ + alpha_-)(n^2 - l^2)/8 ) .
```

Its first exact-pair component is `Dbar (nl/4)(alpha_+ - alpha_-)`. On `U_b` (`l^2 = n^2`) the
second component vanishes and the coefficient is `Dbar (nl/4)(alpha_+ - alpha_-)`, which is zero
exactly when `alpha_+ = alpha_-` (as `nl != 0`). So the two branch terms' fifth-order poles cancel
exactly on `U_b`. (The general-launch argument of note 129 section 5 uses the plus branch alone;
see the Remark.) The program checks the general exact pairs, the pieces and their sum, and the
`U_b` specialization.

*Proof.* `Y3(i) = 2(n+li)`, so `Y3(i)^2 = 4(n+li)^2 = 4(n^2-l^2+2nli)`; `Y3(-i)^2` is the
conjugate with `l -> -l`. Multiplying by `Dbar (2i)^-5 = Dbar (0,-1/32)` gives the displayed
pieces; the sum follows. QED. (Pass 4 used the `U_b` values `(0,+-8nl)` without the hypothesis
`l^2 = n^2`; the program theorem now carries the hypothesis, and the general form is proved too.)

**Corollary 4 (the first digit is consistent on `U_b`).** The first-digit identity (5) of note 129
section 5 is `Phi(u) = constant`. By Proposition 2 this reads
`A[(C_+ + C_-) + 2 Dbar n^2] R(u)^-3 = constant`. `R^-3` is not constant (the program checks
`R(0)^-3 = 1 != 1/8 = R(1)^-3`), so the identity holds **iff** `(C_+ + C_-) + 2 Dbar n^2 = 0`:
**one** linear condition on the two leading scalars. It is **consistent**: the solution set is the
affine line through `(-2 Dbar n^2, 0)`, which the program exhibits. Note 129 section 5's
first-digit pole argument therefore gives no contradiction on `U_b`.

*Proof.* Immediate from Propositions 2 and 3. QED.

**Remark (why the lemma is a second-digit statement).** On a *general* apsis the two critical
values differ (note 128 section 3), so at the plus critical value `u = i` only the plus branch has
the order-five pole; its coefficient is `alpha_+ Dbar Y3(i)^2 (2i)^-5 = alpha_+ Dbar (nl/4,
-(n^2-l^2)/8)`, nonzero because `Y3(i) != 0`, `Dbar != 0`, `alpha_+ != 0` — note 129 section 5
closes the arc there. On `U_b` the two critical values coincide (`l^2 = n^2`, `N2 = 0`), both
branches contribute at `u = i`, and Proposition 3 shows their order-five pieces cancel exactly
when `alpha_+ = alpha_-`, which holds. So **no first-digit invariant obstructs on `U_b`**: the
collapsed function is `R^-3`, analytic at `u0` (as `R(u0) != 0` by J1), hence has zero monodromy
there. The obstruction of the lemma must, and does, come from the second digit, whose `p`-part is
the logarithm `L_+`. This is the exact sense in which the lemma's generating function is a
second-digit object.

## 5. The second digit: (P2a), (P2b), and the hinge

**Proposition 5 (Bell and Leibniz).** Let `B0 = R^-1 d/du = a d/dT`. For every `m >= 1`, with
`g = G^p R^(-2p)` and `ell = log(G/R^2)`, `B0^m g = p g B0^m ell (mod p^2)`. Consequently, for
smooth `H`, the `p`-part of `B0^n(g H)` is `g` times the `n`-th derivative at `T = 0` of
`(ell - ell(0)) H`.

*Proof.* `g = exp(p ell)`. Faà di Bruno: `B0^m exp(p ell) = exp(p ell) Y_m(p ell_1, ..., p ell_m)`,
where `ell_k = B0^k ell` and `Y_m` is the complete Bell polynomial with integer coefficients. Its
monomials enumerate partitions of `{1,...,m}`; a partition into `k` blocks carries `p^k`, so modulo
`p^2` only `k = 1` survives, giving `p ell_m`. The Leibniz statement is the binomial expansion of
the derivation `B0^n(g H)`: the `k = 0` term is `g B0^n H`, and for `k >= 1` the `p`-part of
`B0^k g` is `p g ell_k`, so the `p`-part is `p g` times the binomial sum for the `n`-th derivative
of `ell H`; subtracting the constant `ell(0)` term (which cancels against `ell(0) B0^n H`) gives
the derivative of `(ell - ell(0)) H`. QED. (Hand proof; the program does not check Bell
polynomials. The sibling leaf proves the same as its Proposition 1.)

**Lemma 6 (polynomial side).** Let `P` be a polynomial in `T` of any finite degree `r`, and let
`f` be a single-valued holomorphic germ at `u0`. Then `P(T(u))` is a polynomial in `u`, hence
entire, with `Mon_{u0}(P(T(u))) = 0`; and if `S = f` near `u0` with `f` single-valued then
`Mon_{u0}(S) = 0`.

*Proof.* `T(u) = (u+u^3/3)/a` is a polynomial in `u` (the program checks `3aT = u(3+u^2)`), so
`P(T(u))` is a finite sum of polynomials, hence entire. The second sentence is the definition of
single-valued. QED.

**Proposition 7 ((P2a), the plus log coefficient; proved here, census-free).** By the leading row
form J2 (note 129 equation (4)) and Proposition 5, the plus leading `p`-part is `kappa_+` times
`(log G(u) - log G(0)) H_+(u)`, so its coefficient of `log(u-u0)` is the germ `kappa_+ H_+(u)`.
`H_+ R^5 = C_+ R^2 + Dbar Y3^2` has odd part `4 nl Dbar (u - u^3)`, so its `u`-coefficient
`4 nl Dbar` is fixed, nonzero, and independent of `C_+`; hence `H_+` is **nonconstant for every
`C_+`**. This part depends on the term at `u0` only through the fixed leading row, not on any
unknown amplitude, and it uses neither `(P1)` nor the census. The program checks the odd-part
identity, `(4 nl Dbar)^2 != 0`, and the collision value `ell_i(H_+) = Dbar nl/4 != 0` with
`ell_i(phi) = lim_{u->i}(u-i)^5 phi(u)`.

**Proposition 8 ((P2b), non-leading terms; imported `sorry` S3).** At a nonzero simple zero `u0`
of `G`, the zeros of `G` and `F` are disjoint (`F(u0) = u0 nl/A != 0`, J1), so the minus logarithm
is regular at `u0`. By J7 every **non-leading** second-digit term lies in the class `C`, whose only
branch points are `+-i != u0`; its monodromy about `u0` is zero, so it adds nothing to the
coefficient of `log(u-u0)`. This is the class-C closure, imported from
`h4-k9-uc-second-digit-logarithm-obstruction` section 6 as the named `sorry` **S3**, not proved
here. The only non-trivial step left, there or here, is the bookkeeping induction over
`chi = delta^-1[(1-M)H1 + {Z0,chi}]`.

**Corollary 8.1 ((P2), modulo S3 and the read S2).** By Propositions 7 and 8 the coefficient of
`log(u-u0)` in `S` is the nonconstant germ `kappa_+ H_+(u)`. This is `(P2)` of the lemma, modulo
the imported class-C closure S3 and the read row forms S2.

**Theorem 9 (the hinge).** Under `(P1)` and `(P2)`, `J = 0` fails on `A`.

*Proof.* Assume `J = 0`. By `(P1)` each `E_n = S^{(n)}(0) = 0`, so `S = 0` near `T = 0`; by
Lemma 6 `Mon_{u0}(S) = 0`. Choose `u0` a nonzero simple zero of `G`; it exists (`G` is a quadratic
with leading coefficient `-A != 0`) and avoids `+-i` and the zeros of `F` (J1). By the identity
theorem (J5) the continuation of `S` equals the term-by-term expression whose log coefficient is
computed in Corollary 8.1, so `Mon_{u0}(S)` is `2 pi i` times that coefficient, a **nonzero**
number (a nonconstant germ is not the zero germ). A single-valued function has zero monodromy.
Contradiction. QED.

**Degenerate `T(u0) = 0`.** This is `u0^2 = -3`, `R(u0) = -2 != 0` (the program checks it); in the
`u` variable nothing changes, and `dT/du != 0` at `u0`.

## 6. The assembly (P1), and the precise obstruction

`(P1)` is the passage from the mod-`p^2` second-digit equations, over all `n`, to one
characteristic-zero identity. Write the second-digit equation at index `n` as `E_n = 0`. Its terms
are those of J2. `(P1)` splits into two halves.

**`(P1a)` (finite vocabulary; proved here).** The row types that occur are a fixed finite set, and
each contributes, at index `n`, the `n`-th **derivative** at `T = 0` of one fixed function (the
coefficient of its exponential generating function; not the ordinary `n`-th Taylor coefficient).

*Proof.* The budget `2r+b+3a+2(L-p+b+a)+3 loss+d <= 6` (note 129 section 2) contains **no `j` and
no `p`**; at `a = 0` its integer solutions `(r,b,L-p,loss,d)` are a fixed finite set (the program
enumerates 23 types, bounded by `r <= 3`, `b <= 4`, `-4 <= L-p <= 2`). After the common factor
`G_sigma^p R^(-2p)` is removed, the row's shape is `B0^{J0}(psi)` for a fixed rational `psi`, with
`J0 = n + O(1)` fixed by the order. Since `B0 = a d/dT`, the family `{B0^n psi}_n` gives the
`n`-th derivative at `T = 0` of the fixed function `a^n psi(u(T))` up to the fixed shift `J0 - n`,
so each row contributes one fixed function's `n`-th derivative. QED.

**`(P1b)` (n-freeness; the residual).** The scalar attached to a surviving row is the same at every
`n`. This is the open statement.

**Why `(P1b)` is necessary and sufficient (not a technicality).** Given `(P1a)` and `(P1b)`, the
`E_n` are the `n`-th derivatives at `0` of the fixed finite combination `S = sum_i a_i phi_i`, so
`(P1)` holds. Without `(P1b)`, one free amplitude per order absorbs that order: with
`E_n = kappa l_n + a(n) r_n` and `r_n != 0` the choice `a(n) = -kappa l_n / r_n` solves every order
(the program's `a_single_free_amplitude_solves_every_order`). So no single order obstructs. To be
precise about what fails: a single analytic germ with Taylor derivatives `E_n` may of course exist,
but it is **not** a fixed finite combination of the shapes with fixed scalars, so the term-by-term
expression whose log coefficient Corollary 8.1 computes is unavailable, and Theorem 9 cannot
start. The content is exactly that one `n`-free amplitude serves every `n`, which is `(P1b)`; the
program's `finite_orders_are_always_consistent_but_n_independent_amplitudes_are_not` models the
contrast. (Pass 4 wrote "there is no single function `S`", which is too strong; the accurate
statement is the one just given.)

**The obstruction.** `(P1a)` and `(P1b)` together are `(P1)`. Combining with section 4: on `U_b`
the first digit is *provably* consistent (Corollary 4), so the whole obstruction of the lemma is
`(P1b)` in the second digit. The sibling leaves identify `(P1b)` with the char-zero lift `K5`
(`h4-k9-uc-leading-log-monodromy-nonzero` J4; `h4-k9-uc-characteristic-zero-lift` S1b); this leaf
adds that it is *forced* to be a second-digit statement, by the collapse.

### 6.1 Which part of (P1b) is manifest, and which is the residual

At `a = 0` the second-digit terms of J2 are: the `p`-parts of the two leading rows; the second
digits of the leading launch scalars; the arc variations; single time convolutions; and the
promoted valuation-`-j` rows (F2, F3, the `r = 3` rows with `b = 1`, the loss rows). Their
`n`-freeness is not uniform:

* **Leading rows and their second digits (manifest).** The leading `p`-part at index `n` is
  `g_sigma(0) · B0^n[(ell_sigma - ell_sigma(0)) H_sigma]` with the **fixed** scalar `g_sigma(0)`
  (note 129 section 4: "the input H1 is fixed before any of the `j` divisions"); it is the `n`-th
  derivative of one fixed function. A second digit `C_sigma^(1)`, `Dbar^(1)` multiplies the fixed
  shape `B0^n H_sigma` by a fixed number, so it is likewise one fixed function's `n`-th derivative.
  This is the sibling leaf's Proposition 3.
* **Arc variations (manifest by commuting the data derivative with `B0`).** A data derivative of
  `B0^n H` is `B0^n` of a data derivative of `H`, because `B0` is a fixed vector field and the
  launch data enter only through `H`; the derivative is a fixed function. (An outline, not written
  out — see R3.)
* **Promoted valuation-`-j` rows (residual).** F3, the `r = 3` rows with `b = 1`, and the loss rows
  appear at the first digit one order below their cost; their scalars are coefficients of the
  normal-form recursion `chi = delta^-1[(1-M)H1 + {Z0,chi}]` (note 126 section 1, read). The
  recursion has **no `n`** in it, so they *should* be `n`-free, and their `n`-dependence sits in
  the shape `B0^n`. What is **not written out** is the induction over the recursion for these rows
  at every `n`. This is the residual of `(P1b)`.

## 7. Degenerate cases

* **`n^2 = 1/2`, and any upper bound on `n^2`.** Not used: the lemma is stated for `0 < n^2`, and
  the argument uses only `l^2 = n^2`, `nl != 0`, `N1 != 0`, `Dbar != 0`. So `n^2 = 1/2` is
  **included**, not dropped. (Pass 4's "withdrawn as a boundary" wording is replaced by this
  inclusion.)
* **`T(u0) = 0`** (`u0^2 = -3`, `R(u0) = -2`): handled in section 5.
* **Repeated zero of `G`.** Excluded on exact `U_b`; a zero of multiplicity `m` gives
  `2 pi i m kappa_+ H_+`, still nonconstant, and only `(P1)` changes.
* **`u0 = +-i`.** Excluded (J1): it is what makes `H_+` analytic at `u0` and `T'(u0) != 0`.
* **`nl = 0`, `N1 = 0`, `Dbar = 0`.** Excluded by the exact `U_b` hypotheses; each kills the log
  coefficient (`Dbar = 0` is `alpha = gamma`; `nl = 0` is coplanar).
* **`a > 0` rows.** Section 4's Propositions and Corollary 4 are at `a = 0` (the `s^5` band, where
  note 129 section 3 forces `a = 0`). At `a > 0` the shape `R^(2a-r)/G_sigma^a` has a pole at
  `u0`, so its log coefficient is a *function*, which neither `(P2)` nor `(P1b)` absorbs as stated;
  open there (R1).

## 8. Consequence for the parent

1. **The `U_b` exclusion on the arc at `a = 0`, given `(P1)`, the read rows S2 and the imported
   class-C closure S3, needs no arithmetic filtration.** The contradiction is "single-valued versus
   a nonconstant log coefficient". No prime is selected, no rank transferred, no `B(A)` bound, no
   order-ten pole is used.
2. **The first digit cannot do it, provably.** Corollary 4: note 129 section 5's first-digit pole
   argument (and note 128 section 5's) fails on `U_b` by the collapse; the parent (H772/H773) must
   route through the second digit. This is the precise reason `U_b` is the hard case.
3. **`(P1b)` is the whole remaining gap** — the census / char-zero lift. The gain over the
   arithmetic route is the per-prime and `Q`-fixed bookkeeping, not the lift. This leaf is a
   reduction, not a closure.
4. **It does not exclude `U_b` on rational launches by itself.** The theorem is about an exact
   algebraic arc; the descent to the rational launch (notes 125/126) is a parent join where heights
   enter.

## 9. Status, named sorries, residuals

Proved in full here, no `sorry`: Propositions 1 to 3 (the collapse), Corollary 4 (first-digit
consistency on `U_b`), Proposition 5 (Bell/Leibniz, hand), Lemma 6, Proposition 7 (`(P2a)`),
`(P1a)` (finite vocabulary), Theorem 9 (the hinge, *given* `(P1)` and `(P2)`), and the exact chart,
zero, pole and log-coefficient algebra (the program). Proposition 8 (`(P2b)`) is **not** proved
here; it is the imported S3.

Named `sorry`s:

* **S1 = (P1).** The assembly / census: `J = 0` makes the second-digit equations assemble into one
  analytic function of `T`, i.e. the shape amplitudes are finite and `n`-free. Read from note 129
  section 5, r3 section 6.4, and `h4-k9-uc-characteristic-zero-lift` S1a/S1b. **Open**: section 6.1
  shows `(P1a)` is proved, the leading and arc-variation classes of `(P1b)` are manifest, and the
  sole residual is the `n`-freeness of the promoted valuation-`-j` rows.
* **S2 = the leading row forms.** The `p`-part of the leading row is
  `B0^j(C_sigma R^-3 + Dbar Y3^2 R^-5)` and carries the only `log(G_sigma/R^2)`. Read from note 129
  section 4 (equation (4)); the full term list from note 129 sections 4, 5, 7.
* **S3 = (P2b), the class-C closure.** Imported, shared with
  `h4-k9-uc-second-digit-logarithm-obstruction` section 6 (its `non_leading_terms_are_single_
  valued_at_u0`) and `h4-k9-uc-second-digit-fixed-part` section 5. It is load-bearing for `(P2)`.

Residuals (open cases, not `sorry`s): **R1** the `a > 0` rows; **R2** the arc-to-rational descent
(parent); **R3** the bookkeeping induction inside the class-C closure (= S3), which is also where
the arc-variation commuting step sits; **R4** no second-agent check, so strict closure is **no**.

**Stale cross-reference, not edited.** `h4-k9-uc-second-digit-logarithm-obstruction` section 9
cites "`h4-k9-uc-degree-one-obstruction` Proposition 10" for the equivalence of `(P1)` with the
assembly. This leaf has no Proposition 10; the content is section 6 here. That sibling file is not
owned by this repair and was left unchanged.

## 10. Checks

Run on this file only, on branch `h-polar-leaves`:

```text
$ uv run chemlean three_bodies/leaves/h4-k9-uc-degree-one-obstruction.chem.py
chart: 3aT = u(3+u^2); T' = R/a; T = 0 at u = 0 or u^2 = -3 (R = -2)
U_b collapse: Y3(u)^2 + Y3(-u)^2 = 2 n^2 R^2; first digit = A[(C+ + C-) + 2 Dbar n^2] R^-3
first digit: order-five pole ~ Dbar (nl/4)(alpha+ - alpha-) = 0 on U_b; one condition
first digit consistency: (C+ + C-) = -2 Dbar n^2, an affine line; no contradiction
polynomial side: any polynomial in T pulls back to a polynomial in u (entire)
(P1a) finite vocabulary: budget (2) at a=0 has 23 row types; 2 leading rows
log coefficient: odd part 4 nl Dbar (u - u^3); collision coefficient nl Dbar/4 != 0
census needed: a free amplitude solves every order; n-free amplitudes do not
hinge: J = 0 fails on the exact U_b arc, given S1 (census), S2 (rows), S3 (class-C)
...: not finished (5 assertions, 30 theorems; resting 4 on sorry, 18 on assumptions)   [exit 0]

$ uv run chemlean --sorries <same file>
...: not finished (5 assertions, 30 theorems; resting 4 on sorry, 18 on assumptions)
  line 528 theorem 'the_row_forms_of_note_129'                     (S2, read)
  line 547 theorem 'the_census_and_assembly'                       (S1, read + open)
  line 567 theorem 'non_leading_second_digit_terms_are_single_valued_at_u0'  (S3, imported)
  each waiting for 'j_zero_is_incompatible_with_the_single_valued_side'
```

`uv run ruff check` reports only the repo-wide `E741` for the mathematical variable `l` (11
occurrences); `uv run ruff format --check` is clean. Only this leaf's `.md` and `.chem.py` were
written; no round-1/2/3 leaf, note, chemlean or other worktree was touched; nothing was committed.
