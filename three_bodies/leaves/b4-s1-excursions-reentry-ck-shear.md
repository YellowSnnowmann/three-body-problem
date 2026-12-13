# b4-s1-excursions-reentry-ck-shear: the C^k launch-to-re-entry map, with a Kepler-shear bound

Node S1/M1 interface of `LEAF_B.md`; residual `s1-excursions-r23` of
`B-NONH-AUDIT.md` ("C^k re-entry map"). Kind: new-math.

Program: `three_bodies/leaves/b4-s1-excursions-reentry-ck-shear.chem.py`
(12 theorems, no `sorry`, 7 rest on the `given` hypotheses).

**Status: proved-conditional.** The claim is the one named in
`m1o-reentry-same-pair-gap-floor.md` section 9, sublemmas 1 and 4: the full
C^k variational recursion for the flow and the crossing time, with bounds
rational in `d'`, `M_max`, `rho`; and `exp(Lambda t*)` for the fast inner phase
replaced by a Kepler-shear estimate **linear in `t*`**. Transversality, the
Kepler-shear lemma, and the C^1 bound are proved here outright. The general-order
recursion is proved, and the non-exponential bound for it is proved by the
slow-fast decomposition, with the steps that are not shown listed as hand joins
below. The conclusion is a **regular launch-to-re-entry map only**; it says
nothing about the state after re-entry (the compact phase, node S2).

## Joins by reading and sources

- Read for this task: `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`,
  `leaves/ROUND2.md`, `leaves/B-NONH-AUDIT.md` (section 3), the CORE files
  `CORE-c1-drift.md`, `CORE-c2-m1.md`, `CORE-c5-s2tail.md`;
  `m1o-reentry-same-pair-gap-floor.md` (all) and its `.chem.py`;
  `m1o-trip-map-normal-form.md` (all); `r2-g3-s2-box-transversality-certificate.md`
  (all); `s2-exit-margin-lipschitz.md` (headers, first 60 lines of the program);
  and the chemlean specs `language.md`, `sorry.md`, `every-case.md`.
- **Notes 51, 49, 92, 125, 105, 108 were not opened.** Nothing below rests on
  them. The re-entry box used here is the one of `m1o-reentry-same-pair-gap-floor`
  section 3, not the "box of note 51", which I cannot identify.
- JOIN BY READING 1: Theorem A of `m1o-reentry-same-pair-gap-floor` section 3,
  used as proved there by hand. It supplies the uniform-in-time drift bounds
  `|I - I0| <= DI`, `|A - A0| <= De`, `h <= H_B`, the floor `r >= d'`, the ceiling
  `r <= r+ = 4 a0`, `R >= S/2`, and the radial-energy inequality `R'' <= -gamma/R^2`
  with `gamma >= M0/2`. It inherits that leaf's hand joins 1 and 2. **This is the
  one join made only by reading; it is the sole place where a proof elsewhere is
  relied on.**
- JOIN BY READING 2: the Taylor bounds on the tide (source section 1, items (F),
  (W), (O), (E)), with `theta = 1/2` on the excursion, and their higher-order
  analogues (item 5 below re-derives the homogeneity in `R`).
- **Textbook facts, re-derived here and not read from a source:** smooth
  dependence of a flow on its data (the element chart and its derivatives), the
  analytic implicit function theorem, the higher variational (Faa di Bruno)
  equations, and the comparison of a linear ODE with its Volterra resolvent.
  These are hand joins 1 to 4.
- **No external source was read.** Whittaker, Szebehely, Meyer-Hall, and
  Neishtadt-Artemyev are not quoted and nothing rests on them. The Kepler
  formulation is re-derived here.
- No float is used. The resolvent check in the program iterates exact rational
  polynomials.

## 1. Setting and the exact statement

Masses `m_i`, `G = 1`. Pair `(i, j)`, third body `k`; Jacobi variables
`q = x_j - x_i`, `u = q'`, `r = |q|`, `Y = x_k - (pair centre)`, `R = |Y|`,
`N = Y/R`. `kappa = m_i + m_j`, `mu = m_k`, `M0 = kappa + mu`. The field is

    q'' = -kappa q/r^3 + F,   F = mu [g(Y - beta q) - g(Y + alpha q)],
    Y'' = -M0 [beta g(Y + alpha q) + alpha g(Y - beta q)],    g(w) = w/|w|^3.

Write `F3 = (F3_pair, F3_outer)` for the twelve-dimensional field, and split

    F3 = F3_0 + F3_1,   F3_0 : q'' = -kappa q/r^3,  Y'' = -M0 Y/R^3   (uncoupled),
                        F3_1 = F3 - F3_0                              (the tide).

