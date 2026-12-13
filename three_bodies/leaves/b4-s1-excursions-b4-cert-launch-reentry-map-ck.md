# b4-s1-excursions-b4-cert-launch-reentry-map-ck: the launch-to-re-entry map, its C^k recursion, the Kepler shear, and the corrected rho-decay

Node S1/M1 interface of `LEAF_B.md`; residual `s1-excursions-r23` of
`B-NONH-AUDIT.md` ("C^k re-entry map"). Group `s1-excursions`, Strategy C
(finite-order certificates and the excursion boundary handoff). Kind: new-math.

Program: [b4-s1-excursions-b4-cert-launch-reentry-map-ck.chem.py](b4-s1-excursions-b4-cert-launch-reentry-map-ck.chem.py)
(19 theorems, no `sorry`, 8 rest on the `given` hypotheses).

This leaf **supersedes** the earlier version of this same file and
`b4-s1-excursions-reentry-ck-shear.md`. It keeps that leaf's transversal-crossing,
Kepler-shear, C^1 and C^k results and the spin-slack certificate, **drops** the
delicate slow-fast hand join (the lemma needs only a polynomial exponent, and the
crude Volterra route supplies it), and **corrects a false exponent**.

**The correction.** The earlier version stated item (i) as
`|D^j Phi(x)| <= C_j (1+t*)^{beta_j} / rho^j`. That is **not a theorem**. The j-th
derivative of an implicit function is a polynomial in the partials of its defining
function divided by `G_t^(2j-1)`, not `G_t^j` (Faà di Bruno, section 7 below); the
model `G = t^2 - x` attains degree 3 at `j = 2` (so no `C/rho^2` holds for it); and
the crossing equation has the same term, because `G_tt = R''` is bounded away from
zero at the crossing. The corrected item (i) is
`|D^j Phi(x)| <= C_j (1+t*)^{2j-1} / rho^{2j-1}`.

**Status: proved-conditional** (corrected). Items (ii) same pair and (v)
transversality are proved outright; item (iv) the spin slack and its sharpness are
proved; item (iii) the drift bounds are read from Theorem A of the source; item (i)
the C^k / polynomial-in-`t*` bound is proved from the source, with the standard
analysis steps named as hand joins in section 10. **`strict_closed = false`**: this
lemma is a statement about higher derivatives of a flow map, which is not an
exact-arithmetic claim and cannot be discharged by chemlean (section 9). A
second-agent sound check has not run.

## Which item of the lemma is which

| Item | Where | Status |
| --- | --- | --- |
| (i) C^k recursion; polynomial in `t*`, never `exp(Lam t*)` | §6, §7, program 11, 16, 18 | proved-conditional (hand joins 1-3) |
| (i) rho-decay of `D^j Phi` | §7, program 14, 15, 17 | **corrected**: `rho^j` is false; correct is `rho^(2j-1)` |
| (ii) same pair, same Jacobi variables | §2, program 2 | proved / definitional |
| (iii) `|I - I0| <= DI = O(S^-3)`, `|A - A0| <= De = O(S^-3/2)` | §4, program 4 | read from Theorem A |
| (iv) spin slack `sigma_in >= sigma0 - O(S^-3/2)`, sharp | §5, program 5, 6, 7 | proved (sharpness read) |
| (v) transversality `R'(t*)^2 >= 2 gamma (1/S - 1/M)` | §3, program 1 | proved |
| the explicit re-entry box | §8, program 10 | proved (box) / read (the drifts in it) |

## 0. Sources, with read status

- **Read:** `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`,
  `B-NONH-AUDIT.md` §3 (residual r23), `CORE-c1-drift.md`, `CORE-c5-s2tail.md`,
  `b4-s1-excursions-b4-cert-s1-assembly.md`;
  `m1o-reentry-same-pair-gap-floor.md` (all) and its `.chem.py`;
  `b4-s1-excursions-reentry-ck-shear.md` (the superseded leaf);
  `s1-far-gaps-and-pair-identity.md`; `b4-m1-margin-local-06-periapsis-reentry.md`;
  the chemlean specs `language.md`, `sorry.md`, `every-case.md`.
- **Not opened:** notes 51, 49, 92, 125, 105, 108, 87, 89. Nothing below rests on
  them; the re-entry box used here is the one of `m1o` §3.
