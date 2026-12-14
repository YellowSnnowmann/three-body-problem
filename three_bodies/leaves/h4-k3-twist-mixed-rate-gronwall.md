# H4/k3: the mixed-rate Gronwall, the exact clock and `C^8(j,z)` (second pass)

Lemma `h4-k3-twist-mixed-rate-gronwall` (serves the `k3-twist` core, kind new-math).
Checks: [h4-k3-twist-mixed-rate-gronwall.chem.py](h4-k3-twist-mixed-rate-gronwall.chem.py).

**Status: proved-conditional; `strict_closed = false`.** The five claims of the lemma — the
exact physical-time rates (A), the exact clock (B), the slow-field rows in the `chi`-clock (C),
the mixed-rate Gronwall (D) and the fixed-`psi` `C^8(j,z)` conclusions (E) — are proved below from
named reads. The reads are not re-derived, so under the project's strict rule this is **not
closure**; no second agent has checked the whole argument either. Nothing is weakened, no case
dropped, no float run used as proof.

This pass goes past the previous one in two ways, and does **not** repeat its reduction:

1. **The pivot is proved in-file, not cited, and sharpened to a one-line criterion.** The previous
   pass cited a sibling for "no negative power of `xi`". Section 4 now proves it here from the
   exterior Poisson tensor: the tensor has fixed `xi`-degrees (4a, from the canonical pair, which
   also settles JAC), so `W_3 = {F = xi^3 f}` is preserved by the bracket (4c), the inner average
   `A` and generator `chi` (4d), the pullback `P_v` (4e) and the halving recursion (4f); 4g reads
   off U-A and CHG, and Lemma B gives the base case. The criterion: with `U = M xi^m s` and the
   clock `p^3 xi^2`, the per-`chi` row is `M xi^(m-2)/p^3 = M W^(m-2)/(p^3 q0^(m-2))`, a
   **polynomial in `W`**, pole-free exactly when `m >= 2`; at `m = 1` it is `M q0 s/(p^3 W)`, a
   `1/W` pole of order `1/d` (the `O(p^4/d)` alternative). The `xi^3`-divisibility gives `m >= 3`:
   `W` times a smooth factor, pole-free with a power to spare. Nothing here rests on the sibling
   (kept as a cross-check); a second-agent check is still owed, so this is **not** closure.
2. **The clock convention is settled, not patched.** The previous pass restored the task's
   `(1 + kappa_time)` factor as a polar-angle-versus-canonical difference. Section 3 shows that
   `h22`'s `(E3) theta' = 1 - Omega` **is** the canonical clock (`dchi = H/R^2 dt`, note 183
   section 2), and that the *actual* position velocity `V + dY'` contributes the single correction
   `kappa_time = R (n . dY')/H = O(p^10 xi^2)` on top of it. Both readings give the rows of (C) and
   the same `p,d`-free bounds.

What is **not** settled here: the return-integral differentiation that turns the `C^8(j,z)`
circuit functions into the `O(p^4)` centred twist and return time. That belongs to
[r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md); this leaf supplies the
pointwise field and the flow regularity it rests on. The dichotomy `O(p^4 + p^2 d)` versus
`O(p^4/d)` is the chart split of [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md).

## Sources, and joins made by reading

* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 4. **Read.** Used: the chart
  `xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p`, `W = q0 xi`; the clock `dchi/dtime = sqrt(K q0) p^3
  xi^2`; the section-3 rate list and its "division by the chi rate leaves a factor `xi`"; and (1)
  `U = -<Psi> + O(p^12 xi^3)`, "all bounds retain `xi^3` by section 4 [of note 52]".
* [Note 52](../notes/52-b-averaging.md) sections 1 to 4. **Read.** Section 1 (the exterior chart
  and its brackets `{t, f zeta_j} = -eps t^2 e_j`, `{e_k, f zeta_j} = eps t (delta - e e)`, and the
  divisibility `U` by `t^3`) and section 4 ("all `Z, D, chi` remain divisible by `t^3` ... the
  coefficient on `d/dt` is `O(t^2)`; the flows preserve `t = 0` and take `t` to `t` times an
  analytic factor") are the divisibility source. Sections 2 and 3 are the averaging setup `A`,
  `chi`, `P_v` and the halving recursion (**STEP**).
* [Note 183](../notes/183-b-polar-torque.md) sections 1 to 3. **Read.** Used: `rho = gamma/(K nu)`,
  `v = (C - sigma p)/p^2`, `N = x f + y g`, `A = X f + Y1 g`, `W = 1 + X x + Y1 y`, `R = Q/W`
  (E1), `theta' = 1 - Omega` (E3, "kinematic in the coordinates of (1)"); the normal form (1)
  `E = -1/(2 I^2) + rho B - <Psi> + p^12 D + O(p^n)` with `D` free of the inner mean longitude
  (**FREE**); `chi` given by `dchi/dt = H/R^2`.
* [h22-spin-rate-and-frame-lock](h22-spin-rate-and-frame-lock.md) sections 1, 4, 6, 7. **Read.**
  Used: `(E1) R = Q/W`, `(E3) dtheta/dchi = 1 - Omega`, `(E2) V = (K/H) m x (A+N)`,
  `phi' = (X (A'.g) - Y1 (A'.f))/|A|^2 - Omega`, `(L) Delta phi = 2 pi a0 p^5 v + O(p^6)`
  (**KIN**).
* [r2-g6c-h62-perturbation-rates-xi3](r2-g6c-h62-perturbation-rates-xi3.md). **Read.** The rate
  table with its explicit quotients (**RATES**).
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md) and
  [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md). **Read, not edited**: their
  `FLOW` join is the Gronwall proved in section 6; N185-3's `CHART` join is a named read here,
  its section 6 gives the `C^9` energy root (**ROOT**), and N185-4 section 4 the `C^8` bound;
  U-A is STEP + POT + FREE + section 4, not a separate read.
