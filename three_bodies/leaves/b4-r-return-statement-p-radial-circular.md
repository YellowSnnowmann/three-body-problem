# b4-r-return-statement-p-radial-circular

Node R (also M0). Residual `r-return-r2`: **statement P** and **P-eq** at the radial
circular first leg. Kind: new math. Program:
[b4-r-return-statement-p-radial-circular.chem.py](b4-r-return-statement-p-radial-circular.chem.py)
(`uv run chemlean FILE` prints `not finished (25 theorems; resting 2 on sorry, 1 on
assumptions)`; `--sorries` lists the two named in section 10).

**Status: reduced.** P is *not* closed, but this rewrite of the predecessor **closes its
sorry K1** (the averaging remainder, now a hand lemma, section 6), **corrects its order
bookkeeping** (the averaged octupole is identically zero, section 3), and **replaces its
sorries K2 and K3 by one sharp statement** (section 7). The predecessor draft those
`K`-names refer to is not in the repository; see the provenance note below. What stands,
with the residue named:

* **New, section 3.** The averaged octupole of a circular binary is **exactly zero**
  (parity: the octupole is a degree-three polynomial in the inner phase). The predecessor's
  order-`R^(-4)` octupole row is therefore empty. The true term below the averaged
  quadrupole is the **oscillating quadrupole `R^(-9/2)`**, the *same* order at equal and
  unequal masses; then the averaged hexadecapole `R^(-5)`.
* **New, section 5.** The oscillating quadrupole radial force is **one harmonic of
  frequency two**, of amplitude `9 C (1 - e3^2) R^(-4)`. Its accumulated work is the
  deciding **order-nine** coefficient
  `Psi = (9 C (1-e3^2) sqrt(2K)/(2 n)) sin(2 phi_s - 2 psi)` (the overall sign is fixed by the
  orientation of `psi`).
* **New, section 6.** The averaging remainder is **proved**: a non-stationary-phase
  integration by parts gives `int_R^inf (W - <W>) dR = O(R^(-9/2))` with explicit constants
  (the predecessor's sorry K1).
* **New, section 7.** Off the tie set `Phi = 0`, order six decides; on it (which at the
  magic angle `e3^2 = 1/3` is exactly the exactly parabolic launches `z^2 = 2K`), order
  nine decides unless `sin(2(phi_s - psi)) = 0`. K2 and K3 become the one residual of
  section 8.
* **Correction, section 4.** The averaged-quadrupole constant `b6` is
  `-C (1-3 e3^2)` with `C = G m3 mu a^2/(4 mu3)`, `mu3 = m m3/(m+m3)`. The predecessor's
  `-G m3 mu a^2/4` omits the **positive** Jacobi reduced-mass factor `1/mu3`; the sign and
  the order-six conclusion are unchanged.

`status = proved` and `strict_closed = true` would need every step shown with no `sorry`,
no read-only join and no open reduction. That is false: two `sorry`s remain (section 10)
and the model joins below are read, not proved. The predecessor's other two sorries (K1
averaging, K2/K3 the magic angle and tie sets) are now discharged or sharpened.

## Sources, and joins made by reading

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (node R / M0 rows), `CONTINUE.md`, `leaves/README.md` R rows, `leaves/ROUND2.md` R rows | read |
| [r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md) | read in full |
| [r5-circular-limit](r5-circular-limit.md) | read in full |
| [r6-forced-eccentricity](r6-forced-eccentricity.md) | read in full |
| [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md) (the model `Y'' = -K Y/R^3 + W`, `K = m+m3`, `mu3 = m m3/(m+m3)`) | read in full |
| [b4-r-return-radial-circular-p](b4-r-return-radial-circular-p.md) | read in full (a separate earlier leaf, not the prior draft of this file) |
| notes 125, 182 | read in full this pass (the velocity box and the radial small-spin statement) |
| notes 129, 130, 181 | **not read directly.** Used only as quoted in r2, r5 and r6 (their tilt ranges and the clock-order statement). Nothing here rests on their content beyond those leaves' summaries. |
| note 41, note 132 | **read in part** (quoted openings only) |
| notes 122, 126, 127, 128, 131, 178, 179 | **not read.** Used only as quoted in 129/130/181/182, r5 and r6. |
| Any paper outside the repo (Kozai, Lidov, Naoz, Chaykin, McGehee, GMPS) | **none read.** None used. The quadrupole and the octupole parity are derived here, not quoted. |

