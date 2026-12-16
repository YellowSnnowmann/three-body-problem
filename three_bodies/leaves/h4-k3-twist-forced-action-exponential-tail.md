# h4-k3-twist-forced-action-exponential-tail: the forced return map by the return action

Lemma `h4-k3-twist-forced-action-exponential-tail` (serves `k3-twist`, kind new-math, tractability 3/5).
Checks: [h4-k3-twist-forced-action-exponential-tail.totum.py](h4-k3-twist-forced-action-exponential-tail.totum.py).

**Status: proved-conditional.** The propagation is shown step by step. The proof rests on the five reads
of N185-3 (U-A, CHART, RATES, KIN and the read exponential smallness of F, note 185 (1) and section 4)
and the textbook tools JACOBI (the action and its first variation), DUHAMEL, FDB (Faa di Bruno) and IFT.
Nothing rests on a paper that was not read. No float run is used as proof.

**What is new.** Note 185 (6) is the `G6` join. It is quoted in
[r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md) section 5 and in
[h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md) as a named `sorry`, and it
was read but not rederived there. This leaf reproduces it and says exactly where the horizon sits. The
route is different. Instead of differentiating the long-period orbit integral, it builds the two-point
action on the energy shell, factors the inner Kepler action `2 pi I` out **exactly**, and reads the return
time and the longitude increment from the **first variation** of that scalar and a **Legendre transform**.
Then the C^8 twist bound is a bound on one scalar, and the Gronwall horizon is the fixed angle `2 pi`, not
the physical return time `T ~ p^-3 d^-3/2`. The claim is not weakened: the bound is exactly note 185 (6),
with one fixed `B`.

## 0. Summary

Write `eps = p d`, `u = 1/p^3`, `L = log d`. The transformed energy is (note 185 (1))

    E = -1/(2 I^2) + rho B + U + F,      U = -<Psi> + O(p^12 xi^3),     F = O(exp(-b0 u) xi^3),

with `xi = W/q0`, `W = 1 + e cos psi`, `q0 = p^2 H^2/K`, and the inner action `I = I_inf + p^2 t`. The
F=0 system is integrable: `I` is conserved, `lambda` advances by `omega(j,z)`, `z` by `zeta(j,z)`.

The result (statement in section 2) is: for a fixed `B`, the forced and unforced circuit actions, return
times, longitude increments and lifted section maps differ by `C eps^-B exp(-b0 u)` in `C^8`, with

    |A_F - A_0|_8 <= C eps^-B exp(-b0 u),   the action difference;
    |T_F - T_0|_8 <= C eps^-B exp(-b0 u),   the return times;
    |omega_F - omega_0|_8 <= C eps^-B exp(-b0 u),   the longitude increments;
    |P_F - P_0|_8 <= C eps^-B exp(-b0 u),   the lifted section maps.

The t drift is separate (section 7): `dt = O(p^-5 exp(-b0 u))` per circuit, and `p^-5 <= eps^-5`, so it is
inside the same bound with `B >= 5`.

The three sentences that make this honest:

1. The F=0 map is **exact**, not a truncation: `t` and `j` are conserved, and no power of `1/d` appears
   (section 3).
2. The forced-minus-unforced difference is the **first variation of a scalar** (the circuit action), and its
   C^8 norm is the perturbation integrated over the **fixed** angular circuit `0 <= chi <= 2 pi + O(p^4)`
   (section 5). No step integrates the linearized flow over the physical time.
3. The return time, the longitude increment and the map are the **Legendre conjugates** of that scalar
   (section 6); the transform is nondegenerate because the twist `d omega_0/d j` is `~ p^-3 d^-3/2 > 0`
   (section 6.2). Its derivatives are bounded free of `p` and `d`.

## 1. Sources read, and joins made by reading

* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 4, and especially (1) and (6). **Read in this
  pass.** (1) is the exponential smallness of `F`; (6) is the claim this leaf reproduces. Section 4's
  sentences "The perturbations from F have the exponential factor with only power losses" and "there is no
  exponential of the physical period in (6)" are the two facts used. Its Gronwall induction is **not** used
  as a black box: section 5 below reproves the one-circuit bound and section 8 shows the horizon is fixed.
* [Note 52](../notes/52-b-averaging.md) sections 1, 3, 4. **Read** through the N185-4 leaf; the exterior
  chart, the fixed complex tube and the `xi^3` divisibility are U-A.
