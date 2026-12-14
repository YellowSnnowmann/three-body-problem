# m1-extract-h332: mechanical micro-ledger for h332-section-rates under parent H3

**Scope.** Child **h332** of node **H3** under **H** (and hence under **M1**), with the statement in
[`h332-section-rates.md`](h332-section-rates.md) and its program
[`h332-section-rates.chem.py`](h332-section-rates.chem.py). This is a ledger, not a proof: it writes
no chemlean program, edits no existing file, and closes no node. h332 stays **proved-conditional**.
Nothing here declares a strict closure.

**The remaining claim, exactly.** Fix the mass setup and the band of note 183, and the setting S(M)
of h332 section 1: at a section, on the following circuit, `|c| <= M p`, `|b| <= M p^2`,
`|I - 1| <= M p^2`, `1/sqrt 6 <= |A| <= 1 - eps(d)`. There are constants `M1, M2` depending on
`M, eps(d), nu, gamma, K` and a threshold `p0(d)` such that for `0 < p <= p0(d)`:

    (C1)  |D0 C|       <= M1 p^4,
    (C2)  |D0 phi - (C - sigma p)| <= M2 p^3,

with `D0` the change between consecutive sections divided by `Delta = 2 pi a0 p^3`. Subclaims:
(a) no bound on `v = (C - sigma p)/p^2` is used; (b) the order-`n` remainder of (1), chosen from
`N = 8`, is absorbed into `p0(d)`; (c) the leading coefficients are `d`-uniform, the error
constants are not. The `d`-independence of `M1, M2` was **dropped in review** (section 5, D11).

**Joins made by reading (no program checks these).**

- J1. Normal form (1) of note 183 s.1 and the `C^8` size of its remainder (note 184 s.3).
- J2. `dH/dt = d_theta <Psi>/rho` with `<Psi>` the circular quadrupole mean, relative error `O(p^4)`.
- J3. `d(X,Y1)/dtheta = nu p^4 (F_I, G_I) + O(p^6)`; `Omega = -2 a0 p^3 c W x^2 + O(p^6)`, `c = O(p)`.
- J4. `|s| = 1 + O(p^2)`, `b = O(p^2)`, `a = I^2` fixed, `H = sqrt(K)/p (1 + O(p^2))`,
  `1/sqrt 6 <= |A| <= 1 - eps(d)`.
- J5. The outer force is the gradient of the inner mean of `Psi` over `rho`; one circuit is
  `chi = 2 pi (1 + O(p^4))` (exact (E3) of h22).

**Sources, and read status.** Read in full: `h332-section-rates.md` (285 lines) and
`h332-section-rates.chem.py` (220 lines). Read only the directly linked dependency needed for the
blockers: `h331-spin-mismatch-vanishes.md` (the consumer of C1 and C2) and `h22-spin-rate-and-frame-lock.md`
(the source of J2 to J5 and the `|A| -> 1` blow-up, J6). Notes 183 and 184 are read only through the
child's own quotes; nothing in this ledger rests on a note text alone. No outside paper. No float run.

**Method.** Each eligible row is one self-contained elementary implication: exact hypotheses, one exact
conclusion, exactly one proof step. The step is a finite polynomial identity, an order or quotient
comparison, a substitution, a sign product, or a moment evaluation. A scalar or geometric hypothesis is
admitted only as the exact antecedent of the implication; no desired conclusion is hidden as a hypothesis.
The program already closes the pure-arithmetic subset (section 4); the remaining eligible rows are the
same kind of step, not yet written as programs. The polynomial circle means are exact finite moment
evaluations (the `moment`/`circle_mean` helper); I re-derived `mean(F_I) = 3Y/8`, `mean(G_I) = -3X/8`,
`mean(x y W) = 0`, `mean(W x^2) = 1/2` in exact rational arithmetic and they agree with the program.

**Legend.** ELIGIBLE = finite algebra, order, substitution or quotient that current chemlean can check and
that needs none of the excluded inputs. DROPPED = needs A06 (FTC2), A15 (symbolic trigonometry),
wave-integral composition, a cited source, an unproved read-only join, external analysis, or numerical
evidence, or is the open dynamical conclusion itself.

## 1. The exact remaining claim, split

The child's claim decomposes into the five read joins (dropped), the circuit analysis (dropped), and the
exact algebra plus scalar bookkeeping. The eligible skeleton has these links:

