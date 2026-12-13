# h4-k4-cnew-exact-section-ripple

Leaf of subtree H, core k4-cnew. Kind: computation. Serves the section part of the
k4 transport obligation: the instantaneous Noether identity, the exact section ripple
`delta* = C(|L|, H o Phi) - C(|L|, H)`, its constant, the between-section size, the section
motion, the crossing cost, and the weak direction bounds.
Program: [h4-k4-cnew-exact-section-ripple.chem.py](h4-k4-cnew-exact-section-ripple.chem.py).
`uv run chemlean` on it says "not finished (22 theorems; resting 4 on sorry, 5 on assumptions)".
`--sorries` lists S-NF, S-H, S-band and S-align, and nothing else.

This leaf takes the reduction of [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md)
(its five sorries S-torque, S-ripple, S-other, S-spin, S-cross) and tries to prove them, rather
than quote them, so that the section ripple rests on the normal form alone. Three of the five are
shown here (S-torque, the sign and scale of S-ripple, and the sizes of S-other). S-spin becomes the
movement-of-`A` computation of section 11; S-cross is not needed (see section 12).

## Verdict

**proved-conditional.** The core is shown, and the program checks every exact identity in it:

1. **The Noether identity.** `dH/dt = d_theta Psi / rho` and `dC = -(rho + C/H) dH` (section 4).
   The second is exact algebra; the first is the outer-bracket identity `{H, F} = -R_m F / rho`
   applied to the exact energy `E = eps_in + rho B - Psi`, together with `{H, eps_in} = {H, B} = 0`.
2. **The orientation.** `eps = -1`, forced by `q x dq/dlam = i x g = -k` and spin along `+k`
   (section 5). This fixes the sign of the section ripple, hence the sign of `J`.
3. **The exact delta*.** `delta* = -(rho + C/H)(H o Phi - H) + (H o Phi - H)^2 M/(2 rho H^2 (H o Phi))`,
   exact, no series (section 6). Its leading part is `(1 + C/(rho H)) d_theta G`.
4. **The section ripple.** `C_old - C* = (3 nu sqrt(K)/8) W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8)`
   at the sections, `O(p^6)` between (sections 7 to 9), with the slow integration-by-parts terms
   `O(p^9)` and the octupole, eccentricity, `G'`, second-order parts `O(p^8)` (section 10).
5. **Section motion `O(p^7)`, crossing cost `O(p^12)`** (section 12).
6. **Weak direction bounds.** `|c_new - c_old| = O(p^6) <= O(p^2)` and `|phi_new - phi_old| = O(p^6)
   = o(1)`, by the movement of `A` under the normal-form change (section 11), not quoted.

**What is not shown** is exactly the normal form of note 183 (1): the existence of the map `Phi`
and its generator `G`, the size and rotation-invariance of both, and the smoothness of the band.
These are S-NF, S-H, S-band. They are hand proposals of note 183 section 1, carried by the H21 and
H41 leaves. **Under the strict rule the leaf is not closed**: S-NF is an open reduction of the
normal form, and `r3-k4-cnew-definition` shows the whole H2 to H4 machinery reads it. Nothing is
weakened: the sizes `p^7`, `p^6`, `p^12`, `p^2`, `o(1)` all stand.

## Sources, with read status

- [Note 183](../notes/183-b-polar-torque.md) sections 1 to 3. **Read.** The normal form (1) and its
  sizes; the frame `f, g, i, k, m` and `c = k.m`; `A = X f + Y1 g`, `N = x f + y g`; `C` and `v`;
  the stated identity `dH/dt = d_theta <Psi>/rho` and `dC = -(rho + C/H) dH`; the rate
  `dC/dtheta = -2 a0 p^3 W x y + O(p^5)`.
- [Note 184](../notes/184-b-polar-band.md) section 2. **Read.** `c = O(p)`; `D_0 C = O(p^4)`,
  `D_0 phi = C - sigma p + O(p^3)`; "the coordinate change in note 183 alters these directions by
  `O_d(p^6)` or less". Its alignment paragraph is S-align.
