# Lemma b4-r-return-forced-eccentricity

Serves node **R** of `LEAF_B.md`, and its cross-node assembly with M0. It completes the
forced-eccentricity asymptotic of [r6-forced-eccentricity](r6-forced-eccentricity.md): it
supplies the spatial form (r6's A2), the remainder constant (r6's A1), the Gronwall closure,
the equal-mass all-orders statement with the sup-norm on the osculating eccentricity (r6's C),
the degenerate inclination `cos^2 iota = 1/5`, and the submersion r6 left as item D.

Program: [`b4-r-return-forced-eccentricity.chem.py`](b4-r-return-forced-eccentricity.chem.py)
(`uv run chemlean FILE`; `--sorries` lists two). Kind: computation, on top of the analytic
joins below.

Status: **proved-conditional**. Sections 2 to 7 are complete arguments given the joins J1-J5
and the two named sorries S-sp, S-sub; every exact algebraic step is machine-checked. This
supersedes nothing but sharpens r6 and its three sorry leaves. It is **not** a closure of
node R: as section 8 says, the sharpened asymptotic only *removes* note 182 as a route at
circular-limit departures; it does not decide any rational start.

## 1. Reading, sources, joins

**Read.** `LEAF_B.md` (node R row and tree); `CONTINUE.md`; `three_bodies/leaves/README.md`
and `ROUND2.md` (the R index lines); `CORE-c1-drift.md` in full;
[r6-forced-eccentricity.md](r6-forced-eccentricity.md) in full;
[r2-g6-r-circular-sorryA](r2-g6-r-circular-sorryA-averaging-remainder.md),
[sorryB](r2-g6-r-circular-sorryB-parabolic-outer-orbit.md),
[sorryC](r2-g6-r-circular-sorryC-equal-mass-all-orders.md) in full;
[r1-parabolic-asymptotics.md](r1-parabolic-asymptotics.md) sections 1 to 6. The three r6
programs were run.

**Not read, nothing rests on them.** Kozai 1962, Lidov 1962, Ford-Kaula-Tremaine 2000,
Naoz 2016; Banach 1938 (the symmetric-form norm fact, quoted, used as r1 uses it). No outside
paper was opened for this file.

**Joins made by reading (no program checks them).**

1. **J1.** r6's identities: the tidal force `f = G m3 [F(Y - a_m q) - F(Y + b_m q)]`, its Taylor
   multipole expansion, and the formula `E' = (1/kappa)[2(v.f)q - (q.v)f - (q.f)v]`. The program
   re-checks only the binomial series and the Fourier coefficients.
2. **J2.** The outer-orbit inputs (O1)-(O6) of sorry A section 2, proved in r1 and sorry B.
3. **J3.** Every inequality and integral: integration by parts, the Gronwall closure, and the
   Taylor remainder bound `|D^k F| <= sqrt2 (k+1)! |x|^(-k-2)`.
4. **J4.** Units `kappa = a_inf = 1` and the passage back by dimension.
5. **J5.** The analytic-dependence (Cauchy) step in section 7: a smooth function on a fixed
   compact domain that is `O(R_0^(-3/2))` uniformly has derivative `O(R_0^(-3/2))`.

**Sorries (named).**

- **S-sp.** The spatial moving-plane remainder (section 2.4) and, inside it, the exact
  coefficient of the degenerate first nonzero term (section 6.3).
- **S-sub.** Nothing is left: section 7 proves the submersion, resting on J5.

## 2. The spatial form (A2)

Planar statements are r6's, re-checked in the program (parts I). Write `mu3 = m3/m`,
`d = (m2 - m1)/m`, `a_m = m2/m`, `b_m = m1/m`.

### 2.1 The averaged rate at e = 0 in space

The exact equation J1 is vectorial and frame-free. Expand `q` in the instantaneous inner
frame `(e1, e2)` with normal `hhat = e3`: to leading order `q = a (cos phi e1 + sin phi e2)`.
Averaging `E'` over the inner phase picks the `z^0` term of each degree. The program
(`spatial_quadrupole_average_is_zero`, `spatial_octupole_average_is_one_minus_five_cos_squared_times_h_cross_Y`)
computes, with `Yhat = (y1, y2, y3)`, `y1^2 + y2^2 + y3^2 = 1`:

    <E'>_{j=1} = 0,
    <E'>_{j=2} = (15/16)(1 - 5 y3^2)(y2, -y1, 0) = -(15/16)(1 - 5 cos^2 iota)(hhat x Yhat),

where `cos iota = hhat . Yhat`. In the plane `y3 = 0` this is `(15/16)(y2, -y1, 0)`, which is
r6's octupole source (4.2) after the complex-to-vector dictionary. So the only change from the
plane is the factor `1 - 5 cos^2 iota`; at `e = 0` the quadrupole mean is zero in space too.

### 2.2 The instantaneous-plane bookkeeping

Define `Z0, Z1, Z2, Z3` in the instantaneous plane exactly as in sorry A sections 4 to 5, with
`z = e^(i phi)`, `w` the unit direction inside the plane. Two new error terms appear:

- the plane turns at `|hhat'| = O(R^-3)` (section 6.2), relative `O(R^-3/2)` against the inner
  rate `n`;
- the inclination drifts at `O(R^-3/2)` (sorry B (B3)), relative `O(R^-3/2)`.

Both are `O(R^-3/2)`, **below** the `O(R^-1/2)` relative error of the planar main term (sorry A
section 0.1). Hence they are absorbed in the remainder `rho`, and the planar theorem's structure
survives.

### 2.3 The spatial theorem

Restoring units, with `T_vec = (15/16)|d| mu3 n a^4 int_t^inf R^-4 (1 - 5 cos^2 iota(s)) (direction) ds`:

    E(t) = T_vec(t) + Z0_vec(t) + rho(t),   |rho(t)| <= C_A (a/R)^4,
    T_vec = (3 sqrt2/16) |d| mu3 sqrt(kappa/K) (a/R)^(5/2)
            (1 - 5 cos^2 iota_inf) (hhat_inf x Yhat_inf) (1 + O(R^-1/2)).

The tail-integral constant is sorry A section 6 (the clock `int R^-4 dt = (2/5)(2K)^(-1/2) R^-5/2`
times the frozen coefficient). So

    e(R) = |E(R)| = C |1 - 5 cos^2 iota_inf| (a/R)^(5/2)(1 + O(R^-1/2)),
    C = (3 sqrt2/16) |d| mu3 sqrt(kappa/K) = (3 sqrt2/16)|m1-m2| m3 /(m sqrt(m(m+m3))),

which is r6's spatial claim, now derived rather than argued.

### 2.4 The one join that stays

The passage from the planar series to the moving plane is "routine in kind": the oscillating
coefficients are carried by the instantaneous frame, and the frame's own motion contributes the
`O(R^-3/2)` terms of 2.2. Writing it line by line (the Poisson bracket of the frame with the
average, and the second-order quadrupole in the rotating frame) is **S-sp**. The planar theorem
itself (sorry A) supplies the frame at each time.

## 3. The remainder constant C_A (r6's A1)

The constant is the sum of the pieces of sorry A section 6, restored to units. With
`c = mu3 (a/R)^3`, `|nu| = 3R'/R <= 3 sqrt(5K/2) R^(-3/2)`, `|Omega| <= H R^-2`, `J_m = sqrt(2/(3K))/(m-3/2)`:

    |Z1| <= mu3 [ (17/2) sqrt(5K/2) R^(-9/2) + (14/3) H R^-5 ] <= mu3 [ (17/2) sqrt(5K/2) + (14/3) H ] R^-4,
    |Z3| <= 78 mu3 R^-5 <= 78 mu3 R^-4,
    N    = 7.0*10^4 mu3 + (17/6) mu3 [(3 sqrt(5K/2)+2H)^2 + 12K + 2 C_W + 4H sqrt(5K/2)]
           + (111/64)|d| mu3 (4 sqrt(5K/2)+3H) + 78 mu3 (5 sqrt(5K/2)+4H),
    g_0  = 4 mu3 + (15/16)|d| mu3 J_4 + N J_{11/2} + L_E mu3 c_a J_6,

    C_A = (111/64)|d| mu3
        + mu3 [ (17/2) sqrt(5K/2) + (14/3) H ]          (the Z1 piece)
        + 78 mu3                                         (the Z3 piece)
        + N J_{11/2}                                     (the Phi_{>3} piece, integrated)
        + L_E mu3 [ (21/8) g_0 J_{11/2} + c_a J_6 ]      (the Gronwall feedback).

Every symbol is an explicit function of the masses, the total energy `E`, the angular momentum
`L`, and the hit distance `d` (through `a_P = P/|E|`, `V0`, `H = (|L|+n a_P V0)/f`,
`C_W = 48 K a_P^2`, `c2 = H^2+C_W`, `c_a`, all from r1 and sorry B), and `L_E = 2.5*10^3` is a
pure number. So `C_A` is an explicit finite expression: its numeric value for a given orbit is
finite rational-and-square-root arithmetic. The program
(`the_remainder_constant_is_a_finite_sum_of_rational_pieces`) checks the pure-number pieces.
This evaluates r6's A1. The R^-4 order and `C_A < inf` are what the theorem needs.

## 4. The Gronwall closure and the outer corrections (r6's A, B)

- **Gronwall (variable `R, theta, a`).** This is sorry A sections 5 to 6, proved there in full
  given (O1)-(O6): with `eps = |E| + |eta|`, `eta = a_in/a_inf - 1`, the transformed equation
  `Et' = M(t) + (E-terms) + (N-terms)` closes by reversed-time Gronwall, `|E| <= g(t) exp((21/16) L_E mu3 J_3 R^(-3/2)) <= 2 g_0 R^(-5/2)`
  for `R_0` with `(21/16) L_E mu3 J_3 R_0^(-3/2) <= ln 2`. The program
  (`the_tail_exponent_table`) checks the exponent `m - 3/2`.
- **Outer corrections.** Sorry B is **proved**: `R'^2 = 2K/R (1+O(1/R))`, `theta = theta_inf + O(R^-1/2)`,
  `|a_in - a_inf|/a_inf = O(R^-3)`, and the inner back-reaction changes the main term by relative
  `O(1/R)` (better than the asked `O(R^-1/2)`). These are the inputs (O1)-(O6) used above.

## 5. Equal masses to all orders (r6's C), and the sup-norm on e

At `m1 = m2` (`d = 0`):

1. **No secular source to any order.** Even degree `j` carries `a_m^j - b_m^j = 0`
   (program `even_degrees_carry_the_mass_difference_factor`); odd degree `j` has zero mean at
   `e = 0` (program `odd_degrees_have_zero_mean_at_a_circular_orbit`, degrees 1, 3, 5). This is
   r6 section 4.3's parity, checked further.
2. **Normal form and backward Gronwall.** By equivariance of the averaging under `q -> -q`, the
   averaged normal form is `E~' = F_N(E~, slow)` with `F_N(0,·) = 0`, `F_N` odd, `|dF_N/dE~| <= C R^-3`
   (sorry C sections 2 to 3). Writing `u = E~`, `u' = F_N(u) + r_N`, `|r_N| <= C_N t^-(2+N)`,
   and using `E_inf = 0` gives, with `M(t) = sup_{s>=t} |u(s)|`,
   `M(t) <= (C/t) M(t) + (C_N/(1+N)) t^-(1+N)`, hence `|u(t)| <= 2 C_N t^-(1+N)/(1+N)` for every `N`.
   This is sorry C, **reduced there to N1, N2** (all-order non-resonant averaging with remainder
   and composition). It is standard and unwritten; I keep N1, N2 as the two named steps, as in
   sorry C.
3. **Sup-norm passed to the osculating eccentricity.** Since `e(t) = |E(t)|`, and
   `E = Z0 + O(R^-M)`,

       sup over the fast phase of | e(R) - |Z0(phi)||  <=  |E - Z0|  <=  C_M R^-M  for every M,

   and `|Z0| in [4 sqrt2/3, 3] mu3 (a/R)^3` exactly (program
   `the_forced_oscillation_modulus_is_quadratic_in_cos_2u`,
   `the_minimum_is_32_over_9_at_x_5_over_9_and_max_9_at_x_minus_1`). So the osculating
   eccentricity equals the forced quadrupole oscillation `|Z0|` to all orders; the mean vector
   is zero beyond every order, and `e = O(R^-3)` with the sharp constants. This is the
   "sup-norm passed to osculating eccentricity" the task asks for.

## 6. The degenerate inclination cos^2 iota = 1/5

### 6.1 The frozen coefficient vanishes

The spatial leading source is `(15/16)|d| mu3 n R^-4 (1 - 5 cos^2 iota)(hhat x Yhat)`. At
`cos^2 iota_inf = 1/5` its frozen coefficient is zero (program
`the_octupole_coefficient_vanishes_at_cos_squared_one_fifth`), so the leading `R^-5/2` secular
term is absent and the next contribution governs.

### 6.2 The inclination does not drift at the torque order

The inner plane is turned by the quadrupole torque `h' = q x f_quad`. The program
(`the_quadrupole_torque_points_along_minus_h_cross_Y_and_scales_with_cos_iota_sin_iota`) checks

    <q x f_quad> = (3/2) mu3 n (a/R)^3 y3 (y2, -y1, 0) = -(3/2) mu3 n (a/R)^3 (hhat.Yhat)(hhat x Yhat),

of size `(3/2)|cos iota_inf sin iota_inf|`, nonzero at `cos^2 iota_inf = 1/5`. It is
perpendicular to both `hhat` and `Yhat` (program `the_inclination_does_not_drift_at_leading_order`),
so `hhat' . Yhat = 0`: the torque rotates the plane but does not change `hhat . Yhat` at this
order. The first variation of `cos iota = hhat . Yhat` therefore comes from the outer direction
convergence, `hhat . Yhat' = O(R^-3/2)` pointwise, whose integral over the tail is `O(R^-1/2)`
(sorry B (B3): `Yhat - Yhat_inf = O(R^-1/2)`). Hence

    1 - 5 cos^2 iota(t) = -10 cos iota_inf (cos iota(t) - cos iota_inf) + O(R^-1) = O(R^-1/2),

generically nonzero (nonzero coefficient `-10 cos iota_inf` times a nonzero geometric factor).

### 6.3 The first nonzero term

The secular octupole tail is

    T_vec = (15/16)|d| mu3 n a^4 int_t^inf R^-4 (1 - 5 cos^2 iota(s)) (direction) ds.

With `|1 - 5 cos^2 iota(s)| <= C' R^-1/2`, `|T_vec| <= C C' int_t^inf R^-9/2 ds = O(R^-3)`.
Since `|T_vec| = O(R^-3)` and the quadrupole oscillation `Z0 = O(R^-3)`, while the next tidal
degree (4) source is `R^-6` (tail `R^-9/2`, program `degree_four_planar_source_value`),

    e(R) = |T_vec + Z0| + O(R^-4) = O(R^-3)  at cos^2 iota_inf = 1/5,

with the leading order `R^-3`, not `R^-5/2`. The exact coefficient of the `R^-3` secular part is
**S-sp** (it is the same first correction sorry A section 6 computes for the generic case,
`T = T_main(1 - i(5/6) h_inf sqrt(2/K) R^-1/2 + O(R^-1))`, evaluated with `T_main = 0`). The
order and the nonvanishing on the generic geometry are shown; the coefficient is named.

**Higher-order vanishing.** `1 - 5 cos^2 iota = 0` has only the solutions `cos^2 iota = 1/5`, so
this is the unique degenerate inclination. No other leading-coefficient vanishing occurs: at all
other `iota_inf` the order is `R^-5/2`; at `cos^2 iota_inf = 1/5` it is `R^-3`. (A special outer
geometry with `hhat_inf . (transverse) = 0` would push the `R^-3` piece to `R^-7/2`; that is not
generic and is not asserted.)

## 7. Submersion of the departure-to-E_inf map

Let `D` be the set of parabolic departures: orbits with `R -> infinity`, `R' -> 0`, the pair
`{1,2}` remaining the bounded inner pair, with the inner osculating semi-major axis bounded. Let
`Phi: D -> R^2` be `Phi(departure) = E_inf = lim_{t->inf} E(t)`, the two components of the limit
eccentricity vector in the limit inner plane. r6 section 6 asserts `{E_inf = 0}` is codimension
two "if the map is a submersion". This section proves it.

Parameterize `D` near a departure by the inner state at a large sphere `R = R_0`, with the
eccentricity vector `E_0 = E(t_0)` as a coordinate (the inner state `(q_0, v_0)` is 4-dimensional
in the plane). Write

    E_inf = E_0 + G(E_0),   G(E_0) = int_{t_0}^inf E'(s) ds,

the tail integral of the same equation (J1); `G` is the correction the tail makes to the frozen
value `E_0`. Then:

1. **`|G| = O(R_0^-3/2)`.** `|E'| <= 4 mu3 R^-3` for `R >= R_0` (quadrupole `3 mu3 R^-3` plus
   octupole `O(R^-4)`), so `|G| <= 4 mu3 int_{t_0}^inf R^-3 ds = 4 mu3 J_3 R_0^-3/2`.
2. **`G` is analytic in `E_0` on a fixed disk.** `G` is an integral of the analytic flow over
   `[t_0, inf)` with an integrable majorant `R^-3`; it is analytic in a complex neighbourhood of
   radius `r > 0` of the compact `E_0`-domain (J5), uniformly in `R_0`.
3. **Submersion.** By 1 and 2, `|dG/dE_0| <= |G|/r <= 4 mu3 J_3 R_0^-3/2 / r < 1` for
   `R_0 >= (4 mu3 J_3/r)^(2/3)`. Hence `dPhi/dE_0 = I + dG/dE_0` is invertible, of rank two.
   So `Phi` is a submersion, and `Phi^{-1}(0) = {E_inf = 0}` is a codimension-two submanifold of
   `D` on the region `R_0 >= R_*`.

So r6's codimension-two count of the circular limit is valid: it is not merely a count of the
modulus `e_inf = |E_inf|`. This discharges r6's item D. The only unshown input is J5 (the
Cauchy/analytic-dependence step), recorded as a join; the rank computation itself is exact.