**Provenance of the corrections.** The earlier draft that the corrections below call "the
predecessor" (a prior version of this same file) is not in the repository: the file's only
committed revision is the present one, and no dangling blob matching its sorry names or
other worktree holds that draft. So its four `sorry` names `K1`-`K4`, its order-`R^-4`
octupole row, and its `b6` constant are quoted from the author's earlier attempt and
**cannot be re-checked against a recovered text**. Nothing rests on that attribution. Each
correction is re-derived and checked here on its own: the octupole parity (§3,
`octupole_phase_average_is_zero`); the `1/mu3` factor (§4, where
`predecessor_b6_is_mu3_times_the_correct_one` measures the ratio to the formula as written
in this file, not to a recovered document); and the averaging lemma (§6, with its explicit
proof). The mathematical content stands whether or not the quoted predecessor text is ever
recovered. The one file actually in the tree that this leaf builds on is
`b4-r-return-radial-circular-p.md` (read in full; it is a different file, with seven
sorries of its own, and is not "the predecessor" of the `K`-list).

Joins made by reading, checked by no program here:

* **J1 (model).** The outer body obeys `Y'' = -K Y/R^3 + W`, `K = m+m3` (`G = 1`), with `W`
  the tidal acceleration, and `R'' = -K/R^2 + h^2/R^3 + W` (`W = e.W`) — the Jacobi
  equation of r1 §0 and b4-r-return-tail-calculus §0. This is the standing model of the
  tree, not a claim of this file.
* **J2 (multipole expansion).** The tidal force on the outer body is the multipole series of
  the inner pair in `q`: the multipole of degree `l` (`l = 2` quadrupole, `l = 3` octupole)
  gives a force of size `R^(-(l+2))`, so quadrupole `R^-4` and octupole `R^-5` — the
  outer-body index used by the tables of §3. The program re-derives the *phase averages*,
  not the force. (r6 §2 writes instead the tidal force on the *inner* pair: its "quadrupole"
  is degree `1` in `q` at size `R^-3`, the same series one degree-label lower. That index is
  not the outer-body one; the tables here use the outer-body index, which is why the
  quadrupole force here is `R^-4`, not `R^-3`.)
* **J3 (tail limits).** On a zero-speed departure the inner semi-major axis `a` and the
  outer limiting direction `e3` are launch limits, and `a -> a_inf`, `e3 -> e3_inf` at rate
  `R^(-3/2)` (b4-r-return-tail-calculus (T4); r5 Fact 1.2). Used only through the fact that
  the drift is slower than the leading amplitudes.
* **J4 (phase rate).** The inner phase advances like `R^(3/2)` along the outer leg, so
  `dphi/dR = n R^(1/2)/sqrt(2K)`; with `phi = 2 phi_in` the harmonic phase rate is
  `2 n R^(1/2)/sqrt(2K)`. Hand, standard for the parabolic radius law `R'^2 = 2K/R`; the
  program checks the exponent arithmetic only.
* **J5 (averaged energy).** Along the phase-averaged dynamics the energy
  `Ebar = V^2/2 - K/R + <U_tide>/mu3` is conserved, and `B_inf = Ebar`. This is how the
  accumulated averaged tide is computed without an error-prone term-by-term integral
  (section 2). Standard for a static averaged potential; not formalised.

No float run is used. No grid check is used.

## 0. The claim

**Setting.** `G = 1`, masses `m1, m2, m3 > 0`, `m = m1 + m2`, `mu = m1 m2/m`,
`mu3 = m m3/(m+m3)`, `K = m + m3`. Outer variables `Y`, `V`, `R = |Y|`, `e = Y/R`,
`h = Y x V`, `s = R^(-1/2)`, `z = V/s`, `w = e.z`. The **outer energy** is
`B = R'^2/2 - K/R + h^2/(2R^2) = V^2/2 - K/R` (per unit `mu3`), `R' = e.V`.

