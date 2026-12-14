# m1-extract-h41-averaged-closeness-c8: mechanical micro-ledger for h41 under H4

Read-only extraction. This file writes no proof program and edits no existing file. It splits the
exact remaining claim of child `h41-averaged-closeness-c8` (a leaf serving `H41` in
[LEAF_B.md](../../LEAF_B.md), recorded under parent **H4** in
[m1-extract-h4.md](m1-extract-h4.md)) into elementary obligations with one proof step each, and
it names every piece that is not eligible and why. It claims no strict closure.

## Sources read

- [`h41-averaged-closeness-c8.md`](h41-averaged-closeness-c8.md), the whole child, and
  [`h41-averaged-closeness-c8.chem.py`](h41-averaged-closeness-c8.chem.py), the whole program.
- [`h21-return-map-differentiated.md`](h21-return-map-differentiated.md), header, verdict and the
  join list J1 to J7. This is the directly linked dependency: it owns the same normal-form and
  remainder premises (its N1, N2) that this child imports as R1, R2, and it is where the `C^8`
  closeness argument was first made for the slow rows.
- [`H-README.md`](H-README.md) row 132, which records the child as `proved-conditional` with
  premises R1 to R5 and three `sorry`.
- [`m1-extract-h4.md`](m1-extract-h4.md), for the parent's claim wording and the H4-xx row
  conventions.

I did not reopen notes 183 and 184; the child quotes the sentences it needs, and those notes are
read-only joins here. No outside paper was read. No numerical run was used: every number below is
an integer exponent.

## The exact remaining claim of the child

The child's verdict is **proved-conditional**. Under five named read-only premises R1 to R5 and
the standard ODE facts R6, the hand proof of sections 3 to 6 gives the following.

> Fix `k = 8`. Let `P_eps` be the exact return map of the normalized system from the section
> `theta = 0` to itself on `(lambda, t, z)`, and `P_0` the map after the remainder of order `n` is
> dropped. Then `P_0(lambda, t, z) = (lambda + omega(t, z), t, Z(t, z))` with `omega`, `Z` smooth,
> `||Z||` bounded, `||D^j omega|| <= C p^-3` for `0 <= j <= 9`; and for every `N` there are
> `n = N + kappa + 27`, constants `C_N`, `p_N` such that for `0 < p < p_N`
>
>     ||P_eps - P_0||_{C^8} <= C_N p^N,
>
> with the slow rows `(t, z)` in fact `O(C_N p^(N+3))`.

The child also corrects the sentence it serves: the loss is per derivative in the slow data, not
in `lambda` (correction 1); the lambda row loses `3(k+1) = 27`, the slow rows `3k = 24`
(correction 2); theta-as-time removes the return-time root (correction 3); "return map" means the
normalized system (correction 4); the order is chosen after `N` (correction 5). Section 7 then
carries the result to H41: the frequency derivative `p^9`, the base `r(x, 0) = O(p^(M+7))`, and
`n = M + kappa + 43`.

Every substantive step is one of: a read-only join (R1 to R5), a calculus estimate (sections 4 to
6), or exponent bookkeeping. Only the exponent and order bookkeeping is eligible below. The
Eligibility rule is the parent's: one self-contained implication, explicit scalar antecedents, one
step of finite algebra, order, substitution or quotient/remainder, using no `A06` (FTC2), no `A15`
(symbolic trigonometry), no wave-integral composition, no cited source, no unproved join, no
external analysis, no numerical evidence.

## Coverage of the claim

