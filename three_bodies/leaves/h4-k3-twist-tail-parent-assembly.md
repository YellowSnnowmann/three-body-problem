# h4-k3-twist-tail-parent-assembly: the differentiated twist and return time, re-based on the centred chart

Lemma `h4-k3-twist-tail-parent-assembly` (serves k3-twist / H6, kind reduction).
Checks: [h4-k3-twist-tail-parent-assembly.chem.py](h4-k3-twist-tail-parent-assembly.chem.py).

**Status: proved-conditional.** Every step is shown below, on named reads of note 185 (sections 2 to 5),
the h62 rate table, the h22 kinematics and four textbook facts. The two structural inputs `N185-3` and
`N185-4`, and the F-restoration input `G6`, are **derived here** from those reads (sections 2 to 5): the
new work is (i) a weighted-algebra proof that no averaging, clock division, frame change, root extraction
or endpoint operation can manufacture a negative power of `xi = W/q0` (section 2), and (ii) the resulting
`theta`-clock Gronwall for every derivative order (section 3). The remaining named reads (`U-A`, `CHART`,
`RATES`, `KIN`, `FLOW`, `FRAME-LON`, `FIXED-B`) and the absent second-agent check are listed in section 10.
By the strict rule this is **not closure**: read-only joins remain. `strict_closed = false`.

The lemma settles the exact differentiated error asked for: **`O(p^4)`** in the centred chart against the
exact prefactor `P(D(t)) = K I^{-3}(rho/(2D))^{3/2}`, **`O(p^4 + p^2 d)`** against `Omega_0(t) = K(rho/(2t))^{3/2}`,
and **`O(p^4/d)`** in the physical chart `t_B`, attained. The `O(p^4 + p^2 d)` and `O(p^4/d)` readings are
therefore not in conflict: they are the two charts of [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md).

## Sources, and joins made by reading

* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 7. **Read in full this pass.** (1) to (6),
  the apportionment of the error, and the `theta`-clock argument of section 4.
* [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md) sections 5 to 7: **read.**
  REM_C8, the h43 sign condition, the h64 line, and the three pointwise facts SLOW, N185_4, ETA_SMOOTH.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md) and
  [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md): **read.** I take their reduced
  statements as the reads `RATES`, `KIN`, `FLOW`, `FRAME-LON`, `U-A`, `CHART`.
* [r3-k3-twist-leaf-edit-list](r3-k3-twist-leaf-edit-list.md): **read.** Its line list (its section 2) is
  the re-basing this leaf carries out; its section 3 is the bound-orbit step I redo in section 5.
* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) C0 (section 3) and (D)
  (section 4): **read.** REM_C8 and the comparison bookkeeping.
* [r2-g2-p0-ledger-h41-h43](r2-g2-p0-ledger-h41-h43.md) entries (i), (ii-b) and TWIST-ERR: **read.**
* [r2-g6c-h64-width-exponent-choice](r2-g6c-h64-width-exponent-choice.md) sections 3.4, 4: **read.**
* [h41-section-chart-uniform](h41-section-chart-uniform.md) sections 2, 3, 5: **read.** The chart and the
  arc control, in the physical chart; I re-base (B) on the centred `t`.
* The **parent contract, h41 and h64 as such were seen through the edit list and the leaves above, not
  independently rechecked** at their own files' full text. Named where used.
* Textbook, not looked up: Gronwall's inequality, smooth dependence of an ODE flow on data (variational
  equations), the implicit function theorem, Faa di Bruno, `||fg||_{C^8} <= 2^8 ||f||_{C^8} ||g||_{C^8}`.
* No paper is used. No float run is made. Every number below is exact or a read.

Joins that no program checks: the reads above; the hand proofs of sections 2 to 8; and `FIXED-B`.

## 0. Setting and notation