1. The four exact identities (I1) to (I4): the `C`-slope in `H`, the `C`-`c`-`S` decomposition, the
   prefactor `2 a0 p^3 eta^3`, the circular torque `6 l^2 x y`.
2. The four circle means and the constant identity `a0 sigma = 3 nu/8`.
3. The bootstrap closure `|c| <= 2 M p` from `|c0| <= M p` and the per-circuit change.
4. The pointwise product bound `|Lambda W - Lambda0 W0| <= (2A + K K2) p^7`.
5. The `C`-to-`c` order bound `|C - c| <= (M k1 + 3 k1 k2) p^3`.
6. The monomial exponent arithmetic of the slow variation and of the two remainder rows.
7. The division by `Delta = 2 pi a0 p^3`, turning a per-circuit `p^7` into `D0` of order `p^4`.

## 2. Case coverage

Every case of the child's claim is assigned eligible rows or entered in section 5. No case is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | C1, the `C`-slope bound `|D0 C| <= M1 p^4` | E01 to E09, E14, E15, E18, E19, E11, E20; the circuit integral dropped (D06, D07) |
| C02 | C2, the phi-rate `|D0 phi - (C - sigma p)| <= M2 p^3` | moment rows E05 to E09; derivation dropped (D13) |
| C03 | (a) no bound on `v` is used | structural: no eligible row refers to `v`; the constants come from `M` only (E10, E14) |
| C04 | (b) the order-`n` remainder is negligible | exponent arithmetic E12; the remainder itself dropped (D01, D16) |
| C05 | (c) leading coefficients are `d`-uniform | dropped (D15); error constants never claimed |
| C06 | The dropped `d`-independence of `M1, M2` | dropped (D11) |
| C07 | Identity (I1), `dC/dH = -(rho + C/H)` | E01 |
| C08 | Identity (I2), `C = c S + (S^2 - 1)/(2 rho H)` | E02 |
| C09 | Identity (I3), the prefactor `2 a0 p^3 eta^3` | E03 |
| C10 | Identity (I4), the circular torque `6 l^2 x y` | E04 |
| C11 | Circle mean (M1), `mean(W x^2) = 1/2` and `mean(x y W) = 0` | E05, E06 |
| C12 | Circle mean (M2), `mean(F_I) = 3Y/8`, `mean(G_I) = -3X/8` | E07, E08 |
| C13 | The constant identity `a0 sigma = 3 nu/8` | E09 |
| C14 | Bootstrap closure of `|c| <= 2 M p` | E10 |
| C15 | Variation of `Lambda` within the circuit | exponent arithmetic E15; the differentiation dropped (D08) |
| C16 | Variation of `W` in `x y W` | exponent arithmetic E15; the `J3` rate dropped (D03) |
| C17 | The pointwise `C` budget, `x y` and the two bracket terms | E18, E19 |
| C18 | The `C`-`c` order bound `c - C = O(p^3)` | E14 |
| C19 | Division by `Delta = 2 pi a0 p^3` | E11, E20 |
| C20 | The two remainder exponent rows | E12, E13 |
| C21 | Any route through A06, A15, or wave-integral composition | excluded (D18) |
| C22 | Cited sources | none used to prove a row; notes dropped as proof inputs (D19) |
| C23 | The final claim for a real orbit and its use in H331 | dropped (D17); only the conditional arithmetic is eligible |

## 3. Eligible obligations

**H332-E01. The slope of `C` in `H` is exact.** (closes `the_slope_of_C_in_H_is_exact`)
*Hypotheses:* `rho > 0`, `H > 0`; `A, C` symbols with `C = (A - 1 - rho^2 H^2)/(2 rho H)` and
`slope = -(A - 1)/(2 rho H^2) - rho/2`.
*Conclusion:* `slope = -(rho + C/H)`.
*Step:* substitute `C` and clear the denominator `2 rho H^2`; both sides equal `-(A - 1 + rho^2 H^2)/(2 rho H^2)`.
*Route:* `show`; rational identity.

**H332-E02. `C` decomposes into `c S` plus a small term.** (closes `C_equals_c_times_s_plus_a_small_term`)
*Hypotheses:* `rho > 0`, `H > 0`; `Lsq = S^2 + 2 rho H c S + rho^2 H^2`, `C = (Lsq - 1 - rho^2 H^2)/(2 rho H)`.
*Conclusion:* `C = c S + (S^2 - 1)/(2 rho H)`.
*Step:* substitute `Lsq`; the `rho^2 H^2` cancels and `2 rho H c S/(2 rho H) = c S`.
*Route:* `show`; rational identity.

