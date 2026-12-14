# m1-extract-h63: mechanical micro-ledger for H63 under H6

Read-only extraction. This file writes no proof program and edits no existing file. It splits
the exact remaining claim of child `H63` under parent **H6** into elementary obligations with
one proof step each, and names every piece that is not eligible and why. It claims no strict
closure.

## Sources read

- [`notes/185-b-shrinking-band.md`](../notes/185-b-shrinking-band.md) section 4 (H63), the whole
  child, plus section 3 only where section 4 points at it for the frozen integrand and rates.
- [`r2-g6c-h63-long-period-twist.md`](r2-g6c-h63-long-period-twist.md) and
  [`r2-g6c-h63-long-period-twist.chem.py`](r2-g6c-h63-long-period-twist.chem.py), the first-half
  leaf: its claims A and B, its inputs I1 to I3, and its 13 scalar theorems.
- [`r2-g6c-h63-F-perturbation-C8-bound.md`](r2-g6c-h63-F-perturbation-C8-bound.md) and
  [`r2-g6c-h63-F-perturbation-C8-bound.chem.py`](r2-g6c-h63-F-perturbation-C8-bound.chem.py), the
  second-half leaf: its Statement S, premises P0 to P3, and its exponent bookkeeping.
- [`m1-micro-inventory.md`](m1-micro-inventory.md) H6 row, which records `H63` as a non-strict
  child with no dedicated program.

I opened no other leaf, note, or paper. Notes 52, 89, 95, 100, 183, 184 are only used through
what note 185 states of them; none is re-read here, so nothing below rests on them.

## The exact remaining claim of H63

The child has two halves and covers two charts. Setting uniformly: `p > 0`, `d > 0`,
`0 < p < p0`, `|E + 1/2| <= eta*p^2`, band `d <= t <= 6d`, `j = t/d` in `[1,6]`,
`eps = p*d`, `I = I_inf + p^2*t`, `D(t) = t*(I + I_inf)/(2*I^2*I_inf^2)`, and the section is
near either alignment. Let `omega` be the increment in turns of the inner mean longitude over
one section circuit.

1. **First half, F omitted (equation (5)).**
   `p^3*omega = (K/I^3)*(rho/(2*D(t)))^(3/2)*(1 + O(p^4))`, with the relative error
   `r` satisfying `|d^k r| <= C*p^4` for every `k <= 8` in `(j,z)`, `C` independent of
   `p, d`.
2. **Twist on the graph.** On `z = z_*(d*j)` the rescaled increment
   `p^3*d^(3/2)*omega` tends in `C^8` to `K*(rho/(2*j))^(3/2)` as `p, d -> 0`; and
   `d(omega)/dj` is negative with `|d(omega)/dj|` comparable to `p^-3*d^(-3/2)`.
3. **Second half, F restored (equation (6)).** In `(j,z)` with `lambda` lifted, the map
   difference from the F-omitted map has `C^8` norm at most
   `C * eps^(-B) * exp(-b0/p^3)` for a fixed `B`, whenever that bound is small.

The chart cases are the aligned section (`theta = 0`) and the opposed section
(`theta = pi`); in both the section sits near periapsis and `W = 1 + e*cos(psi)` with the same
`e_f`. The band has `t > 0`, so no negative-`t` case lies in the child.

## Eligible obligations