- [Note 95](../notes/95-b-forced-pair.md) section 1. **Read.** The definitions `s = q x u`, `h = Y x V`,
  `L = s + rho h`, `E = eps + rho B - Psi`, `Psi = lam[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`,
  and `p = rho sqrt(K)/|L|`. Used for the Noether identity of section 4.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) sections 1 to 7. **Read.** The frame algebra,
  (3.1) to (3.4), (4.1), (5.1), the sign convention, and the constant `(3 nu sqrt(K)/8)`. Its five
  sorries are the objects of this leaf.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md) sections 2, 4, 8. **Read.** `C*` is the formula `C`
  in the coordinates of (1); `C_new = C* + R`, `|R| = O(p^12)`; the exact expansion (4.1); `L o Phi = L`.
- [r3-k4-cnew-audit-uses](r3-k4-cnew-audit-uses.md) sections 1, 3. **Read.** The sizes of note 183 (1)
  (its NF_SIZES and join 4), and its own movement-of-`A`/`c`/`phi` computation, which section 11 re-does
  and extends.
- [r2-g5-source-ledger](r2-g5-source-ledger.md) section 6. **Read.** S7b: the definition of `delta`,
  (6.1), and the physical-`C` refutation (6.2), whose sign is fixed in section 7 below.
- No outside paper. No float run.

## Joins made by reading, and conventions

Each is a named `sorry` in the program, or a convention that fixes a sign once and for all.

1. **S-NF.** The map `Phi = exp(X_G) o ...` of note 183 (1) exists on the band, is canonical and
   rotation equivariant, is `O(p^6)` in the inner variables and `O(p^7)` in the scaled outer variables
   `p^2 Y, V/p`, keeps `L` exactly, and its first generator is `G = G_I + G_II`, `G_I = S Psi_osc`,
   `G_II` removing the weight-9 oscillation. Note 183 section 1, a hand proposal; carried by h21/h41.
2. **S-H.** `t := H o Phi - H` satisfies `||t - {H,G}||_{k} <= K_H p^12` on the band. Taylor with
   integral remainder for the time-one maps; note 183 section 1. This is the first attempt's S-rem for
   the one function `H`.
3. **S-band.** On the band `|A| <= A1 < 1`, `0 < b0 <= -B/p^2 <= b1 < K/2`, bounded `u1, u2, v`, the
   variables `theta, lam, I`, the frame, `A, m, N` are smooth functions of the scaled coordinates with
   bounded derivatives, uniformly in `p`, and `R` is bounded below. Read off note 183 section 1 and
   note 95; join 4 of `r3-k4-cnew-audit-uses`.
4. **S-align.** The note 184 section 2 alignment `|phi_old - j pi| <= eps` on a window. Needed only for
   the H3 window bound, not for the pointwise ripple (section 12).
5. **J-conv.** The sign and the placement of `rho`: `{H, F} = -R_m F/rho`, and `R_m = d_theta` on
   functions of the outer position (ledger E1; note 183 section 2). Every size is independent of it.
   The physical content that survives is the sign of the ripple, fixed by `eps = -1` (section 5).

## Notation

`lam` is the inner longitude from `i` toward `g`; `theta` the angle of `N = x f + y g` in the frame
`(f, g)`; `n = I^-3`; `N_i = N.i = -c x`, `N_g = N.g = y`; `W = 1 + X x + Y1 y`;
`K = 1 + gamma`; `a0 = 3 gamma/(4 sqrt K)`; `sigma = nu sqrt(K)/(2 gamma)`; `c = k.m = sigma p (1 + O(p))`;
`P0 = gamma p^6 W^3 (1 + O(p^2))`; `M = |L|^2 - 1`;
`C(H) = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`, `C* = C(H)` and `C_old o Phi = C(H o Phi)`.

## 4. The instantaneous Noether identity

Write the energy of note 95,

    E = eps_in + rho B - Psi,    eps_in = |u|^2/2 - 1/r,   B = |V|^2/2 - K/R,
    Psi = lam [ alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R ],

in the outer variables `Y, V` and inner variables `q, u`, both relative positions and the third-body
position relative to the pair centre. `L = s + rho h` is conserved.