**H332-E03. The slope prefactor has no `v` in it.** (closes `the_slope_prefactor_has_no_v_in_it`)
*Hypotheses:* `g, s, p, eta > 0`; `H = s/(p eta)`, `a0 = 3 g/(4 s)`.
*Conclusion:* `(3 g/2) s^2 / H^3 = 2 a0 p^3 eta^3`.
*Step:* `H^3 = s^3/(p^3 eta^3)`, so the left side is `(3 g/2) p^3 eta^3 / s = 2(3 g/(4 s)) p^3 eta^3`.
*Route:* `show`; substitution and quotient.

**H332-E04. The circular torque is proportional to `x y`.** (closes `the_circular_quadrupole_torque_is_proportional_to_x_y`)
*Hypotheses:* `l, x, y` real; on the circle `x' = -y`, so the derivative of `-3 l^2 x^2` is `-6 l^2 x x'`.
*Conclusion:* `-6 l^2 x (-y) = 6 l^2 x y`.
*Step:* the product of the two minus signs.
*Route:* `show`; sign product.

**H332-E05. The frozen torque has zero circle mean.** (closes `the_frozen_torque_has_zero_circle_mean`)
*Hypotheses:* `X, Y` real; `W = 1 + X x + Y y`; the circle moment of `x^a y^b` is `0` when `a` or `b` is odd.
*Conclusion:* `mean(x y W) = 0`.
*Step:* `x y W = x y + X x^2 y + Y x y^2`; each monomial has an odd exponent, so each moment is `0`.
*Route:* `show`; moment evaluation.

**H332-E06. The frame term has circle mean one half.** (closes `the_frame_term_has_circle_mean_one_half`)
*Hypotheses:* `W = 1 + X x + Y y`; circle moment rule as in E05, with `mean(x^2) = 1/2`.
*Conclusion:* `mean(W x^2) = 1/2`.
*Step:* `W x^2 = x^2 + X x^3 + Y x^2 y`; the two odd monomials vanish and `mean(x^2) = 1/2`.
*Route:* `show`; moment evaluation.

**H332-E07. The inertial apsidal rate is a rotation at three eighths.** (closes `the_inertial_apsidal_rate_is_a_rotation_at_three_eighths`)
*Hypotheses:* `F_I = (1/4)[W^2 (15 x^2 - 3) y + 6 W x y (X + x)]`, `G_I = (1/4)[-W^2 (15 x^2 - 9) x + 6 W x y (Y + y)]`, `W = 1 + X x + Y y`; circle moment rule.
*Conclusion:* `mean(F_I) = 3Y/8` and `mean(G_I) = -3X/8`.
*Step:* expand both polynomials, keep the even monomials, evaluate the moments; the `X`-dependent part of `mean(F_I)` and the `Y`-dependent part of `mean(G_I)` cancel.
*Route:* `show`; moment evaluation.

**H332-E08. `X mean(G_I) - Y mean(F_I)` is `-3|A|^2/8`.**
*Hypotheses:* `mean(F_I) = 3Y/8`, `mean(G_I) = -3X/8`.
*Conclusion:* `X mean(G_I) - Y mean(F_I) = -(3/8)(X^2 + Y^2)`.
*Step:* substitute: `X(-3X/8) - Y(3Y/8) = -(3/8)(X^2 + Y^2)`.
*Route:* `show`; substitution.

**H332-E09. The two constants agree.** (closes `the_two_constants_agree`)
*Hypotheses:* `g, n, s > 0`; `a0 = 3 g/(4 s)`, `sigma = n s/(2 g)`.
*Conclusion:* `a0 sigma = 3 n/8` and `2 a0 sigma = 3 n/4`.
*Step:* multiply `(3 g/(4 s))(n s/(2 g)) = 3 n/8`; then double both sides.
*Route:* `show`; substitution.

**H332-E10. The bound on `c` closes by bootstrap.** (closes `the_bound_on_c_closes_by_bootstrap`)
*Hypotheses:* `M, B, p > 0`; `|c0| <= M p`, `|c - c0| <= 7 B p^3`, `7 B p^2 <= M`.
*Conclusion:* `|c| <= 2 M p`.
*Step:* `|c| <= |c0| + |c - c0| <= M p + 7 B p^3 = M p + (7 B p^2) p <= M p + M p = 2 M p`.
*Route:* `show`; triangle inequality and order.

