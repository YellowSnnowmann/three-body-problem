# b4-m1-margin-local-05-uniform-dr: the local DR package on the true arc

Serves node M1 outside H (residuals m1-margin-r1, r24, r50, r51, r52; group m1-margin).
Kind: new-math. Program: `b4-m1-margin-local-05-uniform-dr.chem.py`.

**Status: proved-conditional.** Every scalar step is shown and checked by program (34 theorems,
4 named `sorry`, 20 resting on their stated assumptions). The statements DR, H, C, A, S, Z and the
corollary are assembled here with one explicit `S*` and constants independent of the launch radius
`B`, the outer binding `|h|`, the launch speed `v0` and the number of inner revolutions. Four steps
stay named `sorry`: the re-run of the s1 constants for `|h0| <= H`, the true-arc perturbation join,
the averaging remainder on the true arc, and the existence of an admitted symmetric excursion.
Nothing here proves M1: no sum over trips is taken, and DR is a one-excursion upper bound.

This leaf supersedes the four r2-g1 drift leaves as the single local statement, and closes the
*assembly* they each left open. It does not refute any of them.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `notes/87-b-grazing.md` sections 1 to 3 | **read** (H1 force bounds, the mean tensor, the averaging bookkeeping). Constants taken as given. |
| `s1-spin-and-energy-drift-whole-excursion.md` (H1 to H3, Lemma I, Theorems A, B) | **read** |
| `s1-averaging-remainder-many-revolutions.md` | **read in full** (the bounded primitive W, the integration by parts) |
| `r2-g1-drift-averaging-remainder-h3.md` | **read** (H3 for every launch speed) |
| `r2-g1-drift-h-and-outer-bound-uniform.md` | **read** (Theorem U, the `|h|` bound) |
| `r2-g1-drift-hyperbolic-and-no-return.md` | **read** (clock integrals, cases A and B, TAIL) |
| `r2-g1-drift-uniform-S-star.md` | **read** (one section radius, the margin algebra) |
| `r2-g4-ledger-K1-per-trip-margin-loss-true-flow.md` | **read** (K1-up, K1-sharp, K1-zero) |
| `m1o-reentry-same-pair-gap-floor.md` (Thm A, Thm B, Lemma L, Lemma AV, Lemma PC) | **read** |
| `s1-escape-and-return-endpoint-hypotheses.md` (DR, the `Loss` formula, TAIL) | **read** |
| `notes/108-b-tail-work.md`, `notes/18-b-kepler-mean.md`, `notes/41-b-matched-limits.md` | **not read here**; only through the leaves above (marked there). |
| GMPS, FHL, Herman | **not read.** Nothing here rests on them. |

Joins that no program checks. Each is a step of *reasoning* unless it says "read".

1. **J-eq.** The Newtonian equations in Jacobi variables; total angular momentum
   `L = mu_in s + mu_out h` is conserved. (Textbook; the program checks one component in the
   sibling leaf, not here.)
2. **J-osc.** Osculating elements: `eps = -kappa/(2a)`, `|s|^2 = kappa a (1-e^2)`, `|A| = e`,
   and the identity `|b|^2 = 1 + 2 eps |s|^2/kappa^2`. (Textbook; program checks the scalar form.)
3. **J-kepler.** Textbook Kepler clock: `dt = R^2 dtheta/h`; one open conic sweeps `< 2 pi < 7`;
   `R'` changes sign at most once for `E >= 0`.
4. **J-even.** Reversibility: the force law is invariant under `Sigma = diag(1,-1)` with
   `t -> -t` (checked exactly on rational points), the symmetric apocentre state is a fixed point
   of the reversor (checked), so by uniqueness the motion is even about the apocentre, and
   `I, |s|, |A|, R` are even. Hence the excursion net drift vanishes (section 7).
5. **Read-joins inside the sorries.** H1 of note 87 (section 2) and the mean tensor of note 87
   (section 3) are read, not re-derived. The bounded primitive `W` is argued, not mechanised.