Every clause of the Claim, of the five corrections, of section 7, and of the open items of
section 8 is either an eligible row or a named dropped piece. Nothing is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | s.2 Claim: form `P_0 = (lambda+omega, t, Z)`, `omega`, `Z` smooth | dropped **D-FORM** (flow, R4) |
| C02 | s.2 Claim: `\|\|Z\|\|` bounded, `\|\|D^j omega\|\| <= C p^-3`, `0<=j<=9` | dropped **D-OMEGA** (R1, analysis) |
| C03 | s.2 Claim: for every `N`, `n = N + kappa + 27`, `\|\|P_eps-P_0\|\|_{C^8} <= C_N p^N` | rows H41C-01..07; general `N` **D-EXP-SCHEMA**; estimate **D-C8DIFF** |
| C04 | s.2 Claim: slow rows `O(p^(N+3))` | row H41C-08; estimate **D-C8DIFF** |
| C05 | s.3: theta is a time; no return-time root; `theta' = 1` as state | dropped **D-THETA** (R3, R5) |
| C06 | s.3: `X_0` independent of `lambda`; `Lambda`, `V`, `a`, `b` have `C^9` norm `<= B` | dropped **D-FIELD** (R1, R2) |
| C07 | s.3: `D Phi_0` entries; lambda row `<= C p^-3`, w rows `<= C` | dropped **D-SETUP** (R1, flow) |
| C08 | s.4: variation-of-constants formula (4.1) | dropped **D-DUHAMEL** (calculus) |
| C09 | s.5 Lemma A: `eps p^(-3k) <= 1`; `\|D^j w_eps\|<=C`, `\|D^j lambda_eps\|<=C p^-3` | rows H41C-07, 14; proof **D-LEMMA-A** |
| C10 | s.6: bounds on `D^a A`, `D^a B`, the product, `eps p^-27`, `eps p^-24` | rows H41C-03..08; analysis **D-C8DIFF** |
| C11 | s.6: `n = N + kappa + 27` pays `eps p^-27`; `eps p^-24 = p^(N+3) <= 1` | rows H41C-04, 07; schema **D-EXP-SCHEMA** |
| C12 | s.6: form of `P_0` | dropped **D-FORM** |
| C13 | s.7(a): frequency map `F - id`, orders 1..7 `O(p^9)` | rows H41C-01, 02; bound **D-OMEGA** |
| C14 | s.7(a): exact map error below `p^9` once `n >= kappa + 36` | row H41C-11 |
| C15 | s.7(b): `r(x, 0)` has `C^7` norm at most `C p^(n-kappa-24-12)` | row H41C-09; composition **D-R0** |
| C16 | s.7(c): `N' = M+7 > M+6`; `n = M + kappa + 43` | rows H41C-09, 10, 12; quantifiers **D-QUANT** |
| C17 | correction 1: lambda derivatives lose nothing | dropped **D-CORR1** (structure) |
| C18 | correction 2: `3k = 24`, `3(k+1) = 27` | row H41C-03 |
| C19 | correction 3: no loss to the return-time root; only further loss 12 | dropped **D-CORR3** (R5) |
| C20 | correction 4: return map of the normalized system | dropped **D-CORR4** (R5) |
| C21 | correction 5: constants and `p0` depend on `n`; order after `N` | dropped **D-QUANT** |
| C22 | s.8: R1 to R5 | dropped **D-R1** to **D-R5** |
| C23 | s.8: dependence on `n` of all order-`n` objects and the gaps | dropped **D-N** |
| C24 | s.8: domain shrinks at each time-one map | dropped **D-DOMAIN** (R3) |
| C25 | s.8: `p^3 omega -> Omega_0` in `C^8` (h21 join J2) | dropped **D-OMEGALIM** |
| C26 | s.8: statement says `C^8`, H41 needs `C^7` and `C^6`; one spare | row H41C-13 |
| C27 | any route through A06, A15, wave-integral composition | none (D-ROUTE) |
| C28 | numerical evidence | none used (D-FLOAT) |

## Eligible obligations

Each row is one self-contained implication over the reals. The hypotheses `p > 0` and `p <= 1` are
the exact antecedents of the implication: positivity is needed for division by a power of `p`, and
`p <= 1` is needed for a higher power to be no larger. No row assumes a derivative bound, a flow
property, a join, or its own conclusion. Definitions (such as `kappa = 6` or `N = 4`) are part of
the statement, not hypotheses of the conclusion. `N` denotes the closeness exponent of the Claim;
`M` denotes the graph-norm exponent of section 7.