- **No external paper was read.** Whittaker, Szebehely, Meyer-Hall and
  Neishtadt-Artemyev are not quoted, and nothing rests on them. The Kepler
  formulation and the Faà di Bruno degree are re-derived.
- **Joins by reading** (a proof written elsewhere, no program checks it):
  1. **Theorem A** of `m1o` §1-3: `|I-I0| <= DI`, `|A-A0| <= De`, `r <= r+ = 4 a0`,
     `r >= d'`, `R >= S/2`, `R'' <= -gamma/R^2`. It inherits that leaf's hand joins
     1 and 2. **This is the sole place a proof written elsewhere is relied on.**
  2. `m1o` §6 step 3 (the direct integration of `s' = q x F` giving
     `|s - s0| <= 2 mu r+^2 theta^-3 L`) and the tide Taylor bounds of §1.
  3. **Theorem B** of `m1o` §6, used **only** for the sharpness of the spin-slack
     exponent.
- No float is used in any claim. The resolvent check iterates exact rational
  polynomials; the degree recursion is exact integer arithmetic; the counterexample
  is exact rational.

## 1. Setting and the exact statement

Masses `m_i`, `G = 1`; pair `(i, j)`, third body `k`; Jacobi variables `q = x_j - x_i`,
`u = q'`, `r = |q|`, `Y = x_k - (pair centre)`, `R = |Y|`, `N = Y/R`;
`kappa = m_i + m_j`, `mu = m_k`, `M0 = kappa + mu`, `m_red = m_i m_j/kappa`,
`mu_o = kappa mu/M0`. The field is

    q'' = -kappa q/r^3 + F,   F = mu [g(Y - beta q) - g(Y + alpha q)],
    Y'' = -M0 [beta g(Y + alpha q) + alpha g(Y - beta q)],   g(w) = w/|w|^3.

Split `F3 = F3_0 + F3_1`, `F3_0` the uncoupled field, `F3_1` the tide (`= O(S^-3)` on
the excursion). Fix Data B of `m1o` §3 and the section `S`; let `gamma = gamma(B) >= M0/2`,
`d' = d'(B)`. Fix `M_max = lam S` (`lam >= 1`) and `rho > 0`. The **launch set** is

    K_ret = { launches x of Theorem A whose excursion returns to R = S with peak
              M <= M_max and slack 1/S - 1/M >= rho^2/(2 gamma) }.

For `x` in `K_ret`, `tau(x)` is the **first** time after launch with `R(phi_tau x) = S`
and `R' < 0`, and `Phi(x) = phi_{tau(x)}(x)`.

**Lemma (as assigned).** `Phi: K_ret -> ` the re-entry box of §8 has an explicit C^k
variational recursion and a Kepler-shear bound on the crossing time (linear in `t`,
never `exp(Lam t*)`); the same pair and the same Jacobi variables are preserved;
`|I - I0| <= DI = O(S^-3)`; `|A - A0| <= De = O(S^-3/2)`; the spin slack
`sigma_in >= sigma0 - O(S^-3/2)` is sharp; and the crossing is transverse,
`R'(t*)^2 >= 2 gamma (1/S - 1/M)`.

**The corrected quantitative form (item i).** With `t* = t*(x)`:

    |D^j Phi(x)| <= C_j (1 + t*)^{2j-1} / rho^{2j-1},   j = 1, 2, ... ,

`C_j` rational in `M_max, rho^-1, d'^-1, gamma^-1`, the masses and `a0`. (The earlier
`/rho^j` is corrected to `/rho^{2j-1}`; §7 gives the reason and the counterexample.)

## 2. Same pair and same Jacobi variables (item ii) — proved

`Phi` is the time-`tau` map of the flow of `F3` in the fixed chart `(q, u, Y, Y')`, so
the Jacobi variables are unchanged **by definition**. The **pair** is the same:
Theorem A gives `r <= r+ = 4 a0`, and condition (a) gives `S >= 8 a0`, so `4 a0 <= S/2`;
at `R = S` every third-body gap is `R - r >= S - r+ >= S/2 >= r`. Thus `(i, j)` is the
nearest pair at re-entry. (Program `pair_stays_nearest_at_re_entry`: `S >= 8 a0` implies
`4 a0 <= S/2`.)

## 3. Transversality (item v) — proved