**(i) `dC = -(rho + C/H) dH` is exact algebra.** At fixed `M = |L|^2 - 1`,
`C = (M - rho^2 H^2)/(2 rho H)`. Its derivative in `H` is
`dC/dH = -(M + rho^2 H^2)/(2 rho H^2)`, and `M = 2 rho H C + rho^2 H^2` since `C(H)` solves
`2 rho H C = M - rho^2 H^2`. So `(M + rho^2 H^2)/(2 rho H^2) = (2 rho H C + 2 rho^2 H^2)/(2 rho H^2)
= C/H + rho`, i.e. `dC/dH = -(rho + C/H)`. Checked: `dC_dH_is_minus_rho_minus_C_over_H`. (This is
ledger E2 and the definition leaf (4.1); it holds for any flow, true or truncated.)

**(ii) `dH/dt = d_theta Psi / rho`.** Two outer/inner independence facts: `H = |h|` is outer and
`eps_in` is inner, so `{H, eps_in} = 0`; and `h` is conserved by the outer Keplerian energy `B`, so
`{H, B} = 0`. Hence, with `d/dt = {., E}`,

    dH/dt = {H, E} = rho {H, B} + {H, eps_in} - {H, Psi} = -{H, Psi}.

Now `{H, F} = -R_m F/rho` for a function of the outer position alone (J-conv; ledger E1), and
`R_m = d_theta` on such functions (note 183 section 2), so `{H, Psi} = -d_theta Psi/rho` and

    dH/dt = d_theta Psi / rho.                                                            (4.1)

The program checks the scalar algebra: with `Q = m.(q x dPsi/dq)`, `R = m.(Y x dPsi/dY) = d_theta Psi`,
the conservation `L` gives `Q + rho R = 0`, and the torque formulas `m.ds/dt = Q`, `m.dh/dt = R`
give `dH/dt = R` and `m.ds/dt = -rho R` (`the_noether_algebra_from_L_conservation`).

**Remark (normalisation).** In unscaled variables (`L = s + h`, `h` not rescaled) the same two facts
give `dH/dt = d_theta Psi` directly: `{H, F} = -d_theta F` for `F(Y)` by the Poisson bracket
`dH = (V x m).dY + (-Y x m).dV`, and `{H, Psi} = -d_theta Psi`. The factor `1/rho` in (4.1) is the
normalisation of `h` in `L = s + rho h` (J-conv). **The sign is the same either way**, which is what
section 7 needs.

## 5. The orientation eps = -1

The inner orbit is `q = cos(lam) i + sin(lam) g` (note 183 section 2). Its angular momentum is
`s = lam_dot (q x dq/dlam) = lam_dot (i x g)`. The frame algebra gives `i x g = -k` (checked at twelve
rational points of the circle and by the Gram identity, `the_frame_identities_at_twelve_points`,
`the_orientation_is_eps_minus_one`). Writing `lam_dot = eps n` with `n = I^-3 > 0`, we get
`s = -eps n k`. For `s` to lie along `+k`, as note 183 states (the spin is along `+k`), we need
`-eps = +1`, i.e.

    eps = -1.                                                                                 (5.1)

Equivalently `q x q_dot = n k`, along `+k`. The program checks the two signs of `eps` and keeps only
`eps = -1`. This is the whole content of the orientation; the size of the ripple does not depend on it,
but its sign does (section 7).

## 6. The exact delta*

Let `Phi` be the normal-form map (S-NF), which keeps `L` exactly. Then
`C_old o Phi = C(|L|, H o Phi)` and `C* = C(|L|, H)`, so with `t := H o Phi - H`,

    delta* = C(H + t) - C(H).

Since `C(H)` solves `2 rho H C = M - rho^2 H^2`, a two-line computation gives, for every `M`, `rho > 0`,
`H > 0`, `H + t > 0`,

    C(H + t) - C(H) = -(rho + C(H)/H) t + t^2 M / (2 rho H^2 (H + t)).                        (6.1)

