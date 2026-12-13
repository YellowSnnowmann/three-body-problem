# h4-k1-data-contract-correct: the contract re-based on the corrected S4a

Lemma `h4-k1-data-contract-correct`. Kind: reduction and recomputation. It serves S4a of
[r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) (sections 1(D), 3, 4,
7, 8), and carries the refutation of
[h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md),
[h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md) and
[h4-k1-data-v-laurent-firstintegral](h4-k1-data-v-laurent-firstintegral.md) through to its
consequences. Program: [h4-k1-data-contract-correct.chem.py](h4-k1-data-contract-correct.chem.py).

**Status: proved-conditional on the named joins of section 11. Not strictly closed.** The `p^6`
chart clause is false and is withdrawn; the corrected statement is **S4a'** (section 4). The
refutation is now **derived** in this leaf from note 95's interaction (section 3), not cited.
Of the downstream items, only the `b0` ledger is recomputed as an exact consequence of the
refutation (section 5); the other two do **not** follow from it and are re-attributed here:

* **REM_C8's `d`-power is not a consequence of the `p^4` displacement** (section 6). The previous
  attempt quoted the **centred-chart** value `(a_R, B_R) = (4, 19/2)` under the contract's name,
  but the contract's REM_C8 is the `C^8` version of (C0) in the physical `t_B` chart, whose `C^0`
  bound carries a `p^3 d^(-1/2)` frame term as well as the `p^4/d` term. So `a_R = 4` is a
  statement about the `p^4/d` term and about the centred chart, and the contract's `d`-power is
  left open, not re-based.
* **KAPPA_o1's `a_o = 4` is a reading of note 184** (section 7), not a consequence of the `p^4`
  displacement; the displacement is a slow-coordinate `p^4`, while `o(1)` is an eigen-data
  correction at the fixed point.

The two solid consequences are that the **field clause** reindexes to `n+5` and that the `d`-ledger
`b0 = 36`, `b1 = 0` is untouched (section 5). H41, H44, H6 (section 9) remain open.

## 0. What this attack does beyond the previous one

The previous attempt (same file name) reduced S4a to S4a' and recomputed REM_C8, KAPPA_o1 and the
`b0` ledger, but it **cited** the refutation from the sibling leaves. This attack:

1. **Derives the refutation inside the leaf** from note 95's interaction: the quadrupole, its
   circular oscillation and its `beta`-derivative, the order-six `Lambda`-row, the `p^4` `v`-row,
   the generic non-vanishing of the leading coefficient, and the two-power loss as a **forced**
   identity (sections 3.1 to 3.5). The algebra is checked in exact rationals.
2. **Separates what the refutation proves from what it does not.** `b0 = 36` follows (pure
   `d`-arithmetic). REM_C8 and KAPPA_o1 do **not** follow and are re-attributed to their real
   sources (sections 6, 7); the previous attempt's REM_C8 rebasing is corrected.
3. **Names the precise obstruction to strict closure** (section 10): `beta0 = 9` is only an upper
   bound from the inherited inverse chart H2, and the `p^4` needs the inherited induction H1 and
   the normal-form identification of section 11. None is closed inside this leaf.

## 1. Sources, read and quoted

Read in full for this attack:

* [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md): the contract-chart rows, the physical-time table,
  the `a-5` clocked order, the exact quadrupole counterexample, and the corrected ledger.
* [h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md): the exact Laurent form of `v`, `dv/dLambda`, the
  `a-5` and `p^4` orders, and the `S4a-RESCUE` obligation it left open.
* [h4-k1-data-v-laurent-firstintegral](h4-k1-data-v-laurent-firstintegral.md): the valuation law
  `val({v,F}_p) = val({Lambda,F}_p) - 3` and the equivalence of a rescue to a two-order vanishing.
* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md), sections 0 to 9: the
  S4a statement, `CL_W`, `W = C_W p^-3 d^-3`, `W^9 eps`, `n = N + 27`, `b0 = beta0 + 27 beta1 + 27`,
  the (C0) hand bound, and the p0 ledger.
* [h41-section-chart-uniform](h41-section-chart-uniform.md), sections 2, 3, 5, 6: the chart, the arc
  control, and what S4a must give.