On the excursion `R'' <= -gamma/R^2`, `gamma > 0`. Put `Phi_rad = R'^2/2 - gamma/R`;
then `Phi_rad' = R'(R'' + gamma/R^2) <= 0` on the outward leg and `>= 0` on the inward
leg, so `Phi_rad >= -gamma/M` everywhere (stationary at the peak). At the return to
`R = S`,

    R'(tau)^2 = 2 (Phi_rad(tau) + gamma/S) >= 2 gamma (1/S - 1/M) >= rho^2,

by the box condition. As `R' < 0` there, `R' <= -rho`, so `grad R . F3 = R' != 0`: the
crossing is transverse, `tau` is smooth near `K_ret` by the analytic implicit function
theorem, the first return is locally unique, and `K_ret` is open. (Program
`radial_energy_monotone_gives_the_lower_bound`,
`box_condition_gives_the_transversality_slack`, `reentry_crossing_is_transversal`.)

## 4. The slow drift bounds (item iii) — read from Theorem A

Theorem A (`m1o` §3 item 1) bounds the pair energy by `|I - I0| <= DI` and the Laplace
vector by `|A - A0| <= De`, with the explicit exponents `DI = O(S^-3)` and
`De = O(S^-3/2)`, at every time of the trip, with **no** exponential factor and no use
of any shear estimate. The pair-energy exponent `-3` is one power better than the
Laplace exponent `-3/2`, from the exact identity `I' = d/dt W2 - grad_Y W2 . Y'`
(`m1o` §2). (Program `slow_bounds_are_nonexponential`.)

## 5. The spin slack (item iv) — proved, and sharp

Let `s = q x u`, `sigma = |s|^2`. On the trip `s' = q x F`, so

    |Delta s| <= int_0^{t*} r |F| dt <= 2 mu r+^2 theta^-3 L,   L = int_0^{t*} R^-3 dt.

By `m1o` §1 `(F)`, `|F| <= 2 mu r/(theta R)^3`, hence `r|F| <= 2 mu r+^2 theta^-3 R^-3`,
and `L <= (16/(3 sqrt M0)) S^-3/2` (`m1o` §3). So `|Delta s| <= De_s = O(S^-3/2)`, and

    sigma_in - sigma0 = (s0 + Delta s)^2 - s0^2 = 2 s0 . Delta s + |Delta s|^2
                      >= -2 |s0| De_s = sigma0 - C_s S^-3/2,

with `C_s = 4 |s0| mu r+^2 theta^-3 · (16/(3 sqrt M0))`. The coefficient `2|s0|` is exact
(Cauchy-Schwarz is sharp when `Delta s` is antiparallel to `s0`). (Program
`spin_slack_coefficient_is_two_abs_s0_times_the_drift`.)

**Sharpness.** Theorem B fixes the planar family with `P.N0 = 3/5`, `Q.N0 = -4/5` and
gives `Delta s = (15/2) mu a0^2 e0^2 (P.N0)(Q.N0) L + O(S^-5/2) = -(18/5) mu a0^2 e0^2 L
+ O(S^-5/2)` (`(15/2)(3/5)(-4/5) = -18/5 != 0`; program
`spin_loss_leading_coefficient_is_minus_eighteen_fifths`). There `Delta s` is parallel
to the orbit normal `n`, so `sigma_in - sigma0 = -(36/5)|s0| mu a0^2 e0^2 L + O(S^-5/2)`,
of **exact** order `S^-3/2` and nonzero: the exponent `-3/2` is sharp and the weaker
`-2` floor fails (`S^-3/2 > S^-2` for `S > 1`). (Program
`spin_loss_exponent_is_three_halves_and_sharp`.)

## 6. The Kepler shear: polynomial, not exponential (item i, `t*`-part)

**The tide is small (Lemma P).** On the excursion `R >= S`, `r <= r+ = 4 a0`, so
`theta = 1/2` and `|Y +- (alpha or beta) q| >= R/2 >= S/2`. The tide is built from
`W = mu[1/(beta|Y - beta q|) + 1/(alpha|Y + alpha q|)]`, whose order-`l` multipole is
`O(mu r^l/R^(l+1))`; since `r/R <= r+/S < 1` the quadrupole `l = 2` dominates every
derivative, so `|D^j F3_1| <= c_j S^-3 d'^(-(j-2))`. (Program
`tide_derivatives_have_S_exponent_minus_three`,
`tidal_perturbation_is_small_over_the_trip`.)