## 1. Setting

`G = 1`. Inner pair `(i,j)`, third body `k`. `kappa = G(m_i+m_j)`, `mu = m_k` in normalised units,
`q = x_j - x_i`, `u = q'`, `r = |q|`, `s = q x u`, `I = |u|^2/2 - kappa/r`, `A = u x s/kappa - q/r`,
`e = |A|`, `a = -kappa/(2I)`. Outer: `Y = x_k -` (pair centre), `R = |Y|`, `N = Y/R`, `h = Y x V`,
`v = R'`, `V = Y'`. Section radius `S = R` at launch. `y = S^(-1/2)`, so `S^(-3/2) = y^3`,
`S^(-3) = y^6`, `S^(-5/2) = y^5`.

A **launch** is a time with `R = S`, `v >= 0`, the pair the nearest pair, and `I < 0`,
`a` in `[a_lo, a_hi]`. An **excursion** runs from `R = S` outward to the first return to `R = S`
(if any), with `R >= S` between; for an escaping leg the excursion is all of `[t0, infinity)`.

`DR` (the drift lemma of `s1-escape`, section 1) is the statement that over one excursion there are
`C_s, C_I` and constants with `|Delta s| <= C_s S^(-3/2)` and `|Delta I| <= C_I S^(-3)`, uniform in
the turn radius. This leaf proves it and pins the constants.

## 2. H. The uniform launch bound on `|h|` (residual r51)

**Proposition H.** At every launch, in the Jacobi variables of the pair `(i,j)`,

    |h|  <=  Hh_glob := ( |L| + mu_in sqrt(kappa a_hi) ) / mu_out,   mu_in = m_i m_j/kappa,
    mu_out = kappa mu / (kappa + mu).

The bound uses only the conserved `|L|`, the masses and `a_hi`. No outer energy, apogee, time, trip
index or history enters. For the three choices of far body take the maximum.

*Proof.* `J-eq`: `mu_out h = J - mu_in s`, so `mu_out |h| <= |L| + mu_in |s|` (`h_bound_from_conservation`,
square form; triangle inequality read). `J-osc`: `|s|^2 = kappa a (1-e^2) <= kappa a <= kappa a_hi`
(`spin_square_below_kappa_a`). QED.