* [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md), section 6, and
  [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md), sections 1 to 4: the **centred** REM_C8 and
  the chart dichotomy (the physical chart is valid only for `4 p^4 Theta <= d`).
* [h4-k1-data-beta0-ledger-reconcile](h4-k1-data-beta0-ledger-reconcile.md): the two meanings of
  `beta0` and the ledger arithmetic.
* [H-ROUND3.md](H-ROUND3.md), sections k1 and k3: the round-3 verdicts, including the chart
  re-basing of the contract's C0/REM_C8 and the audit of the `p^(n-3)` claim.
* Notes read: [95](../notes/95-b-forced-pair.md) section 1 (the interaction `Psi` and the frame);
  [183](../notes/183-b-polar-torque.md) sections 1 and 2 (the reduced action `v`, the normal form,
  the chi clock); [184](../notes/184-b-polar-band.md) section 3 (the chart, the eigenvalues).

Quoted only (nothing here rests on them beyond the named join): notes 52, 89, 100, 185, 186, 187,
and the h21 leaves in full. No outside paper is used. No float run is used; every number below is
an exact rational or an exponent. Cauchy on a polydisc, the chain rule in a chart, and the
holomorphic dependence of ODE flows are textbook, not looked up.

## 2. Setup: the chart, the reduced action, the grading

Fix the masses as in notes 95 and 183: `alpha, beta` are the inner mass fractions with `alpha != beta`,
`nu = alpha beta`, `gamma` the third mass in units of the pair, `K = 1 + gamma`, `rho = gamma/(K nu)`,
`lambda = gamma/nu`. Fix the family `|L| = rho sqrt(K)/p`, and put

    Lambda = |Y' x V'| = p H,     H = |h|,
    C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H),     v = (C - sigma p)/p^2,

with `Y' = p^2 Y` the scaled outer coordinate. The contract chart is `(lambda, theta, t, z)` with
`z = (u_1, u_2, phi, v)` and `u_j = b_j/p^2`, `t_I = (I-1)/p^2` (note 184 section 3). The scaled
bracket is `{F,G}_p = {F,G}_in + (p/rho){F,G}_out` and the chi clock is `dchi/dt = H/R^2 =
Lambda p^3/|Y'|^2` (READ, JOIN JC).

Because `|L|^2 = rho^2 K/p^2` and `H = Lambda/p`, the exact Laurent form is

    v = rho(K - Lambda^2)/(2 Lambda) p^-3 - (1/(2 rho Lambda) + sigma) p^-1,                (2.1)

and at fixed `|L|` and `p`, `C` is a function of `Lambda` alone with

    dv/dLambda = C_H/p^3,     C_H = -(|L|^2 - 1)/(2 rho H^2) - rho/2 <= -rho/2.             (2.2)

The lower bound is unconditional for `|L| >= 1`. This is checked exactly (the two theorems
`the_reduced_action_is_the_laurent_function_of_Lambda` and `dv_dLambda_carries_the_nonzero_coefficient`).

An object is of **weight `a`** if it is `p^a` times a chart function whose chart partials are
bounded on the arc. This is the grading of note 183's construction. Two rows follow at once and are
the source of everything below:

    the Lambda-row of a weight-a object F is   {Lambda, F}_p = O(p^(a+1));                    (2.3)
    the v-row is {v, F}_p = (C_H/p^3){Lambda, F}_p = O(p^(a-2)),                              (2.4)

with the same constant, because (2.2) is exact. The clock (JC) multiplies every row by
`O(p^-3)`, giving the clocked exponents `a-2` (outer rows), `a-3` (inner rows) and `a-5`
(the reduced-action rows `u_j, v, t_I`). Since `a-5 < a-3 < a-2`, the reduced-action rows
**dominate** the supremum for `p < 1`:

    ||Z_a||_{C^9} <= C_a d^-9 p^(a-5).                                                       (2.5)

