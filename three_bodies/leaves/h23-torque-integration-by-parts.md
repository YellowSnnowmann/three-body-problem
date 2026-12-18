# H23. The torque value by integration by parts

Leaf `h23-torque-integration-by-parts`. It serves H23 of the
[proof tree](../../LEAF_B.md). Kind: computation. Program:
[h23-torque-integration-by-parts.totum.py](h23-torque-integration-by-parts.totum.py).

**Status: proved-conditional.** The statement is true as written.
The earlier attempt left two gaps: S1, the expansion of (3) to p^4,
and S2, the rates J1, F, G and O0 taken from notes 100 and 183. Both
are closed here, given the inputs of leaves H21 and H22:

- S2 is re-derived from the Hamiltonian of note 95. The quadrupole of
  Psi, the outer force, the eccentricity rate, the spin rate, the
  frame rate and the form of (3) are all checked by the program as
  exact identities. F, G and O0 come out exactly as in note 183.
- S1 needs a new idea, not the rates of J1. On one circuit every scale
  factor of (3) is a function of H alone, and H is driven by (3)
  itself. So the first correction is a function times its own running
  integral. Its mean is half the square of the mean, which is O(p^8).
  The numbers in J1 do not matter at all. Section 3 gives the order
  bookkeeping by hand, in full.

What is left is the list R1, R2 below. These are inputs from H21 and
H22, not steps of H23. In the program they were one named `sorry`; since
2026-12-18 the program calls the theorems that state them and checks
the rest (R1', R2' below), except |s| along a circuit, a narrower
sorry. The bookkeeping of section 3 is a `sorry`,
because no program checks it. It is written out in full below.

## Joins made by reading (no program checks these)

- **R1. Normal form (leaf H21, note 183 section 1).** In the normal
  form coordinates I and |L| are fixed. L = s + rho h holds. The outer
  force is grad <Psi> / rho, up to relative order p^6. |s| =
  I sqrt(1 - |b|^2) changes by O(p^7) over one circuit.
- **R2. Band sizes (leaf H22, note 183 sections 1 and 2).** a^2, |s|,
  q^2 = p^2 Q, l^2 and 1 + C/(rho H) are all 1 + O(p^2), and
  c = sigma p + O(p^2). The noncircular, octupole and hexadecapole
  parts of the force are of relative order p^4 or less. They are the
  H24 terms, not part of (3). The force along m moves m by O(p^5).