**Statement P** (r2 §5). Unequal inner masses, a compact family with spin slack, the
velocity box `sqrt(K) <= w <= sqrt(3K)`, `|e x z|^2 <= K/8` of note 125, polynomial input
height, outer data **radial at leading order** `|e x z|^2 = O(1/R)` (equivalently `h`
bounded, since `|e x z|^2 = h^2/R`), and in space `|Proj e| >= eta`, `e3 != 0`. **No** lower
bound on the inner angular momentum `H`. Then one fixed clock order separates permanent fast
escape from a turn and re-entry for all large `R` — equivalently, no first parabolic
departure.

**Statement P-eq.** P with `alpha = gamma` (equal masses).

The task also asks for the transfer to records (Theorem T). Section 10.

## 1. What the notes cover, and the gap

Notes 129, 130, 181 prove a fixed-order separation **only** under the tilt
`|e x z|^2 >= R^(-beta)` with `beta > 0` (r2 J1). A zero-speed departure has
`|e x z|^2 = O(1/R)`, i.e. `beta = 1` at best; whether `beta >= 1` is allowed is not in the
notes. Note 182 treats the radial case but only for `H >= s^(1+gamma)`. The uncovered strip
is `0 <= H < s^(1+gamma)`. P is that strip. The content of P is the *outer* fate, which is
not the notes' inner clock; section 2 reduces it to the outer energy, and sections 3-7
pin the leading orders.

## 2. The first-leg fate is the sign of the outer energy limit

`R' = w s` so `R'^2 = w^2/R`, `V^2 = z^2/R`, and at any section

    B = V^2/2 - K/R = (z^2/2 - K)/R,      (2.1)

because `h^2 = |e x z|^2 R` and `z^2 = w^2 + |e x z|^2`. Program
`launch_outer_energy_is_z_squared_over_two_minus_K_over_R`.

**Riccati.** With `R'' = -K/R^2 + h^2/R^3 + W`, `|W| <= C_W/R^4` (J1), the identity

    dB/dR = W,        R'^2 = 2B + 2K/R - h^2/R^2       (2.2)

holds (program `dB_dR_equals_e_dot_W`, `speed_squared_is_two_B_plus_the_barrier`).

**Dichotomy.** Let `B_inf = lim B`. If `B_inf > 0`: `R'^2 -> 2B_inf > 0`, escape. If
`B_inf = 0`: `R'^2 = 2K/R - h^2/R^2 + o(R^-2) > 0`, parabolic escape. If `B_inf < 0`:
`R'^2 < 0` for large `R`, a turn at the larger Kepler root
`R_+ = (K + sqrt(K^2 - 2|B_inf| h^2))/(2|B_inf|)`. Program
`nonnegative_outer_energy_escapes`, `negative_outer_energy_turns_at_the_larger_kepler_root`.
So the fate is `sign(B_inf)`; P holds iff `B_inf != 0` on the family with a fixed-order
margin.

**The accumulated tide, via the averaged energy.** Let `Ubar(Y) = <U_tide>/mu3` be the
per-`mu3` tidal potential averaged over the inner phase. Along the averaged dynamics the
energy `Ebar = V^2/2 - K/R + Ubar(Y) = B + Ubar(Y)` is conserved (J5), and `B_inf = Ebar`
(since `Ubar -> 0`). Hence at a section `R_s`, with `B_s = B(R_s) = (z^2/2 - K)/R_s`,

    B_inf = B_s + Ubar(Y_s) = (z^2/2 - K)/R_s + Ubar(Y_s).        (2.3)

This form avoids a term-by-term integration and automatically carries the slow drift of the
direction. The next three sections evaluate `Ubar`. `Ubar(Y_s) = b6/R_s^3` by §4, so
`B_inf = B_s + b6/R_s^3`.

## 3. The averaged octupole is zero (correction); the corrected order table

The multipole tidal potential on the outer body is, at degree `l` in the inner separation
`q = a n(phi)`, a homogeneous polynomial of degree `l` in `(cos phi, sin phi)` times
`R^(-(l+1))` (J2).