Every row is a self-contained implication over the reals, with exact scalar antecedents. No row
assumes (5), Claim B, (6), the invariance of the section, or its own conclusion. The `supplies`
column says which part of the claim the row feeds. In the route column, `shown` means the exact
theorem is already checked by one of the two child programs; `rule` means the row composes the
same order, positive-power, substitution and quotient rules those programs use and was not
separately run, since this extraction writes no program.

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
|---|---|---|---|---|---|
| H63-01 | `x^2 + y^2 = 1`, `W = 1 + e*x`, `W > 0` | `(1 - e^2)/W^2 = 1/W - e*D(y/W)`, `D` the circle derivative `x' = -y`, `y' = x` | expand `D(y/W) = (x*W + e*y^2)/W^2`; `W*(1 - e*x) = 1 - e^2*x^2`; `x^2 + y^2 = 1` | first half, mean reduction | shown · `squared_denominator_reduces_to_one_circle_derivative` |
| H63-02 | `x^2 + y^2 = 1`, `W = 1 + e*x`, `W > 0` | `D(y/W) = (x + e)/W^2` | quotient rule on `y/W`; `x*W + e*y^2 = x + e*(x^2 + y^2)` | first half, closed form of the circle derivative | shown · `the_derivative_of_y_over_w_is_cos_plus_e_over_w_squared` |
| H63-03 | `q > 0`, `K > 0`, `rho > 0`, `t > 0`, `I > 0`, `I_inf > 0`, `D = t*(I + I_inf)/(2*I^2*I_inf^2)` | `2*q*D/(rho*K) > 0` | product and quotient of positive reals | first half, `1 - e^2 > 0` | shown · `one_minus_e_squared_is_proportional_to_d` |
| H63-04 | `q > 0`, `K > 0`, `rho > 0`, `D > 0`, `I > 0` | `(q^3/(I^6*K))/(2*q*D/(rho*K))^3 = (K/I^3)^2*(rho/(2*D))^3` | cube the denominator `8*q^3*D^3/(rho^3*K^3)`, cancel `q^3`, `8*D^3` | first half, `q` powers cancel in the leading term | shown · `the_frozen_mean_gives_the_stated_leading_period` |
| H63-05 | `e >= 1/2`, `e < 1`, `x >= -1` | `1 + e*x >= 1 - e` | `e*x >= -e` from `x >= -1` and `e > 0` | first half, `W_f` bounded below by `1 - e` | shown · `the_frozen_denominator_is_comparable_to_its_distance_to_one` |
| H63-06 | `e < 1` | `1 - e >= (1 - e^2)/2` | `1 - e^2 = (1 - e)*(1 + e)` and `1 + e <= 2` | first half, `W_f >= (1 - e^2)/2` | shown · `the_frozen_denominator_is_comparable_to_its_distance_to_one` |
| H63-07 | `W > 0`, `-c*W <= W1 <= c*W`, `c > 0` | `-c/W <= -W1/W^2 <= c/W` | first derivative `(1/W)' = -W1/W^2`, then divide by `W^2 > 0` | first half, order-1 relative error of `1/W` | shown · `first_derivative_of_the_reciprocal_is_relative` |
| H63-08 | `W > 0`, `-c*W <= W1 <= c*W`, `-c*W <= W2 <= c*W`, `0 < c <= 1` | `-3*c/W <= -W2/W^2 + 2*W1^2/W^3 <= 3*c/W` | `(1/W)'' = -W2/W^2 + 2*W1^2/W^3`; `2*c^2 <= 2*c` | first half, order-2 relative error of `1/W` | shown · `second_derivative_of_the_reciprocal_is_relative` |
| H63-09 | `q_f > 0`, `D > 0`, `rho > 0`, `K > 0`, `-a <= q - q_f <= a` | `-((a/q_f)*2*q_f*D/(rho*K)) <= 2*(q - q_f)*D/(rho*K) <= (a/q_f)*2*q_f*D/(rho*K)` | bound `|q - q_f| <= a`, multiply by `2*D/(rho*K) > 0`, rewrite `a = (a/q_f)*q_f` | first half, replacing `q` by `q_f` is relative `O(p^4)` | shown · `the_changing_the_frozen_energy_is_a_relative_change_of_one_minus_e_squared` |
| H63-10 | `I = I_inf + p^2*t`, `I > 0`, `I_inf > 0` | `(I + I_inf)/(2*I^2*I_inf^2) = (2*I_inf + p^2*t)/(2*I^2*I_inf^2)` | substitute `I = I_inf + p^2*t` in the numerator: `I + I_inf = 2*I_inf + p^2*t` | first half, `D = d*j*g(j)` form | shown · `the_rescaled_energy_gap_tends_to_t_over_one` |
| H63-11 | `j > 0`, `j <= 6`, `-1/100 <= s <= 1/100` | `-3/(2*j) + s < 0` | `-3/(2*j) <= -3/12 = -1/4`; `s <= 1/100`; `-1/4 + 1/100 < 0` | twist, nonzero sign in `j` | shown · `the_twist_in_j_does_not_vanish` |
| H63-12 | `j > 0`, `j <= 6`, `-1/100 <= s <= 1/100` | `abs(-3/(2*j) + s) >= 1/4 - 1/100 = 6/25 > 0` | `abs(-3/(2*j) + s) >= 3/(2*j) - abs(s) >= 1/4 - 1/100` | twist, lower bound on `abs(d(omega)/dj)` | rule · order companion of H63-11 |
| H63-13 | `d > 0`, `rho > 0`, `j > 0`, `g > 0` | `(rho/(2*d*j*g))^(3/2) = d^(-3/2)*(rho/(2*j*g))^(3/2)` | `(2*d*j*g)^(-3/2) = d^(-3/2)*(2*j*g)^(-3/2)`, positive powers | twist, factoring `d^(-3/2)` out of the leading term | rule · positive-power algebra |
| H63-14 | `A = (K/I^3)*(rho/(2*D))^(3/2)*(1 + r)`, `D = d*j*g`, `d > 0`, `j > 0`, `g > 0`, `K > 0`, `rho > 0`, `I > 0` | `A*d^(3/2) = (K/I^3)*(rho/(2*j*g))^(3/2)*(1 + r)` | multiply `A` by `d^(3/2) > 0`; apply H63-13 to `(rho/(2*d*j*g))^(3/2)*d^(3/2)` | Claim B, rescaled increment algebra | rule · substitution of H63-13 |
| H63-15 | `p > 0`, `d > 0`, `m0 > 0`, `M1 > 0`, `m0 <= M <= M1`, `w = p^(-3)*d^(-3/2)*M` | `m0*p^(-3)*d^(-3/2) <= w <= M1*p^(-3)*d^(-3/2)` | multiply the two bounds on `M` by `p^(-3)*d^(-3/2) > 0` | twist, absolute scale `p^-3*d^(-3/2)` | rule · order multiplication by a positive |
| H63-16 | `p > 0`, `d > 0` | `p^(-3)*d^(-2) = d*(p*d)^(-3)` | `d*(p*d)^(-3) = d*p^(-3)*d^(-3) = p^(-3)*d^(-2)` | second half, lambda-row size `eps^-3` | shown · `lambda_rate_in_theta_is_d_times_eps_to_minus_3` |
| H63-17 | `p > 0`, `d > 0`, `p <= 1` | `p^(-3)*d^(-11) = p^8*(p*d)^(-11)`, `p^8 <= 1`, `p^(-3)*d^(-2) = p^(-1)*(p*d)^(-2)` | `p^(-3)*d^(-11) = p^8*p^(-11)*d^(-11)`; `p^(-1)*(p*d)^(-2) = p^(-3)*d^(-2)`; `p <= 1` | second half, `a1 = 11` safe exponent | shown · `each_derivative_costs_one_inverse_width_and_at_most_one_eps` |
| H63-18 | `eps > 0`, `eps <= 1` | `eps^11*eps^(-11) = 1`, `eps^13*eps^(-11) = eps^2`, `eps^2 <= 1` | exponent law `eps^a*eps^b = eps^(a+b)`; `eps <= 1` | second half, `m >= a1` makes the lift bounded | shown · `scaling_the_lift_by_eps_to_the_m_bounds_the_lambda_row` |
| H63-19 | `eps > 0` | `(eps^(-11))^8 = eps^(-88)`, `eps^(-88)*eps^(-11) = eps^(-99)`, `8*11 + 11 = 9*11` | eight `Lambda`-derivatives cost `eps^(-8m)`, one return `eps^(-m)`; `m = 11` | second half, total `eps` loss `9m` | shown · `a_derivative_in_the_scaled_lift_costs_eps_to_minus_m` |
| H63-20 | no variables | `9*11 + 0 = 99`, `9*11 + 3 = 102`, `9*11 + 10 = 109` | arithmetic at `B2 = 0, 3, 10` | second half, `B = 9*m + B2` | shown · `total_exponent_is_nine_m_plus_B2` |
| H63-21 | `eps > 0`, `eps <= 1`, `M1 > 0` | `eps^11*(1 + 2*3*M1*eps^(-11)) = eps^11 + 6*M1` | expand and multiply `eps^11*eps^(-11) = 1`; `2*3 = 6` | second half, unperturbed orbit stays in the box | shown · `the_unperturbed_orbit_and_perturbed_orbit_stay_in_the_box` |
| H63-22 | `m >= 0`, `B2 > 0` | `B2 + 8*m <= B2 + 9*m` | `8*m <= 9*m` and add `B2` | second half, smallness exponent fits below `B` | rule · order addition |
| H63-23 | `a > 0`, `b0 > 0`, `B > 0`, `s > 0` | `a*B*s - b0*s = -(b0 - a*B)*s` and `b0 - (b0/(2*B))*B = b0/2` | factor `s`; `(b0/(2*B))*B = b0/2` | second half, the exponential rate `b0 - a*B` | shown · `smallness_needs_the_exponent_a_below_b0_over_B` |
| H63-24 | `a > 0`, `B > 0`, `b0 > 0`, `a < b0/B` | `a*B < b0` | multiply `a < b0/B` by `B > 0` | second half, width exponent `a < b0/B` | rule · order multiplication by a positive |