Exact, no series (checked: `the_exact_expansion_of_delta_star`; the same identity is the definition
leaf (4.1)). With `t = {H, G} + (t - {H, G})`, `{H, G} = -d_theta G/rho` (J-conv, S-NF), and
`|t - {H, G}| <= K_H p^12` (S-H),

    delta* = (1 + C/(rho H)) d_theta G + [ -(rho + C/H)(t - {H,G}) + t^2 M/(2 rho H^2 (H + t)) ]. (6.2)

The bracket is `O(p^12)` in `C^0` (`t - {H,G} = O(p^12)`, `t^2 = O(p^12)`, the factors bounded by
S-band). The leading term is `(1 + C/(rho H)) d_theta G`, with `C/(rho H) = O(p^2)` (note 183 section 1:
`H = sqrt(K)/p + O(1)`, `C = O(p)`).

## 7. The quadrupole Fourier decomposition and the primitive

The circular-quadrupole potential is `Psi_2 = P0 P2(q.N)`, `P2(z) = (3 z^2 - 1)/2`. With
`q.N = cos(lam) N_i + sin(lam) N_g`,

    (q.N)^2 = (N_i^2 + N_g^2)/2 + (A0 cos 2 lam + B0 sin 2 lam)/2,
    A0 = N_i^2 - N_g^2,   B0 = 2 N_i N_g,

an exact polynomial identity on the unit circle (checked:
`the_quadrupole_splits_into_the_mean_and_the_second_harmonic`). With `N_i = -c x`, `N_g = y`
(note 183 section 2),

    A0 = c^2 x^2 - y^2,   B0 = -2 c x y,
    d_theta A0 = -2 (1 + c^2) x y,   d_theta B0 = 2 c (y^2 - x^2),                            (7.1)

checked as polynomials (`the_quadrupole_ripple_coefficients_and_their_theta_derivatives`). At the
section `x = 1, y = 0`: `A0' = 0`, `B0' = -2 c`.

So the oscillating part of `Psi` is `Psi_osc = (3/4) P0 (A0 cos 2 lam + B0 sin 2 lam)`, and, since
`d_theta` holds `lam` fixed,

    d_theta Psi_osc = (3/4) P0 (A0' cos 2 lam + B0' sin 2 lam).                                (7.2)

The zero-mean primitive in `lam`, `S F = (1/n) int F dlam`, satisfies
`d/dlam [(A sin 2 lam - B cos 2 lam)/2] = A cos 2 lam + B sin 2 lam` (checked:
`the_primitive_of_the_cosine_sine_pair`). With `dlam/dt = eps n` (5.1),
`int (F cos 2 lam + F2 sin 2 lam) dt = (F sin 2 lam - F2 cos 2 lam)/(2 eps n)`. Hence, at the leading
order of (6.2),

    d_theta G = d_theta G_I + d_theta G_II = S d_theta Psi_osc + O(p^9)
              = (3/(8 n)) P0 (A0' sin 2 lam - B0' cos 2 lam) + O(p^9).                          (7.3)

## 8. The section ripple and the constant

Combining (6.2) and (7.3) and using `C/(rho H) = O(p^2)`,

    delta* = (3/(8 n)) P0 (A0' sin 2 lam - B0' cos 2 lam) (1 + O(p^2)) + O(p^12).               (8.1)

**At the section.** `A0' = 0`, `B0' = -2 c`, `n = 1`, and the coefficient of `cos 2 lam` is
`(3/(8 n)) P0 ( -B0' ) = (3/4) P0 c`. Substituting `P0 = gamma p^6 W^3` and `c = sigma p`, and using
`(3/4) gamma sigma = (3/8) nu sqrt(K)` (i.e. `2 gamma sigma = nu sqrt(K)`, checked:
`the_section_ripple_constant_is_three_eighths_nu_sqrtK`; `P0 = gamma p^6 W^3` checked:
`P0_is_gamma_p6_W3`),

    delta* = (3 nu sqrt(K)/8) W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8).                           (8.2)

