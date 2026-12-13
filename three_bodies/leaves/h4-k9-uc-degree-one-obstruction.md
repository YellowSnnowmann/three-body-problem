# h4: the degree-one obstruction (k9-uc, U_b) — escalation pass 4

Leaf `h4-k9-uc-degree-one-obstruction` (serves k9-uc, the `U_b` core; kind: impossibility).
Program: [h4-k9-uc-degree-one-obstruction.chem.py](h4-k9-uc-degree-one-obstruction.chem.py)
(28 theorems, exact rational and exact complex-tuple algebra; two read inputs, named `sorry`s S1 and S2).

**Status: reduced.** The conditional lemma — `(P1) and (P2) imply J = 0 fails on the arc` — is
proved in full below, with no `sorry`. `(P2)` is proved and census-free. `(P1)`, the **assembly**,
is the one open statement. This pass adds a **new, proved, exact fact about the lemma itself**: the
**U_b collapse**, the reason the lemma is a *second-digit* statement and not a first-digit one.

What this pass adds to pass 3:

* **The U_b collapse (new, proved).** On exact `U_b` the two launch weights agree (`alpha_+ =
  alpha_- = A`) and `l^2 = n^2`. It follows that `Y3(u)^2 + Y3(-u)^2 = 2 n^2 R(u)^2`, so the
  first-digit generating function (5) of note 129 collapses to `A[(C_+ + C_-) + 2 D n^2] R^-3` —
  a multiple of `R^-3`, with **no logarithm**. The first-digit identity of note 129 section 5 is
  therefore equivalent to the **single linear condition** `(C_+ + C_-) + 2 D n^2 = 0`, which is
  **consistent**: the first-digit solution set is an affine line. The **order-five pole** on which
  note 129 section 5 rests its general-launch contradiction has coefficient proportional to
  `alpha_+ - alpha_-`, so it is **cancelled exactly on `U_b`**. *Consequence: the `U_b` exclusion
  cannot come from the first digit; it is irreducibly a second-digit (assembly-requiring)
  phenomenon.* This locates the obstruction precisely and independently of the census. It also
  sharpens `r3-k9-uc-ub-order-eight-nine-rows` section 3 ("the leading layer … collapses to a
  multiple of `R^-3` and is consistent") from a remark into a proved statement plus its corollary
  for note 129 section 5.
* **The obstruction is stated exactly once more, and pinned.** `(P1)` splits into a finite
  vocabulary `(P1a)` (proved here, program-checked) and the `n`-freeness `(P1b)`, which is the sole
  residual. Section 6.1 splits `(P1b)` again, into a part that is manifest from J2 and the chart
  (the leading rows, their second digits, and the arc variations) and a residual (the promoted
  valuation-`-j` rows). The markdown exhibits a model in which `(P1a)` holds and no finite list of
  orders obstructs, so `(P1b)` is **necessary and sufficient** — it is the whole content, not a
  technicality.

## 1. Sources, and whether I read them

Read in full this pass: note [129](../notes/129-b-circular-transverse.md) (sections 1 to 7); note
[126](../notes/126-b-four-derivatives.md) (section 1, the recursion `chi = delta^-1((1-M)H + {Z,chi})`
and the residue (3)); note [128](../notes/128-b-transverse-launches.md) (sections 2 to 5, the
assembly template and the pole argument). Read in full: leaves
[h4-k9-uc-leading-log-monodromy-nonzero](h4-k9-uc-leading-log-monodromy-nonzero.md),
[h4-k9-uc-characteristic-zero-lift](h4-k9-uc-characteristic-zero-lift.md),
[h4-k9-uc-second-digit-logarithm-obstruction](h4-k9-uc-second-digit-logarithm-obstruction.md),
[r3-k9-uc-ub-order-eight-nine-rows](r3-k9-uc-ub-order-eight-nine-rows.md),
[r2-g6b-ub-seventh-pole-nonvanishing](r2-g6b-ub-seventh-pole-nonvanishing.md),
[CORE-H-k9-uc](CORE-H-k9-uc.md) (the k9-uc verdict), [H-README.md](H-README.md),
[H-ROUND2.md](H-ROUND2.md) (G6b), [H-ROUND3.md](H-ROUND3.md) (k9). Read in part: `LEAF_B.md`
H/H6/H7, `CONTINUE.md`, note [187](../notes/187-b-apsidal-reflection.md) (through the leaves above),
the chemlean language spec. Quoted only, nothing resting on them through this leaf: notes 74, 124,
125, 127, 130, 181, 185, 186. No outside paper. No float run: every number here is exact.

## 2. Joins made by reading or by hand (no program checks them)

* **J1 (chart, read).** Note 187 section 2 and note 129 section 5: the parabolic chart
  `R = 1+u^2`, `aT = u+u^3/3`, `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`, `A = N.g_+`, `C = N.g_-`,
  `J = P.g_+`, `D = P.g_-`. The two time signs are the parameters `u` and `-u`, so the minus
  branch at time `-T` has parameter `-u`; its third component is `Y3(-u)`, and its quadratic is
  `F(u)`, not `F(-u)` (`h4-k9-uc-leading-log-monodromy-nonzero` J1). On exact `U_b` (`N2 = 0`,
  `l^2 = n^2`, `nl != 0`, `0 < n^2 < 1/2`, `N1 != 0`, `Dbar != 0`) the weights are `alpha_+ =
  e·g_+ = N1/2` and `alpha_- = e·g_- = N1/2` (equal), both quadratics have two simple zeros, none
  at `u = +-i`, and no common zero.
* **J2 (row forms, read; `sorry` S2).** Note 129 sections 4, 5, 7 and note 126 section 1: the terms
  of the second `p`-adic digit at order `N(n)`, `n = j+1`, are the `p`-parts of the two leading rows
  (the sole source of `log G_sigma`, with `H_sigma = C_sigma R^-3 + Dbar Y3^2 R^-5`), rational
  second digits, single time convolutions, arc variations, and `a > 0` shapes `R^(2a-r)/G_sigma^a`.
* **J3 (the lift / census, read; `sorry` S1, open).** `h4-k9-uc-characteristic-zero-lift` Lemmas A
  to D and sorries S1a/S1b, r3 section 6.4: `J = 0` supplies a mod-`p` solution at infinitely many
  primes; the linear system over the number field `K` has finitely many unknowns (`(P1a)` and
  `(P1b)`); the nested nonempty solution sets stabilize; one `K`-solution serves every `n`, giving
  the analytic identity `sum_i u_i phi_i(T) = P(T)`.
* **J4 (assembly template, read).** Note 128 section 2: when second-digit shapes solve a fixed
  finite-dimensional linear ODE, the unknowns are finitely many initial values, manifestly `j`-free.
* **J5 (analytic continuation and monodromy, hand).** Identity theorem, uniqueness of analytic
  continuation, additivity of monodromy over sums, and the log coefficient at a simple zero (one
  counterclockwise loop about `u0` adds `2 pi i` to `log G`).
* **J6 (a product of two nonzero numbers is nonzero, hand).** Used to read `F(u0) = -2 P1 u0 != 0`.

## 3. The lemma, exactly

Let `A` be an exact `U_b` algebraic arc at `a = 0`, with `N1 != 0`, `nl != 0`, `Dbar != 0` and
`0 < n^2 < 1/2`, complexified at its constant point. Let `u0` be a nonzero simple zero of `G`, and
let `L_+(u) = kappa_+ (log G(u) - log G(0)) H_+(u)`, `H_+(u) = (C_+ R^2 + Dbar Y3(u)^2)/R^5`, be the
leading plus logarithm (`kappa_+ != 0` a fixed product of nonzero factors).

> **Lemma (degree-one obstruction).** Assume
> **(P1) the assembly:** the second-digit equations `E_n` over all indices `n` are the Taylor
> coefficients at `T = 0` of one analytic function `S(T) = sum_i a_i phi_i(T)` of finitely many
> fixed functions with fixed (`n`-free) scalars `a_i`; and
> **(P2) the log coefficient:** the coefficient of `log(u-u0)` in `S`, computed from the row forms
> J2, is a nonconstant germ at `u0`.
> Then `J = 0` is impossible on `A`.

Since `J = 0` makes each `E_n = 0`, `(P1)` forces `S = 0` near `T = 0` (the "degree `<= 1`" reading
of the task is the case where a first-digit polynomial residual remains; single-valuedness is what
the hinge uses, so the degree bound is never needed and Lemma 2''' below keeps only that).

## 4. The first digit on U_b: the collapse (new)

**Proposition 1 (reflection identity).** With `Y3(u) = n(1-u^2) + 2lu`,
`Y3(u)^2 + Y3(-u)^2 = 2 n^2 (1-u^2)^2 + 8 l^2 u^2`, and
`Y3(u)^2 + Y3(-u)^2 - 2 n^2 R(u)^2 = 8 u^2 (l^2 - n^2)`. On `U_b` (`l^2 = n^2`) this is
`Y3(u)^2 + Y3(-u)^2 = 2 n^2 R(u)^2`. The program checks both identities.

*Proof.* Expand the two squares: the cross terms `+- 4 n l u (1-u^2)` cancel, leaving
`2 n^2 (1-u^2)^2 + 8 l^2 u^2`. Since `R^2 = (1+u^2)^2 = (1-u^2)^2 + 4u^2`, the difference is
`2 n^2[(1-u^2)^2 - (1+u^2)^2] + 8 l^2 u^2 = -8 n^2 u^2 + 8 l^2 u^2 = 8 u^2 (l^2 - n^2)`. QED.

**Proposition 2 (the collapse).** On `U_b` the weights are equal, `alpha_+ = alpha_- = A`. The
first-digit generating function of note 129 section 5,
`Phi(u) = alpha_+[C_+ R^-3 + D Y3(u)^2 R^-5] + alpha_-[C_- R^-3 + D Y3(-u)^2 R^-5]`, satisfies

```
Phi(u) R^5 = A [ (C_+ + C_-) + 2 D n^2 ] R(u)^2 ,
```

i.e. `Phi(u) = A[(C_+ + C_-) + 2 D n^2] R(u)^-3`: a **multiple of `R^-3`**, with no logarithm.

*Proof.* `Phi(u) R^5 = A(C_+ + C_-) R^2 + A D (Y3(u)^2 + Y3(-u)^2)`. By Proposition 1 the second
term is `A D · 2 n^2 R^2`. Adding, `Phi R^5 = A[(C_+ + C_-) + 2 D n^2] R^2`. QED. The program
checks the crossed form `Phi(u) R^5` and also the pole form: `Y3(i)^2 = (0, 8nl)` and
`Y3(-i)^2 = (0, -8nl)` as exact complex pairs on `l^2 = n^2`.

**Proposition 3 (the order-five pole is proportional to the weight difference).** Near `u = i`,
`R = (u-i)(u+i)` with `R'(i) = 2i != 0`, so `R^-5 -> (2i)^-5 (u-i)^-5`. Hence the coefficient of
`(u-i)^-5` in `Phi` is `D (2i)^-5 (alpha_+ Y3(i)^2 + alpha_- Y3(-i)^2) = D (nl/4)(alpha_+ -
alpha_-)`, a **complex number that vanishes exactly when `alpha_+ = alpha_-`**. The program checks
`(2i)^-5 · (0, 8nl) = (nl/4, 0)`, the two pieces, and their sum `((alpha_+ - alpha_-) nl/4, 0)`.

*Proof.* On `U_b`, `Y3(i) = 2(n+li)` so `Y3(i)^2 = 4(n+li)^2 = 4(n^2 - l^2 + 2nli) = (0, 8nl)`, and
`Y3(-i)^2 = (0, -8nl)`. The order-five piece of the plus term is
`alpha_+ D (2i)^-5 (0, 8nl) = alpha_+ D (nl/4, 0)`; of the minus term `-alpha_- D (nl/4, 0)`. Sum:
`D (nl/4, 0)(alpha_+ - alpha_-)`. QED.

**Corollary 4 (the first digit is consistent on `U_b`; note 129 section 5 gives no contradiction
here).** The first-digit identity (5) of note 129 section 5 is `Phi(u) = constant`. By Proposition 2
this reads `A[(C_+ + C_-) + 2 D n^2] R(u)^-3 = constant`. `R^-3` is not constant (the program checks
`R(0)^-3 = 1 != 1/8 = R(1)^-3`), so the identity holds **iff**

```
(C_+ + C_-) + 2 D n^2 = 0 ,
```

**one** linear condition on the two leading scalars `(C_+, C_-)`. It is **consistent**: the solution
set is the affine line through `(-2 D n^2, 0)`, which the program exhibits. Equivalently, by
Proposition 3, the order-five pole that note 129 section 5 uses to contradict (5) on a *general*
launch is cancelled exactly on `U_b`, because there `alpha_+ = alpha_-` makes its coefficient zero.

*Proof.* Immediate from Proposition 2 and Proposition 3. QED.

**Remark (why the lemma is a second-digit statement).** On a general launch `alpha_+ != alpha_-`
generically, so the order-five pole survives and note 129 section 5 (and note 128 section 5) close
the arc at the first digit. On `U_b` the weight symmetry and `l^2 = n^2` collapse the first-digit
function to a single meromorphic `R^-3` germ, whose monodromy about a zero `u0` of `G` is **zero**
(it is analytic at `u0`, since `R(u0) != 0` by J1). So **no first-digit (degree-zero) invariant
obstructs on `U_b`**; the obstruction of the lemma must, and does, come from the second digit, whose
`p`-part is the logarithm `L_+`. This is the exact sense in which the lemma's generating function is
a second-digit object.

## 5. The second digit and the hinge

**Lemma 5 (polynomial side).** Let `P` be a polynomial in `T` of any finite degree `r`, and let `f`
be a single-valued holomorphic germ at `u0`. Then `P(T(u))` is a polynomial in `u`, hence entire,
with `Mon_{u0}(P(T(u))) = 0`; and if `S = f` near `u0` with `f` single-valued then `Mon_{u0}(S) = 0`.

*Proof.* `T(u) = (u+u^3/3)/a` is a polynomial in `u` (the program checks `3aT = u(3+u^2)`), so
`P(T(u))` is a finite sum of polynomials, hence entire. The second sentence is the definition of
single-valued. QED.

**Proposition 6 ((P2), census-free).** At a nonzero simple zero `u0` of `G` the zeros of `G` and `F`
are disjoint (`F(u0) = u0 nl/A != 0`, J1), so the minus logarithm and every rational-only term are
analytic or single-valued at `u0`. The only term that branches there is the plus leading `p`-part,
with coefficient of `log(u-u0)` equal to `kappa_+ H_+(u)` plus a constant. `H_+ R^5 = C_+ R^2 +
Dbar Y3^2` has odd part `4 nl Dbar (u - u^3)`, so its `u`-coefficient `4 nl Dbar` is fixed,
nonzero, and independent of `C_+`; hence the log coefficient is **nonconstant** for every `C_+`.
This is `(P2)`, and it depends on the term at `u0` only through the **fixed** leading row, not on
any unknown amplitude. The program checks the odd-part identity and `(4 nl Dbar)^2 != 0`, and the
collision value `ell_i(H_+) = Dbar nl/4 != 0` with `ell_i(phi) = lim_{u->i}(u-i)^5 phi(u)`.

**Theorem 7 (the hinge).** Under `(P1)` and `(P2)`, `J = 0` fails on `A`.

*Proof.* Assume `J = 0`. By `(P1)` each `E_n = S^{(n)}(0) = 0`, so `S = 0` near `T = 0`; by Lemma 5
`Mon_{u0}(S) = 0`. Choose `u0` a nonzero simple zero of `G`; it exists (`G` is a quadratic with
leading coefficient `-A != 0`) and avoids `+-i` and the zeros of `F` (J1). By the identity theorem
(J5) the continuation of `S` equals the continuation of its term-by-term expression of Proposition 6,
so `Mon_{u0}(S)` equals the monodromy of that expression, whose coefficient of `log(u-u0)` is a
nonconstant germ. A germ with zero `log(u-u0)` coefficient is single-valued, i.e. its value in a
neighbourhood of `u0` is a single constant; a nonconstant germ is not. Contradiction. QED.

**Degenerate `T(u0) = 0`.** This is `u0^2 = -3`, `R(u0) = -2 != 0` (the program checks it); in the
`u` variable nothing changes.

## 6. The assembly (P1), and the precise obstruction

`(P1)` is the passage from the mod-`p^2` second-digit equations, over all `n`, to one
characteristic-zero identity. Write the second-digit equation at index `n` as `E_n = 0`. Its terms
are those of J2. `(P1)` splits into two halves.

**`(P1a)` (finite vocabulary; proved here).** The row types that occur are a fixed finite set, and
each contributes, at index `n`, the `n`-th Taylor coefficient of one fixed function.

*Proof.* The budget `2r+b+3a+2(L-p+b+a)+3 loss+d <= 6` (note 129 section 2) contains **no `j` and no
`p`**; at `a = 0` its integer solutions `(r,b,L-p,loss,d)` are a fixed finite set (the program
enumerates 23 types, bounded by `r <= 3`, `b <= 4`, `-4 <= L-p <= 2`). After the common factor
`G_sigma^p R^(-2p)` is removed, the row's shape is `B0^{J0}(psi)` for a fixed rational `psi`, with
`J0 = n + O(1)` fixed by the order. Over `n` the family `{B0^n psi}_n` is the Taylor series of the
single fixed function `psi(u(T))`. QED.

**`(P1b)` (n-freeness; the residual).** The scalar attached to a surviving row is the same at every
`n`. This is the open statement.

**Why `(P1b)` is necessary and sufficient (not a technicality).** Given only `(P1a)`, one free
amplitude per order absorbs that order: with `E_n = kappa l_n + a(n) r_n` and `r_n != 0` the choice
`a(n) = -kappa l_n / r_n` solves every order (the program's
`a_single_free_amplitude_solves_every_order`). So no single order obstructs; the content is
precisely that one `n`-free amplitude serves every `n`, which is `(P1b)`. With `(P1b)` the scalars
are finitely many `K`-numbers and the system is finite-dimensional, so the compactness of J3 applies
and the hinge runs; the program's `finite_orders_are_always_consistent_but_n_independent_amplitudes_are_not`
models the contrast. So `(P1b)` is exactly the content.

**The obstruction.** `(P1a)` and `(P1b)` together are `(P1)`. If `(P1b)` fails, `E_n` is a sum of
shapes with `n`-dependent scalars, there is no single function `S` to continue, and Theorem 7 cannot
start — even though a free amplitude per order absorbs every order. Combining with section 4: on
`U_b` the first digit is *provably* consistent (Corollary 4), so the whole obstruction of the lemma
is `(P1b)` in the second digit. The sibling leaves identify `(P1b)` with the char-zero lift `K5`
(`h4-k9-uc-leading-log-monodromy-nonzero` J4; `h4-k9-uc-characteristic-zero-lift` S1b); this pass
adds that it is *forced* to be a second-digit statement, by the collapse.

### 6.1 Which part of (P1b) is manifest, and which is the residual

At `a = 0` the second-digit terms of J2 (sibling leaf section 8) are: the `p`-parts of the two
leading rows; the second digits of the leading launch scalars; the arc variations; single time
convolutions; and the promoted valuation-`-j` rows (F2, F3, the `r = 3` rows with `b = 1`, the loss
rows). Their `n`-freeness is not uniform across these classes:

* **Leading rows and their second digits (manifest).** The leading `p`-part at index `n` is
  `g_sigma(0) · B0^n[(ell_sigma - ell_sigma(0)) H_sigma]` with the **fixed** scalar `g_sigma(0)`
  (note 129 section 4: "the input H1 is fixed before any of the `j` divisions"); it is the `n`-th
  Taylor coefficient of one fixed function. A second digit `C_sigma^(1)`, `Dbar^(1)` multiplies the
  fixed shape `B0^n H_sigma` times a fixed number, so it is likewise the `n`-th coefficient of one
  fixed function. This is the sibling leaf's Proposition 3.
* **Arc variations (manifest by commuting the data derivative with `B0`).** A data derivative of
  `B0^n H` is `B0^n` of a data derivative of `H`, because `B0` is a fixed vector field and the
  launch data enter only through `H`; the derivative is a fixed function, so the class is the `n`-th
  coefficient of one fixed function with scalar `1`. (This is the sibling leaf's arc-variation
  bullet; it is an outline, not written out — see R3.)
* **Promoted valuation-`-j` rows (residual).** F3, the `r = 3` rows with `b = 1`, and the loss rows
  appear at the first digit one order below their cost; their scalars are coefficients of the
  normal-form recursion `chi = delta^-1[(1-M)H1 + {Z0,chi}]` (note 126 section 1, read). The
  recursion has **no `n`** in it, so they *should* be `n`-free, and their `n`-dependence sits in the
  shape `B0^n`. What is **not written out** is the induction over the recursion for these rows at
  every `n`. This is the residual of `(P1b)`.

So `(P1b)` splits into a manifest part and this residual; the manifest part uses only J2 and the
chart, and the residual is the recursion induction. This is finer than pass 3, which put all of
`(P1b)` into one undifferentiated gap.

## 7. Degenerate cases

* **`n^2 = 1/2`.** Withdrawn as a boundary: the minus branch is `F(u)` (J1), so `F(u0) = -2P1u0
  != 0` for every `n`, and the two logarithms never share a branch point.
* **`T(u0) = 0`** (`u0^2 = -3`, `R(u0) = -2`): handled in section 5.
* **Repeated zero of `G`.** Excluded on exact `U_b`; a zero of multiplicity `m` gives `2 pi i m
  kappa_+ H_+`, still nonconstant, and only `(P1)` changes.
* **`u0 = +-i`.** Excluded (J1): it is what makes `H_+` analytic at `u0` and `T'(u0) != 0`.
* **`nl = 0`, `N1 = 0`, `Dbar = 0`.** Excluded by the exact `U_b` hypotheses; each kills the log
  coefficient (`Dbar = 0` is `alpha = gamma`; `nl = 0` is coplanar).
* **`alpha_+ = alpha_-` on a non-`U_b` launch.** Then the order-five pole of note 129 section 5 is
  cancelled, but Proposition 1 needs `l^2 = n^2` for the collapse; without it the first-digit
  function still has a `Y3`-odd part and the pole argument may survive. `U_b` is the case where both
  conditions hold.
* **`a > 0` rows.** Section 2's Propositions and Corollary 4 are at `a = 0` (the `s^5` band, where
  note 129 section 3 forces `a = 0`). At `a > 0` the shape `R^(2a-r)/G_sigma^a` has a pole at `u0`,
  so its log coefficient is a *function*, which neither `(P2)` nor `(P1b)` absorbs as stated; open
  there.

## 8. Consequence for the parent

1. **The `U_b` exclusion on the arc at `a = 0`, given `(P1)` and J2, needs no arithmetic
   filtration.** The contradiction is "single-valued versus a nonconstant log coefficient". No
   prime is selected, no rank transferred, no `B(A)` bound, no order-ten pole is used.
2. **The first digit cannot do it, provably.** Corollary 4: note 129 section 5's first-digit pole
   argument (and note 128 section 5's) fails on `U_b` by the collapse; the parent (H772/H773) must
   route through the second digit. This is the precise reason `U_b` is the hard case.
3. **`(P1b)` is the whole remaining gap** — the census / char-zero lift. The gain over the
   arithmetic route is the per-prime and `Q`-fixed bookkeeping, not the lift.
4. **It does not exclude `U_b` on rational launches by itself.** The theorem is about an exact
   algebraic arc; the descent to the rational launch (notes 125/126) is a parent join where heights
   enter.

## 9. Status, named sorries, residuals

Proved in full here, no `sorry`: Propositions 1 to 3 (the collapse), Corollary 4 (first-digit
consistency on `U_b`), Lemma 5, Proposition 6 ((P2), census-free), Theorem 7 (the hinge), `(P1a)`
(finite vocabulary), and the exact chart, zero, pole and log-coefficient algebra (the program).

Named `sorry`s:

* **S1 = (P1).** The assembly / census: `J = 0` makes the second-digit equations assemble into one
  analytic function of `T`, i.e. the shape amplitudes are finite and `n`-free. Read from note 129
  section 5, r3 section 6.4, and `h4-k9-uc-characteristic-zero-lift` S1a/S1b. **Open**: section 6.1
  shows `(P1a)` is proved, the leading and arc-variation classes of `(P1b)` are manifest, and the
  sole residual is the `n`-freeness of the promoted valuation-`-j` rows.
* **S2 = J2.** The row forms. Read from note 129 sections 4, 5, 7. Its class-`C` consequence is
  *proved* in the sibling leaves at `a = 0`.

Residuals (open cases, not `sorry`s): **R1** the `a > 0` rows; **R2** the arc-to-rational descent
(parent); **R3** the bookkeeping induction inside the class-`C` closure (a shared `sorry`), which is
also where the arc-variation commuting step sits; **R4** no second-agent check, so strict closure is
**no**.

## 10. Checks

Run on this file only, on branch `h-polar-leaves`:

```text
$ uv run chemlean three_bodies/leaves/h4-k9-uc-degree-one-obstruction.chem.py
chart: 3aT = u(3+u^2); T' = R/a; T = 0 at u = 0 or u^2 = -3 (R = -2)
U_b collapse: Y3(u)^2 + Y3(-u)^2 = 2 n^2 R^2; first digit = A[(C+ + C-) + 2 D n^2] R^-3
first digit: order-five pole ~ D (nl/4)(alpha+ - alpha-) = 0 on U_b; one condition
first digit consistency: (C+ + C-) = -2 D n^2, an affine line; no contradiction
polynomial side: any polynomial in T pulls back to a polynomial in u (entire)
(P1a) finite vocabulary: budget (2) at a=0 has 23 row types; 2 leading rows
log coefficient: odd part 4 nl Dbar (u - u^3); collision coefficient nl Dbar/4 != 0
census needed: a free amplitude solves every order; n-free amplitudes do not
hinge: J = 0 fails on the exact U_b arc, given the read inputs S1 (census), S2 (rows)
...: not finished (5 assertions, 28 theorems; resting 3 on sorry, 17 on assumptions)   [exit 0]

$ uv run chemlean --sorries <same file>
...: not finished (5 assertions, 28 theorems; resting 3 on sorry, 17 on assumptions)
  theorem 'the_row_forms_of_note_129'      (S2, read)
  theorem 'the_census_and_assembly'        (S1, read + open)
  each waiting for 'j_zero_is_incompatible_with_the_single_valued_side'
```

`uv run ruff check` reports only the repo-wide `E741` for the mathematical variable `l` (10
occurrences); `uv run ruff format --check` is clean. Only this leaf's `.md` and `.chem.py` were
written; no round-1/2/3 leaf, note, chemlean or other worktree was touched; nothing was committed.