* [h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md). **Read**, as a
  cross-check of section 4 (it carries the fuller pullback/contraction bookkeeping).
* Textbook, sections 4 to 7: Duhamel/Gronwall, Faa di Bruno, the inverse function theorem, Taylor
  with integral remainder.

Reads and joins (PIVOT and DIV-52 proved in section 4; JAC strict via h6-shared-join-0; rest named steps):

* **POT (read: definition).** `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]` in note 95's
  units, `alpha + beta = 1`, `nu = alpha beta`, `lambda = gamma/nu`: the model's definition (note 95
  section 1). The `xi^3` divisibility is proved from it in section 4 (Lemma B).
* **JAC, PIVOT, DIV-52.** JAC is independently strict and cited: the linear Jacobi change
  preserves the canonical two-form, so `(q,u)` and `(Y, rho V)` are canonical pairs with zero cross
  bracket; proved in [h6-shared-join-0](h6-shared-join-0-h-jacobi-canonical-two-form.md) (`sound`,
  `strict_closed=true`, no sorry). PIVOT and DIV-52 are proved in section 4 (4a-4g): fixed
  `xi`-degrees, preservation of `W_3 = {F = xi^3 f}`, and the `t^3 = xi^3` divisibility.
* **CHART (read).** `q0` and the frame `(f, g, m)` are smooth in `S` while `|c| <= 1/2`, and
  `q0 = 1 + O(p)`: note 185 section 3 and h62 J3, through the N185-3 `CHART` join.
* **STEP (read).** The averaging setup of note 52 sections 2 and 3: the definitions of `A`, `chi`,
  `P_v` and the halving recursion. Taken as given.
* **FREE, CHG-p, RATES, KIN, ROOT (read).** Note 183 (1): the normal-form remainder is free of the
  inner mean longitude (FREE). The chart-change `p`-powers `O(p^7 xi^4)`, `O(p^7 xi^4)`, `O(p^7
  xi^5)`, note 185 section 2 (CHG-p; the `xi`-powers are section 4's). The h62 rate table (RATES).
  h22 (E1), (E2), (E3), the `phi'` formula and (L) (KIN). The `C^9` energy root `e` at the section
  with `p`-free bounds, `e >= 1/2`, `W >= c d` on the band (ROOT: `C^9` from N185-3 section 6,
  `C^8` bound from N185-4 section 4).
* **TEXTBOOK.** Duhamel/Gronwall, smooth dependence of a `C^9` ODE family on its data, the inverse
  function theorem. The mixed-rate Gronwall is proved by hand in section 6.

## 0. Setting and notation

`F` is omitted. `0 < p < p0`; the band is `d <= t <= 6 d`, `6 d0 <= t1`, `j = t/d in [1,6]`,
`0 < d <= d0`. Coordinates as in note 185 sections 2 to 4 and note 183 section 2:

    xi = 1/(p^2 R) = W/q0,   W = 1 + X cos theta + Y1 sin theta,   Q = H^2/K,   q0 = p^2 Q,
    N = Y/R = cos(theta) f + sin(theta) g,   zeta = V/p,   A = X f + Y1 g,   e = |A|,
    phi = arg(X + i Y1),   psi = theta - phi,   C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H),
    v = (C - sigma p)/p^2,   b = p^2 (u1 i + u2 g),   u = (u1, u2).

The **slow state** is `S = (theta, t, u1, u2, v, X, Y1) in R^7`; `q0`, `phi`, `psi`, `xi`, `N`,
`zeta` are smooth functions of `S` (below, `q0 = q0(v)` through `H(v)`). The band fixes
`|v| <= V0`, `|u| <= U0`, `|t| <= t1`, and `1/2 <= e = |A| <= 1 + r0` on a fixed interval containing
the whole H6 regime (there `e = 1 - O(d)`). `chi` is the outer angle, `' = d/dchi`. Section data are
`S0 = S0(j,z)`: `t = d j`, `(u, v)` given, `theta = theta_s` fixed (`0` at alignment, `pi` at
opposition), `(X, Y1) = e (cos phi, sin phi)` with `e` the energy root at `psi_0 = theta_s - phi`
(ROOT); `z = (u, phi, v)`.

## 1. The statement

**Lemma.** Let `G = M xi^3 g(N, zeta, inner)` be a perturbation, `g` smooth with `C^10`-bounded
`(N, zeta, inner)`-derivatives free of `p` and `d` through `xi = 0`. (One order more than the rows
need: each field row is a *first* derivative of `g` times a smooth chart factor, so a `C^10`
perturbation gives `C^9` quotients and rows. This is the regularity U-A actually supplies — the
sibling [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md) section 3
states "when `u` is in `C^10`, each quotient is in `C^9`". A `C^9` hypothesis would give only `C^8`
rows and a `C^7` flow, one short of (D) and (E).)

* **(A) Exact physical-time rates.**

      dY'/dtime = rho^(-1) M p^(-1) xi^3 g_zeta,
      dV'/dtime = -rho^(-1) M p^2 xi^4 g_Y^reg,   g_Y^reg = -(3 g + xi g_xi) N + g_N (I - N N^T),

  and both quotients are `C^9` through `xi = 0`: no negative power of `xi` appears.