**Lemma KS (the shear).** In Delaunay coordinates the uncoupled pair flow is
`(C, theta) |-> (C, theta + n(C) t)`: the elements `C` are conserved and bounded, and
the phase advances at `n(C) = kappa^(1/2) a^(-3/2)`. Differentiating `theta + n(C) t`
in `C` any number of times gives `n^(k)(C) t`, **one** power of `t`; the chain rule
through the bounded analytic state map `X(C, theta)` therefore gives
`|D^j phi^{K,pair}_t| <= C^pair_j (1 + t)`, and the slow outer block has `O(1)`
derivatives by (crude) Gronwall. The frequency is nondegenerate,
`n'(a) = -(3/2) n/a != 0` (program `kepler_frequency_slope_is_negative`) — this is the
Kepler shear, and it is why no `exp(Lam t*)` with `Lam ~ d'^-3` belongs in the bound.

**Lemma V (the C^1 bound).** Variation of constants against `phi^0`:
`D phi_t = D phi^0_t + int_0^t D phi^0_{t-s} . D F3_1(phi_s) . D phi_s ds`. With
`|D phi^0_u| <= C_0 (1+u)` and `|D F3_1| <= beta = c_1 S^-3`,
`z(t) := sup_{s<=t} |D phi_s|/(1+s)` obeys `z <= C_0 + C_0 beta K[z]`,
`K[p](t) = int_0^t (1+t-s) p(s) ds`, a Volterra inequality whose resolvent is
`<= C_0 e^Gamma` with `Gamma = C_0 beta t*^2 (1+o(1)) = C_0 c_1 lam^3 = O(1)` (since
`t*^2 <= pi^2 lam^3 S^3/(2 gamma)`). Hence `|D phi_t| <= C_0 e^Gamma (1+t)`. The program
confirms the resolvent in exact rationals (`volterra_resolvent_is_bounded`). The crude
Gronwall bound would instead give `exp(O(d'^-3 S^(3/2)))`; the shear removes the Kepler
rate from the exponent and leaves only the tidal rate `O(S^-3)`, for which
`S^-3 t* = O(S^-3/2)` and `S^-3 t*^2 = O(1)`.

**Lemma R_k (the C^k recursion).** With `V_j = D^j_x phi_t`,
`d/dt V_j = D F3(phi_t) V_j + B_j(t)`, `V_1(0) = Id`, `V_j(0) = 0`, `B_j` a polynomial
in `{D^i F3 : 2 <= i <= j}` and `{V_i : i < j}`. Splitting off `D^j phi^0_t`, the same
Volterra comparison, now with `|D^i phi^0| <= C_i (1+s)` (Lemma KS) and
`|D^i V| <= C_i (1+s)^{a_i}` inductively, gives `a_j = 1 + max` over compositions of
`j` (at least one factor of order `j-1`, or a ≥2-factor split), i.e.
`a_j = 2j-1`. So `|D^j phi_t| <= C_j (1+t)^{2j-1}`: **polynomial in `t`, never
exponential.** (Program `trip_time_and_constant_shape`,
`shear_beats_the_crude_gronwall_bound`.) The `t`-exponent `2j-1` is not the delicate
part of the lemma — the lemma needs only *some* polynomial exponent — so the earlier
version's "sharp slow-fast chart" hand join is **dropped** here.

## 7. The rho-decay of the map's derivatives — corrected (item i, `rho`-part)

This is the part the earlier version got wrong. `tau(x)` solves the scalar equation

    G(x, tau(x)) = 0,   G(x, t) = R(phi_t x) - S,   G_t = R'(phi_t x) = R'.

By Faà di Bruno, expand `G(x + h, tau(x+h)) = 0` to order `h^j`, with
`dtau = sum_k T_k h^k/k!`:

    sum_{p,q} (1/p! q!) G^{(p,q)} h^p (dtau)^q = 0.