Here `d^-9` is a **loose** count, not the sharp exponent: nine derivative slots, each charged at
most `d^-1`. Only the `theta` and `t` directions have a polydisc radius of order `d`; the other
seven coordinates have order-one radii, so the sharp relative count is `d^-2`, and
`d^-2 <= d^-9` for `d < 1`. The nine-slot bound is the safe upper bound inherited from H2
(sections 4 and 10); no step below needs it sharp.

## 3. The refutation, derived

### 3.1 The quadrupole of note 95's interaction

Note 95 gives `Psi = lambda[alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R]`, with `q` the inner
separation, `Y` the third body relative to the pair centre, `R = |Y|`. Expanding one inverse
distance to second order in a direction `d`,

    1/|Y + eps d| = (1/R)[1 - (d.Y)eps/R^2 + (3(d.Y)^2 - |d|^2 R^2)eps^2/(2 R^4) + O(eps^3)].

The program checks this **without a square root**: squaring the truncation reproduces the `eps^0`,
`eps^1`, `eps^2` coefficients of `1/|Y + eps d|^2 = 1/(S + 2A eps + D eps^2)`, `S = R^2`, `A = Y.d`,
`D = d.d` (`the_interaction_truncation_is_exact_to_the_quadrupole`). Applying it to the two
directions `beta q` and `-alpha q` and recombining with weights `alpha, beta`:

* the `eps^1` coefficient is `alpha(-beta) + beta(alpha) = 0`: the **dipole cancels** (the
  centre-of-mass cancellation of note 95);
* the `eps^2` coefficient is `(alpha beta^2 + beta alpha^2)(3(q.Y)^2 - |q|^2 R^2)/(2 R^5)
  = nu(3(N.q)^2 - |q|^2)/(2 R^3)`, `N = Y/R`.