* **(B) The exact clock.** With `chi` the polar angle of `Y` about `m = h/H`,
  `chi-dot = sqrt(K q0) p^3 xi^2 (1 + kappa_time)`, and the single correction is
  `kappa_time = R (n . dY')/H = O(p^10 xi^2)`, `n = m x N`, a `C^9` function of `S`. In the
  canonical clock `dchi/dtime = H/R^2` this factor is exactly `1` and the same `kappa_time` appears
  additively in the `theta` row, (B').

* **(C) Slow field in the `chi` clock.** Dividing (A) by (B), and dropping the relative
  `O(p^10 xi^2)` on the `theta` row (B'), gives a `2 pi`-periodic field whose rows are `C^9` in
  `S` with norms free of `p` and `d`:

      t' = 0,   u' = p g_u,   v' = p g_v,   q0' = p^4 g_q,
      X' = p^4 g_X + Omega Y1,   Y1' = p^4 g_Y - Omega X,   Omega = p^4 g_Omega,
      theta' = 1 - Omega + kappa,   phi' = a - Omega,   psi' = 1 - a + kappa,

  with `a = O(p^4)`, `kappa = O(p^10 xi^2)`, and `Omega` cancelling in `psi` exactly. For `M = p^6`
  the rows `u, v` are of order `p`; `q0, X, Y1, theta - 1, phi'` are of order `p^4`; the row `t` is
  exactly `0`. Every row is a smooth function of `S`; **no row contains `1/W`** (section 4).

* **(D) Flow.** The flow `Phi(chi; S0)` of (C) on `0 <= chi <= 4 pi` is `C^8` in `S0`, and for
  `1 <= k <= 8` and each row `i`, `|| D^k_{S0} (Phi_i - S0_i - chi delta_{i,theta}) || <= C_k
  p^{m_i}`, with `m_t = infinity`, `m_u = m_v = 1`, `m_X = m_{Y1} = m_{theta} = 4`; the `C_k` depend
  on the band and the `C^9` norms, not on `p` or `d`.

* **(E) Fixed `psi`.** At fixed `psi` the state `S(psi; j, z)` is `C^8` in `(j, z)` with `p`- and
  `d`-free bounds, and a `j`-derivative is `d` times a `t`-derivative. With `q_f = q0` at the
  section and `delta = (psi range) - 2 pi`, `|| q0 - q_f ||_{C^8} <= C p^4`, `|| delta ||_{C^8} <=
  C p^4`.

## 2. The exact physical-time rates (A)

The momentum conjugate to `Y` is `rho V` (RATES `J1`; the fixed positive constant is absorbed), so
`{Y_i, V_j} = delta_{ij}/rho`. For a Hamiltonian term `G`,

    dY'/dtime = {Y, G} = rho^(-1) dG/dV,    dV'/dtime = {V, G} = -rho^(-1) dG/dY.

The second sign is the bracket: with `p_i = rho V_i`, `{V_i, G} = sum_j (d V_i/d p_j)(-dG/dY_j)
= -(1/rho) dG/dY_i`. `G` depends on `V` only through `zeta = V/p`, so `dG/dV = p^(-1) M xi^3
g_zeta` and (A1) follows. For `dG/dY`, use `xi = 1/(p^2 R)`, `N = Y/R`:

    dxi/dY = -N/(p^2 R^2) = -p^2 xi^2 N,    dN/dY = (I - N N^T)/R = p^2 xi (I - N N^T),

so with `dG/dY = M[(3 xi^2 g + xi^3 g_xi) dxi/dY + xi^3 g_N dN/dY]`,

    dG/dY = M p^2 xi^4 g_Y^reg,    g_Y^reg = -(3 g + xi g_xi) N + g_N (I - N N^T),               (A2)

giving (A2). The `xi^2` lost from `d(xi^3)` is repaid by `dxi/dY = O(xi^2)`; the `xi^3` on `g_N` by
`dN/dY = O(xi)`. So `g_zeta, g_Y^reg` are `C^9` at `xi = 0` (product and chain rules; RATES derives
the same two identities with the same weights). The program checks the two identities
(`the_zeta_derivative_...`, `the_Y_derivative_...`).

## 3. The clock, and `kappa_time` (B)

`chi` is the polar angle of `Y` about `m = h/H`; `Y = R N` and, by (E2), the position velocity is
`V` (the canonical velocity), whose perturbation is `dY'` of (A1). The areal law gives the polar
angle rate

    chi-dot = m . (Y x (V + dY')) / R^2 = (H + m . (Y x dY')) / R^2,

because `m . (Y x V) = H` exactly and `Y` is perpendicular to `m = h/H` (as `h = Y x V`), so the
denominator is `|Y_perp|^2 = R^2`. With `Y = R N` and `m x N = n`, `m . (Y x dY') = R (m x N) .
dY' = R n . dY'`, and `H = sqrt(K q0)/p`, `R = 1/(p^2 xi)`:

    chi-dot = (H/R^2)(1 + kappa_time),    kappa_time = R (n . dY')/H.                            (B2)

`dY'` from the leading interaction `-<Psi>` vanishes: `-<Psi>` is a function of `Y`, the inner
elements and the reconstructed `zeta` (note 185 section 3), **independent of `V`** (U-A of
[r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md)). Only the `O(p^12 xi^3)`
remainder of the normal form, and the exponentially small `F`, depend on `V`. So `dY'` from the
remainder is `rho^(-1) p^11 xi^3 g_zeta` (A1 with `M = p^12`), and

    kappa_time = (1/(p^2 xi)) (n . rho^(-1) p^11 xi^3 g_zeta) / (sqrt(K q0)/p)
               = rho^(-1) p^10 xi^2 (n . g_zeta)/sqrt(K q0) = O(p^10 xi^2).                       (B3)

By (A), `g_zeta` is `C^9`, so `kappa_time` is `C^9` in `S` with `p`-, `d`-free bounds. This is (B).

**The two clocks (settling the convention).** `h22 (E3) dtheta/dchi = 1 - Omega` is derived with
`dchi = (H/R^2) dt` and `h = R^2 N x N'`, i.e. `h` built from the **canonical** velocity `V`.
Hence (E3) is exact in the **canonical** clock `dchi/dtime = H/R^2`, which note 183 section 2 uses
("Let `chi` be given by `dchi/dt = H/R^2`") and which note 185 section 3 writes
`dchi/dtime = sqrt(K q0) p^3 xi^2`. The **polar angle** of the true trajectory (velocity `V + dY'`)
is the canonical one multiplied by `(1 + kappa_time)`; equivalently, working in the canonical clock,
the position angle picks up the additive term `kappa = kappa_time`. So

    polar angle:  chi-dot = sqrt(K q0) p^3 xi^2 (1 + kappa_time),   kappa_time = O(p^10 xi^2),
    canonical:    theta' = 1 - Omega + kappa,                        kappa = kappa_time.        (B')

Either reading gives `theta' = 1 + O(p^4)` and leaves every row of (C) unchanged, because a relative
`1 + O(p^10 xi^2)` factor is `1 + o(p^4)`. Dividing any rate by `sqrt(K q0) p^3 xi^2 (1 +
kappa_time)` multiplies it by `(1 + O(p^10 xi^2))`, and `p^10 xi^2 <= p^4` for small `p`: no row's
leading power changes (program `the_clock_correction_does_not_change_any_row_order`). The clock is
`C^9` with `p, d`-free bounds by (B3) (program
`the_clock_correction_is_order_p10_xi_squared`).

## 4. The pivot: `xi^3` divisibility, and no `1/W` pole, proved here

Sections 5 and 6 need one fact: the slow field has **no factor `1/W`**. This section proves it
directly, self-containedly. It gives the criterion (PIV), proves the exterior Poisson tensor has
fixed `xi`-degrees (4a), that the Hamiltonian field of a weighted function keeps its degree (4b), and
that the class `W_3 = {F = xi^3 f}` is preserved by the Poisson bracket (4c), the inner average `A`
and generator `chi` (4d), the Lie pullback `P_v` (4e) and the halving recursion (4f); 4g reads off
U-A and CHG and the base case (Lemma B) is proved. Neither **PIVOT** nor **DIV-52** is a read here:
they are the conclusions 4a-4g. [h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md)
gives the fuller pullback and contraction bookkeeping; the statements this leaf uses are proved here.

**The criterion (PIV).** Let a perturbation be `U = M xi^m s`, `s` smooth through `xi = 0`. The
rate of a slow coordinate is a bracket `{a, U}`; note 185 section 3 gives, for a perturbation
`M xi^3`, the rates `O(M xi^3)` (inner elements), `O(p M xi^3)` (`A`, extra `N`), and "Division by
the chi rate thus leaves a factor `xi` in every perturbation": per unit `chi` the perturbation
contributes `M xi^3 / (p^3 xi^2) = M xi/p^3`. In general, per `chi`,

    row ~ M xi^m / (p^3 xi^2) = M xi^(m-2) / p^3 = M W^(m-2) / (p^3 q0^(m-2)),                    (PIV)

a **polynomial in `W`** (since `xi = W/q0`). It is finite (pole-free in `W`, equivalently in `xi`)
exactly when `m >= 2`. At `m = 1`, `row = M s/(p^3 xi) = M q0 s/(p^3 W)`: a `1/W = 1/(q0 xi)`
pole of order `1/d`, the `O(p^4/d)` alternative. The actual `U` is `xi^3`-divisible, `m >= 3`, so
the row is `W` times a smooth factor and vanishes at `W = 0`: **no `1/W` pole, with a power to
spare.** Chem `a_xi_power_below_two_would_be_a_pole` checks (PIV) for `m = 3` (row `= (M s/(p^3
q0)) W`) and `m = 1` (row `= M q0 s/(p^3 W)`).

**4a. Fixed `xi`-degrees of the exterior tensor (EXT-POISSON), which settles JAC.** The Jacobi change
`(y_1,y_2,y_3) -> (q,Y)` is linear, `q = y_2 - y_1`, `Y = y_3 - (alpha y_1 + beta y_2)`. With the
inverse-transpose momentum change it preserves the canonical two-form `sum dy_i ^ dp_i`, because
`sum_i (S dy)_i ^ (S^{-T} p)_i = sum_i dy_i ^ dp_i` for any invertible `S`. Hence `(q,u)` (inner) and
`(Y, Pi)` (outer, `Pi = rho V`) are canonical pairs with **zero cross bracket** (this is **JAC**,
cited strict; recorded here). On the outer block `R = 1/(p^2 xi)`, `N = Y/R`, so `d_Y xi = -p^2 xi^2 N` and
`d_Y N_k = p^2 xi (delta_kj - N_k N_j) dY_j`, and `xi, N` do not depend on `Pi`. With `{Y_i, Pi_j} =
delta_ij`,

    {xi, Pi_j} = -p^2 xi^2 N_j,   {N_k, Pi_j} = p^2 xi (delta_kj - N_k N_j),   {xi,N_k}={Pi_i,Pi_j}=0.

In the scaled momentum `zeta = Pi/(rho p)` the constants change but the **`xi`-degrees do not**:
`{xi, zeta_j} = -p xi^2 N_j` (degree two), `{N_k, zeta_j} = p xi (delta_kj - N_k N_j)` (degree one).
The `xi` row carries one extra power; this asymmetry is the whole mechanism. Chem
`the_exterior_tensor_xi_degrees`.

**4b. The field of a weighted function (FLD).** With `X_G^a = {a, G}`, reading the degrees off
(EXT-POISSON): `X_G^xi = {xi,zeta_j} d_{zeta_j}G = O(xi^2)`; `X_G^N = {N_k,zeta_j} d_{zeta_j}G =
O(xi)`; `X_G^zeta = {zeta_k,xi} d_xi G + {zeta_k,N_j} d_{N_j} G = O(xi^2) + O(xi) = O(xi)`; the inner
row `X_G^w = O(1)`. Chem `the_hamiltonian_field_weights`.

**4c. The class `W_3`, and the bracket.** Let `W_3 = {F = xi^3 f}` with `f` holomorphic and
`C^k`-bounded. Let `F = xi^3 f in W_3`, `G` holomorphic. Its partials are `d_xi F = xi^2(3f + xi
f_xi)` and `d_{N,zeta,w} F = xi^3 f_{...}`. Multiply by (FLD):

    xi-row:   O(xi^2).xi^2(3f + xi f_xi) = xi^3.O(xi);   N-row:    O(xi).xi^3 f_N    = xi^3.O(xi);
    zeta-row: O(xi).xi^3 f_zeta          = xi^3.O(xi);   inner:    O(1).xi^3 f_w     = xi^3.O(1).

So `{F,G} = xi^3 q`, holomorphic; the lowest degree is three, from the inner term. Chem
`the_outer_bracket_raises_the_weight`.

**4d. Inner averaging `A` and the generator `chi`.** With `G = H_i = n I` (inner energy), FLD gives
`X_{H_i}^xi = X_{H_i}^N = X_{H_i}^zeta = 0`, so the flow `g_s` of `X_{H_i}/omega` (period `2 pi`)
**fixes `(xi, N, zeta)` exactly** and moves only `w`. Then `F o g_s = xi^3 (f o g_s)`, so `A F =
xi^3 (A f)` and `chi_F = (1/omega) average (s - pi) F o g_s = xi^3 c` are in `W_3`. (The identity
`{chi_F, H_i} = F - A F` is integration by parts in `s`.) Chem
`the_inner_circle_action_fixes_the_exterior_variables`.

**4e. The Lie pullback `P_v`.** Let `chi = xi^3 c in W_3` with flow `Phi_v`, `|v| <= 1`. From FLD
with `G = chi`: `X_chi^xi = O(xi^5)`, `X_chi^N = O(xi^4)`, `X_chi^zeta = O(xi^4)`, `X_chi^w =
O(xi^3)`. Integrating, `xi(Phi_v x) = xi(1 + xi^4 s)` for a bounded holomorphic `s`, so
`xi(Phi_v x)^3 = xi^3 (1 + xi^4 s)^3` and `P_v F = xi^3 [(1 + xi^4 s)^3 . f o Phi_v] in W_3`: **no
division by `xi`** (the factor is a polynomial in `xi` with constant term one). Chem
`the_flow_of_a_W3_generator_keeps_xi_zero`, `the_chi_bracket_of_F_has_weight_xi_fourth`.

**4f. The halving recursion.** Note 52 section 3 leaves
`E = (P-1)(F+Z) + (P-1)D - int_0^1 (P_v-1)(D - A D) dv`. If `D, Z in W_3` then `A D in W_3` (4d);
`D - A D = {chi_D, H_i} in W_3` (4c); `(P-1)D = int_0^1 {D, chi} o Phi_s ds in W_3` (4c, 4e); and
`(P_v-1)(D - A D) in W_3` (4e). The term `F = rho B` is not in `W_3`, but `X_chi F = X_chi^xi d_xi F
+ X_chi^zeta d_zeta F = O(xi^5)O(p^2) + O(xi^4)O(p^2) = xi^3 . O(p^2 xi)`, so `(P-1)F in W_3` too
(with an extra `p^2`). Hence `E in W_3`. Chem `the_halving_recursion_keeps_W3`.

**4g. U-A, CHG, and the criterion, from the tensor.** Every operation of the construction preserves
`W_3` (4c-4f), so every object of the normal form is `xi^3`-divisible. In particular the coupling is
`U_0 = -rho Psi = xi^3 (p^6 u_0)` (**U-A**): the multipole series of `alpha/|N + beta z| + beta/|N -
alpha z| - 1` has constant term `alpha + beta - 1 = 0` and linear term `-alpha beta + beta alpha =
0` (the binary dipole about its barycentre), leaving the quadrupole `nu r^2 P_2(N.qhat)(p^2 xi)^2`, so
`Psi = lambda nu r^2 P_2(N.qhat) p^6 xi^3 + O(p^8 xi^4)` and `u_0` is holomorphic on the fixed tube.
The chart change is `Delta xi = O(xi^5)`, `Delta N = O(xi^4)` (**CHG**), positive powers. The **only**
division in the construction is by the clock `p^3 xi^2`, and `M xi^3/(p^3 xi^2) = M xi/p^3 = M W/(p^3
q0)` is **linear in `W`**: no operation manufactures `xi^{-1}`, so no correction carries a `1/W`
pole. This is **DIV-52**'s content, derived from the tensor rather than read. Chem
`the_chart_change_xi_powers`, `the_chart_scale_is_the_weight_over_q0`, `the_raw_perturbation_has_weight_xi_cubed`.

**Lemma B (base case of the divisibility, proved).** Fix `alpha, beta > 0`, `alpha + beta = 1`,
`nu = alpha beta`. Let `Y in R^3`, `R = |Y| > 0`, `Yhat = Y/R`, `q in R^3`, `g(s) = |Y + s q|^(-1)`.
Then

    alpha g(beta) + beta g(-alpha) - g(0)
        = alpha beta int_0^1 (1 - t) [ beta g''(t beta) + alpha g''(-t alpha) ] dt,               (B1)

and with `R = 1/(p^2 xi)`, `B_s = [3 (Yhat.q + s q^2 p^2 xi)^2 - q^2 |Yhat + s q p^2 xi|^2] /
|Yhat + s q p^2 xi|^5`, one has `g''(s) = R^(-3) B_s = p^6 xi^3 B_s`, so `Psi = p^6 xi^3 w` with `w
= lambda alpha beta int_0^1 (1 - t)[ beta B_(t beta) + alpha B_(-t alpha) ] dt`. On `|Yhat| = 1`,
`|q| <= r0`, `p^2 xi <= 1/(2 r0)`, the factors `B_s` and `w` are real-analytic in `(Yhat, q, p^2
xi)` with every derivative bounded by a constant free of `p` and of the width `d`.

*Proof (B1).* Taylor with integral remainder at `0`: `g(beta) = g(0) + beta g'(0) + beta^2 int_0^1
(1-t) g''(t beta) dt`, `g(-alpha) = g(0) - alpha g'(0) + alpha^2 int_0^1 (1-t) g''(-t alpha) dt`.
Multiply by `alpha`, `beta` and add: the constants give `g(0)`, the linear terms
`(alpha beta - alpha beta) g'(0) = 0`. Subtract `g(0)`: (B1). The vanishing linear terms are the
binary dipole about its barycentre. *Proof (`xi`-form).* With `Z = Y + s q`: `g''(s) = [3(Z.q)^2 -
q^2 |Z|^2]/|Z|^5`; and `Z = R(Yhat + s q p^2 xi)` gives `g''(s) = R^(-3) B_s`, `R^(-3) = (p^2
xi)^3 = p^6 xi^3`. Analyticity: on `|s q p^2 xi| <= 1/2`, `|Yhat + s q p^2 xi| >= 1/2`, the
denominator is nowhere zero, and compactness bounds every derivative by a constant depending only
on `r0`. The width `d` never enters.  QED

**Why the pivot is settled.** If the dipole failed to cancel, the leading `Psi` would be
`O(1/R^2) = O(p^4 xi^2)` and (PIV) with `m = 2` at best, `m = 1` for a residual `1/R` piece: a
`1/W` pole. The cancellation `alpha beta - alpha beta = 0` is exactly its absence for the leading
term. For the **whole normal form**, 4c-4f give the preservation of `xi^3`-divisibility under the
bracket, the averaging `A`, the generator `chi`, the pullback `P_v` and the halving recursion (4g).
Hence `U = p^6 xi^3 u` with `u = U/(p^6 xi^3)` smooth, the field rows are `xi` times a smooth
function of `S`, and no correction carries a `1/W` pole. The program checks (PIV), the identity `xi^3
= W^3/q0^3` that turns a `xi`-power into a `W`-power (`the_xi_cubed_is_w_cubed_over_q0_cubed`), and
the dipole cancellation, integral remainder and weight `R^(-3) = p^6 xi^3` of Lemma B.

## 5. The slow field in the `chi` clock (C)

Divide each rate of section 2 by `chi-dot = p^3 xi^2 sqrt(K q0)` (the `(1 + kappa_time)` factor is
harmless, section 3). With `M = p^6` the rows are (note 185 section 3, RATES):

| row | physical-time rate | per `chi` | order |
|---|---|---|---|
| inner elements, `h` | `p^6 xi^3` | `p^3 xi / sqrt(K q0)` | `p^3 xi` |
| `b = p^2 u`, hence `u` | `p^6 xi^3` | `p xi / sqrt(K q0)` | `p` |
| `C` (hence `v`) | `(dC/dH) p^6 xi^3` | `p xi (dC/dH)/sqrt(K q0)` | `p` |
| `q0 = (pH)^2/K` | `2 (pH)(pH)'/K` | `2 p^4 xi / K` | `p^4` |
| `A` in-plane | `p^7 xi^3` | `p^4 xi / sqrt(K q0)` | `p^4` |
| extra `N` | `p^7 xi^4` | `p^4 xi^2 / sqrt(K q0)` | `p^4` |

* `t' = 0`: `dI/dtime = -dG/d(lambda) = 0` by FREE, and `t = (I - I_inf)/p^2`.
* `u' = p g_u`, `v' = p g_v`: the rows above; `xi <= C` on the band so `p xi = O(p)`. (Note 185
  gives the sharper `db/dchi = O(p^5)`, hence `u' = O(p^3)`; the bound `O(p)` suffices for (D).)
* `q0' = p^4 g_q`: `q0 = (pH)^2/K`, `(pH)' = p H'`, `H' = p^3 xi/sqrt(K q0)`, so `q0' = (2 p^2 H/K)
  H' = (2ps/K)(p^3 xi/s) = 2 p^4 xi/K = O(p^4)`, `s = sqrt(K q0)`.
* `X' = p^4 g_X + Omega Y1`, `Y1' = p^4 g_Y - Omega X`: KIN gives the in-plane inertial rate of `A`
  as `p^4 xi` times a smooth function, and `X' = (A'.f) + Omega Y1`, `Y1' = (A'.g) - Omega X`.
* `theta' = 1 - Omega + kappa`: (E3) of h22 is exact in the canonical clock; `kappa` is (B').
* `phi' = a - Omega`: h22 section 6, `a = (X (A'.g) - Y1 (A'.f))/e^2 = p^4 g_a`; by Lagrange
  `|a| <= |(A'.f, A'.g)|/e <= 2 C p^4` since `e >= 1/2`.
* `psi' = 1 - a + kappa`: `Omega` cancels exactly in `theta' - phi'`, the frame cancellation the
  core asks for.

Every `g_*` is a smooth function of `S`. In the exterior chart `A = X f + Y1 g` and the frame
`(f, g, m)` are smooth in `S` while `|c| <= 1/2` (CHART); `xi = W/q0` with `W` a polynomial in
`(cos theta, sin theta, X, Y1)` and `q0 = 1 + O(p) >= 1/2`; `zeta = sqrt(K/q0) m x (A+N)`; the
inner elements from `I = I_inf + p^2 t`, `b = p^2 u`. So each `g_*` is `C^9` in `S` with `p, d`-free
norms, the `theta`-dependence is through `cos theta, sin theta`, and the field is `2 pi`-periodic.
By section 4 every row is `xi = W/q0` times a smooth function (a polynomial in `W/q0` over `q0`):
**no `1/W` pole**. The program checks the row orders, the `Omega` cancellation and the apsidal
bound.

## 6. The mixed-rate Gronwall (D)

Let `D subset D' subset R^7` be open and `G : D' x [0, Chi0] -> R^7` continuous, `2 pi`-periodic in
`theta`, `C^9`. Consider `S' = e_theta + G(S, chi)`, `0 <= chi <= Chi0`, `S(0) = S0`.

**Lemma 6.1.** Suppose (G1) every derivative of `G` of order at most `9` is bounded by `p M` on
`D'`, and (G2) `S0 in D` with `dist(D, R^7 \ D') > Chi0 p M`. Then the flow stays in `D'` on
`[0, Chi0]`; for `1 <= k <= 8`, `|| D^k_{S0} (Phi - S0 - chi e_theta) || <= C_k p`; and if a row
`j` satisfies `|D^alpha G_j| <= p^{m_j} M` for `|alpha| <= 9`, then
`|| D^k_{S0} (Phi_j - S0_j - chi delta_{j,theta}) || <= C_k p^{m_j}` for `0 <= k <= 8`. The `C_k`
depend on `M, Chi0` and the dimension, not on `p` or `d`.

*Proof.* **`k = 0.`** `Phi - S0 - chi e_theta = int_0^chi G(Phi, s) ds`, of norm at most
`Chi0 p M < dist(D, D'^c)`, so `Phi` stays in `D'` (continuity argument); row `j` is at most
`Chi0 p^{m_j} M`. **`k = 1.`** `V = D_{S0} Phi` solves `V' = DG(Phi) V`, `V(0) = Id`; by Duhamel
`|V - Id| <= Chi0 p M exp(Chi0 p M) = O(p)`, giving the first bound; for the second
`D_{S0}(Phi_j - S0_j) = int_0^chi D(G_j o Phi) ds`, bounded by `p^{m_j} M |V| = O(p^{m_j})`.
**`k >= 2.`** `W_k = D^k Phi` solves `W_k' = DG(Phi) W_k + Q_k`, `W_k(0) = 0`, where Faa di Bruno
writes `Q_k` as a finite sum of terms `D^r G(Phi)(D^{m_1} Phi, ..., D^{m_r} Phi)`, `r >= 2`, all
`m_l < k`; by induction each `|D^m Phi| <= C`, so `|Q_k| <= C p M` and Gronwall gives
`|W_k| = O(p)`. For the second bound, `D^k[G_j o Phi] = sum D^r G_j (D^{m_1} Phi, ...)`, each
`O(p^{m_j})` because `|D^r G_j| <= p^{m_j} M` and `|D^m Phi| <= C`; integrating over `[0, Chi0]`
gives `O(p^{m_j})`.  QED.

**Application.** Take `Chi0 = 4 pi` and `S = (theta, t, u1, u2, v, X, Y1)`; write `G` for
`(theta' - 1, t', u1', u2', v', X', Y1')` (so the constant `e_theta` direction is the winding and
the residual field is `O(p)`). By section 5 every row of `G` has `C^9` norm bounded by `p M`: the
`u, v` rows are `p`; the `X, Y1, theta - 1` rows are `O(p^4) <= p` for `p <= 1`. The band (0.1) is
a fixed compact set (with `theta` circle-valued) with room, so (G1) holds and (G2) holds for small
`p` (`S0` has `1/2 <= e <= 1 + r0`, inside `D`, and the one-circuit residual displacement
`4 pi p M` is far below `dist(D, D'^c)`). The derived scalars `q0 = q0(S)` and `phi` have rates
`Dq0 . G`, `Dphi . G`; `q0(S) = p^2 H(v)^2/K` gives the `q0` row `Dq0 . G = q0' = O(p^4)`, so
appending them as rows with `m = 4` is legitimate. Then the uniform part gives `Phi = S0 + chi
e_theta + O(p)` in `C^8`, and the per-row part gives `m_t = infinity`, `m_u = m_v = 1`,
`m_X = m_{Y1} = m_{theta} = 4`; hence `q0 - q_f = O(p^4)` and so for `phi`. The constants are free
of `p` and `d`: `d` enters only through `t = d j` in the data. The program checks the `k = 0` and
per-row arithmetic (`the_mixed_rate_gronwall_bounds_are_p_free`). This is (D).

## 7. Fixed `psi`, and the `C^8(j,z)` conclusions (E)

**The `psi` clock.** `psi' = 1 - a + kappa = 1 + O(p^4)`, so `psi' >= 1/2` for small `p`. Thus
`psi` is a `C^8`, strictly increasing function of `chi`, and by the inverse function theorem
`chi(psi; S0)` is `C^8` in `(psi, S0)` with `dchi/dpsi = 1 + O(p^4)`. The inverse is taken in `chi`
at fixed `S0`, so no `1/d` enters.

**Composition.** `S(psi; S0) = Phi(chi(psi; S0); S0)` is a composition of `C^8` maps into a bounded
region, so `S0 -> S(psi)` has `C^8` norm bounded by `C`, free of `p` and `d`. And `S0(j,z)` is
`C^9`: `t = d j`, `(u, v)`, `phi` are given, `theta = theta_s`, and `e` is the `C^9` energy root at
`psi_0 = theta_s - phi` (ROOT). Composing gives `S(psi; j, z)` `C^8` in `(j, z)` with `p`-free
bounds. A `j`-derivative is `d` times a `t`-derivative: `t = d j` at the section, so `D_j S0 =
d D_t S0` with `d <= d0 <= 1`; a `j`-derivative of the flow is `D_{S0}Phi . D_j S0`, and `d` is a
fixed factor, not differentiated. The program checks `d B <= B`
(`a_j_derivative_is_d_times_a_t_derivative`).

**`q0 - q_f`.** `q0 = p^2 H(v)^2/K` is smooth in `v` with `dq0/dv = (2 p^2 H/K)(dH/dv) = O(p^3)`
(`2 p^2 H/K = O(p)`, `dH/dv = O(p^2)`). By (D) `v - v_f = O(p)` in `C^8` and `u - u_f = O(p)`,
`X - X_f, Y1 - Y1_f = O(p^4)`; but `q0` depends on `v` alone, so Leibniz and the chain rule give
`|| q0 - q_f ||_{C^8} <= C (p^3 . p) = C p^4`. (Equivalently, the `q0` row `p^4 g_q` gives the same
at `C^0`, and its `C^8` bound is `p^4`.)

**`delta`.** Over a `theta`-circuit `theta(chi*) = theta_s + 2 pi`, so `delta = (psi range) - 2 pi
= -(phi(chi*) - phi_0) = -Delta phi` exactly. `phi' = a - Omega = O(p^4)` in `C^8` (and `phi =
arg(X + i Y1)` is smooth in the `O(p^4)`-moving `(X, Y1)`, with `e >= 1/2`). The circuit length is
`chi* - 2 pi = O(p^4)` in `C^8`, so, differentiating `Delta phi = int_0^{chi*} phi' dchi`, the
boundary term `(dchi*/d(j,z)) phi'(chi*)` is `O(p^4)·O(p^4) = O(p^8)` and the bulk term carries
`|| phi' ||_{C^8}`; hence `|| Delta phi ||_{C^8} <= C p^4` and `|| delta ||_{C^8} <= C p^4`. The
program checks `delta = -Delta phi` (`delta_is_minus_the_apse_increment`). This proves (E), hence
the lemma.

## 8. What is settled, and what stays open

**Settled.** (A) the exact physical-time rates; (B) the exact clock, with `kappa_time = O(p^10 xi^2)`
identified as the polar-angle/canonical-clock difference (B'); (C) the slow-row list with `p, d`-free
`C^9` bounds and no `1/W` pole; (D) the mixed-rate Gronwall; (E) the fixed-`psi` `C^8(j,z)`
conclusions. The pivot — the criterion (PIV), the exterior tensor, and the preservation of
`xi^3`-divisibility with the base case (Lemma B) — is proved in section 4; JAC is cited strict there.

**Open, and why (the precise obstruction to strict closure).** Two inputs are not statements of this
file:
1. **STEP** (note 52 sections 2 and 3): the averaging setup `A`, `chi`, `P_v`, the halving
   recursion, and the two preparatory steps that produce the normal-form remainder `U`. This is the
   normal-form construction of the whole project; it is read (section 4 proves its *preservation*
   properties, not its definition), and it is itself conditional downstream.
2. **FREE, RATES, KIN, ROOT, CHG-p, POT, CHART**: the model (`POT`, note 95), the intermediate
   reads from notes 183, 185 and h22/h62, the section energy root, and the frame smoothness.
   U-A is reduced, not read separately: weight and smoothness are section 4 on the note-52 tube
   (STEP), `V`-independence is the `POT` form, inner-longitude freedom is `FREE`. `TEXTBOOK` (Duhamel/Gronwall, smooth
   dependence, the inverse function theorem) is used as a named hand step;
   chemlean has no derivatives, so it cannot be machine-checked.

No constant `C` is collected; all bounds are asymptotic in `(p, xi)` with the band hypotheses. So
this is **proved-conditional**, not closure: no second agent has checked the whole argument, and the
named reads are not re-derived. The return-integral differentiation — the step that would turn
`S(psi; j, z)` into the `O(p^4)` centred twist and return time — is **not** done here; it is
[r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md), and the dichotomy
`O(p^4 + p^2 d)` versus the attained `O(p^4/d)` is
[r3-k3-twist-chart-split](r3-k3-twist-chart-split.md). This leaf supplies the pointwise field and
the flow regularity those two consume.

## 9. Checks run

```
uv run chemlean three_bodies/leaves/h4-k3-twist-mixed-rate-gronwall.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-mixed-rate-gronwall.chem.py
```

Result: `chemlean` -> `not finished (29 theorems; resting 1 on sorry, 28 on assumptions)`; `--sorries`
lists the remaining named reads (JAC is no longer one); no theorem failed; ruff check/format pass.

The results are reported in the final message. The program checks the scalar identities of
sections 2 to 7: the base-case dipole cancellation, the integral-remainder form and the weight
`R^(-3) = p^6 xi^3` (Lemma B); the exterior-tensor `xi`-degrees (4a), the field weights FLD (4b),
the inner action fixing the exterior variables (4d), the bracket monomials (4c), the pullback
weights (4e) and the halving step (4f); the criterion (PIV) for `m = 3` and `m = 1`, and
`xi^3 = W^3/q0^3` (4g); the two rate weights of (A); the clock identity and the `O(p^10 xi^2)` order
of `kappa_time` (B, B'); the row orders and the `Omega` cancellation (C); the mixed-rate Gronwall
bounds and the `j`-derivative factor (D, E); the chart-change `xi`-powers (CHG-p); and
`delta = -Delta phi`. Python is byte-compiled and ruff-clean. It rests its reads on named steps. It
proves no dynamics. No float run. No other file was edited.