`CHECKED` means the exact statement is already a theorem in
`h41-averaged-closeness-c8.chem.py` and rests only on its `given`s. `RULE` means the same
`show`/`given` constructs can state it by one arithmetic step, but no program for that row was
written in this pass.

| id | exact hypotheses | exact conclusion | the one proof step | supplies | route |
|---|---|---|---|---|---|
| H41C-01 | `p > 0` | `p^12 / p^3 = p^9` | subtract exponents `12 - 3 = 9`; divide by `p^3 > 0` | s.7(a): `T = t/p^12` turns the `p^-3` t-derivative of `omega` into `p^9` | CHECKED `scaling_turns_p_minus_3_into_p_9` |
| H41C-02 | `p > 0`, `p <= 1` | `p^24 / p^3 = p^21`, `p^21 <= p^9`; `p^36 / p^3 = p^33`, `p^33 <= p^9` | `24-3=21`, `36-3=33`; for `0<p<=1` a larger exponent gives a smaller power | s.7(a): `j`-th `T`/`y` derivative gains `p^(12j)`, giving `p^(12j-3) <= p^9` for `j = 2, 3` | CHECKED `higher_derivatives_in_the_scaled_variables_are_no_larger` |
| H41C-03 | `p > 0` | `p^-3 * p^-3 * p^-3 * p^-3 * p^-3 * p^-3 * p^-3 * p^-3 = p^-24`; `p^-24 * p^-3 = p^-27`; `3*8 = 24`; `3*(8+1) = 27` | add the eight exponents to `-24`, add one more to `-27`; count 8 and 9 factors | s.6 and correction 2: slow rows lose 24, lambda row loses 27 at `k=8` | CHECKED `lambda_row_loses_one_more_power_than_the_slow_rows` |
| H41C-04 | `p > 0`, `p <= 1`; `n = 37`, `kappa = 6`, `N = 4` | `p^37 / p^6 / p^27 = p^4` | `37 - 6 - 27 = 4`; cancel the powers of `p > 0` | s.2 Claim, lambda row at `N=4`: `eps p^-27 = p^N` | CHECKED `choice_of_order_for_the_c8_statement` |
| H41C-05 | `p > 0`, `p <= 1`; `n = 41`, `kappa = 6`, `N = 8` | `p^41 / p^6 / p^27 = p^8` | `41 - 6 - 27 = 8` | s.2 Claim, lambda row at `N=8` | CHECKED `choice_of_order_for_the_c8_statement` |
| H41C-06 | `p > 0`, `p <= 1`; `n = 45`, `kappa = 6`, `N = 12` | `p^45 / p^6 / p^27 = p^12` | `45 - 6 - 27 = 12` | s.2 Claim, lambda row at `N=12` | CHECKED `choice_of_order_for_the_c8_statement` |
| H41C-07 | `p > 0`, `p <= 1`; `n = 37`, `kappa = 6`, `N = 4` | `p^(4+27) * p^-24 = p^7` and `p^7 <= 1` | `31 - 24 = 7`; `p<=1` makes `p^7 <= 1` | s.5 Lemma A condition `eps p^(-3k) <= 1` at `k=8`, `N=4` | CHECKED `choice_of_order_for_the_c8_statement` |
| H41C-08 | `p > 0`; `n = 37`, `kappa = 6`, `N = 4` | `p^37 / p^6 / p^24 = p^7` | `37 - 6 - 24 = 7` and `7 = N+3` | s.2 Claim, slow rows `O(p^(N+3))` at `N=4` | RULE |
| H41C-09 | `p > 0`; `kappa = 6`, `M = 10` or `M = 20` | `p^59 / p^6 / p^24 / p^12 = p^17`; `p^69 / p^6 / p^24 / p^12 = p^27` | subtract the loss `6+24+12 = 42`; `59-42=17`, `69-42=27` | s.7(b): `r(x,0)` loss `24+12=36`, giving `M+7` at `M=10,20` | CHECKED `h41_interface_budget` |
| H41C-10 | none (whole-number comparison) | `10 + 7 > 10 + 6` and `20 + 7 > 20 + 6` | add each side, then compare | s.7(c): `N' = M+7 > M+6` at `M=10,20` | CHECKED `h41_interface_budget` |
| H41C-11 | `p > 0`, `p <= 1`; `n = 59`, `kappa = 6`, `M = 10` | `p^59 / p^6 / p^27 = p^26` and `p^26 <= p^9` | `59-6-27 = 26`; `p<=1` makes `p^26 <= p^9` | s.7(a): exact lambda error `p^(n-kappa-27)` is below `p^9` | CHECKED `exact_lambda_derivatives_stay_below_p9` |
| H41C-12 | none; `M = 10` or `M = 20`, `kappa = 6`, `N' = M+7` | `10 + 7 + 6 + 24 + 12 = 59`; `20 + 7 + 6 + 24 + 12 = 69` | collect the whole numbers | s.7(c): `n = N' + kappa + 24 + 12 = M + kappa + 43` | RULE |
| H41C-13 | none (whole-number comparison) | `8 >= 7` and `7 >= 6` | compare | s.8: the `C^8` statement has one spare derivative over the `C^7` for `r` and `C^6` for the graph | RULE |
| H41C-14 | `p > 0`, `p <= 1`; `n = 37`, `kappa = 6` | `p^31 * p^-3 = p^28` and `p^28 <= 1` | `31-3=28`; `p<=1` makes `p^28 <= 1` | s.5: the matrix entry `eps p^-3` in the induction is at most 1 | RULE |