The program checks that the sign of the `cos 2 lam` coefficient is `+` for `eps = -1` and `-` for
`eps = +1` (`the_section_ripple_coefficient_is_positive_for_eps_minus_one`). **Therefore the sign of
`J`** in the ledger (6.2) is `+`: with `lam_0` free and the circuit advance of size `p^-3` continuous
in the band, some band point has `cos 2 lam_1 - cos 2 lam_0 = -2` (`lam_0 = 0`, a quarter turn), and

    J = +(nu K/(4 pi gamma)) (1 + X)^3 [cos 2 lam_1 - cos 2 lam_0],   |J| = (nu K/(2 pi gamma)) (1 + X)^3 > 0.

This is the sign the section-shift leaf left to `eps`; it is fixed here by (5.1).

**The physical `C`.** `dC_old/dtheta` at `y = 0` is the `theta`-derivative of (8.2),
`(3 nu/4) W p^4 sin 2 lam`, of order `p^4`, **not** `p^5`. Equivalently, from (4.1) directly,
`dC/dtheta = -(1 + C/(rho H)) d_theta Psi / thetadot` has the oscillating part
`-(3/4)(P0/thetadot) B0' sin 2 lam = (3 nu/4) W p^4 sin 2 lam` (`P0/thetadot = (4/3) a0 p^3 W`,
`a0 sigma = 3 nu/8`). Checked: `the_theta_derivative_of_the_physical_C_at_the_section_is_order_p4`.
So the averaged slope `O(p^5)` is false for `C_old` at the section; it is true for `C*`/`C_new`
(note 183 section 3, `dC/dtheta = -2 a0 p^3 W x y + O(p^5)`, which vanishes at `y = 0`). Something
that has to stand on `C_old` gives up the `p^4` term; `C*` does not.

## 9. Between the sections

Off the section, `|A0'| = O(1)`, so the amplitude of (8.1) is
`(3/(8 n)) P0 sqrt(A0'^2 + B0'^2) (1 + O(p^2))`. The program checks

    A0'^2 + B0'^2 = 4 [ c^2 + t (1 - c^2)^2 ],   t = x^2 y^2

(`the_squared_amplitude_is_four_times_c2_plus_t_times_one_minus_c2_squared`), so
`sqrt(A0'^2 + B0'^2) <= 1 + c^2` with equality at `t = 1/4`
(`the_amplitude_is_largest_at_t_one_quarter`), and `(1 + c^2) <= (1 + c)^2`
(`one_plus_c_squared_is_at_most_one_plus_c_squared_the_square`). With `c = O(p)`,

    |delta*| <= (3/8) P0 (1 + c)^2 (1 + O(p^2)) + O(p^8) = O(p^6).                             (9.1)

So **(c)**: `O(p^7)` at the sections with the leading term (8.2), `O(p^6)` between them, constants in
`nu, K, gamma, a0`.

## 10. The slow and other terms

**Slow integration by parts.** The coefficients `A0', B0', P0` drift in `theta`. Integrating by parts
in (7.2) instead of freezing them adds `d/dt(A0')/(2 n)` times the primitive, i.e.
`A0'' * (dtheta/dlam) / (2 n) * P0`. The outer angle advances at the orbital rate `~ p^3`
(`R ~ 1/p^2`), the inner at `1` (`n ~ 1`), so `dtheta/dlam ~ p^3`; and `A0'' = O(1)`. The correction
is `P0 * p^3 = O(p^9)`, of the order of the `O(p^8)` bucket (checked: `the_slow_and_other_sizes`).
This is S-ripple (ii), now with its constant.

**Other parts.** At the section: the octupole oscillates as `P0' * (3/2) sin lam` with
`P0' = gamma' a^3/R^4 = O(p^8)`; the eccentric corrections to the quadrupole keep the factor
`q.N = q_i N_i`, because `b` lies in the plane `(i, g)`, so they carry `c` or `|b| ~ p^2` and are
`O(p^9)`; `G'` (`G_II`) is `O(p^9)`; the second-order brackets begin at `p^12`. Total `O(p^8)`
(`the_slow_and_other_sizes`). This is S-other, with its sizes; the constants are not carried. Every
one of these is smaller than the `O(p^8)` of the leading ripple at the section, and than the `O(p^6)`
between sections.