* **Degree 2 (quadrupole).** `<3(n.e)^2-1> = (1-3e3^2)/2` (exact even moments
  `<cos^2> = <sin^2> = 1/2`, `<cos sin> = 0`). Program
  `quadrupole_phase_average_is_one_minus_three_e3_squared_over_two`. **Nonzero.**
* **Degree 3 (octupole).** Every monomial `cos^a sin^b` with `a+b = 3` is odd under
  `phi -> phi + pi` (because `(cos,sin)(phi+pi) = -(cos,sin)(phi)` and `(-1)^(a+b) = -1`),
  so the integrand cancels its antipode: `<(degree 3)> = 0`. Program
  `octupole_phase_average_is_zero`. So the averaged octupole force is **identically zero**,
  and its contribution to `B_inf` is purely oscillating, at `R^(-11/2)`. The predecessor's
  order-`R^(-4)` octupole row is empty. (The predecessor's `D = (m1-m2)/m` factor belongs to
  the *inner* eccentricity source of r6/r2, a different functional.)
* **Degree 4 (hexadecapole).** The even moments are the standard ones
  (`<cos^4> = <sin^4> = 3/8`, `<cos^2 sin^2> = 1/8`), so the averaged degree-four term is
  **nonzero**, at `R^(-5)`. Program `averaged_hexadecapole_is_nonzero`. This shows the
  octupole is special by parity, not by a sign slip.

**Corrected order table for `B_inf - B_s`:**

| contribution | order in `R` | how |
| --- | --- | --- |
| averaged quadrupole | `R^-3` | `Ubar` degree 2, (2.3) |
| **oscillating quadrupole** | `R^(-9/2)` | amplitude `R^-4`, phase rate `R^(1/2)`, one half power saved |
| averaged hexadecapole | `R^-5` | `Ubar` degree 4 |
| oscillating octupole | `R^(-11/2)` | amplitude `R^-5`, one half power saved |
| forced eccentricity | `R^-7` | `e_f ~ R^(-5/2)` (r6 §5) times the oscillating quadrupole `R^-4`, one half power saved |

Program `corrected_leading_tide_orders_below_R_to_the_minus_three`,
`the_oscillating_quadrupole_integrates_with_one_half_power_saved`. The next term after the
averaged quadrupole is `R^(-9/2)` (oscillating quadrupole), the **same** order at equal and
unequal masses; there is **no** `R^-4` term. An earlier draft put the forced-eccentricity
term in the `R^(-11/2)` row with amplitude `R^-4 x R^(-5/2)`; that product is `R^(-13/2)`,
and after the half-power saving it is `R^-7`, not `R^(-11/2)`. The row is now split: the
forced eccentricity is the smallest term in the table (`R^-7`, below the oscillating
octupole). Its averaged effect is still smaller, `R^-8` (`e_f^2 ~ R^-5` times `Ubar ~
R^-3`), so neither it nor the octupole affects the order-six / order-nine conclusions of
§7. None of this row is load-bearing for P.

## 4. The averaged quadrupole coefficient `b6` (with the reduced-mass factor)

The averaged quadrupole tide potential is

    <U_tide> = -(G m3 mu a^2/(2 R^3)) <3(n.e)^2 - 1> = -G m3 mu a^2 (1-3e3^2)/(4 R^3).

Divided by `mu3` (the `Y`-coordinate reduced mass), this is `-C (1 - 3 e3^2)/R^3` with

    C = G m3 mu a^2 / (4 mu3) = G mu a^2 K/(4 m),      b6 := -C (1 - 3 e3^2).   (4.1)

By (2.3), `B_inf - B_s = Ubar(Y_s) = - C(1-3e3^2)/R_s^3 = b6/R_s^3` (plus the smaller
degree-four and oscillating terms of §3).
Programs `b6_is_nonzero_exactly_off_the_magic_angle`,
`b6_vanishes_exactly_when_three_e3_squared_is_one`, `b6_is_nonzero_at_equal_and_unequal_masses`.

`b6 = 0` exactly when `e3^2 = 1/3` (the quadrupole magic angle). `e3^2 = 1/3` is in range
(`|e3| = 1/sqrt 3`), so it is a genuine codimension-one sub-family.