Rows H41C-04 to H41C-08 are the Claim's own budget at `N = 4`, and H41C-05, H41C-06 repeat the
lambda-row instance at `N = 8, 12`. H41C-09 and H41C-12 are the budget of section 7 at
`M = 10, 20`. No row uses `M`, `N` or `kappa` as a symbolic exponent; those appear only as fixed
whole numbers, because current chemlean takes exponents as numbers (see D-EXP-SCHEMA).

## What the rows give and do not give

- They give the complete exponent skeleton of the child: the `p^12` scaling identity (H41C-01,
  02), the row-by-row loss `24` versus `27` (H41C-03), the order choice and smallness at the
  stated `N` (H41C-04 to 07), the slow-row `N+3` instance (H41C-08), the interface losses and the
  order comparison (H41C-09 to 12), the spare-derivative count (H41C-13), and the Lemma A
  smallness entry (H41C-14).
- They do **not** prove the Claim. No row produces the return map, its form, its smoothness, the
  bound on `omega` or `Z`, the variation-of-constants formula, Lemma A, or the `C^8` estimate.
  Every dynamic, structural and analytic input is dropped below. The rows only check that, once
  those inputs are granted, the exponents add up as the child says.
- **No strict closure.** `strict_closed` is not asserted. The child's `proved-conditional`
  verdict stands.

## DROPPED (ineligible, with reason)

- **D-R1 (join R1).** The truncated normal form of note 183 (1), in the chart of note 184
  section 2 and in theta time, has coefficients with `C^9` norms bounded uniformly in `p` on a
  fixed compact domain. Reason: an unproved read-only join and a cited mathematical source
  (note 183), read not rederived. Ineligible.
- **D-R2 (join R2).** The remainder of (1), as a vector field in this chart, has `C^9` norm at
  most `C_n p^(n-kappa)` with `kappa` independent of `n`. Reason: the named `sorry`
  `the_remainder_vector_field_is_c9_small_with_fixed_loss`, an unproved read-only join. The
  independence of `n` is the child's reading, not a statement of note 183. Ineligible.
