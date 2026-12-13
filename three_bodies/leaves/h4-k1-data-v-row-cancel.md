# H4 K1: the v-row does not cancel — the loss is the `p^-2` in `v`

Lemma `h4-k1-data-v-row-cancel`. Kind: refutation of the proposed rescue (Strategy A),
with the precise obstruction and the chart that does supply the claimed exponents.
Program: [h4-k1-data-v-row-cancel.chem.py](h4-k1-data-v-row-cancel.chem.py).

**Status: refuted.** The lemma asks to restore the contract's clocked `p^(n-3)` `v`-row by
showing that the two powers of `p` lost in the contract chart never occur in the ACTUAL H21
normal form, because the offending Laurent coefficients of the action `v` are functions of the
first integrals `(K, Lambda)` alone, hence `g_t`-invariant and in `ker{H0,.}`. (The `p`-exponent
`n-3` and the `d`-ledger exponent `beta0 = 9` are separate; section 7 shows the `d`-ledger is
untouched.) The claim is false. The two powers are real, they occur in the actual order-six
remainder, and they are exactly the `p^-2` in the definition `v = (C - sigma p)/p^2`.

Three statements are proved here.

1. **The invariance is the loss, not its removal.** `v` is a function of `Lambda` alone, so
   `{v, F}_p = (dv/dLambda) {Lambda, F}_p`, and `dv/dLambda` carries the nonzero `p^-3`
   coefficient `A'(Lambda) = -rho (K + Lambda^2)/(2 Lambda^2)`. A weight-`a` perturbation with
   a nonzero `Lambda`-row gives a `v`-row `p^(a-2)` unclocked, `p^(a-5)` clocked. Being in
   `ker{H0,.}` is the condition for **survival** under the fast average (`A x = x`), not for
   cancellation; only a zero-mean term is killed.
2. **The actual order-six remainder realises it, sorry-free.** The quadrupole
   `psi_6 = gamma (3 (N.q)^2 - q.q)/(2 |Y'|^3)` is derived here from the interaction by the
   multipole Taylor expansion, and its `beta`-derivative at the arc point is `-18 gamma/25`.
   Hence `{v, Z_6}_p` has a nonzero `p^4` coefficient and is `p^1` clocked, not `p^3`.
3. **The precise obstruction and the rescuing chart.** The loss is exactly the `p^-2` between
   the contract's scaled action `v` and the scalar action `C = sigma p + p^2 v`. In `C` the
   clocked row is `p^(a-3)` and the near-identity displacement is `p^6`, i.e. exactly the
   exponents the lemma names; in `v` they are `p^(a-5)` and `p^4`. So the exponents are a chart
   fact, not an analytic one, and the lemma's error is the coordinate scaling.

Nothing here weakens or widens a claim. No theorem is softened to obtain a pass.

## Sources, and whether they were read

* [h4-k1-data-v-laurent-firstintegral](h4-k1-data-v-laurent-firstintegral.md), **read in
  full.** Used for the Laurent form of `v`, its derivative, the chain rule
  `{v,F}_p = (dv/dLambda){Lambda,F}_p`, and the fact that the coefficients lie in `ker{H0,.}`.
  Its conclusion is re-derived here, not assumed.
* [h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md), **read in full.** Used for the exact `v`,
  `dv/dLambda`, the apsis bracket `{Lambda, W}_out = W_beta`, and `S4a-RESCUE`.
* [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md), **read in full.** Used for the contract chart,
  the row table, the order-six quadrupole and primitive, the `p^4` near-identity displacement,
  and the corrected ledger.
* [h4-k1-data-invariant-kernel](h4-k1-data-invariant-kernel.md), **read in full.** Used for the
  fast-average fixed-point statement and the invariant-kernel form of the same refutation.
* [h4-k1-data-quadrupole-v-coeff](h4-k1-data-quadrupole-v-coeff.md), **read in full.** Used for
  the generic `p^4` displacement and its non-vanishing.
* [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), **read in full.** Used for
  the row table and the clocked `p^(a-3)` claim the rescue was meant to restore, and for the
  fact that this table carries no `v` row.
* [r2-g1-h21-induction-and-p-analyticity](r2-g1-h21-induction-and-p-analyticity.md), **read in
  full.** Used for D1 to D4, the weight calculus, and `Z_6 = -(Psi - A Psi)`.
* [h21-equivariant-normal-form](h21-equivariant-normal-form.md), **read in full.** Used for the
  normal-form scheme, `Z_6 = -(Psi - <Psi>)`, the weights, and the zero-mean invariant.