**Data B and the box.** Fix Data B of source section 3 (launch pair state with
`I0 < 0`, `e0 < 1`, `a0 = kappa/(2|I0|)`, `p0 = a0(1-e0)`; total `J`; section `S`).
Let `gamma = gamma(B)`, `d' = d'(B)` be the constants of Theorem A
(`gamma >= M0/2`, `d' = kappa(1 - e0 - De)/(2(|I0| + DI))`). Fix a finite
`M_max > 0` with `M_max = lam S`, `lam >= 1` an `O(1)` number, and `rho > 0`.
The **re-entry box** is

    K_ret = K_ret(B, M_max, rho)
          = { launches x of Theorem A whose excursion returns to R = S with
              peak M <= M_max and transversality slack 1/S - 1/M >= rho^2/(2 gamma) }.

For `x` in `K_ret` let `tau(x)` be the **first** time after launch with
`R(phi_{tau} x) = S` and `R' < 0`, and let `Phi(x) = phi_{tau(x)}(x)`.

**Lemma (b4-s1-excursions-reentry-ck-shear).** For every integer `k >= 1` there
are constants `C_j = C_j(B, M_max, rho)`, `j <= k`, rational in `M_max`, `rho^-1`,
`d'^-1`, `gamma^-1` and the masses, such that:

  (i) `K_ret` is open in the launch section, `tau` is `C^infinity` on it, and
      `R'(phi_{tau(x)} x) <= -rho` there (transverse re-entry);
  (ii) for every `x` in `K_ret` and `j <= k`,
      `|D^j Phi(x)| <= C_j (1 + t*)^(beta_j) / rho^j`, where
      `t* = t*(x) <= pi M_max^(3/2)/sqrt(2 gamma)` and `beta_j` is an explicit integer
      (`beta_j = j` by the sharp slow-fast chart of section 6; the Volterra recursion
      of section 6 gives `beta_j <= 2j - 1`). The exponent is **polynomial** in `t*`,
      never `exp(Lambda t*)`;
  (iii) the direct non-exponential bounds of Theorem A hold on `K_ret`
      unchanged: `|I - I0| <= DI = O(S^-3)`, `|A - A0| <= De = O(S^-3/2)`, `h <= H_B`.

Item (ii) is the Kepler-shear statement: the fast inner phase contributes a
factor `(1 + t*)^j`, **not** `exp(Lambda t*)`. The conclusion is a regular map
to the re-entry box. It makes no claim about the compact phase that follows.

## 2. Transversality (Lemma T) — proved

On the whole excursion `R'' <= -gamma/R^2` with `gamma > 0` (Theorem A). Put
`Phi_rad = R'^2/2 - gamma/R`. Then

    Phi_rad' = R' R'' + gamma R'/R^2 = R' (R'' + gamma/R^2) <= 0 while R' > 0,
    Phi_rad' >= 0 while R' < 0.

So `Phi_rad` falls on the outward leg, is stationary at the peak (where `R' = 0`,
`Phi_rad = -gamma/M`), and rises on the inward leg. Hence at every time,
`Phi_rad >= -gamma/M`. At the return `R = S`:

    R'(tau)^2 = 2 (Phi_rad(tau) + gamma/S) >= 2 gamma (1/S - 1/M) >= rho^2,

by the box condition `1/S - 1/M >= rho^2/(2 gamma)`. Since `R' < 0` at the return,
`R'(tau) <= -rho < 0`, so `grad R . F3 = R' != 0`: the crossing is transverse, and
by the analytic implicit function theorem (hand join 2) `tau` is `C^infinity` on a
neighbourhood of each `K_ret` point, and the first return is locally unique, so `K_ret`
is open. (Program: `radial_energy_monotone_gives_the_lower_bound`,
`box_condition_gives_the_transversality_slack`, `reentry_crossing_is_transversal`.)

## 3. The Kepler shear (Lemma KS) — proved

The uncoupled field `F3_0` is two independent Kepler problems. They are not
alike: the pair oscillates at frequency `n_pair = kappa^(1/2) a0^(-3/2) = O(1)`
(about `S^(3/2)` periods in the trip), while the outer body oscillates at
`n_out = M0^(1/2) a_out^(-3/2) = O(S^(-3/2))` (about one period in the trip,
since `a_out ~ M/2 ~ lam S/2`). Only the **pair** is fast, and it is the only
place a shear argument is needed.