- **D-R3 (join R3).** The outer orbit stays in a compact regular domain `0 < a0 <= |A| <= a1 < 1`,
  with outer angle rate at least `theta_min > 0` on `W1`. Reason: read-only join and cited source
  (note 183 sections 1 and 2). Ineligible.
- **D-R4 (join R4).** `t` is an exact first integral of the truncated system and `z_*(t)` an exact
  fixed point of the angle-free map. Reason: read-only join; note 183's "Then I is exactly fixed"
  is quoted, not shown. Ineligible.
- **D-R5 (join R5).** The return map used in H41 is that of the normalized system, not the
  original Jacobi coordinates. Reason: read-only join and a coordinate-change argument the child
  says note 184 does not settle. Ineligible.
- **D-R6 (join R6).** Variation of constants, Faa di Bruno and linear Gronwall, used from memory.
  Reason: external standard analysis and a cited (unread) source. Ineligible.
- **D-THETA (s.3).** That theta is a time, `theta' >= theta_min`, `theta'` may be divided out, and
  `theta' = 1` is carried as a state. Reason: depends on R3 and R5 and on a small-remainder
  estimate; external analysis and read-only joins. Ineligible.
- **D-FIELD (s.3).** The system (3.1), `X_0` independent of `lambda`, `X_0 = X_0 + eps Y`, and
  the `C^9` bounds on `Lambda, V, a, b`. Reason: R1 and R2 are premises; deriving the sizes is
  external analysis over an unproved join. Ineligible.
- **D-SETUP (s.3).** The flow `Phi_0`, `L(s;w)`, the entries of `D Phi_0`, and their derivative
  bounds (`lambda` row `<= C p^-3`, `w` rows `<= C`). Reason: flow properties and R1; external
  analysis. Ineligible.
- **D-DUHAMEL (s.4).** The variation-of-constants formula (4.1) and its four-line derivation.
  Reason: it is a definite-integral identity (the role of A06, which chemlean lacks) plus external
  analysis. It is not routed through A06 in any eligible row. Ineligible.
- **D-LEMMA-A (s.5).** Existence of the exact flow in `W1` and the induction
  `|D^j w_eps| <= C`, `|D^j lambda_eps| <= C p^-3` for `1 <= j <= 8`, via Faa di Bruno and linear
  Gronwall. Reason: external analysis (D-R6) resting on R1 to R3. Rows H41C-07 and H41C-14 check
  only the scalar condition `eps p^(-3k) <= 1` and the entry `eps p^-3 <= 1`; they do not produce
  the bounds. Ineligible.
- **D-C8DIFF (s.6).** The bounds on `D^a A` and `D^a B`, the Leibniz product, the integration over
  `r` and the resulting `C^8` estimates `eps p^-27` (lambda row) and `eps p^-24` (w rows).
  Reason: chain rule, Faa di Bruno and integration, i.e. external analysis. Rows H41C-03 to
  H41C-08 check only the exponents, not the estimate. Ineligible.
- **D-FORM (s.2, s.6).** The form `P_0 = (lambda + omega, t, Z)`, `omega = p^-3 L(2pi;w)`, the
  boundedness of `Z`, and `||D^j omega|| <= C p^-3` for `0 <= j <= 9`. Reason: uses the flow, R4
  and R1, and bounds nine derivatives; external analysis and a read-only join. Ineligible.
- **D-OMEGA (s.7(a)).** The analytic derivative bounds on the frequency map: `F - id` of orders
  1 to 7 is `O(p^9)`, each `T`/`y` derivative gaining `p^12` over `t`/`z`. Reason: external
  analysis over the `omega` bound of D-FORM. Rows H41C-01, H41C-02 and H41C-11 check only the
  exponents. Ineligible.