* [h41-section-chart-uniform](h41-section-chart-uniform.md), **read in full.** Used for the
  S4a statement, the chart, and the interaction form
  `Psi = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R]` (section 3, quoting note 95).
* [h4-k1-data-beta0-ledger-reconcile](h4-k1-data-beta0-ledger-reconcile.md), **read in full.**
  Used for the `d`-bookkeeping `b0 = 36`, and the separation of the `p`-exponent from the
  `d`-exponent.
* Note 183, [183-b-polar-torque.md](../notes/183-b-polar-torque.md), **read in full.** Used for
  `C`, `v = (C - sigma p)/p^2`, the reduced system `phi' = v, v' = Lambda_inst X Y_1`, and the
  chart. Note 95, [95-b-forced-pair.md](../notes/95-b-forced-pair.md), **not read directly**;
  its interaction is quoted through `h41-section-chart-uniform` section 3, and the quoted form
  is what section 3 below expands. Nothing here rests on note 95 beyond that quoted form.

No outside paper is used. No float run is used; every number in the program is an exact
rational. Textbook facts used by name and not looked up: the chain rule for Poisson brackets,
differentiation of a rational function, Taylor expansion of `(1 + z)^(-1/2)`, and Fourier
averaging (extract the mode-zero coefficient).

## 0. The lemma, its hypotheses, and its two readings

The lemma: assume `v-laurent-firstintegral` and `invariant-kernel` plus D1 to D4. Then the
actual `v`-row of `X_{Z_n}` is `O(p^(n-3)|y|^-3)`, the clocked row is `O(p^(n-3)|y|^-1)`, and
hence `||Z_n||_{C^9} <= C_n p^(n-3) d^-9`, with `p`-exponent `n-3`, `d`-ledger exponent
`beta0 = 9`, and `beta1 = 0`.

The hypotheses. **v-laurent-firstintegral:** `v = A(Lambda) p^-3 + B(Lambda) p^-1` with
`A(Lambda) = rho(K-Lambda^2)/(2 Lambda)`, `B(Lambda) = -(1/(2 rho Lambda) + sigma)`, and
`Lambda = p H = |Y' x V'|`. **invariant-kernel:** `A`, `B` lie in `ker{H0,.}`; equivalently
they are `g_t`-invariant, because `{H0, Lambda} = 0` and `g_t` acts on the inner variables
only. **D1 to D4:** the data of `r2-g1-h21-induction-and-p-analyticity` section 0 — weights of
the interaction and the outer term, the bracket
`{F,G}_p = {F,G}_in + (p/rho){F,G}_out`, and the circle action.

**Two readings.** The statement is internally inconsistent, because the clock
`c = |Y'|^2/(p^3 Lambda)` carries `p^-3`, so an unclocked `p^(n-3)` would clock to `p^(n-6)`.
The two readings are:

* **Literal.** Take the unclocked claim at face value: the `v`-row is `O(p^(n-3))`. The truth is
  `O(p^(n-2))`, one power *smaller*, so this unclocked bound is **satisfied** (a smaller quantity
  is still `O(p^(n-3))`); the literal unclocked clause is true, and the refutation does not rest
  on it. (The lemma's own clocking is inconsistent here too: an unclocked `p^(n-3)` clocks to
  `p^(n-6)`, not to the stated `p^(n-3)`.)
* **Intended.** The unclocked `v`-row is `O(p^n)` (as good as the generic inner rows) and the
  clocked row `O(p^(n-3))`. The truth is clocked `O(p^(n-5))`: refuted by two powers.

The refutation below is of the intended (clocked) reading, which is the one the conclusion uses.
The program checks the exponent arithmetic for every weight
`a = 6 .. 79` (`the_chain_rule_loses_exactly_two_powers_in_v`).

## 1. The exact chain rule and the two-power count

Write `v = A(Lambda) p^-3 + B(Lambda) p^-1`. Differentiate in `Lambda`:

    dv/dLambda = A'(Lambda) p^-3 + B'(Lambda) p^-1,
    A'(Lambda) = -rho (K + Lambda^2)/(2 Lambda^2),   B'(Lambda) = 1/(2 rho Lambda^2).   (1)

For every `Lambda > 0` and `K, rho > 0`, `A'(Lambda) < 0`; it never vanishes. At the zero
`Lambda^2 = K` of `A` one has `A' = -rho != 0`. This is exact, with no estimate.