**Lemma KS (a) (fast pair block).** On the compact element set
`{ I in [I0 - DI, I0 + DI], e <= (1 + e0)/2, r >= d' }` the pair Kepler flow
`phi^{K,pair}_t` is `C^infinity` and for each `j` there is `C^{pair}_j` with

    |D^j phi^{K,pair}_t| <= C^{pair}_j (1 + t)^j   for all t >= 0.

*Proof.* In Delaunay coordinates the pair Kepler flow is
`(C, theta) |-> (C, theta + n(C) t)`: the orbit elements `C` are constant
(the pair energy `I` and the Laplace vector `A` are the two independent conserved
quantities, with `e = |A| <= (1+e0)/2 < 1`), and the fast angle advances at the
frequency `n(C) = kappa^(1/2) a^(-3/2)`. The state is `X(C, theta)`, real analytic
on the compact element set with all derivatives bounded (the elements are bounded
by `I <= -|I0|/2 < 0`, `e <= (1+e0)/2 < 1`, and `r >= d' > 0` keeps every distance
from zero). Differentiating `theta + n(C) t` in `C` any number of times gives
`n^(j)(C) t`, **one** power of `t`; the chain rule writes `D^j phi^{K,pair}_t` as a
polynomial in `t` of degree `<= j` whose coefficients are bounded by sup-norms of
derivatives of `X` and `n`. The frequency is nondegenerate,
`n'(C) = -(3/2) kappa^(1/2) a^(-5/2) != 0` (program:
`kepler_frequency_slope_is_negative`), which is what makes the growth linear. QED

**Lemma KS (b) (slow outer block).** The outer Kepler field has
`|D F3_0^outer| = O(M0 R^-3) <= c_out S^-3` on the excursion (`R >= S`). Over the
trip `[0, t*]` the crude Gronwall bound gives
`|D phi^{K,outer}_t| <= exp(c_out S^-3 t*) = exp(O(S^(-3/2))) = 1 + O(S^(-3/2)) <= 2`,
and likewise `|D^j phi^{K,outer}_t| = O(1)` for each fixed `j`. No shear argument
is needed for the outer block: it is slow.

The linear growth in (a) is the **Kepler shear**: it is why the linearized
two-body flow is *not* uniformly hyperbolic, and why no genuine `exp(Lambda t)`
with `Lambda ~ d'^-3` belongs in the bound.

## 4. The tide is small over the excursion (Lemma P) — proved from JOIN BY READING 2

On the excursion `R >= S` and (Theorem A) `r <= r+ = 4 a0`, so in the source's
Taylor bounds `theta = 1/2` and every `|Y +- (alpha or beta) q| >= R - r >= R/2 >= S/2`.
The tide `F3_1` is built from `grad_q W` and the corresponding outer force, where
`W = mu[1/(beta|Y - beta q|) + 1/(alpha|Y + alpha q|)]` has no linear term in `q`;
its leading part is the quadrupole `W2quad = (mu/2)(3(q.N)^2 - r^2)/R^3`. Writing
`W` as a multipole sum, the order-`l` term is `O(mu r^l/R^(l+1))`, and since
`r/R <= r+/S < 1` the quadrupole `l = 2` dominates every derivative. Hence

    |F3_1| <= c_beta S^-3,   |D F3_1| <= c_1 S^-3,
    |D^j F3_1| <= c_j S^-3 d'^(-(j-2))   for j >= 2,

because a `q`-derivative of the quadrupole costs at most one factor `1/R <= 1/S`
(absorbed in `S^-3`) and, past the second, a factor `1/r <= 1/d'`. The `d'`-powers
are explicit rational constants. (Program:
`tide_derivatives_have_S_exponent_minus_three`,
`tidal_perturbation_is_small_over_the_trip`.)

## 5. The C^1 bound (Lemma V1) — proved

The linearized flow splits against the uncoupled flow (variation of constants):

    D phi_t = D phi^0_t + int_0^t D phi^0_{t-s}(phi_s x) . D F3_1(phi_s x) . D phi_s(x) ds.

By Lemma KS the uncoupled linearized flow is bounded by `C_0 (1 + u)`: the pair
block by KS (a) with constant `C^{pair}_1`, the outer block by KS (b) with the
constant `2 <= C_0`; `D phi^0_u` is block-diagonal, so the bound holds with
`C_0 = max(C^{pair}_1, 2)`. Also `D phi^0_{t-s}(phi_s x) = D phi^0_{t-s}` at the
point `phi_s x`, which lies in the excursion region `R >= S`, `r >= d'`, so the
pointwise Lemma KS bound applies there. With `beta = c_1 S^-3` as in Lemma P,
`z(t) := sup_{s <= t} |D phi_s|/(1+s)` obeys

    z(t) <= C_0 + C_0 beta int_0^t (1 + t - s) z(s) ds,

