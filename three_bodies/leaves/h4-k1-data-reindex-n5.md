# H4 k1: the corrected S4a reindex `n -> n+5`, with the exponent read off the grading

Lemma `h4-k1-data-reindex-n5`, **second attack**. Kind: computation and bookkeeping. It serves S4a of
[r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) (sections 1(D), 4, 7, 8) and
the transfer [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md).
Program: [h4-k1-data-reindex-n5.chem.py](h4-k1-data-reindex-n5.chem.py).

## Status: proved-conditional; the exponents come from the grading and the chart, the constants from H1 and H2

The first attack computed the exponent correctly but bundled it with the inherited hypotheses H1 and H2,
so it reported the whole thing `proved-conditional` on them. This attack separates *how an exponent is
fixed* from *what value its constant takes*. The result is sharper about what is conditional:

* **(S) The `p`-exponent is read off the grading.** The clocked `p`-exponent of every contract row follows
  from the chart scalings of notes 183/184 and from the **grading** — an object of weight `a` is `p^a` times
  a chart function whose first partials are bounded on the arc. This grading is H1's content *apart from
  its d-freeness*: H1 adds that the bound on the chart function is `d`-free and fixes the tube, and neither
  addition is used to get the exponent. **No `d`-free constant and no H2 constant enters the `p`-exponent.**
  The reduced action rows `u_j`, `v`, `t_I` carry `a-5`; the worst row is `a-5`.
* **(R) The refutation of the old `p^(a-3)` holds modulo JOIN-Z6.** The order-six
  coefficient is the actual quadrupole's, and it is a **nonzero real-analytic function on a dense open
  subset** of the arc — not merely at the one point of
  [cart-s4a](h4-k1-data-cart-s4a.md) section 3. So `O(p^(a-3))` is false for the actual remainder on that
  set. This upgrades cart-s4a's single-point statement to a generic one.
* **(C) The reindex is forced and minimal.** `n -> n+5` is the least shift that reaches the contract's
  `p^n`: `n -> n+4` gives `p^(n-1)`, so the ratio `p^(n-1)/p^n = p^-1` diverges as `p -> 0`.
* **(D) The `d`-power is unchanged and the ledger survives.** The `C^9` Cauchy count is `d^-9` and is
  independent of the order, so `beta0 = 9`, `beta1 = 0`, and `b0 = 36`, `b1 = 0` survive the reindex. The
  count uses the chart tube of the transfer, whose radii are H2's direction (I); H2's constants enter only
  the size of `C_n`, not the exponent `9`.

What remains conditional is the **d-free constant** and the tube size (H1), and the **inverse chart** with
its constants and `Lambda` band (H2), plus the read joins JOIN-chart, JOIN-reduced, JOIN-Z6. The
conclusion of the lemma — the corrected S4a with its true `p`-power and `d`-power — takes the *shape* of
the `p`-exponent from the grading (H1 minus d-freeness) and the *shape* of the `d`-power from the chart
tube (H2's direction (I), whose radii shrink like `d`). H1 and H2 supply the *value* of `C_n` and the
domain on which the bound holds.

This leaf does **not** prove H1 or H2 and does **not** close S4a. `S4a-RESCUE` (a special two-power
cancellation in the actual H21 normal form) is not assumed; section 4 refutes it at leading order.

## 0. Sources, and what was read

Read in full for this attack:

* [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md), **read in full.** Sections 2 and 3 give the row table,
  the exact scalings, the `a-5` exponent, and the quadrupole sharpness; section 5 gives the corrected
  conditional transfer. Its counterexample family is the one made generic in section 4 below.
* [h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md), **read in full.** The exact Laurent form of `v` and its
  `Lambda`-derivative (its (1) to (3)).
* [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), **read in full.** Lemma 1 (the chart
  rows of a weighted field), the pointwise clock cancellation, the `C^9` Cauchy count, and the old
  `p^(n-3)`.
* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md), sections 0, 1, 4, 5, 7, 8,
  **read.** The S4a statement, `CL_W`, the `W^9 eps` bookkeeping, `n = N+27`, `b0 = beta0 + 27 beta1 + 27`,
  and the p0 ledger.