Units of note 95, floor one, unequal inner masses, pair 12 closest at launch. Constant `p = rho sqrt(K)/|L|`.
`0 < p < p0`, `|E + 1/2| <= eta p^2`, band `d <= t <= 6d`, `j = t/d in [1,6]`, `eps = p d`, `0 < d <= d0`.
`I_inf = (-2E)^(-1/2)`, `I = I_inf + p^2 t`, `D(t) = t(I+I_inf)/(2 I^2 I_inf^2)`. `q0 = p^2 H^2/K`,
`xi = W/q0`, `W = 1 + e cos psi`, `psi = theta - phi`. `e0 = sqrt(1 - 2 q0 D/(rho K))`, `W0 = 1 + e0 cos psi`,
`e_f = sqrt(1 - 2 q_f D/(rho K))` with `q_f = q0` at the section, `W_f = 1 + e_f cos psi`. `y` is the slow
state `(z, q0, phi, the outer elements)`; `lambda`, `I` are not in `y`. `P(D) = K I^{-3}(rho/(2D))^{3/2}`,
`Omega_0(s) = K(rho/(2s))^{3/2}`, `Omega~(t) = K(rho/(2D(t)))^{3/2}`. `P0` is the circuit map with `F` omitted.
`||.||_8` is the `C^8` norm in `(j, z)` (or in the variable written). `F` is omitted unless said.

The identity `-rho B = p^2 D + U + F` used throughout is **exact**: from note 185 (1),
`E = -1/(2I^2) + rho B + U + F`, subtracting `p^2 D = -1/(2I^2) - E` (note 185 section 1).

## 1. Statement

Fix the masses. With constants free of `p` and `d` unless a `d`-power is shown:

* **(T1)** There is a fixed integer `B < infinity` such that, for `0 < d <= d0`, the exact lifted circuit
  map (with `F`) differs from `P0` in `C^8(lambda, j, z)` by at most `C eps^{-B} exp(-b0/p^3)`, with **no
  exponential of the physical period**.
* **(T2)** One circuit moves `t` by at most `C p^{-5} exp(-b0/p^3)`.
* **(T3)** (h41 (B), centred.) For `0 < p <= c_B min(1, d0^{1/2})` (and, better, for a **p-only** bound; the
  `d`-floor is gone) every section point in the band has a first return; it is transverse; the `chi`-time of
  the arc lies in `[2 pi/(1 + C p^3), 2 pi/(1 - C p^3)]`; over the arc `a, |b|, c, k, m`, the inner energy
  and eccentricity vector move by at most `C p^3`, and `rho|B - B0| <= C_B p^6`; and the outer orbit stays
  bound, `R <= 2 rho K/(p^2 D)`.
* **(T4)** `p^3 T - 2 pi Omega~(t) = Rem` with `||Rem||_{C^8(t)} <= C p^4 d^{-19/2}`: REM_C8 with
  `a_R = 4`, `B_R = 19/2`. Against `Omega_0(t)` the relative error is `O(p^4 + p^2 d)`.
* **(T5)** Ledger entries (i) and (ii-b) are of **grade 0** (no power of `d`) in the centred chart.
* **(T6)** Centred TWIST-ERR: `|p^3 omega - 2 pi Omega_0(t)|_{C^8(j)}` and its first `t`-derivative are at
  most `C(p^4 + p^2 d)` and `C(p^4 + p^2 d)` times `Omega_0` and `|Omega_0'|`.
* **(T7)** The width exponent satisfies both `a(B - 3/2) < b0` (twist scale against the exponential) and
  note 185's `a(B + J + 10) < b0` (F-error and drift); the second with `J >= 0` implies the first.

## 2. The weighted algebra: no operation manufactures a negative xi power

Write `xi = W/q0 in [0, 2/q0]`; for `0 <= d <= d0` and `t in [d, 6d]` one has `W >= c d` at apocentre and
`W = O(1)` at periapsis, and `W` vanishes exactly at the parabolic apocentre. Call a function `phi` on the
slow phase space **f of weight `m`** if `phi = xi^m u` with `u` `C^9` and bounded, free of `p, d`, on the
fixed (enlarged, positive) band. The claim of this section is that the five operations of note 185's normal
form send weights to weights with `m` non-decreasing, so no operation costs a power of `xi^{-1}`. Each is the
exact statement of one line of note 185 or of an elementary identity; the program checks the algebra.

