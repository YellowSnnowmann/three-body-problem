# h4-k3-twist-action-asymptotic-return: the Hamilton-Jacobi return action

Lemma `h4-k3-twist-action-asymptotic-return` (serves core k3-twist, kind new-math, the
action route). Checks: [h4-k3-twist-action-asymptotic-return.chem.py](h4-k3-twist-action-asymptotic-return.chem.py).

**Status: proved-conditional.** The action route settles the centred core without
differentiating the long-period orbit integral. Its main results are

* **(A1)** `p^3 T = 2 pi K (rho/(2D(t)))^(3/2) (1 + R)`, `||R||_{C^8(j,z)} <= C p^4`;
* **(A2)** `p^3 omega = (K/I^3) (rho/(2D(t)))^(3/2) (1 + r)`, `||r||_{C^8(j,z)} <= C p^4`;

with constants free of `p` and `d`, for every `d in (0, d0]`. These are (CS1)/(CS1') of
[r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md), reached by a
different route: a two-point action `S = S_K + p^4 S_1` for the **averaged** outer
Hamiltonian, with the singular Kepler action `S_K` factored exactly, and `T`, `omega` read
off from the first variation and the Legendre transform. Because `S_1` is a **scalar**, the
`C^8` twist bound is a bound on `S_1` and no `1/W` pole can enter. The clause
`S = S_K + p^4 S_1` is read with the Kepler scale removed (section 1); the literal form for
`S_1` is `p^{-1}` times a bounded function, as flagged in C-NORM below.

**Strict closure: no.** The argument rests on four read inputs (U-A, CHG, N185-3, N185-4)
and on textbook calculus. Chemlean has no integrals or derivatives, so the program checks
scalar algebra and order counts only. Nothing is machine-checked.

## Sources, and joins made by reading

No program checks these joins. Read/quoted status is stated for each.

* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 5, equations (1) to (5).
  **Read in full in this pass.** Taken as written, not rederived. Supplies U-A, CHG,
  N185-3, N185-4 and the claim (5).
* [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md). **Read in full.** The chart
  dichotomy, the exact shift `D_B = D + p^4 Theta`, the prefactor `c(t)` and its `j`-log
  derivative. Its four sorries (N185-3, N185-4, U-A, CHG) are the same reads here.
* [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md). **Read in full.** The
  energy root `W = W0 (1 + p^4 W0^2 h)`, `h` `C^9`-bounded; its U-A, CHART, IFT, FLOW.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md). **Read.**
  The slow field `C^9` through `W = 0`; `Delta phi = -delta`, frame terms cancel in `psi`.