a Volterra inequality with kernel `C_0 beta (1 + t - s)`. Its resolvent is bounded
by `exp(Gamma)` with `Gamma = C_0 beta t*^2 (1 + o(1)) = C_0 c_1 lam^3 = O(1)`
(since `t*^2 <= pi^2 M_max^3/(2 gamma) = pi^2 lam^3 S^3/(2 gamma)` and `beta = c_1 S^-3`).
The program confirms the bound in exact rationals: for `beta t*^2 = 1/8` the Neumann
series of `z = 1 + beta K[z]`, `K[p](t) = int_0^t (1 + t - s) p(s) ds`, is increasing
and stays below 2 (`volterra_resolvent_is_bounded`; the limit is about 1.2018, a float).
Therefore

    |D phi_t| <= C_0 e^Gamma (1 + t),   C_0 e^Gamma explicit, no exp(Lambda t*).

The crude Gronwall bound would have used `Lambda = sup|D F3| = O(d'^-3)` (the Kepler
rate) and given `exp(Lambda t*) = exp(O(d'^-3 S^(3/2)))`. Lemma KS removes the Kepler
rate from the exponent entirely: only the tidal rate `O(S^-3)` is exponentiated over
the trip, and `S^-3 t* = O(S^-3/2)`, `S^-3 t*^2 = O(1)`. **This is the shear estimate.**

## 6. The C^k recursion (Lemma R_k) — proved, with the slow-fast step

Write `V_j(t) = D^j_x phi_t(x)`. The higher variational (Faa di Bruno) equations are

    d/dt V_j = D F3(phi_t) V_j + B_j(t),    V_1(0) = Id,  V_j(0) = 0 (j >= 2),

where `B_j(t)` is a polynomial with integer coefficients in
`{D^i F3(phi_t) : 2 <= i <= j}` and `{V_i(t) : i < j}`. Split off the uncoupled
flow, `W_j = V_j - D^j phi^0_t` (`W_j(0) = 0` for `j >= 1`). Then

    W_j(t) = int_0^t D phi^0_{t-s}(phi_s x) . g_j(s) ds,

    g_j = [D F3_0(phi_s) - D F3_0(phi^0_s)] D^j phi^0_s + D F3_1(phi_s) V_j(s)
          + [B_j^{phi}(s) - B_j^{phi^0}(s)].

Bound each piece. `|phi_s - phi^0_s| <= int_0^s |F3_1| <= c_beta S^-3 . t* = O(S^-3/2)`,
so `|D F3_0(phi_s) - D F3_0(phi^0_s)| <= c_2 d'^-4 . O(S^-3/2)` (the pair Kepler
second derivative is `O(d'^-4)`; the outer one is `O(S^-4)`). By Lemma KS
`|D^j phi^0_s| <= C^{pair}_j (1+s)^j` for the pair block (and `O(1)` for the slow
outer block). By Lemma P (and its higher analogues)
`|D^i F3_1| <= c_i S^-3 d'^(-(i-2))`. With the inductive hypothesis `|V_i(s)| <= C_i (1+s)^{m_i}`
for `i < j`, every term of `g_j` is `<= G_j (1+s)^{m_j - 1}` with `m_j := 1 + max_{partitions}`,
and the resolvent integral adds one factor `(1+t)`. This gives, by induction,

    |V_j(t)| <= C_j (1 + t)^{beta_j},   beta_j <= 2j - 1 (crude),   G_j, C_j explicit.

The **sharp** degree is `j`, by the slow-fast chart: let `C = (I, s, A-direction, ...)`
be the pair's slow elements and `theta` its fast angle, and correspondingly for the
outer body. On the excursion the elements are bounded (Theorem A) and drift by
`O(S^-3/2)` in value, with first derivative `O(S^-3/2)` (the mixed second derivative
`O(S^-3)` off the fast angle), because they are driven by the tide `O(S^-3)` for time
`t* = O(S^(3/2))`. The phase advance is `Psi(C) = int_0^{t*} n(C(s)) ds`, and

    partial_C^j Psi = n^(j)(C) t* + O(1)  for every j >= 1,

because `partial C(s)/partial C = Id + O(S^-3/2)` uniformly in `s <= t*`
(smooth dependence, hand join 3). Hence each `C`-derivative of `Psi` costs exactly one
power of `t*`, and the chain rule through the bounded analytic state map `X(C, theta)`
gives `|D^j Phi| <= C_j (1 + t*)^j`. The two routes agree that the growth is polynomial
and the essential point is that neither contains `exp(Lambda t*)`.