The term containing `T_j` is `G_t T_j`; every other monomial is a product of **lower**
`T_k`'s. So, in degrees of `1/G_t`, `e_j = 1 + max(e_{j-1}, max_{k1+..+kq=j, q>=2} sum e_{ki})`.
The recursion gives `e_1 = 1`, `e_j = 2j-1` (program
`implicit_derivative_rho_degree_is_two_j_minus_one`, computed for `j <= 12`:
`1, 3, 5, 7, ...`). Equivalently the standard formulas: `D tau = -G_x/G_t` (degree 1),
`D^2 tau = -(G_{xx} + 2 G_{xt} D tau + G_{tt} (D tau)^2)/G_t` (degree 3),
`D^3 tau` degree 5. Hence `e_j = 2j-1`, **not** `j`.

**The earlier claim is false.** The model `G(x,t) = t^2 - x` has the implicit function
`tau(x) = sqrt(x)`, with `G_t = 2 sqrt(x) =: rho` and `tau'' = -2/rho^3`. At `x0 = 4`
(`rho = 4`): `tau' = 1/4 = 1/rho` and `tau'' = -1/32 = -2/rho^3 != -2/rho^2 = -1/8`
(program `the_model_map_has_rho_degree_three`). So at `j = 2` the degree is exactly 3,
and no constant `C` with `|tau''| <= C/rho^2` exists: the bound `/rho^j` is not true in
general. And `2j-1 > j` for every `j >= 2`, with equality only at `j = 1` (program
`the_stated_rho_power_j_is_not_the_degree`).