- **D-R0 (s.7(b)).** `y_+ = 0` by R4, the division by the `p^12` scale of `y`, the composition
  with `z_*(t_+)` and the `C^7` bound on `r(x,0)`. Reason: needs R4 and R5 and the coordinate
  change; external analysis. Row H41C-09 gives only the exponent. Ineligible.
- **D-QUANT (s.2, s.7, corrections 5).** The quantifier order (fix `M`, then `n`, then
  `C_n, p_n`, then `p`; `d` fixed before `p`), the existence of `C_N` and `p_N`, and the fact
  that the constants depend on `n` and `d`. Also the unchecked uniformity of `C_n` as `d -> 0`.
  Reason: a logic-and-constants assembly, not elementary arithmetic. Rows H41C-10 and H41C-12
  supply only the two whole-number comparisons. Ineligible.
- **D-CORR1 (correction 1).** Lambda derivatives lose nothing because the angle-free system does
  not depend on `lambda`. Reason: a structural fact about `X_0` and its flow (D-SETUP, D-FIELD);
  not a self-contained scalar implication. Ineligible.
- **D-CORR3 (correction 3).** No power is lost to the return-time root when theta is the time; the
  only further loss, 12, is the `y` scale of H41. Reason: structural, resting on R5 and
  D-THETA; the `12` is counted in row H41C-09, but the structural claim itself is not scalar.
  Ineligible.
- **D-CORR4 (correction 4).** `P_eps` is the return map of the normalized system, not of the
  original Jacobi coordinates. Reason: the R5 read-only join. Ineligible.
- **D-N (s.8).** That every order-`n` object (`P_0`, `omega`, `Z`, `z_*(t)`, the eigenbasis `B`,
  the spectral gaps) exists and the gaps hold for every `n`. Reason: the child states it is not
  shown; an unproved join and external analysis. Ineligible.
- **D-DOMAIN (s.8).** The domain shrinks at each of the finitely many time-one maps and `W0` sits
  inside the final domain. Reason: R3 read-only join. Ineligible.
- **D-OMEGALIM (s.8).** `p^3 omega -> Omega_0(t)` in `C^8`, which needs `Lam = Lam_0 + O(p^2)` in
  `C^9` and smooth dependence of `Lam` on `p` through `p = 0` (h21's open join J2). Reason: an
  unproved read-only join and an asymptotic limit; explicitly not part of this lemma. Ineligible.
- **D-EXP-SCHEMA.** The universal statement "for every `N`, take `n = N + kappa + 27`" and the
  general symbolic identity `p^(N+kappa+27) / p^kappa / p^27 = p^N` for a variable `N`. Reason:
  current chemlean takes exponents as whole numbers, so only numeric instances (H41C-04 to 12)
  are checkable; the general statement is a schema over instances, not one self-contained
  elementary implication. It is recorded so no reader mistakes the instances for the universal
  claim. This matches the D-EXP-SCHEMA convention in
  [m1-extract-h16-action-coordinate-identity.md](m1-extract-h16-action-coordinate-identity.md)
  and [m1-extract-h21-return-map-differentiated.md](m1-extract-h21-return-map-differentiated.md).
- **D-ROUTE.** No eligible row uses a definite integral (A06), symbolic trigonometry (A15), a
  trigonometric parametrisation, or a phase/wave composition. The integral of section 4 is
  D-DUHAMEL and is not an A06 route.
- **D-FLOAT.** No float run is used; every number above is a whole-number exponent or an exact
  integer comparison. Numerical evidence would be ineligible in any case.

## What this ledger does not do

No row closes a node, and no row is a strict closure. The child's `proved-conditional` verdict
stands: it rests on R1 to R5 (D-R1 to D-R5) and its hand proof (D-THETA, D-FIELD, D-SETUP,
D-DUHAMEL, D-LEMMA-A, D-C8DIFF, D-FORM, D-OMEGA, D-R0, D-QUANT) is not machine-checked here. The
eligible rows are only the finite exponent and order subset, recorded so a reviewer can see
exactly what is left and that the arithmetic of the claim is sound.