## Case coverage

Every case of the child's claim is either an eligible row or a named dropped piece. No case is
omitted.

| case | exact case | disposition |
|---|---|---|
| C01 | F omitted, aligned chart `theta = 0`, band `d <= t <= 6d` | leading-term algebra H63-01 to H63-10; frozen integrand dropped D-I1; mean value dropped D-MEAN; circle-derivative zero mean dropped D-ZEROMEAN |
| C02 | F omitted, opposed chart `theta = pi` | the same rows: H63-01 to H63-13 are chart-independent, with `psi` measured from periapsis in either chart; the chart identification is dropped D-ALIGN |
| C03 | Relative error through eight derivatives in `(j,z)` | orders 1 and 2 are H63-07 and H63-08; the general order `<= 8` is dropped D-C8-ORDER |
| C04 | Replacing `q_f` by `q` in one circuit | H63-09, H63-10 |
| C05 | `C^8` limit of `p^3*d^(3/2)*omega` on `z_*(d*j)` | algebra H63-13, H63-14; the limit as `p,d -> 0` is dropped D-LIMIT |
| C06 | Twist in `j` negative and comparable to `p^-3*d^(-3/2)` | H63-11, H63-12, H63-14, H63-15; the frame/apsidal rate that produces the smooth `j`-factor is dropped D-FRAME |
| C07 | First half, F omitted, as a whole | H63-01 to H63-15; the joins D-I1, D-I2, D-I3 remain |
| C08 | Second half, F restored, `C^8` difference bound (6) | exponent bookkeeping H63-16 to H63-24; the Gronwall/Faa di Bruno lemma is dropped D-GRONWALL; the field premises are D-P0 to D-P3; the constant choice is D-CONST |
| C09 | Reverse traverse `2d -> 5d`, sign of `omega` under time reversal | parent H6 assembly, outside this child; dropped D-REVERSE |
| C10 | Negative `t` (the band mirrored) | the child's band has `t > 0`; the `t <= 0` extension is H62/H66, not H63; dropped D-NEGT |