**The crossing equation has the same term.** For `G = R(phi_t x) - S`, `G_tt = R''`.
At the crossing `R = S`, `R'' = N . Y'' + h^2/R^3` with `h = |Y x Y'|`: `N . Y'' =
-M0/S^2 + O(S^-3)` (the tide's radial part is `O(S^-3)`) and `h^2/R^3 <= H_B^2/S^3 =
O(S^-3)`, so `G_tt = R'' <= -M0/(2 S^2) < 0` for large `S`. Then `D^2 tau` contains
`G_tt (D tau)^2 / G_t = R'' (D tau)^2 / R'`. On the open subset of `K_ret` where the
crossing-time covector `G_x = (grad R) . D_x phi_tau` is nonzero (nonempty, since
`K_ret` is open and `G_x` is a nonzero analytic covector), `|D tau| >= c/rho` and so
`|D^2 tau| >= c' / (S^2 rho^3)`, which exceeds any `C/rho^2` as `rho -> 0` at fixed `S`.
So `/rho^j` is false for `j = 2` on the three-body map too; the correct uniform exponent
is `2j-1`.

**Conclusion.** The corrected item (i) is
`|D^j Phi(x)| <= C_j (1+t*)^{2j-1}/rho^{2j-1}`, `j >= 1`. (Program
`crossing_time_derivative_has_one_power_of_rho` for the correct `j = 1` case.)

## 8. The explicit re-entry box

At the inbound crossing `R = S`, `R' < 0`, the state lies in

    B_re(B) = { (q, u, Y, Y') :  R = S,  0 < r <= 4 a0,  |I - I0| <= DI,
               |A - A0| <= De,  |s - s0| <= De_s,  R'^2 >= 2 gamma (1/S - 1/M),
               R' < 0,  and  |Y'|^2 = (2/mu_o)(E - K_cm - m_red I - V_ext) to O(S^-3) }.

It depends only on the data `B` and is closed. `Phi(K_ret) subset B_re(B)`: `R = S`,
`R' < 0` by definition of `tau`; `R'^2 >= rho^2` by §3; the drift bounds by §4-5. The
`|Y'|` clause is the energy identity in Jacobi variables,
`E = K_cm + m_red I + (1/2) mu_o |Y'|^2 + V_ext(Y, q)`; at `R = S` the four other terms
are each fixed to `O(S^-3)` (the pair's kinetic and potential parts combine into the
single `m_red I`), so `(1/2) mu_o |Y'|^2` and `|Y'|` are fixed to `O(S^-3)`. (Program
`reentry_box_outer_speed_is_fixed_to_O_S_minus_three`.)

## 9. Why this cannot be strictly closed

`strict_closed = false`, and it is a boundary of the method, not an oversight. The
lemma's conclusions are about higher derivatives of the solution flow of an ODE. They
are not exact-rational-algebraic statements, so chemlean — whose proofs are lists of
nonnegative terms summing to a claim, over exact rationals — cannot state them, let
alone check them. A proof rule that could certify "the flow is `C^k` with this bound"
is a new rule of real analysis; per `CLAUDE.md` it would go into chemlean with its part
in `certificates.py`, its tests and an ADR, as a pull request — and it is not present.
So every proof of this lemma rests on the analysis hand joins of §10. What the program
*does* check is the exact part the earlier leaf got wrong: the Faà di Bruno degree
recursion, the arithmetic refutation of `/rho^j`, and the sharpness constants.

## 10. Hand joins, sorries, joins by reading

**Named `sorry`: none.** The program is finished (19 theorems; the 8 "resting on
assumptions" take their hypotheses as `given`).

Hand joins (no program checks them) — **three**, down from four: the delicate
slow-fast chart join of the earlier version is dropped (§6).

1. **Smooth dependence.** The flow depends smoothly on its data through the Kepler
   element chart of Lemma KS and §6, and the state map `X(C, theta)` and its derivatives
   are bounded on the compact element set.
2. **The analytic implicit function theorem and its higher derivative formula**
   (Faà di Bruno): existence and smoothness of `tau`, the chain rule through the norm,
   and the degree `2j-1` of §7. This is the load-bearing step and the one the correction
   lives in. Its *algebraic content* (the degree recursion) is checked in the program;
   its *analytic content* (that the formula applies) is not.
3. **The Volterra/Gronwall comparison** of §6: the resolvent inequality and the
   convolution bounds. The program checks only the exact rational resolvent value
   (`volterra_resolvent_is_bounded`), not the derivation.

Joins by reading: 1 (Theorem A, and its hand joins 1-2), 2 (the tide Taylor bounds and
the direct `s' = q x F` integration), 3 (Theorem B, sharpness only). Join 1 is the only
place the lemma rests on a proof written elsewhere.

## 11. What the lemma does not give: the next launch (S2)

The inbound crossing has `R' < 0`. The next launch is an outward crossing after the
third body has been inside `S`, where the tide is not small and the pair can change; no
estimate here reaches that state (node S2, `m1o` §8). The per-trip loss of exact order
`S^-3/2` is carried in the box, not summed.
`the_inbound_crossing_is_a_launch_of_the_next_trip` and
`per_trip_losses_combine_to_a_common_margin` stay open; the all-time core
`NB(d, S1) = Q_II = P` is the open core of `CORE-c5-s2tail.md`.

## 12. Resolving residual r23

`c_k_bounds_of_the_launch_to_reentry_map` (`m1o` §9 item 1) is resolved
**conditionally** and **corrected**: the C^k recursion is explicit and the growth is
polynomial (`t*`-exponent `2j-1`, never `exp(Lam t*)`), the crossing is transverse, the
pair and Jacobi variables are preserved, the drift and spin-slack bounds are exact, and
the map's rho-decay is `rho^{-(2j-1)}` — the earlier `rho^{-j}` being refuted in §7.
What stays open: the three analysis hand joins, the read of Theorem A, and S2 / M1
(§11). No node closes.

## Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-cert-launch-reentry-map-ck.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-cert-launch-reentry-map-ck.chem.py
uv run chemlean --evidence three_bodies/leaves/b4-s1-excursions-b4-cert-launch-reentry-map-ck.chem.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-b4-cert-launch-reentry-map-ck.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-b4-cert-launch-reentry-map-ck.chem.py
```

Exact results:

* `chemlean`: `ok (19 theorems; resting 8 on assumptions)`, exit 0. The 8 "on
  assumptions" are the conditional scalar theorems taking their hypotheses as `given`
  (transversality x3, pair-nearest, Kepler slope, spin-slack coefficient, crossing-time
  rho power, constant shape). No false theorem.
* `--sorries`: `ok (19 theorems; resting 8 on assumptions)` — **no `sorry`** is listed.
* `--evidence`: each of `slow_bounds_...`, `spin_loss_leading_coefficient_...`,
  `spin_loss_exponent_...`, `reentry_box_...`, `tide_derivatives_...`,
  `tidal_perturbation_...`, `volterra_resolvent_...`,
  `implicit_derivative_rho_degree_is_two_j_minus_one`,
  `the_stated_rho_power_j_is_not_the_degree`, `the_model_map_has_rho_degree_three`,
  `shear_beats_...` rests on nothing but its own numbers.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.
* `--sorries` on `general_theorem.chem.py` was **not** run: no file there changed, and
  the full suite belongs to the final judge. No commit was made.