Because `v` factors through `Lambda`, the chain rule is an identity on phase space:

    {v, F}_p = (dv/dLambda) {Lambda, F}_p.                                            (2)

Let `F` have the H1 weight `|F| <= C_a p^a |y|^-3`. The Cartesian row table gives, for the
`Lambda`-row, `{Lambda, F}_p = O(p^(a+1) |y|^-3)`, and this order is attained in general.
Substituting (1), the leading term of (2) is `A'(Lambda) p^(a-2)`, with `A'(Lambda) != 0`:

    {v, F}_p = O(p^(a-2) |y|^-3).                                                     (3)

The clock multiplies by `c = |Y'|^2/(p^3 Lambda)` and changes `|y|^-3` into `|y|^-1`:

    c {v, F}_p = O(p^(a-5) |y|^-1).                                                   (4)

For `F = Z_n`, `a = n`, this is `p^(n-2)` unclocked and `p^(n-5)` clocked: the clocked `v`-row
has exponent `n-5`, two lower than the claimed `n-3`, so it is the larger (worse) quantity for
small `p`.

The point of the hypothesis is now visible. The coefficient in (3), `A'(Lambda)`, **is** a
function of the first integral `Lambda` alone — exactly the "offending Laurent coefficient" the
rescue names. It is nonzero, and it multiplies a generically nonzero `Lambda`-row. So the
invariance of the coefficient is what produces the `p^-3`, hence the two lost powers.

## 2. Why `invariant-kernel` does not cancel: a kernel element is a fixed point

The rescue reads "in `ker{H0,.}`" as "killed by the normal form". That is the wrong direction.
Let `A x = (1/2 pi) int_0^(2 pi) x o g_t dt` be the fast average over the circle action. Then
`A` is a projection onto `ker{H0,.}`: for `x` invariant, `A x = x`. A term is removed by the
normal form exactly when it is **zero-mean**. An invariant has only mode zero, so its average
equals itself and it **survives** in full. The program checks this on exact Fourier data
(`an_invariant_is_a_fixed_point_of_averaging_not_killed`): a mode-zero term is fixed, a
zero-mean term is killed.

So `invariant-kernel` is the condition for the coefficient to survive, not to cancel. The
rescue's success criterion — "the leading `v`-coefficient is shown to be exactly the killed
invariant monomial" — is self-contradictory: a monomial that is invariant is not killed. The
leading `v`-coefficient is indeed the invariant monomial `A'(Lambda)`, and that is why it is
retained and carries the two lost powers.

## 3. The quadrupole from the interaction (sorry-free)

The interaction, quoted from `h41-section-chart-uniform` section 3 (note 95),

    Psi = lambda [ alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R ],   R = |Y|,

expands in powers of `q/R`. Because `|Y + s q| = R (1 + 2 s (Y.q)/R^2 + s^2 q.q/R^2)^(1/2)`,
put `x = (Y.q)/R^2` and `w = q.q/R^2`. The Taylor expansion of the scalar factor is

    (1 + 2 s x + s^2 w)^(-1/2) = 1 - x s + (3 x^2 - w) s^2 / 2 + O(s^3).              (5)

The coefficients `1, -x, (3x^2-w)/2` solve `g^2 (1 + 2sx + s^2 w) = 1` to order `s^2`; the
program verifies the two defining equations in exact rationals at many `(x, w)`
(`the_multipole_taylor_coefficients_are_exact`).

Insert the two bodies. The `s^1` terms cancel: `-alpha beta (Y.q)/R^2 + beta alpha (Y.q)/R^2
= 0`, so there is no dipole. The `s^2` coefficient of `alpha g(beta s) + beta g(-alpha s)` is

    alpha beta (alpha + beta) (3 x^2 - w)/2 = alpha beta (alpha + beta)(3 (Y.q)^2 - R^2 q.q)/(2 R^4).