* [h21-equivariant-normal-form](h21-equivariant-normal-form.md), sections 1, 2, 3, **read.** The weights
  and the generators `G_6, ..., G_(n-1)`; used for the identification `Z_6 = -(Psi - A Psi)`.
* [h4-k1-data-beta0-ledger-reconcile](h4-k1-data-beta0-ledger-reconcile.md), **read in full.** The two
  meanings of `beta0`, and that the `d`-ledger is unchanged by a `p`-reindex.
* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md) and
  [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md), **read in full.** The two
  inherited hypotheses H1 and H2.
* Notes [183](../notes/183-b-polar-torque.md) (sections 1 and 2) and
  [184](../notes/184-b-polar-band.md) (lines 45 to 190), **read**; note 95, **read** through cart-s4a.

No outside paper is used. Cauchy on a polydisc, the chain rule in a chart, and holomorphic dependence of
ODE flows are textbook, **not looked up**. Every number in the program is an exact rational. No float run
is used. Only the two files named at the top were written.

## 1. The chart, the scalings, and the clock (readings)

Fix the masses and the family of note 183, so `K`, `rho`, `sigma`, `gamma` are mass constants and

    |L| = rho sqrt(K)/p,    Lambda = |Y' x V'| = p H,    H = |h|,
    C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H),    v = (C - sigma p)/p^2.                (1)

The contract chart is `(lambda, t, z)` with `z = (u_1, u_2, phi, v)` (note 184 section 3), and the two
action times are `t_B = -rho B/p^2 = tau/p^2` and `t_I = (I-1)/p^2`. The reduced action rows are

    u_j = b_j/p^2,    v = (C - sigma p)/p^2,    t_I = (I-1)/p^2,                    (2)

with `b = p^2 (u_1 i + u_2 g)` the inner eccentricity vector in the frame `(i,g)` and `I = sqrt(a)` the
inner semimajor axis. The scaled bracket is `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`, and the `chi` clock is

    c_chi = R^2/H = |Y'|^2/(p^3 Lambda).                                             (3)

Two exact facts about `C`, both used below. Substituting `|L|^2 = rho^2 K/p^2` and `H = Lambda/p`,

    C = rho (K - Lambda^2)/(2 Lambda) p^-1 - p/(2 rho Lambda),
    v = rho (K - Lambda^2)/(2 Lambda) p^-3 - (1/(2 rho Lambda) + sigma) p^-1.        (4)

And at fixed `|L|` and `p`, `C` is a function of `H` alone with

    dv/dLambda = C_H/p^3,    C_H = dC/dH = -(|L|^2-1)/(2 rho H^2) - rho/2 <= -rho/2.  (5)

The lower bound is unconditional for `|L| >= 1`, so `C_H` is bounded away from zero. On the arc
`sqrt(K)/2 <= Lambda <= 2 sqrt(K)` (cart-s4a (9)), so `|C_H| <= 5 rho/2` too: `C_H` is bounded above and
away from zero, `d`-free.

The readings in (1) to (3) — that the contract chart is note 183/184's, that `b_j = p^2 u_j`, that the
bracket has the factor `p/rho`, and that the clock is `|Y'|^2/(p^3 Lambda)` — are joined by reading
(**JOIN-chart**, section 7). They are not re-derived here. Equations (4) and the identity `dv/dLambda =
C_H/p^3` are exact and are checked in the program.

## 2. Lemma S: the clocked p-exponent is fixed by the grading

The one new observation of this attack is that the `p`-exponent is fixed by the grading, without needing
H1's d-free constant. Call an object **of weight `a`** on the arc a function `F = p^a f`, where `f` is a
fixed chart function whose first derivatives in `(q, u, Y', V')` are bounded on the arc (the bound may
depend on `d`; the `p`-exponent below does not). This is exactly the grading that note 183's construction
attaches to the order-`a` term, and it is H1's content apart from its d-freeness: the analytic content H1
adds is to make the bound on `f` *`d`-free* and to fix the tube, and neither addition is used to read off
the exponent.

**Lemma S.** Let `F` be of weight `a`. Its clocked chart rows `c_chi X_F f` are `O(p^(a+e_f))` with