**Consequence for the counting.** The vector `E_inf` lies in the inner limit plane: two real
equations, codimension two. Counting the modulus `e_inf >= 0` alone gives codimension one (its
zero is the boundary), which is the count r6 warned against; the submersion above shows the
vector count is the correct one at all non-degenerate departures.

## 8. What is shown, what is not, and the link to R

**Shown.** The spatial form A2 (section 2, given S-sp); the remainder constant `C_A` as an
explicit finite expression (section 3); the Gronwall closure (section 4, from sorry A) and the
outer corrections (section 4, from sorry B); equal masses to all orders with the sup-norm on the
osculating eccentricity (section 5, given N1, N2); the degenerate inclination `cos^2 iota = 1/5`
with the first nonzero order `R^-3` (section 6); the submersion and the codimension-two count
(section 7, given J5). The exact algebra of every piece is machine-checked (22 theorems).

**Not shown.** S-sp (the moving-plane bookkeeping and the degenerate coefficient); N1, N2
(all-order averaging); the joins J1-J5. The theorem is for the limit `R -> infinity`; nothing
here concerns a specific orbit.

**Link to node R.** At a circular-limit departure with `d != 0` and non-degenerate inclination,
`e(R) ~ C R^-5/2`; at the degenerate inclination, `e(R) ~ R^-3`. Both are **larger** than
`R^(-1/2-delta)` for every `delta < 2`, so note 182's eccentricity hypothesis
`e >= R^(-1/2-delta)` **fails** at every such departure (except `delta >= 2`). So note 182
gives no information at circular-limit departures; it does not say anything there is false.
This removes one proposed route to node R and confirms `CONTINUE.md`'s correction
("the grid route to node R fails"). It does **not** decide any rational start, and node R
remains open: a return must still be forced, or a global radius bound proved, by other means
(the arithmetic non-incidence route of the group brief, or an explicit parabolic witness routed to P).