The program checks this identity exactly (`the_quadrupole_follows_from_the_interaction`).
Dividing by `R` and using `Y = R N`, `alpha + beta = 1`, `lambda alpha beta = gamma`, gives the
order-`q^2` part of `Psi`:

    Psi_6 = gamma (3 (N.q)^2 - q.q)/(2 R^3) = p^6 gamma (3 (N.q)^2 - q.q)/(2 |Y'|^3),   (6)

since `R^3 = |Y'|^3/p^6`. So `psi_6 = gamma (3 (N.q)^2 - q.q)/(2 |Y'|^3)`, the quadrupole
`h4-k1-data-quadrupole-v-coeff` and `r2-g1-h21-data-exact-weights` use. It is derived here, so
it is no longer a read join.

## 4. The actual order-six row: `p^4` unclocked, `p^1` clocked

Take the circular inner orbit `q(s) = (cos s, sin s, 0)`, the outer point
`Y' = N(beta) = (cos beta, 0, sin beta)`, `|Y'| = 1`, with `V'` chosen so that `Lambda` is in
the arc band. With `q.q = 1` and `N.q = cos beta cos s`, (6) gives
`psi_6 = gamma (3 cos^2 beta cos^2 s - 1)/2`, whose oscillatory part is

    psi~ = 3 gamma cos^2(beta) cos(2s) / 4.                                           (7)

At the apsis point `{Lambda, W}_out = W_beta` for a function `W(Y')`, so
`d_beta psi~ = -3 gamma cos(beta) sin(beta) cos(2s)/2`. At `(cos beta, sin beta) = (3/5, 4/5)`
and `s = 0`,

    d_beta psi~ = -18 gamma / 25.                                                     (8)

The order-six remainder is `Z_6 = -(Psi - <Psi>)`, so its leading term is `-p^6 psi~`. With
the outer bracket factor `p/rho` and (2),

    {Lambda, Z_6}_p = (p/rho)(-p^6)(d_beta psi~) = 18 gamma/(25 rho) p^7 + O(p^8),
    {v, Z_6}_p      = (dv/dLambda){Lambda, Z_6}_p
                    = -9 gamma (K + Lambda^2)/(25 Lambda^2) p^4 + O(p^5).               (9)

The `p^4` coefficient is nonzero and is a function of `Lambda` alone. After the clock
`c = 1/(p^3 Lambda)` (at `|Y'| = 1`),

    c {v, Z_6}_p = -9 gamma (K + Lambda^2)/(25 Lambda^3) p + O(p^2).                    (10)

So for `n = 6` the actual `v`-row is `p^4` unclocked and `p^1` clocked. The lemma wants `p^3`
(clocked, or literally unclocked). The unclocked actual exponent is one higher (`p^4` against
`p^3`), so the literal unclocked bound still holds; the clocked actual exponent is two lower
(`p^1` against `p^3`), so the clocked row is two powers larger and breaks the claimed bound. The
program checks (8), (9), (10) in exact rationals
(`the_actual_order_six_v_row_is_p_to_the_fourth`); the coefficient at
`gamma = K = Lambda = rho = 1` is `-27/25`.

The coefficient does not vanish asymptotically: `A'(Lambda) -> -rho/2` as `Lambda -> infinity`
at fixed `K`, and `A'(Lambda) = -rho != 0` at `Lambda^2 = K`. No arc point removes it. Since
the lemma is a single universally quantified claim over `n`, the order-six instance alone
refutes it; the same `p^-3` mechanism is present at every weight for which the `Lambda`-row of
`Z_n` is nonzero at leading order. The order-six instance is the first; the actual composite
near-identity map has the same `p^4` `v`-displacement at every `n >= 7`
(`h4-k1-data-cart-s4a` section 3.3).

## 5. The precise obstruction: the loss is the `p^-2` in `v`

The loss has a one-line cause, and it is not analytic. Let

    C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H) = sigma p + p^2 v,
    C = rho (K - Lambda^2)/(2 Lambda) p^-1 - p/(2 rho Lambda).                         (11)

On the family `C`, like `v`, is a function of `Lambda` alone, so the same chain rule applies:

    dC/dLambda = A'(Lambda) p^-1 + B'(Lambda) p,                                       (12)

with the **same** `A'(Lambda) != 0`, since `dv/dLambda = (dC/dLambda)/p^2`. The two rows are

    {C, F}_p = (dC/dLambda){Lambda, F}_p = O(p^a),     c {C, F}_p = O(p^(a-3)),         (13)
    {v, F}_p = (dv/dLambda){Lambda, F}_p = O(p^(a-2)), c {v, F}_p = O(p^(a-5)).         (14)

So the scalar action `C` has exactly the **claimed** clocked exponent `p^(a-3)`, matching the
generic inner rows, while the contract's scaled coordinate `v = (C - sigma p)/p^2` has
`p^(a-5)`. The two differ by exactly `p^-2`. The same holds for the near-identity map: the
`Lambda`-displacement is `p^(a+1)`, so

    Delta C = (dC/dLambda) Delta Lambda = O(p^a) = O(p^6) at a = 6,
    Delta v = (dv/dLambda) Delta Lambda = O(p^(a-2)) = O(p^4) at a = 6.                 (15)