## DROPPED (ineligible, with reason)

**D-I1 (join I1).** The integrand of `p^3*omega` in `psi` equals the frozen one
`q_f^(3/2)/(I^3*sqrt(K)*W_f^2)` times `1 + eps` with `|d^k eps| <= C*p^4` for all `k <= 8` in
`(j,z)` at fixed `psi`, uniformly in `psi` and `d`. Reason: an unproved read-only join from note
185 sections 3 and 4; the W^3 and `W_0/W_f` factors and `e - e_0 = O(p^4*W^3)` are hand
estimates, and the derivative uniformity is external analysis. This is the first-half leaf's
weakest join.

**D-I2 (join I2).** The range of `psi` over one circuit is `2*pi + delta(j,z)` with
`|d^k delta| <= C*p^4`, and `W_f >= 1` at both endpoints (the section sits near periapsis in
both charts). Reason: a read join that needs a symbolic angle and `pi`, i.e. `A15`; the
endpoint and range claims are external analysis. Dropped.

**D-I3 (join I3).** `z_*(t)` has `t`-derivatives bounded through order 8, uniformly in `p`.
Reason: read from note 184 section 3 through note 185; an unproved read-only join. Dropped.

**D-MEAN.** `mean(1/W_f^2) = (1 - e_f^2)^(-3/2)`, from `mean(1/W_f) = (1 - e_f^2)^(-1/2)` by the
tangent half-angle integral. Reason: a definite integral (A06) with a trigonometric substitution
and `pi` (A15); the Kepler mean is also a textbook result quoted, not looked up. Ineligible.