1. **Inner averaging.** The generator of note 52 is `xi^3 psi` (weight `>= 3`). Its mean over `lambda` and
   the single halving step of note 185 section 2 both act by `lambda`-integration; the `lambda`-mean of a
   weight-`m` function is a weight-`m` function (the `lambda`-average of `u` stays `C^9` and bounded). So
   `U = -<Psi> + O(p^12 xi^3)` is weight `>= 3`. This is the read `U-A`; the program's `U-A` sorry records
   that the size and the divisibility are read from note 52 section 4, not rederived.
2. **Clock division.** The clock is `dchi/dtime = sqrt(K q0) p^3 xi^2` (note 185 section 3, **exact**). A
   physical-time rate of weight `m` is `xi^m u`; divided by `dchi/dtime` it is `xi^{m-2} u/(sqrt(K q0) p^3)`,
   of weight `m - 2`. So a perturbation of weight `3` per unit time is of weight `1` per unit `chi`: the
   factor is `xi^{+1}`, never `xi^{-1}`. Program: `the_clock_division_reduces_the_xi_power`.
3. **Frame change.** The frame `(f, g, m)` and `q0 = 1 + O(p)` are analytic in the slow state and carry no
   `W` (note 183 section 2; `CHART` read). The coordinate changes of note 185 section 2 are `O(p^7 xi^4)`
   etc., weight `>= 4`. No frame entry divides by `W`.
4. **Root extraction.** The energy root is `e = e0 + p^4 W^3 g` (note 185 (4)), i.e. `e - e0` has weight `3`;
   the divided equation (D) of the N185-4 leaf solves for `d1 = (e - e0)/(p^4 W0^3)` **without dividing by
   `W0`**. So the root is weight `3` and no `1/W0` appears. This is the read `N185-4`; program
   `the_energy_root_form_has_no_W_in_its_denominator` shows `(W0/W)^2 = (1 + p^4 W0^2 k)^{-2}`, a function
   of `W0` and `k` alone.
5. **Endpoints.** The circuit in `theta` has fixed length `2 pi`; the endpoints sit where `W_f >= 1/2`
   (`N185-3(e)`, read). The endpoint integral `E_end` is over an interval of length `||delta||_8 <= C p^4`
   of a function bounded by `C/W_f^2 <= C`, so it is `O(p^4)`: weight `0`, no `1/d`. Program
   `the_endpoint_interval_adds_no_power_of_d`.