| row `f` | physical exponent | clocked exponent `e_f` |
|---|---:|---:|
| inner (`lambda`) | `a` | `a-3` |
| outer (`tau`, `Lambda`, frame, `nu`, `theta`) | `a+1` | `a-2` |
| `t_B = tau/p^2` | `a-1` | `a-4` |
| `u_j = b_j/p^2` | `a-2` | `a-5` |
| `v = (C-sigma p)/p^2` | `a-2` | `a-5` |
| `t_I = (I-1)/p^2` | `a-2` | `a-5` |

The worst clocked exponent is `a-5`, attained on `u_j`, `v`, `t_I`.

**Proof.** Every row of `X_F` is a bracket `{f, F}_p`. The chart partials of `tau`, `Lambda`, the frame,
`nu`, `theta`, and the inner functions are bounded (cart-s4a section 1 and transfer Lemma 1), and the
first partials of `F = p^a f` are `O(p^a)` by the definition of weight. The clock (3) multiplies by
`O(p^-3)`. Row by row:

* **inner.** `{f,F}_in` has the inner partials of `f` (bounded) against `F`, so `O(p^a)`. Times `p^-3`:
  `a-3`.
* **outer.** `{f,F}_p = (p/rho){f,F}_out = O(p^{a+1})`. Times `p^-3`: `a-2`.
* **`t_B`.** `dtau/dt = O(p^{a+1})`, so `dt_B/dt = p^-2 O(p^{a+1}) = O(p^{a-1})`. Times `p^-3`: `a-4`.
* **`u_j`.** `db/dt = {b,F}_in = O(p^a)` (the frame rate contributes `b.(di/dt) = O(p^2)O(p^a) =
  O(p^{a+2})`, smaller). So `du_j/dt = p^-2 O(p^a) = O(p^{a-2})`. Times `p^-3`: `a-5`.
* **`v`.** By (5), `dv/dLambda = C_H/p^3`, and `dLambda/dt = (p/rho){Lambda,F}_out = O(p^{a+1})`
  (`{Lambda,F}_out` has the bounded partials of `Lambda` against the `O(p^a)` partials of `F`). So
  `dv/dt = C_H/p^3 O(p^{a+1}) = O(p^{a-2})`. Times `p^-3`: `a-5`. This is the chain
  `+1` (the outer bracket `p/rho`) `-1` (`dH/dLambda = 1/p`) `-2` (the division `v = (C-sigma p)/p^2`).
* **`t_I`.** `dI/dt = (1/(2I)) da/dt = O(p^a)`, so `dt_I/dt = p^-2 O(p^a) = O(p^{a-2})`. Times `p^-3`:
  `a-5`.

The minimum of the clocked exponents is `-5`. QED.

**What Lemma S does and does not say.** It fixes the `p`-exponent of every row from the chart scalings
and the grading. It does **not** assert a `d`-free constant (that is H1), nor that the object is nonzero
(that is section 4). Because the reduced action rows carry the most negative exponent, the whole
completed field is `O(p^{a-5})` whenever it is `O(p^(a-5))` row by row; the rows `a-4`, `a-3`, `a-2` are
smaller. In particular the old claim that the *whole* contract field is `O(p^(a-3))` is false already at
the level of the grading: the rows `u_j`, `v`, `t_I` are `p^(a-5)`, which is `p^-2` times the old
`p^(a-3)` bound, while the **unscaled inner chart functions** are only `p^(a-3)` (the scaled
`u_j = b_j/p^2` is `p^(a-5)`, as the table shows).

The program checks the table, that its least clocked exponent is `-5`, and that the chain `+1-1-2-3`
equals `-5`.

## 3. The `d`-power: the `C^9` Cauchy count is `d^-9`, order-independent

At a real chart point `x0` of the arc, the polydisc with radii `r0 d` in `tau` and `theta` and `r0` in the
rest lies in the chart tube, with `r0` `d`-free (transfer section 4). Cauchy for a multi-index with `i`
derivatives in the radius-`d` coordinates and `j` in the rest costs

    (i+j)! r0^(-(i+j)) d^-i <= 9! r0^-9 d^-9,    i + j <= 9.                          (6)