* [Note 183](../notes/183-b-polar-torque.md) section 1 (lines 30 to 60). **Read.** The action-angle setup
  `E = -1/(2 I^2) + rho B - Psi`, `I = sqrt(a)`, and the change (1) with `p^12 D`.
* [Note 184](../notes/184-b-polar-band.md) sections 3 and 4. **Read.** The section coordinates
  `(lambda, t, z)`, `z = (u1,u2,phi,v)`, the F-free return map `(lambda,t,z) -> (lambda+omega, t, Z(t,z))`,
  and the sentence "the integral around a loop by zero ... integrating the action with the endpoint energy
  term". This is the Hamilton-Jacobi step of section 6.
* [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md): **read in full.** Its
  section 2 is the exact F=0 skew product; its section 5 is the `G6` join this leaf replaces.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md),
  [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md): **read in full.** Their row lists and
  their U-A, CHART, RATES, KIN joins are the inputs here, named as the same sorries.
* [h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md): **read in full.** Its Part
  A (mixed-rate flow) is the F=0 counterpart of section 5; its Part B (divided root) is not needed here.
* Gronwall, Duhamel, Faa di Bruno, the implicit and inverse function theorems, Jacobi's theorem and
  Hamilton's principle of stationary action: **textbook**. No paper is used. The scalar content is written
  out and checked.

Joins that no program checks (each is a named `sorry` in the chem file):

* **U-A (read).** `U = p^6 xi^3 u`, `u` smooth with `C^10` bounds free of `p` and `d`, through `xi = 0`; a
  fixed complex tube round `xi = 0`. Note 185 (1), note 52 sections 1, 3, 4.
* **CHART (read).** `q0 = p^2 H^2/K` and the frame `(f,g,m)` smooth in the slow state for `|c| <= 1/2`;
  `q0 = 1 + O(p)`. Note 185 section 3, h62 J3.
* **RATES (read).** The h62 table; a Hamiltonian term `M xi^3 g` gives per-`chi` rows `M xi/(s p^3)` (inner,
  `h`), `M/(s p^2)` (`A`), `M xi^2/(s p^2)` (extra `N`). Its `C^9` form is the same formulas differentiated.
* **KIN (read).** h22 E1, E3 and `phi' = (X A'.g - Y1 A'.f)/e^2 - Omega`, exact.
* **F-EXP (read).** `F = O(exp(-b0 u) xi^3)` and every mixed derivative of order <= 9 of `F` is
  `exp(-b0 u) xi^3` times a `C^9` function of the slow state with `p`- and `d`-free norm. Note 185 (1) and
  section 4 ("the exponential factor with only power losses"). This is the one input that is itself a hand
  argument, not a textbook fact; everything below is its propagation.