## 11. The weak direction bounds, by the movement of A

Under the normal-form change (S-NF, sizes NF_SIZES), the scaled outer variables `p^2 Y, V/p` move by
`O(p^7)` and the inner variables by `O(p^6)`. Each claim is a smooth-function estimate (S-band), so
it does not quote note 184's sentence but computes the movement.

**(a) `|c_new - c_old| = O(p^2)`.** `c = k.m` with `k = s/|s|`, `m = h/H`. The inner angular momentum
`s` is an inner variable, so `delta s = O(p^6)`; `|s| = I sqrt(1 - |b|^2) = 1 + O(p^2)` (note 183
section 2), so `|s|` is bounded above and below and `delta k = delta s/|s| - k (k.delta s)/|s|
= O(p^6)`. The outer angular momentum `h = Y x V` is a smooth combination of `p^2 Y` and `V/p`, so
`delta h = O(p^7)`; `H = |h| = sqrt(K)/p + O(1)` is bounded below by `c/p`, so `delta m = delta h/H -
h delta H/H^2 = O(p^7)`. Hence

    delta c = delta k . m + k . delta m = O(p^6) + O(p^7) = O(p^6) <= O(p^2).                  (11.1)

The bound `O(p^6)` is stronger than the requested `O(p^2)`; the program keeps the weaker form
`O(p^2)` as the stated target and checks `6 <= 2 + 4`.

**(b) `|phi_new - phi_old| = o(1)`.** The outer eccentricity vector `A` is a smooth function of the
scaled outer variables, so `delta A = O(p^7)`. The frame `f = (k - c m)/l`, `g = m x f` moves by
`O(p^6)` (both `k` and `m` do, `l = 1 + O(p^2)`). So `X = A.f` and `Y1 = A.g` move by
`O(p^7) + O(p^6) = O(p^6)`. With the band bound `|A| >= 1/sqrt 6` (h332 J4; S-band), the argument
`phi = arg(X + i Y1)` is a smooth function of `(X, Y1)` on the annulus, so

    delta phi = O(p^6) = o(1).                                                                 (11.2)

Checked: `the_weak_direction_bounds`. (This re-derives, and slightly sharpens, the audit-uses section 3
computation; it no longer rests on note 184's unproved sentence, only on S-NF and S-band.)

## 12. The section motion and the crossing cost

Let `z` be the true trajectory point with `theta_old(z) = 0` and `z'` the point with `theta_new(z') = 0`.
The two angles differ because the change of variables moves `N` (outer, `O(p^7)`), the frame (which
moves by (11.2)'s mechanism, `O(p^6)`), and `k`. At the section the move of `k` is the spin ripple
in the `g` direction: rotating the orbit about `g` by `phi` changes `N_i` by `s_g phi l x` (fixing
`N_g`), so `dA0/dphi = -2 s_g c l`, `dB0/dphi = 0`, and the same integration by parts as (7.3) gives
`|s_g ripple| = (3/4) P0 c l |sin 2 lam|`; since `f` turns about `m` by `ripple/l`, the factor `l`
cancels and

    theta_old - theta_new = +- (3/4) P0 c |sin 2 lam| (1 + O(p)) = O(p^7).                     (12.1)

The other contributions (`m` moving, the other parts) are `O(p^8)`. So the **section motion is
`O(p^7)`**. At the crossing, with `Delta theta = theta_new(z) = O(p^7)`,

    C_old(z) - C_new(z') = [C_old(z) - C_new(z)] + [C_new(z) - C_new(z')]
                         = (3/4) P0 c cos 2 lam (1 + O(p)) + O(p^5 * p^7) = O(p^7) + O(p^12),   (12.2)

because the first bracket has `A0' = O(p^7)` (its `theta`-derivative is `O(p^7)`, times `Delta theta`)
and the second is `(dC_new/dtheta) Delta theta = O(p^5 * p^7) = O(p^12)`. So the **crossing cost is
`O(p^12)`** in `C` (`O(p^10)` in `v`); checked: `the_crossing_cost_is_the_product_of_two_small_sizes`.
This is the S-cross step, and it is shown on `C_new` (which has the averaged slope `O(p^5)` at the
section), not on `C_old` (whose slope is `O(p^4)`, section 8).

**Paired sections.** Combining (8.2) and (12.2): at the partner sections of the true flow,

    C_old - C* = (3 nu sqrt(K)/8) W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8),                       (12.3)