The program checks (11) to (15) (`the_scalar_action_has_the_claimants_exponent`,
`the_actual_order_six_v_row_is_p_to_the_fourth`): the `C`-row is `p^2` times the `v`-row as a
Laurent polynomial, the `C`-row coefficient at `p^6` equals the `v`-row coefficient at `p^4`,
and `dC/dLambda = p^2 dv/dLambda` identically.

**This is the precise obstruction, and the rescuing chart.** The clocked row and the
near-identity displacement in the scalar action `C` (equivalently in the centered action
`p^2 v = C - sigma p`) are `p^(a-3)` and `p^6`, exactly the exponents the lemma names; they
become `p^(a-5)` and `p^4` only after the `p^-2` rescaling to `v`. So the lemma's failure is a
coordinate-scaling fact, independent of the structure of any `Z_n`. No invariance argument can
remove it, because the `p^-2` sits in the definition of the coordinate itself, not in `Z_n`.
This is the "identify a different reduced action chart" branch of `S4a-RESCUE`, made explicit:
the chart is `C` (or `C - sigma p`).

What is **not** shown here: that the downstream contract (`note 183`'s reduced system
`phi' = v, v' = Lambda_inst X Y_1`, and so `note 184`, H6, H7) can be re-expressed in `C` or in
`p^2 v` with all its estimates carried over. As written, the contract's chart uses `v`
(`h41-section-chart-uniform` section 1, `z = (u_1, u_2, phi, v)`), so its `p^(n-3)` clause
fails and its correct `p`-exponent is `n-5`. Re-expressing the downstream in the centered
action is the remaining task of the other branch, and is not the lemma's Strategy A.

## 6. The inference fails on an explicit countermodel (no read input)