* **JACOBI (textbook).** The two-point action of an autonomous Hamiltonian flow, its first variation
  (Hamilton's principle), and the Legendre/action-angle dictionary for a return map. The Kepler limit is
  checked in the program.
* **DUHAMEL, FDB, IFT (textbook).** The first-variation (Duhamel) formula for a perturbation of a flow, the
  Faa di Bruno recursion of the variational equations through order eight, and the qualitative inverse and
  implicit function theorems. Their quantitative content is sections 5 and 6.

## 2. The statement

Setting of note 185 sections 1 to 4. `0 < p < p0`, `|E + 1/2| <= eta p^2`, enlarged positive band
`d/2 <= t <= 7d` containing the working band `d <= t <= 6d`, with `0 < d <= d0`, `6 d0 <= t1`, `j = t/d in
[1, 6]`, `eps = p d`. The section is `theta = theta_s` (`0` at alignment, `pi` at opposition). Section data
`sigma = (lambda, j, z)`, `z = (u1, u2, phi, v)`. The inner action is `I = I_inf + p^2 t`, conjugate to
`lambda`; the inner Kepler action over one revolution is `2 pi I` exactly.

**(a) Actions.** The circuit actions `A_F(sigma)` (forced) and `A_0(sigma)` (F=0) are `C^8` in `sigma` with

    |A_F - A_0|_8 <= C eps^-B exp(-b0 u).

**(b) Return times.** `T = 2 pi I^3 omega` up to the rate error and equals `d A / d E` (Jacobi); the return
times satisfy the same bound.

**(c) Longitude increments.** `omega_F - omega_0` is the conjugate first variation of `A_F - A_0`; it
satisfies the same bound.

**(d) Lifted section maps.** The F=0 map is exactly `P_0(lambda, j, z) = (lambda + omega_0, j, z + zeta_0)`.
The forced map `P_F`, lifted to real `lambda`, satisfies

    |P_F - P_0|_8 <= C eps^-B exp(-b0 u),

the norm in `(lambda, j, z)` at fixed `psi` (section 6).

**(e) The t drift.** `P_F` moves `j` by `dt = O(p^-5 exp(-b0 u))` on one circuit, separately (section 7).

`C` and `B` are free of `p`, `d` and the orbit. The bound (d) is exactly (CS3) of
[r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md); the only change is that the
`G6` join becomes a proof.

## 3. The F=0 map is exact, and the Kepler action factors out

**The F=0 field has no `lambda`.** By note 185 (1) with `F` omitted, `E_0 = -1/(2 I^2) + rho B + U`, and
`U = -<Psi>` does not contain the inner mean longitude `lambda` (U-A). So `dI/dtime = -dE_0/dlambda = 0`.
In the `chi` clock, `dI/dchi = 0`. Hence `t = (I - I_inf)/p^2 = d j` is constant on the circuit and `j' = j`.
(chem `the_unforced_circuit_fixes_the_action_and_advances_the_longitude`).

**The Kepler action is exact.** Over one inner revolution `lambda` advances by one turn, and the action
integral is `contour I d lambda = 2 pi I`. This is the "singular Kepler action": it is the exact action of
the inner pair, finite and nondegenerate near the circular orbit (`I = 1 + O(p^2)`). The full circuit action
is

    A_0 = 2 pi I + (slow part),

and only the slow part is estimated. The period follows by Jacobi: `E_0 = -1/(2 I^2)` gives `dE_0/dI =
I^-3`, so `T_0 = d A_0 / d E_0` has leading term `2 pi I^3` (Kepler's third law; chem
`the_kepler_action_of_one_inner_revolution_is_two_pi_i`). The exact form `T_0 = 2 pi I^3 omega_0` up to the
`O(p^6 xi^3)` rate error is [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md)
section 4.

Nothing here is a truncation: the F=0 map is the exact skew product, and `t` is exactly conserved.

## 4. The two-point action, and why the tail is its first variation

For an autonomous Hamiltonian `E` on the section data, the **two-point action** of a circuit is

    A( sigma ) = contour_{ gamma(sigma) } Theta,

with `Theta` the Liouville one-form (`I d lambda + outer pairs`), integrated along the orbit that starts at
the section point `S_0(sigma)` and first returns to the section. By Jacobi's theorem (JACOBI, textbook):

* the elapsed coordinate over the circuit is the return time, `T = d A / d E`;
* the conjugate increments, and so the map, are the Legendre conjugates of `A` in `(E, I, z)`.

**Hamilton's principle (first variation).** Put `E = E_0 + F`. Along the fixed circuit, the action
`A(H) = contour (p dq - H d time)` is stationary on the true path, so its first variation under
`H_0 -> H_0 + F` is

    A_F - A_0 = - integral_0^{T} F( gamma_0(s), s ) d time + O( exp(-2 b0 u) ),                    (4.1)

to first order in `F` (chem `hamiltons_principle_first_variation_is_minus_the_integral_of_F`). This is the
whole point of the route: **the leading difference of the actions is the perturbation integrated once**,
not a Gronwall iteration of the variational equations. The linearised flow never appears in (4.1); it
appears only at second order, which is `exp(-2 b0 u)`, already inside the bound.

**The integral is a finite power times the exponential.** The integrand is `F = O(exp(-b0 u) xi^3)` with
`xi <= 2` on the closed circuit, and the physical period is `T = O(p^-3 d^-3/2)` (note 185 section 4). So

    | integral_0^T F d time | <= T sup |F| <= C p^-3 d^-3/2 exp(-b0 u) <= C eps^-3 exp(-b0 u),       (4.2)

since `d <= 1` gives `d^-3/2 <= d^-3` and `p^-3 = eps^-3 d^3 <= eps^-3`
(chem `the_perturbed_action_integral_is_a_finite_power_not_an_exponential`). **The physical period enters
only as the multiplicative length `T`, a finite power of `eps^-1`; it never enters an exponent.** An
exponential of the period, `exp(C T) = exp(C p^-3 d^-3/2)`, would overflow every bound; it does not occur.

## 5. The C^8 bound, by first variation in the fixed angle

(4.2) is the value bound. For `C^8` we differentiate in `sigma` and use that the horizon is fixed. This is
the rigorous vehicle; (4.1) is the reason it is clean.

**The `chi` clock.** Use the outer angle `chi` as independent variable (note 184 section 3). One circuit is
`0 <= chi <= chi*` with `chi* = 2 pi + O(p^4)` (N185-3 (e)), a **fixed** interval. Write the state
`S = (t, u, v, X, Y1, theta)` and

    dS/dchi = X_0(S, chi) + X_F(S, chi),

with `X_0` the F=0 field and `X_F` the field from `F`.

**The F=0 field is `O(p)` with `C^8` norm free of `p` and `d`.** By N185-3 section 3 (read from U-A, CHART,
RATES, KIN): rows `t` is `0`; `u, v` are `O(p)`; `q0, X, Y1, phi, theta - chi` are `O(p^4)`. So
`|X_0|_{C^8} <= p M` on the fixed domain.

**The F field is exponentially small with bounded derivatives.** By RATES with `M = exp(-b0 u)`, every
per-`chi` row of `X_F` and its derivatives through order 9 are `exp(-b0 u)` times a fixed power of `eps^-1`
times a `C^9` function of `S` (F-EXP). Write `|X_F|_{C^9} <= eps^-b exp(-b0 u) M` for a fixed `b`.

**First variation (DUHAMEL).** Let `Phi_0^chi`, `Phi_F^chi` be the two flows from the same `S_0`. Then

    Phi_F^chi - Phi_0^chi = integral_0^chi D Phi_0^{chi-s}( Phi_F^s ) X_F( Phi_F^s, s ) ds.          (5.1)

On `0 <= chi <= chi*`, `D Phi_0 - Id` is `O(p)` in `C^8` (the F=0 field is `O(p)` and the horizon is
`2 pi + O(p^4)`; the Gronwall factor is `exp(O(p)) = 1 + O(p)`, chem
`the_linearised_unforced_flow_over_a_fixed_circuit_stays_bounded`). So `|D Phi_0|_{C^8} <= M'` free of `p`
and `d`. Substituting into (5.1) and differentiating through order 8 (FDB on the composition),
`|Phi_F - Phi_0|_{C^8} <= C eps^-b exp(-b0 u)` on `[0, chi*]`.

**The section map.** `P_F - P_0` is `Phi_F - Phi_0` read in the section coordinates `(lambda, j, z)`,
composed with the section-coordinate chart and corrected for the `O(exp(-b0 u))` shift of the terminal
`chi*`. The chart is a `C^8` diffeomorphism with `p`- and `d`-free constants (note 184 section 3, N185-3
section 3); the terminal shift is `exp(-b0 u)` by (5.1) at the `theta` row. So

    |P_F - P_0|_{C^8(lambda,j,z)} <= C eps^-B exp(-b0 u),   B = b + (fixed),                          (5.2)

which is (d). This is the F=0 counterpart of [h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md)
Part A, with the perturbation `X_F` carried along.

## 6. From the scalar to `T`, `omega` and the map (Legendre)

### 6.1 The dictionary

By JACOBI and (4.1), `T_F - T_0 = d(A_F - A_0)/dE + O(exp(-2 b0 u))` and
`omega_F - omega_0 = - d(A_F - A_0)/dI,` etc.: the differences of `T`, `omega` and `P` are the first
variations of the single scalar `A_F - A_0`. Each `d/dE`, `d/dI` costs a fixed power of `eps^-1` (the
scalar is a function of the band data), so (4.2) gives (a), (b), (c).

### 6.2 The Legendre transform is nondegenerate

The map is the Legendre transform of `A`; its derivative is `D^2 A`. The F=0 transform is nondegenerate
because the twist is bounded below: `p^3 omega_0 = K (rho/(2 D(t)))^{3/2} (1 + O(p^4))` with
`D(t) = d j g(j)`, so

    d omega_0 / d j = -(3/2) K (rho/2)^{3/2} d^-3/2 (j g(j))^-5/2 (g(j) + j g'(j)) (1 + O(p^4)),

and with `g >= g_m > 0`, `|g + j g'|` bounded above and below away from zero on `j in [1, 6]`, its size is
`>= c p^-3 d^-3/2 > 0` (chem `the_twist_is_bounded_below_so_the_transform_is_nondegenerate`).
So `D^2 A_0` is invertible, with inverse bounded by `C p^3 d^3/2` **relatively**; the Legendre transform is
`C^8` with derivatives bounded free of `p` and `d` (FDB for an inverse). Hence the map difference `P_F - P_0`
has the same `C^8` bound as `A_F - A_0`, namely (5.2). The `p^3 d^3/2` is the twist scale and cancels, as it
must: a small twist makes the transform more sensitive, but here the perturbation is `exp(-b0 u)`, smaller
than every power, so the product is still bounded by `eps^-B exp(-b0 u)`.

## 7. The t drift, separately

In the F=0 map `t` is exactly conserved (section 3). With `F` present, `dI/dtime = -dE/dlambda = -dF/dlambda`
(since `E_0` has no `lambda`). By F-EXP, `d_lambda F = O(exp(-b0 u) xi^2)` (the `xi^3` loses one power and
gains a bounded angular factor). Divide by the clock `dchi/dtime = s p^3 xi^2` (EXACT_CHI):

    dI/dchi = - (d_lambda F) / (s p^3 xi^2) = O( p^-3 exp(-b0 u) ).

Integrate over the fixed circuit `chi in [0, 2 pi]`: `dI = O(p^-3 exp(-b0 u))`, hence
`dt = dI / p^2 = O(p^-5 exp(-b0 u))` (chem `the_t_drift_divides_by_the_clock_and_gives_p_to_the_minus_five`).
The `xi^2` cancels exactly, so there is no `1/d`: the drift is a genuine drift in `t`, not in `j`, and is
`p^-5 exp(-b0 u)`. Since `p^-5 <= eps^-5`, it is inside `eps^-B exp(-b0 u)` for `B >= 5`. This is note 185
section 3 ("a circuit ... changes t by `O(p^-5 exp(-b0/p^3))` from the sole term F"), now derived rather
than read.

## 8. The estimate uses only a fixed angular circuit

This is the sentence the task asks to verify. Collect the horizons:

| step | horizon | size |
| --- | --- | --- |
| first variation (5.1) | `chi in [0, 2 pi + O(p^4)]` | fixed |
| linearised F=0 flow | same fixed interval | `exp(O(p)) = 1 + O(p)` |
| perturbation integral (4.2) | physical time `T` | length `T = O(p^-3 d^-3/2)`, a **finite power** |
| t drift (section 7) | `chi in [0, 2 pi]` | fixed |

No step integrates a growth factor over the physical time. The Gronwall factor is `exp(O(p))`, not
`exp(O(T))`; the physical period appears only as the length of the integral in (4.2), and multiplying an
exponentially small integrand by a finite power of `eps^-1` keeps it `eps^-B exp(-b0 u)`. This is exactly
the content of note 185 section 4's sentence "there is no exponential of the physical period in (6)"; here
it is the structure of the first variation, not a separate Gronwall bookkeeping
(chem `the_horizon_is_the_fixed_circuit_not_the_physical_period`).

## 9. What is left, as smaller statements

None of the following is about the action or the map; each is upstream and named as a `sorry`.

1. **F-EXP.** `F = O(exp(-b0 u) xi^3)` with `C^9`-bounded derivatives. Read from note 185 (1) and
   section 4. This is the one input that is a hand argument rather than a textbook fact. If it fails, every
   H63 leaf fails with it.
2. **U-A, CHART, RATES, KIN.** Read, as in N185-3 and N185-4. The same sorries.
3. **JACOBI, DUHAMEL, FDB, IFT.** Textbook; the quantitative content is sections 5 and 6. The Kepler limit
   of the dictionary is checked in the program.

No reduction remains. The route succeeds: it produces exactly note 185 (6), with one fixed `B`, and it does
not differentiate the long-period orbit integral. The leaf is **proved-conditional** because F-EXP and the
four reads are read, not derived. Under the strict closure rule (no read-only join, no `sorry`) this is **not
closure**.

## 10. Checks run

`uv run totum three_bodies/leaves/h4-k3-twist-forced-action-exponential-tail.totum.py` prints "not
finished (10 theorems; resting 1 on sorry, 7 on assumptions)", and `--sorries` lists exactly U-A, CHART,
RATES, KIN, F-EXP, JACOBI, DUHAMEL/FDB/IFT. No test suite, no `ruff`, no `general_theorem.totum.py
--sorries` (those belong to the final judge). No float run is used as proof. This leaf writes only its own
two files.