**Correction.** The predecessor wrote `b6 = -G m3 mu a^2 (1-3e3^2)/4`, omitting `1/mu3`.
Program `predecessor_b6_is_mu3_times_the_correct_one` shows the ratio is exactly
`mu3 = m m3/(m+m3) > 0`, so the sign, the vanishing set and the order-six conclusion are
unchanged; only the constant was off.

## 5. The oscillating quadrupole and the order-nine coefficient

The oscillating part of the quadrupole radial force is
`3(e1 cos + e2 sin)^2 - 3(e1^2 + e2^2)/2`. On the circle
`cos 2phi = 2c^2 - 1`, `sin 2phi = 2cs`, so this equals
`(3/2)[(e1^2-e2^2) cos 2phi + 2 e1 e2 sin 2phi]`, **one harmonic of frequency two**.
Program `oscillating_quadrupole_is_one_frequency_two_harmonic`. Its amplitude is
`(3/2) sqrt[(e1^2-e2^2)^2 + 4 e1^2 e2^2] = (3/2)(e1^2+e2^2) = (3/2)(1-e3^2)`
(program `oscillating_quadrupole_amplitude_is_three_halves_e1sq_plus_e2sq`), and its phase
average is zero (program `oscillating_quadrupole_phase_average_is_zero`). Including the
`R^-4` factor and the potential normalisation, the oscillating quadrupole radial force is

    W_osc = -9 C (1 - e3^2) R^(-4) cos(2 phi - 2 psi),   cos 2psi = (e1^2-e2^2)/(1-e3^2),
                                                          sin 2psi = 2 e1 e2/(1-e3^2).

Its accumulated work is the order-nine coefficient (J4: phase rate `2 phi' = 2nR^(1/2)/sqrt(2K)`)

    Psi = (9 C (1-e3^2) sqrt(2K)/(2 n)) . sin(2 phi_s - 2 psi),      (5.1)

an assertion checked structurally by `order_nine_coefficient_is_the_oscillating_quadrupole`
(exponent arithmetic and the positive rational factor). The magnitude `9 C (1-e3^2)
sqrt(2K)/(2 n)` is fixed; the overall sign is fixed once the orientation of `psi` is, and
`Psi` vanishes only when `sin(2(phi_s - psi)) = 0`. The factor `1-e3^2` is nonzero under
P's hypotheses (`e3^2 < 1`).

## 6. The averaging lemma (the predecessor's sorry K1, now proved)