and between the sections the bound is `O(p^6)` (9.1). This is (5.1) of the section-shift leaf, with
its five sorries reduced here to S-NF and S-H.

## 13. What the program checks

Exact arithmetic, no floats, 22 theorems. The exact identities and their constants:

- Frame algebra at twelve rational circle points (`the_frame_identities_at_twelve_points`) and the
  orientation `eps = -1` (`the_orientation_is_eps_minus_one`).
- The quadrupole split (`the_quadrupole_splits_into_the_mean_and_the_second_harmonic`); `A0', B0'`
  and their section values (`the_quadrupole_ripple_coefficients_and_their_theta_derivatives`); the
  amplitude identities `A0'^2 + B0'^2 = 4[c^2 + t(1-c^2)^2]` and its `t = 1/4` maximum
  (`the_squared_amplitude_...`, `the_amplitude_is_largest_at_t_one_quarter`,
  `one_plus_c_squared_is_at_most_...`).
- The exact `delta*` (`the_exact_expansion_of_delta_star`) and `dC/dH = -(rho + C/H)`
  (`dC_dH_is_minus_rho_minus_C_over_H`).
- The primitive (`the_primitive_of_the_cosine_sine_pair`); the sign of the section ripple for
  `eps = -1` (`the_section_ripple_coefficient_is_positive_for_eps_minus_one`); the `p^4` slope of
  `C_old` at the section (`the_theta_derivative_of_the_physical_C_at_the_section_is_order_p4`).
- `P0 = gamma p^6 W^3` (`P0_is_gamma_p6_W3`); the section constant `(3/8) nu sqrt(K)`
  (`the_section_ripple_constant_is_three_eighths_nu_sqrtK`); the exponent arithmetic
  (`the_slow_and_other_sizes`, `the_crossing_cost_is_the_product_of_two_small_sizes`,
  `the_weak_direction_bounds`).
- The Noether scalar algebra (`the_noether_algebra_from_L_conservation`).

## 14. What remains

1. **S-NF.** The normal form of note 183 (1) and its generator `G`. This is the load-bearing join:
   it is an open reduction of H21/H41, not a detail of this leaf. See `r3-k4-cnew-definition` and
   [h21-return-map-differentiated](h21-return-map-differentiated.md).
2. **S-H.** The Lie remainder `||t - {H,G}||_k <= K_H p^12` for the one function `H`.
3. **S-band.** Smoothness and uniformity of the band, and `|A| >= 1/sqrt 6` (h332 J4).
4. **S-align.** The note 184 alignment, needed only for the H3 window, not for the pointwise ripple.
5. The constants of S-other (the `p^8` bucket) are not carried; only its size is.

None of items 2 to 5 is new work for the section ripple; items 1 to 3 are the same joins every H
leaf already rests on. The sizes `p^7`, `p^6`, `p^9`, `p^12`, `p^2`, `o(1)` are all shown modulo these.

## 15. Does this close the section part of the k4 transport?

It reduces it to S-NF, S-H and S-band. Every other step is shown: the Noether identity (with its
sign and normalisation), the exact `delta*`, the Fourier decomposition, the primitive, the section
constant and the sign of `J`, the between-section size, the slow and other buckets, the section
motion, the crossing cost, and the weak direction bounds. **Under the strict rule this leaf is
proved-conditional, not closed**: S-NF is an open reduction. It does not by itself prove the
invariant graph, the Herman circle, or the rest of H3/H4.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-exact-section-ripple.chem.py`: 22 theorems, resting 4
on `sorry` and 5 on assumptions. `--sorries` lists exactly S-NF, S-H, S-band and S-align. Ruff and
the full test suite were not run, and `--sorries` on `general_theorem.chem.py` was not run: this leaf
edits no file that program imports. No float run was used. `ruff format` was applied to the program.