**D-ZEROMEAN.** A derivative of a periodic function integrates to zero, so
`(1 - e^2)/W^2 = 1/W - e*(y/W)'` has mean `mean(1/W)/(1 - e^2)`. Reason: fundamental theorem /
definite integral, `A06`. H63-01 and H63-02 keep only the pointwise identity. Ineligible.

**D-C8-ORDER.** The relative error bound through eight derivatives (Faà di Bruno on the smooth
corrections, uniform remainder on the closed angular interval). Reason: outside the prover's
fragment (only orders 1 and 2 are expressible, H63-07 and H63-08), and it consumes D-I1. The
general order statement is dropped, not restated.

**D-FRAME.** The frame and apsidal rates are `O(p^4)` per unit `chi`, `d(chi)/dt = sqrt(K*q0)*p^3*xi^2`,
the change of `q` in a circuit is `O(p^4)`, and the fast-angle derivative is not taken along the
trajectory. Reason: hand join read from note 185 section 3; derivative estimates on the frame.
The algebra H63-13 to H63-15 keeps only what follows once the smooth `j`-factor is granted.

**D-LIMIT.** `p^3*d^(3/2)*omega -> K*(rho/(2*j))^(3/2)` in `C^8` as `p, d -> 0`, with `I -> 1`
and `g -> 1`. Reason: asymptotic limits and `O`-notation, external analysis; chemlean has no
limit or `O`-calculus. H63-13 and H63-14 give the algebraic rewriting only.

**D-GRONWALL.** Lemma A of the second-half leaf: the zeroth-order Gronwall bound, the Faà di
Bruno variational equations, the induction in the derivative order, and the conclusion
`||Phi1 - Phi0||_{C^8} <= C*eta`. Reason: external calculus (analysis), not finite algebra.
Assumed in the child as the proof of (6) and ineligible here.

**D-P0.** The unperturbed slow entries move by `o(1)` in one circuit, so an enlarged fixed box
holds the unperturbed orbit with room `r`. Reason: hand join read from note 185 section 4.

**D-P1.** The unperturbed slow rows `X0` of the theta-time system have `C^9` norm at most `M0` on
the box, with no power of `1/eps`. Reason: hand join; the second-half leaf itself names this as
its weakest premise, and it consumes the regularity claims of note 185 section 3.