**H332-E11. The circuit budget for `C` is `p^4`.**
*Hypotheses:* `a0 > 0`, `p > 0`; `K, K1, K2` real.
*Conclusion:* `(2 K1 + K K2) p^7 / (a0 p^3) = ((2 K1 + K K2)/a0) p^4`.
*Step:* `p^7/p^3 = p^4`; collect the constant.
*Route:* `show`; quotient identity.

**H332-E12. The order-8 remainder is negligible in both rows.** (closes `the_remainder_of_one_is_negligible_in_both_rows`)
*Hypotheses:* `p > 0`, `p <= 1`.
*Conclusion:* `p^8/p^3 = p^5` and `p^5 <= p^4`.
*Step:* exponent subtraction `8 - 3 = 5`; and `p <= 1` gives `p^5 <= p^4`.
*Route:* `show`; exponent and order.

**H332-E13. The phi-row error terms are `p^3`.**
*Hypotheses:* `p > 0`, `p <= 1`.
*Conclusion:* `p^6/p^3 = p^3`, `p^8/p^3 = p^5`, and `p^5 <= p^3`.
*Step:* exponent subtraction; and `p <= 1` gives `p^5 <= p^3`.
*Route:* `show`; exponent and order.

**H332-E14. `C` and `c` differ by order `p^3`.**
*Hypotheses:* `rho > 0`, `H > 0`, `p > 0`, `M, k1, k2 > 0`; `|c| <= M p`, `|S - 1| <= k1 p^2`,
`0 < 1/(2 rho H) <= k2 p`, `k1 p^2 <= 1`, `C - c = c(S - 1) + (S^2 - 1)/(2 rho H)`.
*Conclusion:* `|C - c| <= (M k1 + 3 k1 k2) p^3`.
*Step:* `|c(S-1)| <= M k1 p^3`; and `|S^2 - 1|/(2 rho H) = |S-1||S+1|/(2 rho H) <= k1 p^2 (2 + k1 p^2) k2 p <= 3 k1 k2 p^3`, since `|S+1| <= 2 + k1 p^2 <= 3`; add.
*Route:* `show`; order and product.

**H332-E15. The slow variations cost the stated monomial powers.**
*Hypotheses:* `p > 0`.
*Conclusion:* `p · p^3 = p^4`, `p^3 · p = p^4`, `p^3 · p^3 = p^6`, `p^3 · p · p = p^5`, `p^2 · p^3 = p^5`.
*Step:* each equality is `p^a · p^b = p^{a+b}`.
*Route:* `show`; exponent addition. Given the size inputs `|c| <= M p`, `|c'| <= B p^3`, `d log H = O(p^4)`, `b` changes by `O(p^5)`. The inputs are read joins (D03, D04, D08); only the multiplication is eligible.

**H332-E16. `1/(1 - Omega)` is `1 + O(p^4)`.**
*Hypotheses:* `Omega` real, `|Omega| <= k p^4`, `k p^4 <= 1/2`.
*Conclusion:* `|1/(1 - Omega) - 1| <= 2 k p^4`.
*Step:* `1/(1 - Omega) - 1 = Omega/(1 - Omega)`; `|1 - Omega| >= 1 - |Omega| >= 1/2`; so the quotient is at most `k p^4/(1/2)`.
*Route:* `show`; order and quotient.

**H332-E17. `Omega` is at most one half.**
*Hypotheses:* `a0, M, p > 0`; `|c| <= 2 M p`, `|W| <= 2`, `x^2 <= 1`, `8 a0 M p^4 <= 1/2`.
*Conclusion:* `|2 a0 p^3 c W x^2| <= 1/2`.
*Step:* `2 a0 p^3 |c| |W| x^2 <= 2 a0 p^3 (2 M p)(2)(1) = 8 a0 M p^4 <= 1/2`.
*Route:* `show`; product and order.

**H332-E18. The pointwise `C` budget is `p^7`.**
*Hypotheses:* `|Lambda - Lambda0| <= A p^7`, `|W| <= 2`, `|Lambda0| <= K p^3`, `|W - W0| <= K2 p^4`.
*Conclusion:* `|Lambda W - Lambda0 W0| <= (2 A + K K2) p^7`.
*Step:* `Lambda W - Lambda0 W0 = (Lambda - Lambda0) W + Lambda0 (W - W0)`, so the modulus is at most `A p^7 · 2 + K p^3 · K2 p^4 = (2A + K K2) p^7`.
*Route:* `show`; product and order.