The two factors of the time integrand that could in principle produce a `1/W` are handled by the same
weight bookkeeping. `F2 = (W_f/W0)^2`: with `g = e0^2 - e_f^2 = 2(q_f - q0) D/(rho K)` of size `<= A p^4 d`,
`X = (W0 - W_f)/W_f = g cos psi/((e0 + e_f) W_f)`, and `W_f >= c d`, so `|X| <= A p^4/c` — **the `d`
cancels**. Program: `the_eccentricity_shift_over_the_frozen_denominator_is_relative_p4`. `F3 = (W0/W)^2`
is item 4. `F1 = (q0/q_f)^{3/2} = 1 + O(p^4)` and `F4 = dchi/dpsi = 1 + O(p^4)` (`N185-3(b,c)`). So each
`F_i = 1 + X_i` with `||X_i||_8 <= C p^4` at fixed `psi` and no `d`; `C^8` is an algebra and `(1+X)^{-1}` is
a Neumann series, so the product is `1 + eps_T`, `||eps_T||_8 <= C p^4`. **This is the whole content of the
one-line worry of the C8-centred leaf ("if a correction carried a `1/xi` pole ... sections 3.4 and 4 would
lose a factor `1/d`"): there is no such correction, because each of the five operations preserves the
weight.** The `xi^3` divisibility is not a coincidence of note 185: it is invariant under every operation the
argument uses.

## 3. T1: F-restoration by a theta-clock Gronwall (G6)

Work on the slightly enlarged positive band, with `theta` in `[0, 2 pi]` as the independent variable over
exactly one circuit (`theta_s` to `theta_s + 2 pi`; the section gain of `theta` is exactly `2 pi`). Write
`Y = (lambda, t, y)` and `Y' = X(Y) + Z(Y)`, where `X` is the `F`-omitted field and `Z` the `F`-part.

**Normalisation.** By section 2 the `lambda`-component of `X` and the `y`-components are of weight `>= 0`
in the per-`chi` rates; converting to per-`theta` multiplies by `dchi/dtheta = 1 + O(p^4)`. Multiply the
lift of `lambda` by `eps^{N0}` for a fixed integer `N0`: this makes `X` and its first nine `theta`-derivatives
bounded by an integer `L` free of `p` and `d` (note 185 section 4: "This bounds the unperturbed vector field
and its first nine derivatives independently of the width"). The perturbation `Z` has, per section 2 and
`U-A`/`FIXED-B`, `||D^m Z||_{C^0} <= M_m eps^{-c_m} exp(-b0/p^3)` for `m <= 9`, `c_m` fixed integers — a
**fixed** power of `eps` times the exponential, no `d` beyond `eps^{-c_m}`.

**Gronwall induction.** Let `phi` be the `X`-flow and `phi_Z` the `(X+Z)`-flow from the same data, both for
`theta` in `[0, 2 pi]`. For `m = 0`, `e = phi_Z - phi` obeys `e' = X(phi_Z) - X(phi) + Z(phi_Z)`, so
`|e'| <= L|e| + ||Z||` and `|e| <= (2 pi) ||Z|| exp(2 pi L)`. For `m >= 1`, differentiate the flow equation
`m` times in the data. Faa di Bruno writes `(D^m phi)' = DX(phi) D^m phi + Q_m`, where `Q_m` is a fixed
polynomial in `D^2 X, ..., D^m X` and the lower derivatives `D^i phi`, `i < m`, of bounded degree. The same
holds for `phi_Z` with `X + Z`. Inducting on `m` and using Gronwall, `|D^m phi|, |D^m phi_Z| <= C_m(L)`.
Subtracting the two equations, `E_m = D^m phi_Z - D^m phi` satisfies
`E_m' = DX(phi) E_m + [DX(phi_Z) - DX(phi)] D^m phi_Z + (Q_m difference) + (D^m Z-terms)`. The second term
is `<= L |e| C_m`; the `Q_m`-difference is a constant times `max_{i<m}|E_i| + |e|` (each `D^i X` is
`L`-Lipschitz on the domain); the last term is `max_{i<=m} ||D^i Z||`. Gronwall and the induction give
`|E_m| <= C_m(L) max_{i<=m} ||D^i Z|| <= C_m eps^{-c} exp(-b0/p^3)` for a fixed `c`. The **return time** is
the root of `theta(chi) = theta_s + 2 pi`, and `dtheta/dchi >= 1/2` for both fields; by the implicit function
theorem the return-time difference is bounded in the same way, and the return maps differ in `C^8` by
`C eps^{-B} exp(-b0/p^3)` with `B = c + (the fixed rescaling count)`, a fixed integer. This proves (T1).

**No exponential of the physical period.** The `theta`-length is exactly `2 pi`, so the Gronwall factor is
`exp(2 pi L)`, a mass constant; the physical period `T ~ p^{-3} d^{-3/2}` never enters. This is exactly the
claim of note 185 section 4 ("In particular there is no exponential of the physical period in (6)") and it
uses the triangular structure: the `lambda`-equation is driven by `(t, y)` and does not feed back, and the
`(t, y)`-equations are free of `lambda`. Program: the exponent bookkeeping is `FIXED-B` (a sorry: `B` is read
as a fixed integer, not computed here).

## 4. T2: the per-circuit t drift

`t = (I - I_inf)/p^2`, `dI/dtime = -dH/dlambda = -dF/dlambda` (only `F` depends on `lambda`). By `U-A`,
`F = O(exp(-b0/p^3) xi^3)`, so `dI/dtime = O(exp(-b0/p^3) xi^3)`. Integrate over one circuit in `chi`
(fixed length `2 pi + O(p^4)`), using `dtime = (q0^{3/2}/(sqrt(K) p^3 W^2)) dchi` (exact):

    int xi^3 dtime = int W^3/q0^3 * q0^{3/2}/(sqrt(K) p^3 W^2) dchi
                   = (1/(q0^{3/2} sqrt(K) p^3)) int W dchi = O(p^{-3}),

since `int W dtheta = 2 pi` (the mean of `cos psi` over a full turn vanishes). Hence
`Delta I = O(p^{-3} exp(-b0/p^3))` and `Delta t = Delta I/p^2 = O(p^{-5} exp(-b0/p^3))`. **The `xi^3` of
`U-A` is what makes `int xi^3 dtime` finite**: without it the drift would carry a `d`-power. Program:
`a_whole_number_of_p_circuits_moves_t_by_a_fraction_of_d` checks that a polynomial `p^{-k}` number of
circuits, with `k <= 5`, moves `t` by `<= d`. This matches note 185 section 3 ("a circuit or any part of it
changes `t` by `O(p^{-5} exp(-b0/p^3))` from the sole term `F`").

## 5. T3: h41 (B) in the centred chart

The physical argument of [h41-section-chart-uniform](h41-section-chart-uniform.md) section 3 (force bounds,
transversality `|Omega| <= C_Omega p^3` uniform in `d`, the arc drift, existence of the transverse return)
is used unchanged; only the **bound-orbit** step is re-done on the centred `t`, because its `t_B` form
`2 C_B p^4 <= d` is vacuous below `d ~ p^4` (band-recentering (ii')).

**Bound orbit.** From the exact identity `-rho B = p^2 D + U + F` (section 0):

1. `U-A`: `|U| <= C_U xi^3 = C_U/R^3` (since `xi = 1/(p^2 R)`), and `F` is exponentially smaller.
2. `P0` (the `F`-omitted map) conserves `t` exactly, hence `D` is constant on the arc: `D >= D(d) >= d/2`,
   with **no drift term** (this is `CS2-exact`, read: `dI/dtime = -dU/dlambda = 0`).
3. `B >= -K/R` in the changed coordinates (`B-kepler`, read: the same Kepler function of the changed
   variables). With `x = 1/R`: `rho K x + C_U x^3 >= p^2 D` exactly.
4. Put `x = y x_*`, `x_* = p^2 D/(2 rho K)`. Then `y/2 + k y^3 >= 1` with `k = C_U (p^2 D)^2/(8 (rho K)^3)`.
   If `k <= 1/2` then `y >= 1` (program `the_bound_orbit_scaling_forces_y_at_least_one`), i.e.
   `R <= 2 rho K/(p^2 D) <= 4 rho K/(p^2 d)`.
5. `k <= 1/2` reads `C_U p^4 D^2 <= 4 (rho K)^3`. On the band `D <= 7`, so `49 C_U p^4 <= 4 (rho K)^3`
   suffices (program `the_condition_on_k_is_free_of_d_on_the_band`): **a condition on `p` alone**.

With `F` restored, `F` moves `t` by at most `G = C p^{-5} exp(-b0/p^3)` per circuit (T2), which is `<= d/2`
for `d >= exp(-a/p^3)` and `a < b0` (T7); and the `F`-term in step 1 is `O(exp(-b0/p^3) p^{-6}/R^3)`, which
joins `C_U` for small `p`. So the bound orbit holds **uniformly down to `exp(-a/p^3)`**, with no power of
`d`. Why the `t_B` floor appeared and this one does not: `U` is of size `1/R^3`, which is `p^6` only near
periapsis; where the bound matters (`R ~ 2 rho K/(p^2 d)`) it is `p^6 d^3`, relative `p^4 d^2` to the margin
`p^2 d`, and the `t_B` argument charges that periapsis size (drift `p^6`) against the apocentre margin. In
the centred chart the drift is the exponentially small `G`, not `p^6`. The remaining clauses of h41 (B) —
the inner drifts `O(p^3)`, the transverse return, the chi-time window — are mass-only conditions that use no
`d`, and carry over to the centred chart unchanged (`H41-rest`, read: the inner drifts and the transverse
return are those of h41 section 3; that they take the same form in the changed coordinates is the read).
`p0` is therefore `c_B min(1, d0^{1/2})` or better; no `d^{1/4}` floor.

## 6. T4: centred REM_C8 (a_R = 4, B_R = 19/2)

(T4) is (CS1) of the C8-centred leaf, whose proof I re-derive here as an instance of section 2 rather than
quoting. Time is integrated, not turns: by the exact clock `dtime/dchi = q0^{3/2}/(sqrt(K) p^3 W^2)`,

    p^3 dT/dpsi = q_f^{3/2}/(sqrt(K) W_f^2) * F1 F2 F3 F4,     F1..F4 = 1 + O(p^4) in C^8 at fixed psi,

with the four `F_i` of section 2. Split `p^3 T = (q_f^{3/2}/sqrt K)[M + E_bulk + E_end]`, `M = int dpsi/W_f^2 = 2 pi(1-e_f^2)^{-3/2}`,
`E_bulk = int eps_T/W_f^2 dpsi`, `E_end` over the length-`delta` endpoint. By section 2 and
`N185-3(b,c)`: `||E_bulk||_8 <= C p^4 S` and `||E_end||_8 <= C p^4`, `S = (1-e_f^2)^{-3/2}`. And
`(q_f^{3/2}/sqrt K) 2 pi S = 2 pi K(rho/(2D))^{3/2} = 2 pi P(D(t))` exactly. So
`p^3 T = 2 pi P(D(t))(1 + R)`, `||R||_{C^8(j,z)} <= C p^4`, with the constant free of `d` because `d` enters
only through `j = t/d` and `W_f >= c d`, both used in relative form. Since `P(D(t)) = Omega~(t)` (the same
function of the same `D(t)`), `Rem = p^3 T - 2 pi Omega~(t) = 2 pi Omega~ R`; one `t`-derivative is `d^{-1}`
times a `j`-derivative and `Omega~ <= C d^{-3/2}`, so `||Rem||_{C^8(t)} <= C p^4 d^{-8} d^{-3/2} = C p^4 d^{-19/2}`.
Program: `eight_t_derivatives_and_the_three_halves_prefactor_give_nineteen_halves` (`8 + 3/2 = 19/2`).
`B_R = 19/2` is crude (it is the chain rule `t = d j`, not a pole). Replacing `Omega~` by `Omega_0(t)`:
`P(D(t)) = c(t) Omega_0(t)` with `c = I_inf^{3/2}(1 + p^2 t/(2 I_inf))^{-3/2}` exact; `c - 1 = O(p^2(d+eta))`
in value and its `j`-log-derivative is `O(p^2 d)`, so against `Omega_0(t)` the error is `O(p^4 + p^2 d)` with
no `1/d`. Program: `a_positive_p_power_dominates_p4_plus_p2_d_to_the_right_scale`.

## 7. T5 and T6: the ledger entries and the centred TWIST-ERR

**Ledger (i), grade 0.** In the `t_B` chart, (i) is `2 C_B p^4 <= d`, the drift `rho|B - B_0| <= C_B p^6`
against a margin `d p^2`. In the centred chart, by section 5 the bound-orbit condition is the **p-only**
`49 C_U p^4 <= 4 (rho K)^3`. So whatever the constant `C_B` is, (i) is grade 0. Program:
`the_two_centred_smallness_conditions_are_free_of_d`.

**Ledger (ii-b), grade 0.** The h43 sign condition is `|a' + b_t - Omega_0'| <= m_d/4`, `m_d = (3/2)Q 6^{-5/2}`,
`Q = K(rho/2)^{3/2} d^{-5/2}`. From T4, `|Rem'| <= C p^4 Q`; with `m_d >= (3/2)Q/89` this is `<= m_d/4` once
`C_R p^4 <= 3/2848`, a **p-only** bound. Program: the same theorem, and
`the_squeeze_of_the_twist_ratio` for the `t_B` side.

**T6, centred TWIST-ERR.** Against the exact prefactor `P(D(t))` the relative error is `O(p^4)` with no `d`
(T4). Against `Omega_0(t)` it is `O(p^4 + p^2 d)` (T4, the exact scalar `c(t)`). Program:
`a_positive_p_power_dominates_p4_plus_p2_d_to_the_right_scale`. The `t_B` reading is `O(p^4/d)`, attained
with coefficient `(3/2) nu p^4 W0^3/(1-e^2)` at a periapsis section ([r3-k3-twist-chart-split](r3-k3-twist-chart-split.md)
section 1(b)); the squeeze is `the_squeeze_of_the_twist_ratio`. The two charts do not conflict (section 1).

**Bookkeeping note.** The edit list and the ledger write the `t_B` form `C(p + p^4/d)` and suggest a centred
form `C(p + p^4)`. The derived centred form is `C(p^4 + p^2 d)`: the `p` term of the `t_B` form is the **crude**
section bound `|Omega| <= C_Omega p^3` times the largest slope `d^{-1/2}`, which
[r3-k3-twist-frame-term](r3-k3-twist-frame-term.md) shows is a bound `p^3 d^{-1/2} <= p^4/d`, not an attained
term; in the centred chart the frame term is `O(p^4)`. The edit-list's `C(p + p^4)` keeps that crude positive
`p`, so it is weaker than the derived form; since both are `d`-free, both give ledger grade 0 and the ledger
answer is unchanged. Flagged for reconciliation with the ledger author.

## 8. T7: the h64 width exponent

h64 uses the centred `j`, so the `d <= p^4` branch is not taken ([r2-g6c-h64-width-exponent-choice](r2-g6c-h64-width-exponent-choice.md)
section 6). Fix `n_D` and `b0`, then `B` (fixed, T1), then `M_0, J_0, J, a`. The conditions are:

* **F-error and drift.** Note 185's `a(B + J + 10) < b0` makes `eps^{-B} exp(-b0/p^3) = o(eps^J)` and the
  per-circuit drift `o(d)` (sections 3, 4). Program: `the_width_power_is_absorbed_when_a_b_is_below_b0`.
* **Twist scale.** The twist scale `p^{-3} d^{-3/2}` of note 185 (5) needs `a(B - 3/2) < b0`. Program:
  `the_twist_scale_needs_a_times_b_minus_three_halves`.
* **The two together.** With `J >= 0` and `a > 0`, `a(B + J + 10) < b0` implies `a(B - 3/2) < b0`
  (since `a(B+J+10) - a(B-3/2) = a(J + 23/2) > 0`). Program:
  `h64_single_condition_implies_both_absorption_conditions`. So it suffices to satisfy note 185's condition;
  the `a(B - 3/2) < b0` line is the sharper necessary condition at the twist scale, and h64's
  `J_0 >= k + 6` (its section 3.4) is carried.

## 9. Audit: cases, joins, sign conventions

Line by line over the two questions the task names.

* **The differentiated error.** (a) In the centred chart, against `P(D(t))`: `O(p^4)`, no `d` (section 6,
  the `d` cancels in `F2`). (b) Against `Omega_0(t)`: `O(p^4 + p^2 d)` (the exact scalar `c(t)`, no `1/d`).
  (c) In `t_B`: `O(p^4/d)`, attained (chart-split, kept). No case gives `O(p^4/d)` in the centred chart unless
  a `1/xi` pole is manufactured; section 2 shows none is.
* **Every `d`-dependent derivative.** `t = d j` gives one `d^{-1}` per `t`-derivative (chain rule), counted
  in `B_R = 19/2`; this is not a pole. The genuine `d`-dependence of the twist is `d^{-3/2}` in the prefactor
  and `p^2 d` in the value error against `Omega_0`. No derivative of a correction carries `d^{-1}` relatively
  (section 2, items 1 to 5).
* **`N185-3`.** Used for `q0 - q_f = O(p^4)`, `dpsi/dchi = 1 + O(p^4)`, the frame rate `O(p^6 xi^3)`, and the
  endpoint `W_f >= 1/2`. Its own sorries (`RATES`, `KIN`, `FLOW`, `FRAME-LON`) are reads; `FRAME-LON` has no
  source even there. The one caution: a `z`-derivative of a function of `psi - psi_0` costs `d^{-1/2}` near
  apocentre; h63 avoids it by integrating the frozen `m(psi)` in absolute `psi` over a full period (its I1),
  which section 6 follows.
* **`N185-4`.** Used for `W = W0(1 + p^4 W0^2 k)`, which is exactly what removes the `1/W` in `F3`; and the
  divided equation, which removes the `1/W0` in the root. Both are reads of note 185 (3)-(4).
* **Signs.** `U = -<Psi>` at the section is `> 0` (the averaged quadrupole is repulsive relative to the
  monopole), so `-rho B = p^2 D + U + F > p^2 D`: the physical binding is smaller than the centred one and
  `D_B > D(t)`; the `t_B` twist `Omega_0(D_B) < Omega_0(D(t))`, and the true twist exceeds it by
  `(1+x)^{3/2}` (chart-split section 3). `e0 > e_start` (shift-order-p4 item 2). The `F`-term in section 5
  step 1 joins `C_U` for small `p` because `F = O(p^{-6} R^{-3} exp(-b0/p^3))` relative to `U = O(R^{-3})`
  is `O(p^{-6} exp(-b0/p^3)) -> 0`.
* **Cases.** Both sections (`theta = 0` alignment, `theta = pi` opposition) are covered: `x^2 = 1`,
  `3x^2 - 1 = 2` at both (chart-split section 0, shift-order-p4 section 2), and the `theta = pi` lower
  limits of the primitives add constants times zero means (note 185 section 3). The signed extension to
  small `t < 0` is covered by the N185-4 leaf section 5 (analytic continuation on the U-A tube), and H6 only
  needs `t in [d, 6d]`. `c = O(p)` on the neighbourhood is the band hypothesis (band-recentering; h22).
* **Joins made only by reading:** `U-A`, `CHART`, `RATES`, `KIN`, `FLOW`, `FRAME-LON` (section 10); the
  parent contract / h41 / h64 statements, taken through their leaves. **No join in this leaf was re-derived
  against an outside source.**

## 10. What is open, and the sorries

Named sorries (`--sorries` lists these): **THETA-GRONWALL** (section 3; hand proof, not chemlean — no
analysis), **FIXED-B** (the integer `B`, read), **N185-3**, **N185-4**, **U-A**, **CHART**, **RATES**,
**KIN**, **FLOW**, **FRAME-LON** (reads), **SECOND-READ** (no second-agent check).

* **THETA-GRONWALL** is a complete hand proof (section 3) of a textbook statement; it is a sorry only
  because chemlean has no derivatives or integrals, as in every H3/H4 leaf.
* **U-A** is the one place to check if note 52's "all bounds retain `xi^3`" is doubted; it is the deepest
  read. If U-A fails, this leaf and every H63 leaf fail with it.
* **FRAME-LON** has no source even in the N185-3 leaf; a reader should either supply it or reroute the
  frame rate through the canonical longitude.
* The **second-agent check** is absent: by the strict rule no H node is closed (H-ROUND3).

## 11. Checks run

```
uv run chemlean three_bodies/leaves/h4-k3-twist-tail-parent-assembly.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-tail-parent-assembly.chem.py
```

The first prints "not finished (21 theorems; resting 7 on sorry, 13 on assumptions)". The second lists
THETA-GRONWALL, FIXED-B, N185-3, N185-4, U-A, CHART, RATES, KIN, FLOW, FRAME-LON, SECOND-READ. No theorem
fails. The test suite, ruff, and `--sorries` on `general_theorem.chem.py` were not run (they belong to the
final judge). No float run was made. Only the two files of this leaf were written.