The parameter `p` is frozen, not a differentiation variable, so (6) changes no `p`-power: a row that is
`O(p^(a-5))` pointwise has `C^9` norm `<= C_a d^-9 p^(a-5)`. The `d`-power is exactly `9`: nine
derivatives, at most one `d^-1` each. The **order `a` enters only through the constant `C_a` and the
power of `p`, never through `d`** — so the contract's `d`-slope is `beta1 = 0` and its offset is
`beta0 = 9`, *for every order*. This is why the reindex in section 5 leaves the ledger untouched:

    B_n = beta0 + beta1 n = 9,    beta1 = 0.                                         (7)

The count does use the chart polydisc of the transfer, whose radii `~ d` are H2's direction (I) and its
constants; but H2's constants enter only the size of `C_a`, not the exponent `9`. Likewise H1 supplies
only the `d`-free constant `C_a` in front; the exponent `9` in `d` does not depend on it. What is
structural is the exponent, not the constant: nine derivatives cost at most one `d^-1` each on a tube
whose slow radii shrink like `d`.

## 4. The exponent `a-5` is attained: the actual quadrupole makes it generic

Lemma S gives the upper bound `a-5`. It is sharp, and the sharpness is a property of the **actual**
interaction, not of a countermodel. The order-six term of the H21 construction is `Z_6 = -(Psi - A Psi)`
(read from [h21](h21-equivariant-normal-form.md) section 3 and [cart-s4a](h4-k1-data-cart-s4a.md), the join
**JOIN-Z6**), whose leading part is `-p^6` times the oscillatory quadrupole. Expanding note 95's
interaction to second order in the inner position `q`,

    psi_6 = gamma/(2 |Y'|^3) (3 (N.q)^2 - q.q),    psi~ = 3 gamma cos^2(beta) cos(2s)/(4 |Y'|^3),    (8)

where the second form is its value on the circular inner orbit `q(s) = (cos s, sin s, 0)` with
`Y' = N(beta) = (cos beta, 0, sin beta)`, `|Y'| = 1`. This is cart-s4a section 3.1's regular arc point, a
real, diagonal-rotation-invariant point with `c = k.m = 0`, in the arc for small `d`.