- **R1', R2' (2026-12-18, read).** (a) The normal form is h22-spin's J1
  (H21): I is a first integral of the truncated form and moves by at
  most C p^N per circuit ([h332](h332-section-rates.md)'s J1 at I), |L|
  is kept by every generator, L = s + rho h is note 95's definition.
  (b) |s|^2 = I^2 (1 - |b|^2) at both ends of a circuit, |b| <= M p^2 on
  the band, b moves by at most v = 2 pi a0 B p^5 per circuit (rows (2) of
  [h22-inner-averaged-rates](h22-inner-averaged-rates.md), conditional
  on its remainders: |D0 u| <= B on the band), I by w = C p^N; then
  |S1 - S0| <= 3 w + (9/2) M p^2 v = O(p^7) (checked in three steps);
  that is between sections, and |s| along a circuit is the narrower
  sorry.
  (c) a^2, (pH/sqrt K)^4, 1/(p^2 Q): h22-spin's checked J2; q^2 = p^2 Q,
  |s|, l^2 and C/(rho H) = O(p^2): checked here, in h332 and in h23-drift.
  (d) c = sigma p + O(p^2) is h22-spin's J5. (e) The noncircular,
  octupole and hexadecapole parts are relative p^4 (h22-spin's J3) and
  are the three terms of [h24-slow](h24-slow-row-correction-terms.md)
  (its Phi_2, Phi_3, Phi_4), with its completeness sorry; the
  out-of-plane part (the force along m, relative size |c|: h23-drift's
  tilt step) has no torque about m, so it enters (3) only through l^2,
  which (3) keeps, and it turns m at O(c p^4) = O(p^5) (h22-spin
  section 4: L fixed and the checked components of k x N), as section
  3, step 5 uses. All the called sorries are listed by the tree already.
- **R3. Calculus rules used to set up the identities.** The product
  and chain rules. d/dr_i (r.r)^(-1/2) = -r_i (r.r)^(-3/2). The time
  change d/dtheta = (R^2/H) d/dt / (1 - Omega), with dchi/dt = H/R^2.
  The frame identity g.df = (g.dk - c g.dm)/l. The fundamental
  theorem of calculus.
- **R4. Order bookkeeping.** Section 3. A hand proof.

## Sources, and whether they were read

- Note 95 section 1 (the units, Psi, L, A): read.
- Note 183, all of it: read.
- Leaf `h22-spin-rate-and-frame-lock.md`: read (joins J1 to J4 and
  section 8). Its correction 1 says the error in d(X,Y1)/dtheta is
  `-2 a0 p^5 v W x^2 (Y1, -X) + O(p^6)`. It is O(p^5), which is
  all H23 needs.
- Notes 184 to 187: read only for the status of H. Nothing here
  rests on them.
- The earlier version of this leaf, and `three_bodies/b_polar_averages.py`
  and `three_bodies/b_polar_torque.totum.py`: read. Not changed.
- No outside paper is used.

## 1. The statement

x = cos theta, y = sin theta, W = 1 + X x + Y1 y, O0 = -3 W x^2/4.
(3) is

    I(theta) = -2 x y W (1 + C/(rho H)) a^2 l^2 q^(-3) / (1 - Omega),

with q^(-3) = (p^2 Q)^(-3/2). Claim: the mean of I over one circuit,
theta in [0, 2 pi], is

    nu p^4 * 5 X Y1 / 16 + O(p^5),

with X, Y1 the values at the section theta = 0. In the frozen form
this is note 183 (4):

    -2 mean( x y W O0 + x^3 F/3 - y^3 G/3 ) = 5 X Y1 / 16.

## 2. The derivation of (3), F, G and O0 (program checked)

All of this is exact algebra with rational coefficients. The
program writes K = sK^2, rho = gam/(K nu), a0 = 3 gam/(4 sK),
sigma = nu sK/(2 gam), Q = q^2/p^2, H = sK q/p (so H^2 = K Q), and
R = Q/W.

1. `the_quadrupole_of_psi_has_coefficient_gamma`. From
   Psi = lam [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R], with
   lam = gam/nu. The series of (1+z)^(-1/2) begins 1 - z/2 + 3z^2/8.
   The r/R term cancels by the centre of mass. The (r/R)^2 term is
   lam nu (3u^2 - 1)/2 = gam (3u^2 - 1)/2, with u = qhat.N.
2. `the_ring_mean_of_the_quadrupole`. Over a circle normal to k, the
   mean of (3u^2 - 1)/2 is (1 - 3 (k.N)^2)/4. So
   <Psi>_quad = gam a^2 (1 - 3 (k.N)^2)/(4 R^3).
3. `ring_mean_over_rho_is_the_k_nu_potential`. Dividing by rho gives
   K nu a^2/(4 R^3).
4. `the_quadrupole_acceleration`. The outer acceleration from it is
   K nu a^2/(4 R^4) [(15 (k.N)^2 - 3) N - 6 (k.N) k]. At k = f this
   has the planar parts T1, T2 of note 183.
5. `kepler_part_keeps_the_eccentricity_vector`. The Kepler force does
   not move A = V x h/K - N. So dA/dt = (a x h + V x (R x a))/K, where
   a is the perturbing force.
6. `osculating_velocity_and_radius`. From the definition of A:
   V = (K/H)(-(Y1 + y), X + x), and R = Q/W, exactly.
7. `in_plane_eccentricity_rate_ignores_the_normal_force`. The
   in-plane part of dA/dt does not involve the force along m.
8. `the_inertial_eccentricity_rate_is_f_and_g`. With general l and a:

       dA/dtheta = nu a^2 p^4 q^(-4)/4 [W^2 T2 + 6 l^2 W x y (X + x),
                                        -W^2 T1 + 6 l^2 W x y (Y1 + y)],

   with T1 = (15 l^2 x^2 - 3 - 6 l^2) x, T2 = (15 l^2 x^2 - 3) y.
   At l = a = q = 1 this is note 183's F, G without the O0 terms. The
   prefactor l^2 a^2 q^(-4) is 1 + O(p^2) by R2.
9. `the_spin_rate_of_note_183`. ds/dchi = -rho (R^2/H) R x a, because
   L = s + rho h is fixed. This equals
   -2 a0 p^3 a^2 q^(-3) W (k.N) k x N **exactly**. That is the spin
   rate of note 183 section 2, with its scale factors shown.
10. `the_frame_rate_is_nu_p4_o0`. Omega = g.ds/(l |s|) with c = sigma p
    is nu p^4 a^2 q^(-3) O0 / |s|, with O0 = -3 W x^2/4. The program checks
    g.ds/l only, that is the case |s| = 1. The factor 1/|s| = 1 + O(p^2)
    is the hand join R2 and costs O(p^6) in Omega. The
    c g.dm/l term is smaller by c/(rho H) = O(p^2).
11. `f_and_g_of_note_183_are_the_derived_rates`. Add the frame turn:
    dX = f.dA + Y1 g.df and dY1 = g.dA - X g.df, with
    g.df/dtheta = Omega/(1 - Omega). This gives nu p^4 (F, G) exactly,
    with F, G as printed in note 183. **So S2 holds.** The signs of
    the moving-frame terms are right.
12. `c_is_a_function_of_h_on_a_circuit`. Since |L| is fixed,
    C(H) = (|L|^2 - 1 - rho^2 H^2)/(2 rho H) and
    dC/dH = -(rho + C/H). This is the note's dC = -(rho + C/H) dH, now
    as an identity.
13. `c_and_the_cosine`. 2 rho H C = 2 rho H |s| c + |s|^2 - 1. So c is
    a function of H and |s|.
14. `the_torque_factor_three`. m.ds/dchi = a0 p^3 (-2 x y W a^2 l^2
    q^(-3)). With dH = -m.ds/rho and dC/dH from item 12,
    dC/dtheta = a0 p^3 I(theta). So D0 C, the increment over
    2 pi a0 p^3, is the mean of (3). This is the form of (3) used by
    note 183.

Mutation controls: changing -3/4 in O0 to -1/2, the 6 in the
eccentricity rate to 5, a0 to twice its value, the binomial 3/8 to
1/2, or 15 to 14 in the acceleration makes the matching theorem false.
I ran these on a copy and then deleted it. So the checks bite.

The note 183 rate d log H/dtheta = 3 nu p^4 W x y/2 also follows from
items 9 and 14, since 2 a0/(rho sK) = 3 nu/2. But section 3 does not
use it.

## 3. The expansion of (3) to p^4 (the new idea; hand proof)

Fix one circuit, theta in [0, 2 pi]. Write I = S J, where

    S = (1 + C/(rho H)) a^2 l^2 q^(-3),    J = -2 x y W(theta)/(1 - Omega).

All constants below depend only on the compact band of R2.

**Step 1. S is a function of H alone.** a = I^2 is fixed (R1). q = pH/sK
is a function of H. C = C(H) by item 12, since |L| is fixed. By
item 13, c is a function of H and |s|, and l^2 = 1 - c^2. |s| moves by
O(p^7) on the circuit (R1). The derivative of c in |s| is O(p) there,
and dl^2 = -2c dc. So l^2 moves by O(p^9) through |s|. Hence

    S(theta) = S^(H(theta)) + O(p^9)

for one smooth function S^. Its derivatives: dS^/dH = O(p) and
d^2 S^/dH^2 = O(p^2). Indeed q^(-3) has derivative of size p, by
q = pH/sK. C/(rho H) has derivative O(1/H) = O(p) by item 12. And
dl^2/dH = -2c dc/dH = O(p), with c = O(p).

**Step 2. H is driven by I.** By item 14 and R2,

    dC/dtheta = a0 p^3 I + O(p^7).

The O(p^7) is the H24 part of the torque, which is of relative order
p^4. By item 12, dH/dtheta = mu I + O(p^7), with
mu = -a0 p^3 / (rho (1 + C/(rho H))). mu is O(p^3), and it moves by a
relative O(p^4) on the circuit. Write Pi(theta) for the integral of
I from 0 to theta. Since |I| = O(1),

    H(theta) - H(0) = mu0 Pi(theta) + O(p^7),     |H(theta) - H(0)| = O(p^3).

**Step 3. Taylor in H.** With S0 = S^(H(0)) and S1 = dS^/dH at H(0),

    S(theta) = S0 + S1 mu0 Pi(theta) + O(p^8).

The second order term is O(p^2) O(p^6). The O(p^7) of step 2 enters
times S1 = O(p), and step 1 adds O(p^9).

**Step 4. The running-integral identity.** Average I = S J:

    mean I = S0 mean J + S1 mu0 mean(Pi J) + O(p^8).

Now J = I/S and S = S0 + O(p^4), with |Pi| = O(1). So
mean(Pi J) = mean(Pi I)/S0 + O(p^4). And Pi' = I with Pi(0) = 0, so

    mean(Pi I) = (1/2 pi) * Pi(2 pi)^2 / 2 = pi (mean I)^2.

This is the fundamental theorem of calculus applied to Pi^2/2. The
program checks its polynomial form at leading order in
`a_function_times_its_running_integral_has_mean_half_its_mean_squared`
(J0 = -2 x y W, Pi = -2 (P - P(0))). Since S1 mu0 = O(p^4),

    mean I = S0 mean J + O(p^4) (mean I)^2 + O(p^8).

Step 5 shows mean J = O(p^4). |mean I| = O(1) a priori, so
mean I = O(p^4). Then the middle term is O(p^12), and

    mean I = S0 mean J + O(p^8).

**This is why the scale factors drop out, whatever their rates.** The
earlier version of this leaf showed it for any constant k by the
identity mean(P'P) = 0. That is the leading-order case of step 4. The
argument here no longer needs the factors to move "by a constant times
P". It needs only that they are functions of H, and that H moves with
I. Both are exact facts (items 12 to 14), not rates read from notes.

**Step 5. mean J.** By item 10 and R2,
Omega = nu p^4 O0 + O(p^5). The O(p^5) is the c - sigma p part of c,
together with the 1 + O(p^2) factors a^2 q^(-3)/|s|. Here O0 uses the
section values of X, Y1. The change of W within the circuit only
costs O(p^8). So 1/(1 - Omega) = 1 + nu p^4 O0 + O(p^5).

By items 8 and 11 and R2, d(X, Y1)/dtheta = nu p^4 (F, G) + O(p^5),
with F, G at the section values. The O(p^5) collects the following:

- l^2 a^2 q^(-4) = 1 + O(p^2), which gives p^6;
- the c - sigma p part of Omega, which gives p^5 (H22 correction 1);
- the H24 forces, which give p^6;
- the turning of m, which gives p^5;
- F, G evaluated along the circuit, not at the section, which gives p^8.

So X(theta) = X + nu p^4 (PhiF(theta) - PhiF(0)) + O(p^5), and
likewise for Y1. Here PhiF and PhiG are the periodic primitives
(`the_means_of_f_and_g_vanish`, and `equation_four_without_parts`
finds them). Hence

    mean J = mean(-2 x y W0)
             + nu p^4 mean(-2 x y [W0 O0 + x (PhiF - PhiF(0)) + y (PhiG - PhiG(0))])
             + O(p^5).

The first mean is zero (`the_frozen_torque_has_zero_circle_mean`). The
second is 5 X Y1/16, for any constants of integration
(`equation_four_without_parts`). Integrating by parts with the
primitives -x^3/3 and y^3/3 gives the same value
(`equation_four_by_parts`). That is note 183 (4).

**Step 6.** S0 = 1 + O(p^2) by R2. So

    mean (3) = mean I = nu p^4 * 5 X Y1/16 + O(p^5).    QED (given R1, R2)

## 4. The value and what it feeds

X Y1 = |A|^2 sin(2 phi)/2, so the torque is proportional to
sin(2 phi). For note 183 (5): the H24 terms 0, w^2/32 and
15 (1 - 3 nu)/32, plus 5 nu/16 = 10 nu/32, sum to
(15 - 35 nu + w^2)/32 = Lambda (`h24_sum_matches_lambda`). That is
arithmetic only. The H24 terms themselves are not checked here.

## 5. What is left

`uv run totum` reports: not finished, 22 theorems, 1 resting on
sorry. `--sorries` lists two gaps, both in `h23_torque_value` (since
2026-12-18: 28 theorems; R1, R2 are called, see R1', R2', so its gaps
of their own are R4 and R1 narrowed to |s| along a circuit, and the
list adds the sorries the calls rest on):

1. **R1, R2.** These are the inputs from the normal form and the band
   (leaves H21 and H22). The H22 leaf is itself proved-conditional on
   its joins J1 to J6, which include the same normal form.
2. **R4.** The order bookkeeping of section 3. It is written out in
   full above, but no program checks it.

Nothing was weakened. The value 5/16 is computed, not assumed. The
error claimed is O(p^5) in the mean, as note 183 (2) needs.
I did not run pytest or ruff, as the task instructed.