**Normalisation to `a_lo = 1`.** Rescale lengths by `1/a_lo`, time by `a_lo^(3/2)`. Then `h` goes to
`h/sqrt(a_lo)`, so the normalised bound is `H := Hh_glob/sqrt(a_lo)`, and the radius is
`S~ = S/a_lo >= S/a_hi`. Take `S >= a_hi S*(H)` once. (Scaling by hand; the sibling leaf's section 6.)

**Constants beyond `|h0| <= 4`.** In s1 the number `26` in `|Lambda - 1| <= 26/S` is `25 + 1 = H^2+1`
with `H = 5`; the number `104` is `4*26`. For general `H`, `Lambda = 1 - |h|^2/R - R^2 N.U` gives
`|Lambda - 1| <= (H^2+1)/S` (`lambda_estimate_for_any_h`); positivity `Lambda >= 1/2 > 0` holds once
`S >= 2(H^2+1)` (`lambda_positive_for_large_S`). The h-bootstrap is `|h - h0| <= 60 I_3 <= 60*3.3 y^3 =
198 y^3`, so `|h| <= H + 1` once `y^3 <= 1/200`, i.e. `S >= 200^(2/3)`
(`s1_constants_are_linear_in_Hh_squared`). Each s1 line item depends on `H` only through `H^2+1`
(or through `I_2 <= W/(1-(H^2+1)/S)`), monotonically.

**Sorry `s1_constants_as_function_of_H`.** The explicit constants of s1 Theorems A and B and
Lemma I, with `H` in place of 4 and `S*` in place of `10^12`, are not recomputed. From reading, each
is monotone in `H^2` through the line items above. This is the only cost of the `|h|` generality.
`H` is one fixed number for one orbit, so DR stays uniform over trips.

## 3. C. The clock integrals, for bound, parabolic and hyperbolic legs (residual r52)

`m = G(m_1+m_2+m_3)`. On the excursion `R >= S`. Write `K_D = 7 sqrt2 / sqrt m`, `K_I = 7 sqrt2/sqrt m`.

**Proposition C.** For the **exact Kepler outer arc** of mass `m`, with arbitrary launch speed
`v0 >= 0` and arbitrary `h`, and either `(A) h^2 <= m S/2` (any energy, a single excursion) or
`(B) h^2 > m S/2` and outer energy `E >= 0`:

    I_3 := int dt/R^3 <= K_D S^(-3/2),     I_4 := int dt/R^4 <= K_I S^(-5/2).

*Proof.* Case A: `2h^2 <= mS <= mR` gives `R'' <= -m/(2R^2) < 0`
(`radial_acceleration_negative_case_A`), so `R'` falls, `R` is concave, one turn. Sub-case
`v0^2 S <= 4m`: `I_4 <= S^-2 (2/m) v0 + ...` with the end speed bounded by `2.13 sqrt(m/S)`
(`slow_launch_I4_square`, `end_speed_constants_A1`). Sub-case `v0^2 S >= 4m`: `R'^2 >= v0^2 - 2m/S >=
v0^2/2` (`radial_speed_squared_floor`, `fast_launch_keeps_half_speed`), and `I_4 <= sqrt2/(3v0 S^3)`
(`fast_launch_I4_square`). Case B: `dt = R^2 dtheta/h`, so `I_4 <= Theta/(h S^2)` with `Theta < 2 pi < 7`;
`2h^2 >= mS` gives `Theta^2 S/h^2 <= 98/m` (`angular_case_I4_square`, `angular_case_drift_square`).
QED.

**TAIL.** For the final leg `R -> infinity` with (A) or (B) and `T = infinity`, `T_tail(t) :=
int_t^inf (|da/dt| + |d|s|/dt|) dt <= C_T int_t^inf R^-3 dt`, finite, `-> 0`, and at the launch
`T_tail(t0) <= C_T K_D S^(-3/2)` (`tail_integral_from_clock`). So `Loss(t0) <= C_L S^(-3/2)` on the
final leg too. The rate is `~ t^-2` (hyperbolic, `R ~ v_inf t`) or `~ t^-1` (parabolic, `R ~ t^(2/3)`);
these two asymptotics are `J-kepler`, read as textbook.

**Bound leg with `R >= S` forever.** Excluded, and it is not DR's case: a near-circular outer orbit
with `h^2 = mS`, `v0 = 0` has `R = S` for all time, so `I_4 = infinity`. "No return" must be read as
"no return and `R -> infinity`" (outer energy `>= 0`). This is the ill-posed corner of the sibling
leaf, section 1, kept here.

## 4. A. The averaging remainder and the Kepler-to-perturbed passage (residual r50)

Let `Mbar(x) = <q q^T>` be the inner-orbit time mean, `A(t) = 15 mu |s0| e0^2 G(t)` with
`G(t) = int_0^t (N.i)(N.j) dt/R^3`, `e0 = |A(0)|`, `s0 = s(0)`.

**Proposition A.** On the excursion, for the true outer arc,

    | |s(t)|^2 - |s0|^2 - A(t) | <= C S^(-5/2),

with `C` depending only on `m_i, a_lo, a_hi, delta` (the eccentricity cap) and not on `B`, `v0`,
`v_inf`, `T` or the number of inner revolutions.

*Proof (Kepler arc).* `s' = B[q q^T] + q x F1`, `B[Q] = (3 mu/R^3)(QN) x N`, `|F1| <= C2 r^2/R^4`.
Octupole `|int q x F1| <= C I_4 <= C y^5`. With `g = q q^T - Mbar` and the primitive `W`
(`L W = g`), integrate by parts: `int B[g] = [B[W]] - int B'[W] - int B[D_u W . F]`, each term
`O(S^-3)` or smaller (`monotone_piece_integral` for the weight; no bound on `|V|` is used). Freezing
the elements costs `O(S^-3)` (case (A)/(B)). Assemble
(`diagonal_moment_gap`, `coefficient_fifteen`, `G_bound_from_clock`, `A_bound_from_G`,
`spin_drift_is_S_three_halves`): the coefficient `15 mu |s0| e0^2` is `2*3*(5/2)`, `|G| <= (33/20) y^3`,
so `|A| <= 25 y^3`. QED given `A-primitive`.

**Sorry `A-primitive`** (`averaging_remainder_constant`). `W` smooth and bounded on the compact `K`,
`|W|, |D_u W| <= C_W`, and the integration by parts along the true orbit; the inner-tensor bounds
`|eps'|, |s'|, |b'| <= C R^-3`. The argument is `s1-averaging-remainder-many-revolutions`, section 5
(read), and `r2-g1-drift-averaging-remainder-h3`, sections 4 and 5 (read). `C` exists by compactness
and is not computed. The exponent `5/2` is the octupole order and is sharp for unequal masses.

**Kepler-to-perturbed passage.** The true arc has `Y'' = -m N/R^2 + G`, `|G| <= C3 r^2/R^4`, so it is
Kepler only to `O(R^-4)`. The bootstrap of the sibling leaf, section 7: (1) `|h'| <= C R^-3`, so
`|h(t)-h(0)| <= C S^-1 int R^-2`; (2) `R'' = -m/R^2 + h^2/R^3 + O(R^-4)`, so case A survives with
`m/4` in place of `m/2` for `S` large; (3) `int R^-2` by monotone `R'` closes a continuity argument in
`h`; (4) the energy floor `R'^2 >= v0^2 - 2m/S - O(S^-2)` survives. The one corner that may bite is
near-borderline `h^2 ~ mS/2` and `E ~ 0`: there `E` can cross zero by `O(S^-2)`, and a near-circular
outer orbit can fail case B. **Sorry `true_outer_arc_perturbation_join`.** For the interior regime
(`E >= c S^-2` in case B, and all of case A) steps 1 to 3 close it; step 4 is the open corner.

## 5. DR. The one-excursion drift lemma

Fix once for all trips: `kappa`, the floor `d`, `d <= a_lo < a_hi`, the margin `j_* > 0`, the DR
constants `C_s, C_a` (`|Delta s| <= C_s S^(-3/2)`, `|Delta a| <= C_a S^(-3/2)` from Props C and A), the
`|h|` bound `H` of Prop H, and

    s_max = sqrt(kappa a_hi),   C_L = 2 s_max C_s + kappa d^2 C_a / a_lo^2.

**Theorem DR.** There is one explicit

    S* = max( S*(H),  200^(2/3),  2(H^2 + 1),  (4 C_L / j_*)^(2/3),  2 a_hi + d ),

with `S*(H)` the radius of `s1_constants_as_function_of_H`, such that for every `S >= S*`, every
launch with margin `J(t0) >= j_*` and `a(t0)` in `[a_lo+da, a_hi-da]`, and every `t` on the
excursion (bound, parabolic or hyperbolic, or the escaping TAIL leg):

    |Delta s| <= C_s S^(-3/2),     |Delta I| <= C_I S^(-3),     J(t) >= 3 j_* / 4.

`C_s, C_I, C_L` and `S*` depend only on `(masses, d, a_lo, a_hi, |L|, j_*)`. They do **not** depend
on the turn radius `B`, the outer binding `|h|`, the launch speed `v0`, or the number of inner
revolutions.

*Proof.* `|Delta s|` and `|Delta I|` are Props C, A at once:
`|Delta s| <= |A| + C S^-5/2 <= 26 y^3` (`spin_drift_is_S_three_halves`), `|Delta I| <= 270 y^6`
(`energy_drift_constant`). `Loss = 2 s_max |Delta s| + kappa d^2 |Delta a|/a_lo^2 <= C_L y^3`
(`loss_coefficient`, `J-osc` for `Delta a` from `Delta I`). `T = S^(3/2) >= 4 C_L/j_*` gives
`Loss <= j_*/4` (`loss_below_quarter_margin`), so `J(t) >= 3 j_*/4` (`margin_halved_not_lost`,
same two-line sum as `s1-escape` `J_loss_under_drift`). The uniform `|h|` enters only through
`C_s, C_a` and `S*(H)`; `v0`, `B` and the revolution count enter nowhere (Props C and A are uniform
in them). QED given Props H, C, A.

**What is new versus the r2-g1 leaves.** Each of the four leaves proved one input and stated that it
is uniform. This leaf (a) writes the single `S*` and (b) checks that the four inputs combine with no
`B`, `v0`, `N_rev` and no sum over trips. It is an assembly, not a new estimate.

## 6. S. Sharpness: the `S^(-3/2)` lower example (residual r24)

**Proposition S.** There is a family of planar launches (Theorem B of `m1o-reentry`: pair at
pericentre, `P.N0 = 3/5`, `Q.N0 = -4/5`, radial outer launch `R'(0)^2 = 2Gamma(1/S - 1/B)`, any
`B >= 2S`) with

    |Delta s| >= c_* S^(-3/2),   c_* = (9 sqrt2/40) mu a0^2 e0 |s0| / (kappa sqrt Gamma),

for all large `S` and every turn radius `B` (Lemma L / K1-sharp). The same family has `|Delta p| >=
c S^(-3/2)` (`pericentre fall`).

*Proof.* Both legs spend time `>= S^(3/2)/sqrt(2Gamma)` in `[S, 2S]`, and `R^-3 >= (2S)^-3` there, so
`L = int R^-3 dt >= 2(2S)^-3 S^(3/2)/sqrt(2Gamma) = S^(-3/2)/(4 sqrt(2Gamma))`
(`sharp_lower_coefficient`: `2*(1/8) = 1/4`). Steps 1 to 7 of Theorem B then carry over. QED.

So the exponent `3/2` of DR is attained (`shared_exponent_three_halves`): `Delta s = Theta(S^-3/2)`,
with both an upper `C_s y^3` and a lower `c_* y^3`. The energy exponent `3` is expected sharp
(a boundary term `W2(ret)-W2(launch)`) with the one sorry `energy_drift_not_decaying` of K1, not
re-derived here.

## 7. Z. A symmetric excursion with zero net leading drift

**Proposition Z (parity, complete hand proof).** Let the state at an apocentre `t_a` be collinear and
perpendicular to the velocities, `Y = (R_a,0)`, `V = (0,V_y)`, `q = (q_1,0)`, `u = (0,u_2)`. Then the
motion is even about `t_a` and `I, |s|, |A|, R` are even, so the launch and the return have
`I_ret - I_launch = 0`, `|s|_ret = |s|_launch`, `|A|_ret = |A|_launch`. All margins return exactly.

*Proof.* `Sigma = diag(1,-1)`. The force law is invariant: `|Sigma w| = |w|` gives `g(Sigma w) = Sigma g(w)`,
so `a(Sigma x) = Sigma a(x)` on rational points (`force_law_commutes_with_reflection`, exact) and in
general by continuity. If `x(t)` solves the equations, so does
`x~(t) = (Sigma x(-t), -Sigma v(-t))`. The data above is a fixed point of `(x,v) -> (Sigma x, -Sigma v)`
(`symmetric_apocentre_is_a_fixed_point_of_reversal`, exact). By uniqueness `x~ = x` (`J-even`). Every
scalar `I, |s|, |A|, R` is invariant under `(x,v) -> (Sigma x, -Sigma v)`: `s = q x u -> (Sigma q) x
(-Sigma u) = q x u` for planar `Sigma` (checked). QED.

**Consequence.** The excursion drift `d(phi)` of this family is smooth in the inner phase `phi` at the
apocentre and vanishes at `phi = 0` exactly. So no bound `|d| >= c R_n^(-p)` holds on an open set of
admitted launches.

**Sorry `symmetric_excursion_exists`.** That the symmetric state is also an *admitted* launch (`R = S`
reached with the pair intact, `S >= S_0(B)`) is the reversed-time bootstrap of Theorem A. It is not
written out. Given it, Prop Z is a complete proof of the zero leading drift; the existence is the
open input (K1-zero, join J-sym).

## 8. No uniform per-trip lower bound (separate statement)

**Corollary.** DR, being an upper bound `|Delta s| <= C_s S^(-3/2)` with `C_s` free of the turn
radius, yields **no** lower bound `|Delta s| >= c R_n^(-p)` with `c, p > 0` uniform over trips. Two
independent reasons.

1. An upper bound carries no positivity. The symmetric excursion of Prop Z attains `Delta s = 0`, so
   on the open family near it no positive lower bound holds (`upper_bound_does_not_imply_lower_bound`).
2. Even if a per-trip bound `|d_n| <= C S^(-3)` (constant in `n`, the true form of K1-up) held, its
   sum `N C S^(-3)` diverges for any margin once `N > u_0 S^3/C`
   (`upper_bound_does_not_imply_lower_bound`; `m1o-no-summable-shortcut`, section 2, read).

The refutation is of the *lower bound only*. It does not show M1 fails: the sign of `Delta s` can
cancel across trips (Theorem B remark, read). That cancellation is M1's open question and is not
addressed here.

## 9. The interface to subtree H

Inside the polar band `Z_delta` the constants `C_s, C_a, C_L` and `S*` above are the outside-band
ones; H replaces the `|h|` bound `H` (Prop H) by its own local bound and the section radius by its own.
The interface this leaf supplies to H is exactly Theorem DR with `(C_s, C_I, S*)` as functions of the
data. This leaf does **not** address H, H1 to H7 or H771 to H774; the polar subcase of M1 is left to
the H fleet.

## 10. Sorries and joins, collected

Named `sorry` (4):

1. `s1_constants_as_function_of_H` — s1 constants with `|h0| <= H`, section 2.
2. `true_outer_arc_perturbation_join` — the perturbed arc, near-borderline corner, section 4.
3. `averaging_remainder_constant` — `W` bounded and the integration by parts, section 4.
4. `symmetric_excursion_exists` — reversed-time bootstrap, section 7.

Joins by reading, not checked by any program: J-eq, J-osc, J-kepler, J-even (section header). Hand
joins inside the sorries: H1 of note 87 (section 2) and the mean tensor (section 3) are read, not
re-derived.

## 11. Program results

```
uv run chemlean b4-m1-margin-local-05-uniform-dr.chem.py
  not finished (34 theorems; resting 4 on sorry, 20 on assumptions)
uv run chemlean --sorries b4-m1-margin-local-05-uniform-dr.chem.py
  s1_constants_as_function_of_H, true_outer_arc_perturbation_join,
  averaging_remainder_constant, symmetric_excursion_exists
```

No float run was used. Every numeric constant (`2*(1/8)=1/4`, `2*3*(5/2)=15`, `15*(33/20)<=25`,
`2*(2+2.13)<=8.26`, `213^2>=45000`, the divergent-sum count `30^3+1=27001`) is checked exactly.

## 12. What this closes and what still blocks the parent

Closes (as inputs): the assembly of one `S*` and reconsidered constants free of `B, |h|, v0, N_rev`;
the `|h|` bound with the `H^2+1` dependence; the case coverage A/B/TAIL; the sharpness example; the
symmetric zero-drift property; the no-lower-bound statement.

Still blocks M1: the four sorries above, and — the real gap — the absence of any statement that a
close encounter restores a margin `j_*` at every launch (node S2/M1, O1 to O4 of
`r2-g1-drift-uniform-S-star`, section 4). DR supplies a fresh one-trip margin when `J >= j_*` is
independently supplied; it does **not** supply `j_*` at every launch and does not sum trips.