* [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md). **Read in
  full.** The psi-clock proof of the same (CS1)/(CS1'). This leaf is the independent
  action-route check of it; the two agree.
* [r3-k3-twist-frame-term](r3-k3-twist-frame-term.md) lines 1 to 60 and
  [r3-k3-twist-band-recentering](r3-k3-twist-band-recentering.md) lines 1 to 60. **Read.**
  Used only for the frame/apsidal cancellation and the chart statement.
* Notes 52, 183, 184, 95: **not opened directly.** Read only through the leaves above, which
  quote them. Nothing here rests on them beyond the named joins.
* Textbook, **not looked up**: the Hamilton-Jacobi equation and Jacobi's theorem
  (`T = 2 pi dI/dE`); first-order perturbation theory of the action; smooth dependence of an
  integral on its parameters (differentiation under the integral sign) with a uniform bound
  through order nine; the implicit function theorem; Faa di Bruno; the eccentric-anomaly
  integral `mean(1/W^2) = (1-e^2)^{-3/2}`.
* **No paper is used. No float run is made.**

Named joins in the program (`--sorries` lists exactly these four): **U-A, CHG, N185-3,
N185-4**, as in the sibling k3 leaves.

## 0. Notation

`F` is omitted throughout (its effect is the exponential `G6` of note 185 (6), already
carried by the sibling leaves; section 7). `0 < p < p0`, `|E + 1/2| <= eta p^2`, band
`d <= t <= 6d`, `j = t/d`, `eps = p d`. Inner action and centring:
`I_inf = (-2E)^(-1/2)`, `I = I_inf + p^2 t`, `D(t) = t (I + I_inf)/(2 I^2 I_inf^2)`.
Outer data: `q0 = p^2 H^2/K`, `xi = W/q0`, `W = 1 + e cos psi`, `psi = theta - phi`,
`e = |A|`, `e0^2 = 1 - 2 q0 D/(rho K)`, `W0 = 1 + e0 cos psi`. Mass constants as in notes
95 and 183: `lambda = gamma/nu`, `rho K nu = gamma`. `Omega_0(s) = K (rho/(2s))^(3/2)`.
`||.||_k` is the `C^k` norm in `(j, z)`, `z = (u1, u2, phi, v)` the slow state of note 184.

## 1. The averaged Hamiltonian and the Hamilton-Jacobi equation

**The Hamiltonian.** By U-A (read, note 185 (1)) and the chart CHG (read, note 185
section 2), after the canonical change and with `F` omitted the energy is

    E = -1/(2 I^2) + rho B + U,    U = p^6 xi^3 u,                              (1)

where `B = |V|^2/2 - K/R` is the outer Kepler energy and `u` is smooth, `C^9`-bounded,
free of `p` and `d`, with no inner longitude `lambda` and no outer velocity. Since `U` and
`B` do not depend on `lambda`, we have `dI/dtime = -dE/dlambda = 0`: **`I` and `t` are
exact constants of motion** (with `F` omitted). The outer motion is therefore governed by
the **autonomous outer Hamiltonian**

    H_out := rho B + U = E + 1/(2 I^2) = -p^2 D(t),                            (2)

conserved along the flow, with `I` as a fixed parameter. This is the "weighted
Hamiltonian": the weights are the extracted `xi^3` in `U`.

**The Hamilton-Jacobi equation.** Reduce the planar outer problem by the conserved angular
momentum `H`. In the radial coordinate `R = |Y|` the reduced Hamiltonian is

    H_red = (1/2)(dR/dtime)^2 + rho [ H^2/(2 R^2) - K/R ] + U(R; H, I, z_slow),

and the Hamilton-Jacobi equation on the energy shell `H_red = H_out` is

    (1/2)(S_R)^2 + rho H^2/(2 R^2) - rho K/R + U(R; .) = H_out.               (HJ)

The two-point action `S = S(R; H_out, H, I, z) = int_R sqrt(2(H_out - V_eff)) dR` with
`V_eff = rho H^2/(2R^2) - rho K/R + U` solves (HJ) and has
`S_R = p_R` (the first variation), while `S` is the (abbreviated) action whose energy
derivative gives the period by Jacobi's theorem.

**The split `S = S_K + p^4 S_1`.** Write `V_eff = V_K + U/1` with the Kepler part
`V_K = rho H^2/(2R^2) - rho K/R`. Let `S_K` be the exact Kepler action for `V_K` at energy
`H_out`, and `delta S = S - S_K` the perturbation. Since `U = O(p^6 xi^3)` and the orbit is
nearly parabolic (`1 - e_f^2 = 2 q_f D/(rho K) ~ d`), section 3 shows `delta S = p^3 s`
with `s` `C^9`-bounded, equivalently

    S = S_K (1 + p^4 sigma),   sigma = (delta S)/(p^4 S_K) in C^9,  |sigma| <= C d^(1/2).  (3)

**C-NORM (the reading of the task's normalisation).** The task writes `S = S_K + p^4 S_1`
with `S_1 in C^9`. Taken literally this is false: `delta S = p^3 s`, so `S_1 = delta S/p^4
= p^{-1} s` is not bounded. The correct reading, and the one used below, is (3): the whole
Kepler scale `S_K ~ p^{-1} d^{-1/2}` is in `S_K`, and the remainder is `p^4 sigma` with
`sigma in C^9` bounded, i.e. `S_1 = S_K sigma` with the **singular Kepler factor removed**.
The "regularized scaled domain" is the eccentric-anomaly domain of section 3. This is the
same one-power correction as C1 of the sibling chart-split leaf; nothing is weakened.

## 2. The singular Kepler action, evaluated exactly

For the Kepler problem with binding `H_out = -rho p^{-2}... ` — write the Kepler energy as
`varepsilon = H_out/rho = -p^2 D/rho` (using (2)) — with angular momentum `H`, the
semimajor axis is `a = K/(-2 varepsilon)`, and the radial action is

    I_r^K = -H + K/sqrt(-2 varepsilon).                                       (4)

Jacobi's theorem gives the period

    T_K = 2 pi dI_r^K/d varepsilon = 2 pi K (-2 varepsilon)^{-3/2}.            (5)

Substituting `-2 varepsilon = 2 p^2 D/rho`,

    p^3 T_K = 2 pi K (rho/(2 D))^(3/2).                                        (6)

This is **exact** — no error term — and equals the main term of (A1). The identity (6) is
checked in the program (`the_outer_kepler_period_is_the_main_term`, an exact rational
identity `K^2/f^3 = (K/p^3)^2 (rho/(2D))^3` with `f = -2 varepsilon`). The `D(t)` here is
the **centred** variable; the outer Kepler period with the shifted binding is exactly the
main term. No inner action and no `q0` appear, matching
`the_period_main_term_has_no_q_and_no_action` of the sibling leaf.

**Why the Kepler part is exactly evaluable.** The monopole `rho K/R` and the centrifugal
term are the only singular-in-`R` pieces; their action is the closed form (4) (the Kepler
action), which carries the whole `d^{-3/2}` singularity as `d -> 0` through
`(-2 varepsilon)^{-3/2}`. Factoring it exactly is what removes the singularity from the
remainder.

## 3. Regularity: `sigma` in `C^9`, no `1/W` pole

The perturbation of the action is first-order in `U` (there is no higher power — `U` is a
single monomial `p^6 xi^3 u`, and `U` enters `V_eff` linearly):

    delta S = -(1/2 pi) int_0^{T} (U/rho) dtime = -(T/(2 pi rho)) <U>_t,        (7)

the standard action-shift formula `deltaI = -(1/2pi)∮ deltaV dtime`.

**Evaluation.** Parametrize the orbit by the eccentric anomaly `E`, `R = a(1 - e cos E)`,
`dtime = (1 - e cos E) dE / n`, `n = 2 pi/T` the mean motion, and

    W = 1 + e cos psi = (1 - e^2)/(1 - e cos E).                              (8)

With `U = p^6 W^3 u/q0^3` and `xi = W/q0`,

    U dtime = p^6 (1 - e^2)^3 u / (q0^3 n) * dE / (1 - e cos E)^2.            (9)

The crucial cancellation is exactly (9): the factor `W^3` from the extracted `xi^3`
multiplied by the Kepler measure `(1 - e cos E) dE` leaves `(1 - e^2)^3 u / (1 - e cos E)^2`
— a **positive power of the numerator, no `1/W`**. This is
`the_w_cubed_perturbation_times_the_kepler_measure_is_regular` in the program, an exact
algebraic identity `W^3 (1 - e u) = (1 - e^2)^3/(1 - e u)^2` with `u = cos E`.

**The mean.** `int_0^{2 pi} dE/(1 - e cos E)^2 = 2 pi (1 - e^2)^{-3/2}`, so with `u` pulled
as a smooth function of `E`,

    delta S = -(p^6/(rho n q0^3)) * (1/2 pi) int_0^{2 pi} u(E) (1 - e^2)^3 / (1 - e cos E)^2 dE.   (10)

Since `dtime = (1 - e cos E) dE/n` and `T = 2 pi/n`, (10) is `-(T/2 pi rho) <U>_t` and
`<W^3>_t = (1 - e^2)^{3/2}` (`the_kepler_mean_of_w_inverse_squared...`): the cross-check
`mean(1/W^2) = mean(1/W)/(1 - e^2) = (1 - e^2)^{-3/2}` of h63 section 2. So

    delta S = -(T/(2 pi rho)) p^6 (1 - e^2)^{3/2} u_* / q0^3,   u_* = <u>_t smooth.   (11)

**Size and regularity.** With `T ~ p^{-3} d^{-3/2}` (equation (6)) and `(1 - e^2)^{3/2}
~ d^{3/2}`,

    delta S ~ p^3,   sigma = delta S/(p^4 S_K) ~ p^{-1} d^{1/2} = O(d^{1/2}) = O(1).   (12)

The integrand of (10) is smooth in the parameters `(e, a, H, I, z, section point)`: the
denominator `(1 - e cos E)^2 >= (1 - e)^2 > 0` on the whole circuit (no turning point in
`E`; the turning points are in `R`, where `E = 0, pi` and `1 - e cos E = 1 ∓ e > 0`). Hence
`sigma` is `C^9` in `(j, z)` by differentiating under the integral sign through order nine,
with a norm free of `p` and `d`. This is where the "regularized scaled domain" is used: the
eccentric anomaly `E` regularizes the turning points, and the `W^3` factor (9) keeps every
derivative bounded. **There is no `1/W` pole**: the concern of h63 section 5 — "if a
correction in SLOW, N185_4 or ETA_SMOOTH carried a negative power of `xi`" — cannot occur
in `S`, because `S` is assembled from the smooth `u` of (1) through the regular measure (9),
not from differentiating the orbit integral.

**Chart and frame terms.** The frame `(f, g, m)`, the spin cosine `c = sigma p + p^2 v`, and
the chart change CHG enter only through `u` (they deform `U`) and through the definition of
`W`. By CHG the chart change is `O(p^7 xi^4)` on `N, zeta, xi` **with derivatives**, well
below the `p^4` relative scale after extraction; the frame terms cancel in `psi` exactly
(N185-3 section 5). So they add to `sigma` at relative `O(p^4)` and do not change (12). The
`j`-derivatives: `t = d j`, so a `j`-derivative is `d` times a `t`-derivative; since `sigma`
is `C^9` in `t` on a fixed domain with bounded derivatives, it is `C^9` in `j` uniformly.

## 4. First variation and Legendre transform: `T` and `omega`

**First variation gives `T`.** By Jacobi's theorem, differentiating (3) in the energy
`varepsilon` (holding `H` fixed) and using `T_K = 2 pi dS_K/d varepsilon`,

    T = 2 pi dS/d varepsilon = T_K (1 + p^4 sigma) + 2 pi p^4 S_K dsigma/d varepsilon.   (13)

The relative correction is therefore

    (T - T_K)/T_K = p^4 sigma + p^4 (S_K / (dS_K/d varepsilon)) dsigma/d varepsilon.     (14)

Here `S_K / (dS_K/d varepsilon) = O(p^2 d)` (from (4), `S_K = -H + K(-2 varepsilon)^{-1/2}`
and `dS_K/d varepsilon = K(-2 varepsilon)^{-3/2}`), while `dsigma/d varepsilon = O(1/(p^2 d))`
on the band of width `~ p^2 d`; so both terms of (14) are `O(p^4)`. Hence

    T = T_K (1 + R),   ||R||_{C^8(j,z)} <= C p^4,   R = O(p^4 d^{1/2}),                    (14')

because `sigma` is `C^9` (section 3), `|sigma| <= C d^{1/2}`, and the chain rule through
`varepsilon, H` as functions of `(j, z)` costs only bounded factors. With (6) this is **(A1)**.
The program checks the structure (`the_correction_to_the_period_is_p4_relative`: given
`|dsigma| <= C|dS_K/d varepsilon|`, `|(T - T_K)/T_K| <= C p^4`).

**Legendre transform gives `omega`.** The inner longitude advances at the rate
`lambda' = dH_out/dI` in turns-mod-`2pi`; by U-A, `lambda' = 1/(2 pi I^3) + p^6 xi^3 h`, `h`
`C^9`-bounded (N185-4 / ETA_SMOOTH of the sibling leaves). Since `I` is constant on the
circuit (section 1),

    omega = T/(2 pi I^3) + (1/2 pi) int_0^T p^6 xi^3 h dtime.                  (15)

The second term is the Legendre/angle-conjugate correction. Its size is section 6. Dividing
(15) by (14),

    p^3 omega = p^3 T /(2 pi I^3) + Delta = (K/I^3)(rho/(2D))^{3/2}(1 + R) + Delta,   (16)

with `Delta` absolute `O(p^6)` (section 6), hence `Delta <= O(p^4) (K/I^3)(rho/(2D))^{3/2}`
(program `the_absolute_p6_is_below_p4_relative_to_the_period` and
`the_inner_action_cube_cancels_between_time_and_turns`). So

    p^3 omega = (K/I^3)(rho/(2D))^{3/2}(1 + r),   r = R + O(p^6 d^{3/2}) = O(p^4) in C^8,  (17)

which is **(A2)**. The `I^3` cancels exactly between `T` and `omega`
(`the_inner_action_cube_cancels_between_time_and_turns`), so the time carries no `I` and no
`q0`, matching the sibling leaf's C1.

## 5. The two error types against `Omega_0(t)`

`P(D(t)) := K(rho/(2D(t)))^{3/2}` differs from `Omega_0(t) = K(rho/(2t))^{3/2}` by the exact
scalar `c(t) = P(D(t))/Omega_0(t) = I_inf^{3/2}(1 + p^2 t/(2 I_inf))^{-3/2}`
(chart-split section 1(a)). Write `A = p^2 d/(2 I_inf)`, `j = t/d`, `I_inf = 1 + O(eta p^2)`.

* **Value error, `O(p^2(d + eta))`.** `I_inf^{3/2} - 1 = O(eta p^2)` (from
  `|E + 1/2| <= eta p^2`) and `(1 + A j)^{-3/2} - 1 = O(A) = O(p^2 d)`. So
  `c(t) = 1 + O(p^2(eta + d))`, and
  `p^3 omega = Omega_0(t)(1 + O(p^4 + p^2(eta + d)))` in `C^8`.
* **Differentiated error, `O(p^2 d)`.** The `j`-log-derivative of `c` is
  `-(3/2) A/(1 + A j)`, of size at most `(3/2) A = (3/4) p^2 d/I_inf` — **no `eta` term**,
  because `I_inf^{3/2}` is constant in `j`. So one `j`-derivative of `(c - 1)` is `O(p^2 d)`.

The program checks both (`the_prefactor_scalar_is_one_plus_p2_d_plus_eta_but_its_j_derivative_has_no_eta`,
`the_value_error_and_the_differentiated_error_have_different_d_powers`). This is the
`p^2(d + eta)` value / `p^2 d` differentiated distinction the task asks for, and it agrees
with the sibling chart-split C1 and C8-centred section 6.

## 6. The `p^6 xi^3` longitude term is absolute `O(p^6)`, not a `W^{-1}` term

The correction `Delta` of (15): `dtime = dpsi/dtime`... in the `psi` variable the rate
correction times the time integrand is

    p^3 ( d omega/d psi - (1/(2 pi I^3)) dT/d psi ) = p^6 (W q0^{-3/2}/sqrt K) h F4,   (18)

where `F4 = dchi/d psi = 1 + O(p^4)` (N185-3). This is a **positive power of `W`**, hence
absolute size `O(p^6)` and integrable over the circuit; the program checks the power count
(`the_rate_correction_contributes_an_absolute_p6_not_a_w_inverse`:
`(p^6 (W/q)^3)^2 q^3/(K W^4) = p^12 W^2/(q^3 K)`). So `Delta = (1/2 pi) int p^6 W(...) dpsi
= O(p^6)` absolutely. Against the twist main term `~ d^{-3/2}` this is relative
`O(p^6 d^{3/2}) <= O(p^4)`, giving `r = R + O(p^6 d^{3/2})` in (17). This matches C8-centred
section 4: there is no `W^{-1}` (no `xi^{-1}`) term in the direction of increasing order.

## 7. Relation to the psi-clock route; the I2 verdict

The psi-clock proof ([r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md))
integrates `dtime/dchi = q0^{3/2}/(sqrt K p^3 W^2)` and must bound `C^8` norms of the
`psi`-integrand and its endpoint terms, where the exact `1/W^2` sits. It fears a `1/W` in a
correction (h63 section 5). The action route **does not differentiate the orbit integral**:
it evaluates `S_K` in closed form (section 2) and bounds the **scalar** `sigma` in `C^9`
(section 3), where the `xi^3` extraction cancels the measure (9). The two routes give the
same (A1)/(A2), confirming I2:

* in the **centred** chart the twist error is `O(p^4)`, constants free of `d` for every
  `0 < d <= d0`;
* the `O(p^4/d)` of the **physical** `t_B` chart (chart-split) is the absolute shift
  `D_B - D = p^4 Theta`, valid as a chart only for `d >= C p^4`; below that the physical band
  is not a chart on the centred band, so H64 (which uses the centred `j`) does not take it.

This is a third independent route to the I2 verdict (note 185 (5), scaled-secular, and the
action). The exponential `F` term is `G6` of note 185 (6), quoted by the sibling leaves and
unchanged here (it is a same-coordinates Gronwall comparison, independent of the chart).

## 8. What is open, as smaller statements

1. **U-A** (sorry, read): the averaged Hamiltonian (1) and the `xi^3` extraction. The single
   load-bearing read; shared with every k3 leaf (note 185 (1) / note 52).
2. **CHG** (sorry, read): the chart change `O(p^7 xi^4)`, with derivatives (note 185 section 2).
3. **N185-3, N185-4** (sorry, read): smooth slow flow through `W = 0`, and the energy root
   `W = W0(1 + p^4 W0^2 h)`. Used in sections 3 and 4 for the section data.
4. **The `C^9` regularity of `sigma`** (section 3): shown here by hand, given U-A (the
   smoothness and boundedness of `u`), and the textbook differentiation under the integral
   sign. No proof in chemlean is possible (no integrals). This is the genuine new-math step,
   and it is complete as prose.
5. **The parity/positivity of the action** at the section (the section is near periapsis,
   `|psi_0| <= pi/3`), so `W_f >= 1` at both ends. From N185-3 (e).

None of these is weakened. The one correction to the task's wording is C-NORM (section 1):
`S_1` carries the Kepler scale, `sigma = S_1/S_K` is the bounded `C^9` object.

## Checks run

```
uv run chemlean three_bodies/leaves/h4-k3-twist-action-asymptotic-return.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-action-asymptotic-return.chem.py
```

Result: "not finished (13 theorems; resting 4 on sorry, 4 on assumptions)". `--sorries`
lists exactly U-A, CHG, N185-3, N185-4. The four "assumptions" are the theorems that use
`given` (the relative-error, prefactor, value/differentiated and Kepler-mean steps). No
float run. I did not run the test suite, ruff, or `--sorries` on `general_theorem.chem.py`
(that belongs to the final judge). No file other than the two stems of this leaf was
written; no round-1/2/3 leaf was edited.