Differentiating (8) in `beta` and using `dv/dLambda = C_H/p^3` and the clock (3),

    dLambda/dt = -(p^7/rho) d_beta psi~,    dv/dchi = c_chi dv/dt
               = (3 gamma C_H/(2 rho Lambda |Y'|)) cos beta sin beta cos(2s) · p + O(p^2).   (9)

The leading coefficient is a real-analytic function on the arc. Its prefactor `3 gamma C_H/(2 rho Lambda |Y'|)`
is nonzero because `gamma > 0`, `C_H <= -rho/2` (5), and `Lambda, |Y'| > 0`. The remaining factor is
`cos beta sin beta cos(2s)`, which vanishes only on the closed, nowhere-dense set
`{cos beta = 0} ∪ {sin beta = 0} ∪ {cos(2s) = 0}`. Hence the leading coefficient is **nonzero on a dense
open subset** of the arc (it equals `3 gamma C_H/(4 rho Lambda) ≠ 0` at `beta = pi/4`, `s = 0`, the point
cart-s4a uses, since `cos beta sin beta = 1/2` and `cos 2s = 1` there). On that set the clocked `v` row of
the actual order-six remainder is `p^1 = p^(a-5)` with a nonzero coefficient, and

    |actual p^(a-5)| / |old bound C p^(a-3)|  ~  |coefficient| p^-2  ->  infinity   as p -> 0.   (10)

So the clocked remainder of weight `a` is **not** `O(p^(a-3))`, on a dense open subset of the arc, for the
object `Z_6 = -(Psi - A Psi)` of the actual construction. No constant `C` repairs (10). This is the precise
obstruction: it is not the failure of an estimate (the first attack's `p^(a-5)` is attained), and it is not
a countermodel disjoint from the actual dynamics — the coefficient (9) is the actual quadrupole's, read
through JOIN-Z6. So `S4a-RESCUE` would have to cancel the leading coefficient of the actual `Z_6`, which
contradicts JOIN-Z6; it is not a question left open by the estimates. The only input it rests on is
JOIN-Z6, named below.

The program checks (8) and (9) in exact rational arithmetic on rational samples of
`(cos beta, sin beta, cos 2s)` with `cos^2 beta + sin^2 beta = 1`; checks that the coefficient is nonzero
exactly when `cos beta · sin beta · cos 2s ≠ 0`; and checks the divergence (10).

## 5. The reindex `n -> n+5`, forced and minimal, and the corrected S4a

The contract's S4a asks, at order `n`, for `eps = ||Z||_{C^9} <= C_n d^{-(beta0+beta1 n)} p^n`. By sections
2, 3 and 4 the order-`a` remainder satisfies, on the arc, at real points,

    ||Z_a||_{C^9} <= C_a d^-9 p^(a-5),   and equality of order holds on a dense open subset.    (11)

To reach the contract's `p^n` normalization the order must satisfy `a - 5 = n`, i.e. `a = n + 5`. The
corrected S4a is

    ||Z_(n+5)||_{C^9} <= C_n d^-9 p^n,    beta0 = 9,    beta1 = 0.                   (12)

**The shift is minimal.** `a = n+4` would need `p^(a-5) = p^(n-1) <= C p^n`, i.e. `p^-1 <= C`, false for
every constant as `p -> 0`; by (10) the actual row is `p^(n-1)`, so `n+4` fails. This is the sense in which
the reindex is *forced*: `n+5` is the least order that reaches `p^n`. The old reindex `n+3` (transfer
section 4) counted only the inner rows `a-3` and missed the reduced action rows; it is two powers short.

**The ledger is unchanged.** With (7), `beta0 = 9`, `beta1 = 0`, so the contract's
`b0 = beta0 + 27 beta1 + 27 = 36` and `b1 = beta1 = 0` are exactly as before. The correction is in the
powers of `p` only, so the `d`-ledger survives (beta0-ledger-reconcile section 5). The program checks (12)
for `n = 4, ..., 59`, the minimality, and the ledger.

## 6. What the correction does to the contract

This is what the reindex forces downstream. It does **not** close G2; it moves the open items.

* **(A), the near-identity chart change.** [cart-s4a](h4-k1-data-cart-s4a.md) section 3.3 and (9) here give
  the `v`-component of `Phi~_n - id` as `3 gamma C_H/(8 rho) p^4 + O(p^5) ≠ 0`. So the sup norm of
  `Phi~_n - id` is `~ p^4`, and the contract's **`||Phi~_n - id|| <= C p^6 d^-9` is FALSE**. The correct
  form has exponent `a = 4`: `||Phi~_n - id||_{C^9} <= C p^4 d^-9`. For fixed `d` this still tends to the
  identity; the threshold for "error `<= c r`" becomes `p <= c' (r d^9)^(1/4)` in place of
  `(r d^9)^(1/6)`.
* **(D), the CL_W bookkeeping.** `CL_W` uses `W = C_W p^-3 d^-3`, so `W^9 = p^-27 d^-27`. With the
  corrected S4a the `p`-power at order `a` is `p^(a-5)`, so to pair with `p^-27` and land on `p^N` the
  normal-form order must be `a = N + 32`, not the contract's literal `n = N + 27`. With `a = N+32` the
  `d`-power is `d^-9`, and the total is `d^-27 d^-9 = d^-36 = d^-b0` with `b0 = 36`, `b1 = 0`. So the
  conclusion of (D) — `C_N d^{-(b0+b1 N)} p^N`, `b0 = 36` — is **unchanged**; only the order the normal
  form must be computed to rises by `5` (by `2` relative to the old `n+3` reading). Since any fixed order
  is available (note 183), this is not an obstruction.
* **p0 ledger `P3`, `P4`.** `P3` (`W eps <= 1`) reads `C_n d^{-(beta0+beta1 n)-3} p^{n-3} <= 1`, which
  the contract notes is implied by `P4`. Its `p`-exponent `n-3` and its `d`-exponent
  `-(beta0+beta1 n)-3 = -12` are both unchanged. `P4` is `p <= c_N d^{b1 + b0/N} = c_N d^{36/N}`,
  unchanged because `b1 = beta1 = 0`.
* **`A6`/`P2`.** `p^4 <= c kappa_0 d^{b2}` comes from the graph transform's smallness (contract F4), not
  from the chart error, and is unchanged by the reindex. It keeps the same `4`, but for a different reason:
  not the chart error but the twist.
* **H41'/H44/H6.** The corrected (A) `p^4 d^-9` and the corrected S4a (12) leave H41' (B), (C), (D)
  intact with `b0 = 36`, and weaken only (A). So **H41' survives only in the corrected form** (A): every
  line that used `p^6` for the chart error is off by `p^-2`, and by (10) that re-basing is forced. Whether
  H44's tube entry and H6's `S4(EXCL)` still close on the corrected `p^4` is **not decided here** — their
  smallness budgets must be recomputed against `p^4` in place of `p^6`, and H6's weakest link (the uniform
  graph for `exp(-a/p^3) <= d <= d0`) is unaffected in form but its budget shrinks by `p^2`. This is the
  honest outcome of Strategy C: the contract's `p^6` chart error is false, and the corrected statement is
  `p^4 d^-9`; the H44/H6 thresholds on the corrected statement are left open.

The program checks that the order shift is exactly `+5`, that the chart-error exponent becomes `4`, and
that `b0 = 36`, `b1 = 0` are preserved.

## 7. Named sorries and joins made only by reading

The program names these; the `p`-exponent of section 2 does not rest on H1's d-free constant or on H2,
and the `d`-power of section 3 uses H2's tube radii: their `~ d` shape gives the exponent `9`, and their
constants only the size.

* **H1 (only the constant and the domain).** The `d`-free bound `|Z_a| <= C_a p^a |y|^-3` on the
  anisotropic Cartesian tube, with the derivative bounds and the centre-preserving flows, and its own
  R/N/S/J/O/D1 hypotheses and the unwritten S1/S2 repair. Open at its source. **Used here only for the
  value of `C_n` and the domain, not for any exponent.**
* **H2.** Direction (I) of the inverse outer Kepler chart on the arc tube, its constants, and its
  `Lambda` band. Its tube radii give the `d^-9` Cauchy count; its constants enter only the size of `C_n`,
  not the exponent. The forward direction is refuted and unused.
* **JOIN-chart.** The contract chart is note 183/184's `(u_j, v, t_I)` with `b_j = p^2 u_j`; the scaled
  bracket is `{F,G}_in + (p/rho){F,G}_out`; the clock is `|Y'|^2/(p^3 Lambda)`. Read, not re-derived.
* **JOIN-reduced.** Equivariance descends the rates to the reduced slice, and reality gives the real `C^9`
  bound from the complex derivatives at real points (cart-s4a section 5; reality-of-generators).
* **JOIN-Z6.** The identification `Z_6 = -(Psi - A Psi)` at leading order, so the coefficient (9) is the
  actual quadrupole's. Read from h21 section 3 and cart-s4a section 3, not re-derived here.

`S4a-RESCUE` is cited, not named as a sorry: section 4 refutes its premise at leading order on a dense open
set, so it cannot hold as a cancellation of the leading coefficient of the actual `Z_6`.

## 8. Checks

    uv run chemlean three_bodies/leaves/h4-k1-data-reindex-n5.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-reindex-n5.chem.py

The first prints the four lines above the `@main` and reports `not finished (13 theorems; resting 1 on
sorry)`. Twelve theorems pass on exact rationals: the derivative of `C`, the Laurent form of `v` and its
`Lambda`-derivative, the structural row table with least clocked exponent `-5`, the `+1-1-2-3` chain, the
quadrupole coefficient (8) and (9) with its exact zero set, the divergence (10), the minimality of `n+5`,
the `C^9` Cauchy count (6), the reindex and ledger (12), and the transport of section 6. The thirteenth is
the named `sorry` list. `--sorries` exits `0` and lists exactly H1, H2, JOIN-Z6, JOIN-chart and
JOIN-reduced. `uv run ruff check` and `uv run ruff format --check` both pass. No float run was used, and no
file other than this leaf's two owned files was edited.