**H332-E19. The product `x y` is at most one half.**
*Hypotheses:* `x, y` real, `x^2 + y^2 = 1`.
*Conclusion:* `|x y| <= 1/2`.
*Step:* `0 <= (|x| - |y|)^2 = 1 - 2|x y|`, so `2|x y| <= 1`.
*Route:* `show`; order.

**H332-E20. A per-circuit `p^7` is `D0` of order `p^4`.**
*Hypotheses:* `a0 > 0`, `p > 0`, `pi > 0`; `|Delta C| <= D p^7`; `D0 C = Delta C/(2 pi a0 p^3)`.
*Conclusion:* `|D0 C| <= (D/(2 pi a0)) p^4`.
*Step:* divide; `p^7/p^3 = p^4`.
*Route:* `show`; quotient and order. The passage from the integral `Delta C = integral Lambda W x y dtheta` to `|Delta C| <= D p^7` is the dropped step D07.

## 4. Already machine-checked, not open obligations

The program already closes H332-E01 to H332-E13 as the theorems `the_slope_of_C_in_H_is_exact`,
`C_equals_c_times_s_plus_a_small_term`, `the_slope_prefactor_has_no_v_in_it`,
`the_circular_quadrupole_torque_is_proportional_to_x_y`,
`the_frozen_torque_has_zero_circle_mean`, `the_frame_term_has_circle_mean_one_half`,
`the_inertial_apsidal_rate_is_a_rotation_at_three_eighths`, `the_two_constants_agree`,
`the_bound_on_c_closes_by_bootstrap`, `the_circuit_budget_for_C_is_p_to_the_fourth`,
`the_remainder_of_one_is_negligible_in_both_rows`, `the_phi_row_error_terms_are_p_cubed`.
The remaining eligible rows (H332-E14 to H332-E20) are elementary implications of the same kind, not
yet written as programs. None is an open dynamical claim. The program reports `13 theorems; resting 1
on sorry, 9 on assumptions`, and `--sorries` lists exactly J1 to J5; that is the conditional status, not
a closure.

## 5. Dropped pieces, with reasons

- **D01. J1, the normal form (1) and the `C^8` remainder.** A read join from note 183 s.1 and note 184
  s.3; a hand argument in a cited note. Ineligible; E12 keeps only the exponent arithmetic.
- **D02. J2, `dH/dt = d_theta <Psi>/rho` with the circular quadrupole mean.** A dynamical identity read
  from note 183 s.3 and h22 J3, with a relative `O(p^4)` error. Ineligible.
- **D03. J3, the in-plane rate `d(X,Y1)/dtheta` and `Omega`.** A read join from h22 s.4 and s.6. The
  variation rates of `X, Y1` and of `Omega` used in E15 and E16 come from it. Ineligible.
- **D04. J4, the size estimates `|s| = 1 + O(p^2)`, `b = O(p^2)`, `H = sqrt(K)/p (1 + O(p^2))`, the
  `|A|` band.** A read join from h22 and the band of note 184. Only the conditional scalar step E14 keeps
  its exact antecedents. Ineligible as a rederived statement.
- **D05. J5, the outer-force gradient and the circuit `chi = 2 pi (1 + O(p^4))`.** A read kinematic setup
  (exact (E3) of h22). Ineligible.
- **D06. The circuit integral and the identification of the orbit average with the circle mean.** Writing
  `Delta C = integral_0^{2 pi} Lambda W x y dtheta` and replacing the circuit average by the exact circle
  mean is a dynamics reading plus an average identification; it is not a finite moment evaluation.
  Ineligible; the moment values themselves are E05 to E09.
- **D07. The bounded-integral step `|integral f| <= sup|f| · length`.** Bounding the circuit integral by
  the sup times `2 pi` uses the definite-integral bound (A06, FTC2). Ineligible; E18 and E20 keep the
  pointwise product and the division.
- **D08. The differentiation of the `Lambda` factors along the circuit.** `d l^2/dtheta = -2 c c'`,
  `d log H/dtheta`, `d(C/(rho H))/dtheta`, and the derivative of `Omega` are derivative computations on
  the dynamical variables whose sizes come from J3. Ineligible; E15 keeps only the monomial products.