Section 4 uses the physical quadrupole. The inference itself — that the stated hypotheses
imply the conclusion — fails without it, on a model that satisfies every hypothesis the rescue
names. Let `Q = Y'.Y'` and, for `a >= 6`,

    F_a = p^a (q.Y') Q^-2.                                                            (16)

On the real tube `|q.Y'| <= |q| |Y'|` and `Q = |Y'|^2`, so `|F_a| <= C p^a |y|^-3`: it has the
H1 weight. It is holomorphic on the relative tube, real at real points, and invariant under
every simultaneous spatial rotation of `(q, u, Y', V')`. Put `G_a = F_a - A F_a`. Then `G_a` is
zero-mean, real, rotation-invariant, and has the H1 weight. At a circular inner orbit the
average of `q` is zero, so `G_a = F_a` there. At the apsis point `Y' = (r,0,0)`, `V' = (0,w,0)`,
`q = (0,1,0)`, `Lambda = r w`, direct differentiation gives

    {Lambda, F_a}_p = -(1/rho) p^(a+1) r^-3,
    {v, F_a}_p      = (K + Lambda^2)/(2 Lambda^2 r^3) p^(a-2)
                      - 1/(2 rho^2 Lambda^2 r^3) p^a.                                 (17)

The leading coefficient of the `v`-row is strictly positive. Dividing (17) by the claimed
bound `C p^(a-3)` produces a nonzero multiple of `p^-2` as `p -> 0`; no constant repairs it.
So the weighted holomorphic estimate, reality, diagonal-rotation invariance, zero mean, and
the invariance of the `v` coefficients do **not** imply the lemma's conclusion. The program
checks (17) and the `p^-2` ratio (`the_countermodel_refutes_the_inference`).

The countermodel is not asserted to be the actual H21 remainder. It shows the inference is
invalid; section 4 shows the actual remainder realises the loss too.

## 7. Consequence for the parent

The refutation is carried through with no weakening. Its two parts differ in what they rest
on: the refutation of the inference (sections 1, 2, 5 and 6) uses no read input; the
realisation in the actual remainder (section 4) rests on the read identification `J4` and the
apsis relation `J5`, neither of which is proved here.

* **S4a is not rescued by Strategy A.** The `p^(n-3)` `C^9` bound and the `p^6` near-identity
  bound are not established by the invariance route. The correct conditional conclusions in the
  contract's `v`-chart remain those of `h4-k1-data-cart-s4a`: `||Z_n||_{C^9} <= C_n d^-9 p^(n-5)`,
  `||Z_(n+5)||_{C^9} <= C_n d^-9 p^n`, and `||Phi~_n - id||_{C^9} <= C p^4 d^-9`. The reindex is
  `n+5`, not `n+3`.
* **The `d`-ledger survives.** The `d`-exponent `beta0 = 9` is the Cauchy count of nine
  derivatives and is independent of the field's `p`-power. With `beta1 = 0` the ledger
  `b0 = beta0 + 27 beta1 + 27 = 36` is unchanged by the `p`-exponent correction. This is
  arithmetic, not a closure of S4a; `h4-k1-data-beta0-ledger-reconcile` records the corrected
  reindex `n = N + 32`.
* **The obstruction is exactly the `v`-rescaling, and the fix is the scalar action.** The
  clocked row and the near-identity displacement in `C` (or `C - sigma p`) are `p^(n-3)` and
  `p^6`, as shown in section 5. So the exponents the lemma names are correct for the action,
  and the deficit is the coordinate scaling. Whether the downstream H6/H7 estimates can be
  moved to the centered action is open.
* **G1, G2, H6, H7 remain open.** The rescue was the named obligation `S4a-RESCUE` of
  `h4-k1-data-angle-s4a`; the invariance branch is not discharged, and the chart branch is
  identified here (section 5) but not carried downstream.

## 8. Joins made only by reading, and named sorries

Joins that no program checks:

* **J1.** The parent's contract coordinate `v` is note 183's `v = (C - sigma p)/p^2` with `C`
  as in (11), and `|L|` is the family-fixed total spin, so `p` is constant on the family. Read
  from note 183 and the S4a leaves.
* **J2.** `Lambda = p H = |Y' x V'|` is a first integral of the fast inner flow `g_t` (which
  fixes `Y', V'`) and of the outer Kepler flow, so `{H0, Lambda} = 0`. Read from note 183 and
  the outer-chart leaf.
* **J3.** The scaled bracket `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`, so
  `{Lambda, F}_p = O(p^(a+1)|y|^-3)` for `|F| <= C_a p^a |y|^-3`. Read from note 183 and the
  h21 data leaves. The chain rules (2) and (12) are exact given this convention.
* **J4.** That the interaction `Psi` is the form quoted in section 3 (note 95), and that
  `Z_6 = -(Psi - <Psi>)` is the actual H21 remainder at weight six, are read from note 95
  (through `h41-section-chart-uniform` section 3) and the h21 leaf. This is the one program
  `sorry`, `NF-AND-INTERACTION`. The multipole expansion of the quoted `Psi` is re-derived in
  section 3 and checked in the program, so it is no longer part of the read input; the algebra
  of sections 1, 2, 3, 5, 6 does not depend on the remaining identification, and only the
  "actual normal form" reading of section 4 does.
* **J5.** The apsis relation `{Lambda, W}_out = W_beta` for `W = W(Y')`, used in section 4 to
  turn the outer `Lambda`-row into a `beta`-derivative. Read from `h4-k1-data-cart-s4a` section
  3.1 and `h4-k1-data-angle-s4a`. Verified by hand; it is not separately checked by a program.

The program has exactly one `sorry`, `NF-AND-INTERACTION` (join J4). Everything else — the
Laurent forms and derivatives, the nonvanishing leading derivative, the multipole Taylor
equations, the quadrupole from the interaction, the oscillatory part and its `beta`-derivative,
the two-power count, the averaging fact, the order-six `p^4` row, the `C`-row and the `p^-2`
relation, the failure ratio, and the countermodel — is checked in exact arithmetic or proved in
sections 1 to 6. There is no `sorry` in the refutation of the inference (section 6).

## 9. Checks

    uv run chemlean three_bodies/leaves/h4-k1-data-v-row-cancel.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-v-row-cancel.chem.py

The first prints

    v Laurent form: {-3: Fraction(1, 2), -1: Fraction(-1, 2)}
    C Laurent form: {-1: Fraction(1, 2), 1: Fraction(-1, 2)}
    v-row p^4 coefficient: -27/25
    C-row p^6 coefficient: -27/25
    invariance does not cancel; the loss is the p^-2 in v

and reports `not finished (13 theorems; resting 1 on sorry)`. Twelve theorems pass on exact
rationals. The thirteenth lists the one named `sorry`, `NF-AND-INTERACTION`. `uv run ruff
check` and `uv run ruff format --check` pass on the program. No float run was used. No file
other than this leaf's two owned files was written; no commit was made.