**Lemma.** Let `A, phi` be `C^1` on `[R0, inf)` with, for `R >= R0`, `phi'(R) >= c R^(1/2)`,
`|phi''(R)| <= C_phi R^(-1/2)`, `|A(R)| <= a R^-4`, `|A'(R)| <= a' R^-5` (the amplitude and
the phase rate of one harmonic of the oscillating tide, by §5 and J4, with `a, a', c, C_phi`
fixed by the compact family). Then for `R_s >= R0`

    |int_{R_s}^inf A(R) cos(phi(R)) dR| <= [ a/c + (2/9)( a'/c + a C_phi/c^2 ) ] R_s^(-9/2).

*Proof.* `cos phi dR = (1/phi') d(sin phi)`, and integration by parts gives
`int_{R_s}^inf A cos phi dR = [A sin phi/phi']_{R_s}^inf - int_{R_s}^inf (A/phi')' sin phi dR`.
The boundary term at `inf` is zero; at `R_s`, `|A sin phi/phi'| <= a R_s^-4/(c R_s^(1/2))
= (a/c) R_s^(-9/2)`. For the integral,
`|(A/phi')'| = |A'/phi' - A phi''/phi'^2| <= (a'/c) R^(-11/2) + (a C_phi/c^2) R^(-11/2)`
and `int_{R_s}^inf R^(-11/2) dR = (2/9) R_s^(-9/2)`. Summing gives the bound. ∎

Program `averaging_remainder_is_order_R_to_the_minus_nine_halves` checks the arithmetic
(`int R^(-11/2) = (2/9) R^(-9/2)`, the exponent order, and the constant). With a single
harmonic the sum over the finitely many harmonics of the quadrupole oscillation is bounded
by the same estimate. This **discharges K1**; nothing before rested on anything but its
order.

## 7. Order six off the tie set, order nine on it (K2 and K3, unified)

Write `D = z^2/2 - K`, so `B_s = D/R_s`. By §2 and §4-6,

    B_inf = Phi/R_s^3 + Psi/R_s^(9/2) + O(R_s^-5),
    Phi = D R_s^2 + b6,        (7.1)

with `b6 = -C(1-3e3^2)` (4.1) and `Psi` the order-nine coefficient (5.1). (For a launch not
tuned to the boundary layer, `D` is `O(1)` and the order-two term `D/R_s` dominates; (7.1)
uses the boundary layer `D = O(R_s^-2)`, which is where a departure lives.)

**Theorem (order six / order nine).** On P's family, assuming the model (J1-J5):

1. **Off the tie set `Phi != 0`.** `sign(B_inf) = sign(Phi)` for all large `R_s`: **order
   six separates**. Off the magic angle `Phi = D R_s^2 + b6` vanishes only for the tuned
   `z^2 - 2K = -2 b6/R_s^2`; at the magic angle `b6 = 0` and `Phi = D R_s^2`, so order six
   separates iff `z^2 != 2K`.
2. **On the tie set `Phi = 0`.** `B_inf = Psi/R_s^(9/2) + O(R_s^-5)`; if
   `sin(2(phi_s - psi)) != 0` then `sign(B_inf) = sign(Psi)`: **order nine separates**. At
   the magic angle the tie set is exactly `{z^2 = 2K}`; off it, it is the tuned
   `{z^2 - 2K = -2 b6/R_s^2}`.
3. **Exactly parabolic radial launches** (`z^2 = 2K`, so `Phi = b6`). Off the magic angle
   `Phi = b6 != 0`: order six separates (the averaged tide decides). At the magic angle
   `Phi = 0`: order nine separates, by `Psi`. So **no exactly parabolic radial launch stays
   parabolic** unless `sin(2(phi_s-psi)) = 0` as well.

Programs `boundary_layer_functional_decides_the_sign_of_B_inf`,
`exactly_parabolic_radial_launch_is_decided_by_b6`,
`order_nine_coefficient_is_the_oscillating_quadrupole`.

**Reading.** This replaces the predecessor's K2 (magic angle) and K3 (tie set) by one
statement: the deciding order drops from six to nine on a single codimension-one set, for
equal and unequal masses alike. The predecessor's claim that the magic angle "falls to the
octupole `R^-4` for unequal masses" is corrected — the octupole average is zero (§3) — and
the deciding term is the oscillating quadrupole at order nine, with the explicit coefficient
(5.1).

## 8. The cascade, and the precise obstruction to "one fixed clock order"

On the set `sin(2(phi_s - psi)) = 0` (codimension one, the tie set of order nine), `Psi = 0`
and the next order (ten, the hexadecapole `R^-5`, or eleven) decides; and so on. Writing
`s = R_s^(-1/2)`, the coefficients are: the launch detuning `D` (order `s^2` for a generic
launch; in the boundary layer `D = O(s^4)` and it merges with the next), the
averaged-quadrupole `b6` (order `s^6`, giving `Phi` together with the detuning), the
order-nine `Psi` (`s^9`), and then `s^10, s^11, ...`. The fate is the sign of the **first
nonzero** coefficient. This gives the precise status of P's phrase "one fixed clock
order":

* Every launch whose coefficient sequence is not identically zero is decided at a finite
  order, and the first three coefficients `D, b6, Psi` are explicit. P in this
  pointwise-per-launch sense holds off the nested tie sets `{Phi = 0}`, then
  `{sin(2(phi_s-psi)) = 0}`, etc.
* P as a **single fixed order for the whole compact family** is *not* established here:
  order two decides the generic launch and order six the boundary layer, so no one of
  `2, 6` works for all launches; and on the tie sets the deciding order grows. A proof would
  need the notes' no-algebraic-arc descent, showing the first nonzero coefficient is bounded
  in order over the family — i.e. that no admissible algebraic arc is flat. That descent is
  not carried to the radial small-`H` strip here. This is the residual of P, named in
  section 10.

**Not claimed.** That `B_inf` is nonzero on the tie sets at all orders (the flat case is not
excluded); that the notes 129/130/181/182 are true; that a zero-speed parabolic departure
occurs from any rational start; that this closes node R or M0 (it fixes only the first-leg
orders).

## 9. Equal masses (P-eq)

By §4, `b6 = -C(1-3e3^2)` with `C > 0` at equal masses too (`mu = m/4`). So off the magic
angle the outer fate is decided at the same order six, and on the tie set at the same order
nine with the same coefficient structure (5.1), independent of the mass difference. The
outer functional does not see `d = (m1-m2)/m`. This confirms the predecessor's correction of
r2 §4: the equal-mass degeneracy `M_l = alpha(-gamma)^l + gamma alpha^l = 0` (odd `l`)
concerns the **inner** eccentricity descent, a different functional. Program
`b6_is_nonzero_at_equal_and_unequal_masses` (and the C-coefficient sample in `@main`).

## 10. The transfer (Theorem T) and the remaining sorries

**Transfer (r2 §5, Theorem T; K4).** Assume P, the spin slack of
[r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md), and the
rational-to-algebraic extension of the descent
([r2-g6-r-note179-sec5](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md)). Then by note
132 §3 with P in place of the eccentric first-leg theorem, for every zero-speed departure
with `e_inf = 0`, away from the pole, and every `D, H`, there are `C` and `R0` such that for
integer `R >= R0` the record has max-norm distance `> R^(-C)` from every real algebraic tuple
of entry degrees `<= D` and heights `<= R^H`, with `C > p + 3` (planar) / `p + 4` (space),
`p` the clock order (`6` off the tie set, `9` on it). Program
`transfer_interface_arithmetic` records only the exponent arithmetic; the transfer itself is
`sorry`. The ceiling `C(H) > 2H + 5` (r2-g6-r-ch-exponent-chain) still applies.

**Named sorries** (`--sorries` lists these two; down from the predecessor's four):

* **R1 `subleading_tie_set_after_order_nine`.** The tie set `{Phi = 0}` and the order-nine
  tie set `{sin(2(phi_s-psi)) = 0}` where the deciding order is ten or eleven; and the
  boundedness of the deciding order over the compact family (section 8). This is the
  residual of P after the leading-order proof.
* **R2 `transfer_of_the_first_leg_to_records`.** The transfer of this section.

**Discharged from the predecessor (attributed; its text is not in the repository).** K1
(`averaging_remainder_of_the_outer_energy` in the prior draft) is now the hand lemma of
section 6, checked arithmetically; K2 (`magic_angle_e3_squared_one_third`) and K3
(`subleading_tie_set_at_order_six`) are corrected and merged into R1. The four names and
the "four sorries" count are quoted from the author's earlier draft and cannot be checked
against a recovered text (provenance note above); the mathematical content is re-derived
here and holds independently of that attribution.

## 11. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-r-return-statement-p-radial-circular.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-statement-p-radial-circular.chem.py
uv run ruff check three_bodies/leaves/b4-r-return-statement-p-radial-circular.chem.py
uv run ruff format --check three_bodies/leaves/b4-r-return-statement-p-radial-circular.chem.py
```

Recorded exactly. `chemlean`: four printed lines then
`not finished (25 theorems; resting 2 on sorry, 1 on assumptions)`. `--sorries` lists
`subleading_tie_set_after_order_nine` and `transfer_of_the_first_leg_to_records`; the one
"assumptions" is the `given` hypothesis of `b6_is_nonzero_exactly_off_the_magic_angle`.
`ruff check` prints `All checks passed!`; `ruff format --check` prints
`1 file already formatted`. The `@main` prints:

    quadrupole average <3(n.e)^2-1> for e3 = 0: 1/2 = (1-3e3^2)/2
    octupole average: 0 (parity, f(phi+pi) = -f(phi))
    b6 (unequal 1,2,3, e3 = 3/5): 2/75 (e3^2 - 1/3 > 0), C = 1/3
    b6 (equal 1,1,3, e3 = 0): -5/16 (e3^2 - 1/3 < 0)

No float run; no grid check. `--sorries three_bodies/general_theorem.chem.py` was not run:
no file there was changed. No node closes.