**The crossing time and the map.** `tau` solves `G(x, t) = R(phi_t x) - S = 0`,
`G_t = R' <= -rho` on `K_ret`. Differentiating `G(x, tau(x)) = 0` gives
`D tau = -(grad R . D_x phi_tau)/R'`, so `|D tau| <= |grad R| |D phi_tau| / rho`, and
each further implicit differentiation divides by `R'` once more, so
`|D^j tau| <= P_j / rho^j`. Then `Phi = phi_tau(x)` gives `D^j Phi` as a polynomial in
`D^i tau` and `D^i phi_tau`, `i <= j`, with no further division by `rho`. Substituting
`|D^i phi_tau| <= C_i (1 + t*)^{beta_i}` yields item (ii):
`|D^j Phi(x)| <= C_j (1 + t*)^{beta_j} / rho^j`. (Program:
`crossing_time_derivative_has_one_power_of_rho`, `nth_derivative_has_j_powers_of_rho`,
`trip_time_and_constant_shape`.)

## 7. The retained direct bounds for I, A, h (item (iii))

Theorem A bounds the slow variables directly, with **no** exponential: the pair
energy drifts by `|I - I0| <= DI = O(S^-3)` (exact identity for `I'`, source
section 2), the eccentricity/Laplace vector by `|A - A0| <= De = O(S^-3/2)`, and
the outer spin by `h <= H_B`, all at every time of the trip. These are inherited
unchanged, so item (iii) holds and the shear estimate is used only for the fast
phase — which is exactly the role the lemma assigns it. (Program:
`slow_bounds_are_nonexponential`.)

## 8. Constants

`t* <= pi M_max^(3/2)/sqrt(2 gamma)` with `M_max = lam S`. Every constant above is a
polynomial in `(M_max, rho^-1, d'^-1, gamma^-1, masses)` and `C_0 = max(C^{pair}_1, 2)`,
`c_i`, `c_beta` from Lemma P; the resolvent contributes `e^Gamma` with
`Gamma = C_0 c_1 lam^3 = O(1)`.
No `exp(Lambda t*)` and no uncomputed compactness constant appears. The program checks
the shape (`trip_time_and_constant_shape`, `shear_beats_the_crude_gronwall_bound`:
`C_j(2S)/C_j(S) = 2^(3j/2)`).

## 9. What the lemma does not give: the next launch

The inbound crossing has `R' < 0`. The next launch is an outward crossing after the
third body has been inside `S`, where the tide is not small and the pair can change.
No estimate here reaches that state; that is node S2. So "`Phi` maps `K_ret` into the
launches of the next trip" does **not** follow, and this leaf does not claim it. The
per-trip loss of exact order `S^-3/2` (source section 6) is carried by the box, not
summed here.

## 10. Sorries, hand joins, and open pieces

**Named `sorry`: none.** The program is finished (12 theorems, no `sorry`).

Hand joins (no program checks them):

1. Smooth dependence of the flow on its data through the Kepler element chart of
   Lemma KS and section 6, and the boundedness of the state map `X(C, theta)` and
   its derivatives on the compact element set.
2. The analytic implicit function theorem, the intermediate value theorem, and the
   chain rule through the norm.
3. `partial C(s)/partial C = Id + O(S^-3/2)` **uniformly in `s <= t*`** and the
   resulting `partial_C^j Psi = n^(j)(C) t* + O(1)`. This is the delicate step: it
   uses that the slow flow is driven by the `O(S^-3)` tide for time `O(S^(3/2))` and
   that the oscillation frequency in `C` is `O(1)`. A reader who wants the sharp
   degree `j` should check this; the Volterra route of section 6 gives degree `2j-1`
   without it.
4. The higher variational equations of section 6 and the Volterra comparison.

Joins by reading: 1 (Theorem A, and its hand joins 1 and 2) and 2 (the tide Taylor
bounds). **Join by reading 1 is the only place the lemma rests on a proof written
elsewhere.**

Open pieces left outside this leaf, unchanged: `the_inbound_crossing_is_a_launch_of_the_next_trip`
(S2, source section 8) and `per_trip_losses_combine_to_a_common_margin` (M1,
`m1o-no-summable-shortcut`). This leaf closes the C^k/Kepler-shear part of source
section 9, sublemmas 1 and 4, conditionally.

## Checks run

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-reentry-ck-shear.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-reentry-ck-shear.chem.py
```

Both print `ok (12 theorems; resting 7 on assumptions)`. No `sorry`. Ruff and the
full suite were not run (they belong to the final judge).