- **D09. The bound `2 pi < 7`.** Used to turn `2 pi B' p^3` into `7 B' p^3` in the bootstrap. A numerical
  bound on a transcendental, not finite rational algebra. Ineligible; E10 takes `7 B p^2 <= M` as a
  hypothesis.
- **D10. The diagonal choice of `p0(d)` and its order of quantifiers.** Fix `M`, then `d` with `eps(d)`
  and `C(d)`, then `p0(d)`, and absorb the remainder at `N = 8`. An analytic choice of threshold and
  constants, not an algebraic identity. Ineligible.
- **D11. The claim that `M1, M2` do not depend on `d`.** Dropped in review: it contradicts h22 J6, where
  the constants blow up as `|A| -> 1` (`W` near `0`). It is both unproved and, as stated, false; it must
  not be taken as a hypothesis. Ineligible.
- **D12. The refined row `D0 C = p^4 [T + O(p)]`.** It needs the expansion of (3) to relative `p^4` with
  an `O(p)` error, which is the open sorry S1 of h23. An unproved dependency; the child explicitly does
  not claim it. Ineligible.
- **D13. The C2 derivation from the moving-frame formula and the six-row error table.** The mean of
  `phi'` is built from `h22`'s frame formula and the error sizes of J3, J4, J5; the table is join-derived.
  Ineligible; only the moment values E05 to E09 and the exponents E13 are eligible.
- **D14. The relation `c' = C'/S + O(p^6)`, hence `c' = C' + O(p^5)`.** It differentiates `C = c S + ...`
  along the flow and uses J4's `S = 1 + O(p^2)`. Derivation requires the joins. Ineligible.
- **D15. Subclaim (c), the `d`-uniform boundedness of the leading coefficients.** A limit/uniformity claim
  as `d` decreases, needing compactness or uniform continuity over the band. External analysis.
  Ineligible.
- **D16. Subclaim (b), the negligibility of the order-`n` remainder itself.** It rests on J1 (D01); only the
  exponent arithmetic `p^8/p^3 = p^5 <= p^4` is eligible (E12). Ineligible.
- **D17. The final claim for a real orbit, and its transfer to H331.** That `C` and `phi` of an actual
  orbit satisfy C1 and C2 is the open dynamical conclusion; taking it as a hypothesis would assume the
  conclusion. Ineligible. Only the conditional arithmetic (E01 to E20) is eligible.
- **D18. Any route through A06, A15, or wave-integral composition.** No eligible row uses a definite
  integral, a symbolic angle, a trigonometric parametrisation, or a phase average. Such a route is excluded
  by the round rule.
- **D19. Cited mathematical sources (notes 183, 184, h22, h23).** Every identity in this ledger is either
  checked or an exact antecedent; nothing rests on a quoted note. A paper or note that was only read
  supports no row. Ineligible as a proof input.
- **D20. Float runs and the scripts `b_polar_averages.py`, `b_polar_torque.chem.py`.** The child did not
  run them and uses no numerical evidence; a float run is a guess, not a proof. Ineligible.

## 6. What the eligible rows give, and what they do not

- They give the **mechanical core** of h332: the four exact identities (E01 to E04); the four circle means
  and the constant identity (E05 to E09); the bootstrap closure (E10); the `C`-budget division and the two
  remainder exponent rows (E11 to E13); the conditional `C`-`c` order bound (E14); the slow-variation
  monomial arithmetic (E15); the geometric-series and smallness steps for `Omega` (E16, E17); the pointwise
  `C` budget (E18, E19); and the per-circuit-to-`D0` division (E20).
- They do **not** prove h332. The missing inputs are exactly the read joins J1 to J5 (D01 to D05), the
  circuit integral and its bound (D06, D07), the differentiation of the `Lambda` factors (D08), the
  `2 pi < 7` and threshold choices (D09, D10), the `d`-independence (D11), the refined row (D12), the C2
  error table (D13), the `c'` relation (D14), and the final real-orbit claim (D17). No eligible row
  establishes that `C`, `phi`, `c`, `S` or `Omega` of an actual orbit satisfy their input bounds.
- **No strict closure.** `strict_closed` is not asserted. h332 remains conditional on J1 to J5, and the
  eligible rows are only the mechanical part, recorded so a reviewer can see exactly what is left.