Each check is exact (`the_dipole_of_the_interaction_cancels`, `the_quadrupole_coefficient_is_nu`).
Multiplying by `lambda` and using `lambda nu = gamma`:

    Psi = gamma(3(N.q)^2 - |q|^2)/(2 R^3) + O(r^3/R^4) = p^6 psi_6 + ...,                     (3.1)
    psi_6 = gamma(3(N.q)^2 - |q|^2)/(2 |Y'|^3).                                              (3.2)

The `p^6` is the scaling `Y' = p^2 Y`, `R = |Y'|/p^2` (JOIN JQ). This is the quadrupole
`h4-k1-data-v-laurent-firstintegral` derived; here it is re-derived.

### 3.2 The oscillatory part and its derivative

On the circular inner orbit `q(s) = (cos s, sin s, 0)` and `Y' = N(beta) = (cos beta, 0, sin beta)`,
`|Y'| = 1`, (3.2) gives `psi_6 = gamma(3 cos^2 beta cos^2 s - 1)/2`. Its fast mean over `s` is
`gamma(3 cos^2 beta/2 - 1)/2`, so the oscillatory part is

    psi~ = psi_6 - mean = 3 gamma cos^2(beta) (2 cos^2 s - 1)/4 = 3 gamma cos^2(beta) cos(2s)/4. (3.3)

Differentiating in `beta` (using `d_beta cos beta = -sin beta`):

    d_beta psi~ = -(3 gamma/2) cos(beta) sin(beta) cos(2s).                                   (3.4)

Both are checked at exact rational points of the unit circle
(`the_circular_oscillation_and_its_beta_derivative`). At `beta = pi/4`, `s = 0`, (3.4) is `-3 gamma/4`.

### 3.3 The order-six Lambda-row and v-row

The order-six generator of the H21 construction is `Z_6 = -(Psi - <Psi>)` at leading order, so
`Z_6 = -p^6 psi~ + O(p^8)` (READ, JOIN JQ). The outer bracket obeys `{Lambda, W}_out = W_beta`
(READ, JOIN JQ). Hence

    {Lambda, Z_6}_p = (p/rho) d_beta(-p^6 psi~) = -(p^7/rho) d_beta psi~.                     (3.5)

At `beta = pi/4`, `s = 0`, (3.4) gives `d_beta psi~ = -3 gamma/4`, so

    {Lambda, Z_6}_p = (3 gamma/(4 rho)) p^7 + O(p^8).                                         (3.6)

The chain rule (2.2) then gives the reduced-action row

    {v, Z_6}_p = (C_H/p^3)(3 gamma/(4 rho)) p^7 = (3 gamma C_H/(4 rho)) p^4 + O(p^5).          (3.7)

The primitive `G_6 = P Z_6` (`P` the **fast-angle** primitive of note 52, not the chi clock) has
`Lambda`-row `{Lambda, G_6}_p = (3 gamma/(4 rho)) cos(beta) sin(beta) sin(2s) p^7`, which peaks at
`beta = s = pi/4` with value `3 gamma/(8 rho) p^7` — half the remainder row's peak `3 gamma/(4 rho) p^7`
at `beta = pi/4, s = 0` (the primitive of `cos(2s)` is `sin(2s)/2`, and the two rows are read at their
own maximisers, where `sin(2s) = 1` and `cos(2s) = 1` respectively). So its time-one map **halves**
the leading coefficient, and the **chart-change displacement** of `v` is

    Delta v = (3 gamma C_H/(8 rho)) p^4 + O(p^5),     |Delta v| >= (3 gamma/16) p^4 - O(p^5).  (3.8)

These are checked exactly (`the_order_six_lambda_row_is_p_seven`, `the_order_six_v_row_is_p_four`).

### 3.4 The `p^6` clause is false

From (3.8), `||Phi~_n - id|| >= (3 gamma/16) p^4 - O(p^5)`, and its ratio to any `p^6` bound is
`(3 gamma/16) p^-2 (1 - o(1)) -> infinity` as `p -> 0`. So

    ||Phi~_n - id||_{C^9} <= C p^6 d^-9  is FALSE for the actual H21 normal form.             (3.9)

The same holds for the inverse map, whose leading displacement is the negative of (3.8), and for
every later generator, which starts at weight seven and contributes `O(p^5)` or smaller
(`the_p_six_chart_bound_is_false`).

### 3.5 The two powers are forced, not estimated

The previous leaves prove this; the argument is stated here so the branch is self-contained.

**Lemma (forced exponent).** Let `F` be of weight `a` with `{Lambda, F}_p = O(p^(a+1))` and leading
coefficient not vanishing to higher order. Then `{v, F}_p = (C_H/p^3){Lambda, F}_p` has order
exactly `a-2`, unless `{Lambda, F}_p` vanishes to two higher orders.

**Proof.** (2.2) is an exact identity on the arc: `dv/dLambda = C_H/p^3` with `C_H <= -rho/2 != 0`
and `C_H` bounded above. So the two row orders differ by exactly three in `p`, and the leading
coefficient `C_H` times the leading coefficient of `{Lambda, F}_p` is nonzero. Averaging over the
fast angle acts on the map, not on the identity (2.2); since `v` is defined with a `p^-2` and `C` is
a function of `Lambda`, the factor `p^-3` of `dv/dLambda` is a property of the chart, not of any
estimate. `S4a-RESCUE` would need `{Lambda, Z_6}_p = O(p^9)` (two orders beyond (3.6)); the actual
row is `O(p^7)`. `[]`

This is checked structurally (`the_reduced_action_rows_dominate_the_sup`,
`the_reindex_n_plus_five_is_minimal`) and it is the reason the previous attempt's "invariance
argument" removes the rescue rather than supplying it: `ker{H0, .}`, the fast first integrals, are
the fixed points of the fast average, and the normal form retains its mean part, so the invariant
coefficient is exactly the part that drags the row down.

## 4. The corrected statement S4a'

For every `n` there are `C_n` and a `p0` free of `d` such that, on the arc tube, at real points,

    S4a'.  ||Z_(n+5)||_{C^9} <= C_n d^-9 p^n,     ||Phi~_n - id||_{C^9} <= C p^4 d^-9,
           beta0 = beta0' = 9,   beta1 = 0.                                                    (4.1)

In (4.1) the `d^-9` is a **loose** Cauchy count, not the sharp exponent. Nine derivative slots are
charged at most `d^-1` each. But only the `theta` and `t` directions have polydisc radius of order
`d`; the other seven coordinates have order-one radii. So the sharp relative count is `d^-2`, and
`d^-2 <= d^-9` for `d < 1`: the nine-slot `d^-9` is the safe upper bound inherited from H2
(section 10), and `beta0 = 9` is the corresponding **upper bound** on the `d`-exponent, not its
value. It is independent of the `p`-power, so the same bound serves every order in the contract's
arithmetic. The two changes from the contract as written are the internal order `n+5` (not
`n+3`) and the displacement `p^4` (not `p^6`).

## 5. The b0 ledger survives (proved)

The contract's (D) uses `eps = ||Z||_{C^9}` at order `n`, multiplies by `W^9 = (C_W p^-3 d^-3)^9`,
and reindexes. With the corrected field bound (2.5) the weight-`a` field is `C_a d^-9 p^(a-5)`, so

    W^9 eps = C_W^9 p^-27 d^-27 * C_a d^-9 p^(a-5) = C d^-36 p^(a-32).                        (5.1)

With `a = N + 32` this is `C_N d^-36 p^N`, so `b0 = 36`, `b1 = 0`, and the weight-level order is
`a = N + 32`. In the contract's `p^n` normalization (`Z_(n+5)` at order `n`) the order is
`n = a - 5 = N + 27`, the contract's own line. So (D), and the ledger entries

    b0 = beta0 + 27 beta1 + 27 = 9 + 0 + 27 = 36,   b1 = 0,
    P3: p <= c d^(12/(n-3)),   P4: p <= c_N d^(36/N),                                         (5.2)

are unchanged **as written** once `beta0 = 9` is read as H2's upper bound (section 4): the honest
range is `28 <= b0 <= 36`, and `36` is the safe end, because for `d < 1` a larger `b0` gives the
weaker `d`-bound (`d^-b0 <= d^-36`). `b0` is used this way in (D), so taking `36` weakens nothing
that is actually proved. The only thing that moved is the internal averaging order, from
`N + 27` to `N + 32`; since the order is free and enters no `d`, this is invisible downstream. This
is checked exactly (`the_b0_ledger_survives_the_reindex`,
`the_d_exponent_is_a_loose_upper_bound`). This is the **one** consequence of the
refutation that is solid: the `d`-bookkeeping never sees the `p`-power, only `beta0 = 9`,
`beta1 = 0`, `P = D = 3`, `K = 9`.

## 6. REM_C8: what follows and what does not — a correction

The previous attempt rebased REM_C8 to `(a_R, B_R) = (4, 19/2)`. **That is the centred-chart value,
quoted under the contract's name, and it does not follow from the `p^4` displacement.** Here is the
honest position.

The contract's REM_C8 is the `C^8(t)` version of its (C0), the hand-proved `C^0` bound

    |Rem| <= C Omega_0(t_B)(p^3 d^(-1/2) + p^4/d)   for 4 C_B p^4 <= d,                       (6.1)

(contract section 3). Its two terms have **different** `(p-power, d-power)` pairs: the section-frame
term `p^3 d^(-1/2)` and the outer-binding-drift term `p^4/d`. As a single `(a_R, B_R)` bound the
`C^8` version must dominate both, so in the physical chart the `p`-power is `4` only for the
`p^4/d` term; the `p^3` frame term is not of that form. `a_R = 4` is therefore a statement about
the `p^4/d` term, not a theorem about REM_C8.

What **is** independent: the `chart-split` leaf ([r3-k3-twist-chart-split](r3-k3-twist-chart-split.md)
section 1(c)) derives the physical-chart identity

    p^3 T = 2 pi Omega_0(t_B) (1 + x)^(3/2)(1 + r_T),   x = p^4 Theta/D ~ p^4/d,  ||r_T|| <= C p^4, (6.2)

so the **attained** leading relative term of `Rem` in the physical chart is `(3/2) x ~ p^4/d`,
i.e. a `p^4` term with `d`-power `d^-1` relative to `Omega_0`, and the chart is valid only for
`4 p^4 Theta <= d` (section 4 there). Below that, the physical chart is not a chart on the centred
band, and one must use the **centred** chart: there `Rem = 2 pi Omega~ R` with
`||R||_{C^8(j,z)} <= C p^4`, eight `t`-derivatives cost `d^-8` and `Omega~ <= C d^(-3/2)`, giving

    ||Rem||_{C^8(t)} <= C p^4 d^(-19/2):   a_R = 4,   B_R = 19/2,   for every d.              (6.3)

So `a_R = 4` holds in **both** charts but for two different reasons, and the previous attempt's
`(4, 19/2)` is (6.3), the centred value. This leaf records (6.3) as the centred REM_C8 and leaves
the contract's physical REM_C8 `d`-power **open**, pending the reconciliation of the `p^3 d^(-1/2)`
term of (6.1) that round 3 raises ([H-ROUND3.md](H-ROUND3.md) section k3 calls the first-pass claim
"`p^3 d^(-1/2)` is a term in `T`" into question). The arithmetic of `3/2 + 8 = 19/2` and the chart
range condition are checked (`rem_c8_is_p_four_in_both_charts`).

This is a genuine **carry-through** of the refutation that the previous attempt got wrong: the `p^4`
displacement controls the **chart-change** clause (H41'(A)) and, once re-based, the tube pullback
(section 9), but it does **not** set the return-time remainder. The two are different objects.

## 7. KAPPA_o1 and A6/F4

**KAPPA_o1 (corrected attribution).** Note 184 gives the slow eigenvalues of the normal map at the
fixed point `z_*` as `1 +- Delta p^2(sqrt(Lambda) e(t) + o(1))`, `Delta = 2 pi a0 p^3`. KAPPA_o1 is
the size of the `o(1)` in `C^6(t)` on the band: the previous attempt set it to `C d^(-B_o) p^4` and
the threshold `p <= c d^(B_o/4)`. **This `p^4` does not follow from the `p^4` displacement.** The
displacement (3.8) is a slow-coordinate displacement; `o(1)` is an eigen-data correction at `z_*`
after the fast coordinates are eliminated (note 184 section 3), and the leading normal-form
correction to that linearisation is not computed in any leaf. So `a_o = 4` is a **reading of note
184 by analogy**, not a derived exponent, and the previous attempt's "the same leading normal-form
correction" is the place where the analogy enters. What survives regardless is the form of the
threshold `p <= c d^(B_o/a_o)` and the value `b_kappa = 0` (contract section 5.1). The threshold
arithmetic is checked (`kappa_o1_has_order_p_four`); the `p`-power is flagged open.

**A6/F4 (unchanged).** The contract's F4 is the graph transform's A6: `2400 E <= kp/8`, with
`E = ||F - id_x||_{C^6} <= C_s d^(-b2) p^9` and `kp = kappa_0 d^(a3) p^5`. So `p^4 <= c kappa_0
d^(b2)`, with `b2 in [5/2, 3]` and `a3 = 0` (contract section 5.3): A2 is the normal-form `lambda`
shift, whose `T`-derivative is `p^9 Omega_0'(t)` with `Omega_0' ~ d^(-5/2)`, **not** the chart
change. So the shear exponent `b2` is unchanged by the `p^4` correction, and the contract's F4 line
`p^4 <= c kappa_0 d^(b2)` stands with the same `b2`. What the correction changes is the comparison
error carried by any physical-coordinate statement (`p^6 d^-9 -> p^4 d^-9`), which enters the tube
pullback, not `b2`
(`the_a6_f4_shear_exponent_is_unchanged`, `the_p_four_chart_change_caps_the_tube_pullback`).

## 8. Which contract sorries change

The contract's five sorries are S4a, NF_slow, NF_freq, KAPPA_o1, REM_C8.

| Sorry | After the correction |
|---|---|
| **S4a** | **Replaced** by S4a' (4.1). The `p^6` clause removed (refuted, section 3.4); the `p^(a-5)` reindex and the `p^4` displacement are the corrected statement. |
| **NF_slow** | **Unchanged.** A mass-only `C^9` bound on the `lambda`-free slow field. The chart change does not enter it. |
| **NF_freq** | **Unchanged.** `|D^j omega| <= C_j p^-3 d^(-2-j)`. |
| **KAPPA_o1** | **Replaced in form, not in value.** The threshold `p <= c d^(B_o/a_o)` stands; `a_o = 4` is demoted from a consequence of the refutation to a reading of note 184 (section 7). |
| **REM_C8** | **Split.** `a_R = 4` is kept for the centred chart (6.3); the contract's physical REM_C8 `d`-power is left open (section 6). The previous attempt's `(4, 19/2)` is the centred value. |

The `S4a-RESCUE` of [h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md) is **removed as an obligation**:
the two-power cancellation it asks for cannot hold (section 3.5). A stronger fact is also removed:
the `p^(n-3)`, `p^6` claim of [h4-k1-data-majorant-s4a](h4-k1-data-majorant-s4a.md) is false for the
contract's reduced-action row, for the reason its Cartesian rows never examine `v`.

## 9. H41, H44 and H6

**H41 survives, with the corrected chart change.** H41'(A) (the chart change tends to the identity)
still holds for fixed `d`: `C p^4 d^-9 -> 0` as `p -> 0`. H41'(B) (the return) does not use S4a and
is unchanged. H41'(C) is REM_C8, now (6.3) in the centred chart, or the `C^0` bound (C0) in the
physical chart with its `d`-power left open (section 6). H41'(D)
is (D) with `b0 = 36` unchanged (section 5). Every threshold that used `p^6` for the chart error is
off by `p^-2`: a chart error `C p^4 d^-9` kept below `c` asks `p <= c d^(9/4)`; kept below a radius
of order `d` asks `p <= c d^(5/2)`. These are downstream smallness conditions paid by `p0(d)`; the
construction threshold itself stays free of `d`.

**H44 survives only through route B.** Route A (pull the invariant circle's tube back through the
chart change) fails: `p^4 d^-9` cannot lie below a `p^M` tube with `M > 4`, since that would ask
`p^(4-M) <= d^9`, i.e. `p^(M-4) >= d^-9 > 1` for `d < 1` (`the_p_four_chart_change_caps_the_tube_pullback`).
Route B ([r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md)) pulls back only the two traverse ends
through the energy identity, where the largest error is the mean tide `p^4 xi^3`, and it closes for
every `s > 0` with `d = p^s`. The shadow comparison of
[h44-shadow-and-crossing](h44-shadow-and-crossing.md) already allows a `p^4` comparison error
against its order-`d` margin. So H44 is not newly obstructed, but its pullback must be route B.

**H6 is not newly obstructed in its `d`-ledger.** H6/H64 use the contract's `b0 = 36` (the `d`-offset
of (D)) and the fixed powers of the graph transform; `b0` is unchanged and the order shift is
`d`-free. The `p^4` displacement is the same order as the centred twist error `O(p^4)` that
[r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md) already carries, so it
adds no new loss to H64's width exponent. But round 3 ([H-ROUND3.md](H-ROUND3.md) section k3) records
that the contract's (C0)/REM_C8, the p0 ledger and the physical-chart twist statements must be
**re-based on the centred chart** to reach H6 below `d ~ p^4`; this leaf does the REM_C8 part
(section 6) and leaves the p0 ledger re-basing to its own leaf. H6 remains open for its own reasons:
H61 to H66 have no leaves beyond note 185, and H6 does not supply S, T2 or T3.

## 10. What remains open: the precise obstruction to strict closure

Strict closure needs every step shown, no read-only join, no open reduction. This leaf cannot be
strictly closed from inside, for a structural reason:

* **`beta0 = 9` is an upper bound, not a value.** The `d^-9` is the loose nine-slot Cauchy count of
  section 4 (nine slots at `d^-1` each), dominated by the sharp `d^-2` from the two radius-`d`
  directions. Its content is H2 (the chart radii), an inherited hypothesis, not a bookkeeping fact.
  The lower bound available is `beta0 >= 1` (a `1/d` chart `theta`-Jacobian), so
  the bookkeeping gives only `28 <= b0 <= 36`; the contract takes the safe upper bound `36`, the
  weaker `d`-bound, which loses nothing actually proved (section 5).
* **The `p^4` needs H1 and JQ.** The clocked exponent `a-5` follows from the chart scalings and the
  grading alone (sections 2, 3), but the `d`-free constant `C_n` and the domain are H1 (open at its
  source), the inverse chart is H2, and the identification of `Z_6` with the quadrupole is JQ (a read).
* **The refutation is conditional only on JQ** (section 3): the shape of `psi_6`, the dipole
  cancellation, the circular oscillation and the `beta`-derivative are derived here; only the
  weight-six realisation `Z_6 = -(Psi - <Psi>)` and the outer bracket identity are read.
* **No second-agent check** of this leaf, of cart-s4a, angle-s4a or v-laurent exists.

So the status is **proved-conditional**: the refutation (section 3), the reindex and the `b0` ledger
(section 5) are shown, and REM_C8/KAPPA_o1 are re-attributed to their real sources with the previous
attempt's over-claim corrected. H41, H44, H6 remain open; the correction fixes the true contract
statement and carries the refutation to its consequences, which is progress on the contract, not
closure of any parent.

## 11. Joins made only by reading (named sorries)

* **JQ.** The order-six generator is `Z_6 = -(Psi - <Psi>)`, so its leading term is `-p^6 psi~`;
  and `{Lambda, W}_out = W_beta`. Read from [h21-equivariant-normal-form](h21-equivariant-normal-form.md)
  section 3 and [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md) section 3. The quadrupole itself is
  **derived** in section 3, so only the identification with `Z_6` and the bracket identity are reads.
* **JC.** The contract chart coordinates are note 183/184's `(u_j, v, t_I)`, `b_j = p^2 u_j`; the
  scaled bracket is `{F,G}_in + (p/rho){F,G}_out`; the chi clock is `dchi/dt = H/R^2 = Lambda p^3/|Y'|^2`.
  Read, not re-derived.
* **H1.** The `d`-free weighted induction `|Z_a| <= C_a p^a |y|^-3` on the anisotropic Cartesian tube,
  with its derivative bounds; open at its source (R/N/S/J/O/D1).
* **H2.** Direction (I) of the inverse outer Kepler chart on the arc tube and its `Lambda` band; its
  constants are inherited, not collected.

The program names all four (`the_corrected_contract_rests_on_named_joins`). No other step is unshown.
The joins that are **not** reads: (2.1), (2.2), the quadrupole (3.1)-(3.2), the oscillation (3.3)-(3.4),
the rows (3.5)-(3.8), the falsity (3.9), the reindex and ledger (5.1)-(5.2), and the arithmetic of
sections 6 and 7.

## 12. Sources read vs quoted, and checks

**Read:** cart-s4a, angle-s4a, v-laurent-firstintegral, the contract (sections 0-9),
h41-section-chart-uniform (sections 2, 3, 5, 6), r3-k3-twist-C8-centred-return-time (section 6),
r3-k3-twist-chart-split (sections 1-4), beta0-ledger-reconcile, H-ROUND3, notes 95 (section 1),
183 (sections 1-2), 184 (section 3). **Quoted only, nothing resting:** notes 52, 89, 100, 185, 186,
187 and the h21 leaves in full. No outside paper. No float run.

Run

    uv run chemlean three_bodies/leaves/h4-k1-data-contract-correct.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-contract-correct.chem.py

The first prints the four summary lines and reports
`not finished (19 theorems; resting 1 on sorry)`. Eighteen theorems pass on exact rationals: the
Laurent form of `v` and `dv/dLambda`, the quadrupole truncation and the dipole cancellation, the
circular oscillation and its `beta`-derivative, the generic non-vanishing, the order-six `Lambda`-row,
the `p^4` `v`-row and its lower bound, the falsity of the `p^6` clause, the row dominance, the `n+5`
reindex and its minimality, the `b0 = 36` ledger and `P3`/`P4`, the loose `d^-9` count and the
`28 <= b0 <= 36` range, the two-chart REM_C8, KAPPA_o1's threshold, the A6/F4 shear, and the
tube-pullback cap. The nineteenth names the joins JQ, JC, H1, H2.
`--sorries` exits `0` and lists exactly those four. `uv run ruff check` and
`uv run ruff format --check` both pass. No float run was used, and no file other than this leaf's
two owned files was edited. Full-repo checks, the test suite and `--sorries` on
`general_theorem.chem.py` belong to the final judge.