**D-P2.** The unperturbed `lambda` row has `C^9` norm at most `M1*eps^(-a1)` on the box, with
`W >= const*d`. Reason: hand join read from note 185 (3), (4); external derivative bound.

**D-P3.** The F-difference of the two fields, including the change of the energy root in (3), has
`C^8` norm at most `C0*eps^(-B2)*exp(-b0/p^3)` on the box. Reason: read from note 185 (1), (3),
and the analytic chart of note 52; `B2` is not derived. An unproved read-only join and a cited
source. H63-16 to H63-24 keep only the pure exponent arithmetic downstream of it.

**D-CONST.** The choice of `p0, d0, eta`, the effective constants, the words "provided this bound
is sufficiently small" and "increasing `B` if needed", and the stronger `a < b0/(B + M)` needed
for H64's target accuracy. Reason: external analysis and a choice of constants; the thresholds
are ineffective. H63-24 records only `a < b0/B => a*B < b0`.

**D-ALIGN.** The identification of the two alignment charts (`theta = 0` and `theta = pi`), the
changed lower limits of the primitives, and the persistence of the implicit zero `z_*` and the
two gap pairs down to `t = 0`. Reason: read join from notes 183 and 184 through note 185
section 3; H62 material, not derived here.

**D-REVERSE.** The reverse traverse `2d -> 5d` and the sign of `omega` under time reversal, and
the whole "or the reverse" clause of H6. Reason: an assembly fact of parent H6, not a scalar
obligation of the child; no eligible row states or needs it.

**D-NEGT.** Any negative-`t` case, the mirrored band, and the extension through `t = 0`. Reason:
the child's band is `d <= t <= 6d` with `t > 0`; the `t <= 0` behaviour belongs to H62 and H66,
not H63.

**D-NUM.** Any float run, numerical order test, or theorem count as evidence. Reason: no row
uses one; the "13 theorems" and "11 theorems" reports are program output, not proof.

**D-A06, D-A15, D-WAVE.** Explicitly ineligible by the round rule. `A06` (FTC / definite
integrals) enters D-MEAN, D-ZEROMEAN and D-I2; `A15` (symbolic trigonometry, `pi`, angle atoms,
the tangent half-angle substitution) enters D-MEAN and D-I2; wave-integral composition is not
used. No eligible row contains an integral or a trigonometric atom.

**D-SOURCES.** No outside paper is used. The Kepler mean is the only cited result and it is
quoted, folded into D-MEAN; nothing eligible rests on it.

## What this does and does not do

This file isolates 24 eligible elementary obligations. 18 are the exact scalar theorems the two
child programs already check; 6 (H63-12, H63-13, H63-14, H63-15, H63-22, H63-24) compose the
same positive-power, substitution and order rules and were not separately run, since no program
was written. The rows cover the scalar algebra of both halves and of both
alignment charts: the pointwise circle identity, the `q`-cancellation, the `W_f` comparisons of
order 1 and 2, the `q_f` replacement, the `D`-rewrite, the twist sign and magnitude, the
`d^(-3/2)` factoring, and the `eps`-exponent bookkeeping for `B = 9m + B2` and `a < b0/B`.

It does **not** prove (5), Claim B, or (6). The frozen integrand with its `C^8` relative error
(D-I1), the `psi` range and endpoint placement (D-I2), the smooth implicit zero (D-I3), the
Kepler mean (D-MEAN), the zero-mean step (D-ZEROMEAN), the general eight-derivative bound
(D-C8-ORDER), the frame rates (D-FRAME), the `C^8` limit (D-LIMIT), the flow-perturbation lemma
(D-GRONWALL), the field and box premises (D-P0 to D-P3), the constant choice (D-CONST) and the
chart identification (D-ALIGN) remain dropped, unweakened and unproved. The reverse traverse and
the negative-`t` mirror do not belong to this child. No existing file was edited and no chemlean
program was written for this extraction. This is not a strict closure.
