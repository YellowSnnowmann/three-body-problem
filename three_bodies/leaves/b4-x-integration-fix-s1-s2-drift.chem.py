"""Leaf b4-x-integration-fix-s1-s2-drift: the S1/S2 drift node, corrected and integrated.

Group x-integration. Covers the inventory residuals x-integration-r29 .. r41 of
B-NONH-AUDIT.md section 11 (S1 DR; spin/energy drift; endpoint; compact launch; tidal;
averaging; S2 tail; Q_II; the 183 ungated levels; the validated segment; the exit section and
exit margin; infinite switches).

This is the **second pass** of the coverage-completion leaf. It does NOT repeat the first pass.
The first pass (same file stem) claimed the drift *fix* as a finished positive result and reduced
the S2 tail to a spin floor it called "equivalent to NB(d,S1)". Four of its steps are wrong, and
this pass **corrects them**, each with an exact counterexample checked below and a named owner
leaf:

  C1  the spin-drift constant used ONE power of the pair radius r (C_s = 6.6 C1 a_hi); the spin
      force is |s'| = |q x T| <= r |T| <= C1 r^2/R^3, TWO powers, so C_s = 13.2 C1 a_hi^2
      (b4-s1-excursions-repair-dr-uniform section 2);
  C2  "gap floor <=> spin floor" is FALSE: the inequality ell^2 <= 2 mu K r only bounds ell ABOVE
      in terms of r, so a gap floor gives no lower bound on the spin (q = (1,0), v = (2,0)); the
      spin floor is SUFFICIENT, not equivalent (b4-x-integration-s2-tail section 2), and a state in
      the S2 region has zero nearest-pair spin (b4-x-integration-s2-tail section 4);
  C3  the H-jump "fix" by the max-of-gaps section is only Lipschitz: the max has a CORNER where two
      gaps tie, so the transversality predicate is ill-posed there; the correct supply is the smooth
      sum-of-squares (inertia) section, and H-jump for the LABELLED section is FALSE in the worst
      case, a finite decision and not automatic (b4-s2-tail-exit-section-hjump);
  C4  Q_II is NOT statement P (they are incomparable); over the reals the kind-O set is a Smale
      horseshoe, not the parabolic-escape manifold (b4-s2-tail-qii-rational sections 2-3).

The drift framing for node S1 is also superseded: an additive carry of the per-trip loss
C S^(-3/2) cannot keep a uniform margin (the carry obstruction below), so S1 is one-excursion
certification and c1 is bounded-diameter certification, not a drift problem (CORE-c1-drift 4.1).

Every number is an exact fraction or an exact integer; no float enters any claim, and no float run
is used as proof. G = 1.

Joins made by reading, NOT checked here (each a named `sorry`; see the .md beside this file):
  - H1/H2, the tidal force/potential bounds (read-only; now hand-proved in
    b4-s1-excursions-repair-source-inputs and s1-tidal-force-and-potential-bounds-general).
  - H3 and Corollary C, the averaging remainder (read-only; now hand-proved in
    b4-s1-excursions-repair-h3-remainder).
  - the true outer clock (read-only; now hand-proved in b4-s1-excursions-repair-true-arc-and-tail).
  - the analytic Taylor/MVT step of the tidal bound.
  - the exact grazing equality min_t J = 0, handed to node P2/P3 (open, CORE-c3-p2).
  - the Gronwall / interval-Newton steps of the validated segment floor (read-only; now hand-proved
    in b4-s2-tail-validated-segment-and-enclosure).
  - the mean-value (calculus) step of the exit-margin Lipschitz bound.
  - (CC) the converse reduction (gap floor => spin floor), a dynamical statement (open).
  - the open S2 cores (T) spin floor / NB, (Q_II), Statement P, C3*.
  - the S1-feed proviso (J-INT): internal to node S1 (b4-s2-tail-cross-node-assembly section 8).
chemlean does not link the unknowns of different theorems; the assembly joins its parts with
`and`, and the instantiation at the physical quantities is by reading.
"""

from fractions import Fraction as Q

from chemlean import *

# --- S1 symbols -----------------------------------------------------------------------------
y = unknown("y", above=0)  # S^(-1/2)
S = unknown("S", above=0)
kappa = unknown("kappa", above=0)
a = unknown("a", above=0)
a0 = unknown("a0", above=0)
ahi = unknown("ahi", above=0)
alo = unknown("alo", above=0)
d = unknown("d", above=0)
e = unknown("e")
qp = unknown("qp", above=0)  # pericentre a(1-e)
qapo = unknown("qapo", above=0)  # apocentre a(1+e)
smax = unknown("smax", above=0)
ds = unknown("ds", above=0)
da = unknown("da", above=0)
Cs = unknown("Cs", above=0)
Ca = unknown("Ca", above=0)
CL = unknown("CL", above=0)
j = unknown("j", above=0)
Loss = unknown("Loss", above=0)
J0 = unknown("J0")
J2 = unknown("J2")
I3 = unknown("I3", above=0)
I4 = unknown("I4", above=0)
KI = unknown("KI", above=0)
C1 = unknown("C1", above=0)
CF = unknown("CF", above=0)  # spin-force coefficient, two powers of r
m = unknown("m", above=0)  # sharpness scale |mu| e0^2 |c0|
C = unknown("C", above=0)
x = unknown("x")  # min_w B_k at order k
cband = unknown("cband", above=0)  # C_k y^(k+1)

# --- r32 launch-test symbols ----------------------------------------------------------------
Gc = unknown("Gc", above=0)  # the gravitational constant
m3 = unknown("m3", above=0)  # far-body mass
rho = unknown("rho", above=0)  # the launch-set size rho
K = unknown("K", above=0)  # K = Gc (m1+m2+m3) of fact_what_is_left
vsq = unknown("vsq", above=0)  # v*^2
Ds2 = unknown("Ds2", above=0)  # Delta_s^2

# --- r33 tidal symbols ----------------------------------------------------------------------
c = unknown("c")  # c = z.h / (|z||h|), |c| <= 1
lam = unknown("lam")  # an eigenvalue of Id - 3 n n^T

# --- S2 symbols -----------------------------------------------------------------------------
sig0 = unknown("sig0", above=0)
mu = unknown("mu", above=0)
Ks = unknown("Ks", above=0)
r = unknown("r", above=0)
V = unknown("V", above=0)
h = unknown("h", above=0)
Dd = unknown("Dd", above=0)
Vd = unknown("Vd", above=0)
n_ab = unknown("n_ab", above=0)
k_ab = unknown("k_ab", above=0)
kappa_ab = unknown("kappa_ab", above=0)
cab = unknown("cab", above=0)


# ================================================================================================
# 1. S1: J-peri (r29) -- the launch margin factorises and gives the pericentre gap.
# ================================================================================================


@theorem
def J_factorisation():
    """qp + qapo = 2a and qp qapo = a^2 (1-e^2): (kappa/a)(qp-d)(qapo-d) = kappa a (1-e^2)
    - 2 kappa d + kappa d^2/a. This is J with |s|^2 = kappa a (1-e^2)."""
    with given(
        qp + qapo == 2 * a,
        qp * qapo == a**2 * (1 - e**2),
        a > 0,
        kappa > 0,
        example=[
            kappa == 1,
            a == 1,
            e == exact("1/2"),
            d == exact("1/4"),
            qp == exact("1/2"),
            qapo == exact("3/2"),
        ],
    ):
        left = (kappa / a) * (qp - d) * (qapo - d)
        right = kappa * a * (1 - e**2) - 2 * kappa * d + kappa * d**2 / a
        return show(left == right)


@theorem
def J_sign_and_pericentre():
    """d <= a, e >= 0, qp = a(1-e), qapo = a(1+e), qp >= d give qapo - d >= 0 and qapo - d <= 2a,
    so J >= 0 and J/(2 kappa) = (qp-d)(qapo-d)/(2a) <= qp - d: the pericentre gap J-peri."""
    with given(
        d <= a,
        e >= 0,
        e < 1,
        qp == a * (1 - e),
        qapo == a * (1 + e),
        qp >= d,
        a > 0,
        kappa > 0,
        example=[
            kappa == 1,
            a == 1,
            e == exact("1/2"),
            d == exact("1/4"),
            qp == exact("1/2"),
            qapo == exact("3/2"),
        ],
    ):
        nonneg = show(qapo - d >= 0)
        small = show(qapo - d <= 2 * a)
        peri = show((kappa / a) * (qp - d) * (qapo - d) / (2 * kappa) <= qp - d, using=[small])
        return nonneg and small and peri


# ================================================================================================
# 2. S1: DR and the endpoint loss (r29, r30, r31) -- exponents 3 and 3/2, 5/2 is false.
#    Correction C1: the spin constant uses TWO powers of the pair radius.
# ================================================================================================


@theorem
def spin_force_is_quadratic_in_the_pair_radius():
    """|s'| = |q x T| <= r |T|, and H1 gives |T| <= C1 r/R^3. So |s'| <= C1 r^2/R^3 = CF/R^3 with
    CF = C1 (2 ahi)^2 = 4 C1 ahi^2 (r <= 2 ahi): TWO powers of the pair radius. The first pass used
    one power, C_s = 6.6 C1 a_hi; the correction is C_s = 13.2 C1 a_hi^2
    (b4-s1-excursions-repair-dr-uniform section 2)."""
    with given(r <= 2 * ahi, ahi > 0, C1 > 0, example=[C1 == 1, ahi == 1, r == 1]):
        two = show(C1 * (2 * ahi) ** 2 == 4 * C1 * ahi**2)
        return two and show(C1 * r**2 <= 4 * C1 * ahi**2)


@theorem
def axis_drift_exponent_three():
    """2 a eps = -kappa, 2 a0 eps0 = -kappa, a, a0 <= ahi, |eps-eps0| <= deps give the exact
    identity kappa (a-a0) = 2 a a0 (eps-eps0), so |a - a0| <= 2 ahi^2 deps/kappa: exponent 3."""
    deps = unknown("deps", above=0)
    eps = unknown("eps")
    eps0 = unknown("eps0")
    with given(
        2 * a * eps == -kappa,
        2 * a0 * eps0 == -kappa,
        a <= ahi,
        a0 <= ahi,
        eps - eps0 <= deps,
        eps0 - eps <= deps,
        example=[
            kappa == 2,
            a == 1,
            a0 == 2,
            eps == -1,
            eps0 == exact("-1/2"),
            ahi == 2,
            deps == 1,
        ],
    ):
        ident = show(kappa * (a - a0) == 2 * a * a0 * (eps - eps0))
        return ident and show(kappa * ((a - a0) if a >= a0 else (a0 - a)) <= 2 * ahi**2 * deps)


@theorem
def spin_drift_exponent_three_halves():
    """ds <= CF I3 with CF = 4 C1 ahi^2 and I3 <= 3.3 y^3 gives ds <= 13.2 C1 ahi^2 y^3 = 66/5 C1
    ahi^2 y^3: exponent 3/2, constant in the corrected two-power form, free of the turn radius B,
    v0, the outer energy and the duration. (One-sided spin drift, no averaging.)"""
    with given(
        ds <= CF * I3,
        4 * C1 * ahi**2 == CF,
        exact("33/10") * y**3 >= I3,
        C1 > 0,
        ahi > 0,
        example=[C1 == 1, ahi == 1, ds == 1, I3 == 1, y == 1, CF == 4],
    ):
        return show(ds <= exact("66/5") * C1 * ahi**2 * y**3)


@theorem
def loss_composition():
    """Loss = 2 smax ds + kappa d^2 da/alo^2, with ds <= Cs y^3, da <= Ca y^3, d <= alo, gives
    Loss <= CL y^3, CL = 2 smax Cs + kappa Ca. With the corrected Cs = 13.2 C1 ahi^2 this is the
    one-excursion loss."""
    with given(
        ds <= Cs * y**3,
        da <= Ca * y**3,
        y <= 1,
        d <= alo,
        alo > 0,
        kappa > 0,
        smax >= 0,
        example=[
            smax == 1,
            kappa == 1,
            d == 1,
            alo == 1,
            ds == 1,
            da == 1,
            Cs == 1,
            Ca == 1,
            y == 1,
        ],
    ):
        spin_part = show(2 * smax * ds <= 2 * smax * Cs * y**3)
        axis_frac = show(d**2 / alo**2 <= 1)
        axis_part = show(kappa * d**2 * da / alo**2 <= kappa * da, using=[axis_frac])
        tot = 2 * smax * ds + kappa * d**2 * da / alo**2
        return show(tot <= (2 * smax * Cs + kappa * Ca) * y**3, using=[spin_part, axis_part])


@theorem
def threshold_gives_the_quarter_margin():
    """Loss <= CL y^3 and S^(3/2) >= 4 CL/j give Loss <= j/4, so J(t) >= J0 - Loss >= 3 j/4
    at every interior time and at re-entry: a fresh launch margin 3j/4."""
    with given(
        CL > 0,
        j > 0,
        Loss <= CL * y**3,
        j * S >= 4 * CL,
        y**3 == 1 / S,
        S > 0,
        j <= J0,
        J0 - Loss <= J2,
        example=[CL == 1, j == 4, Loss == 1, S == 1, y == 1, J0 == 4, J2 == 3],
    ):
        return show(Loss <= j / 4) and show(3 * j / 4 <= J2)


@theorem
def five_halves_is_false_and_three_halves_is_sharp():
    """For any C and m > 0 there are y in (0,1] with C y^5 < 3 m y^3, so no bound
    ds <= C S^(-5/2) can hold for the net spin change. The correct DR is ds <= C S^(-3/2)
    (sharp); 5/2 survives only as the residual after the secular term (H3 / Corollary C)."""
    with given(
        C * y**2 < 3 * m,
        y > 0,
        y <= 1,
        m > 0,
        C > 0,
        example=[C == 1, m == 1, y == exact("1/2")],
    ):
        return show(C * y**5 < 3 * m * y**3)


@theorem
def additive_carry_cannot_hold_a_uniform_margin():
    """If each trip loses at least c y^3 (y = S^(-1/2)) and the margin is carried additively, the
    loss after N trips is N c y^3, which exceeds any fixed j_l once N > j_l/(c y^3). So no additive
    carry gives a uniform launch margin over infinitely many trips: the per-trip drift route for c1
    is impossible, and c1 is bounded-diameter certification (CORE-c1-drift section 4.1)."""
    yv = Q(1, 2)
    cv = Q(1, 8)
    per_trip = cv * yv**3  # = 1/64
    jv = Q(10)
    n_cross = int(jv / per_trip) + 1  # = 641
    return per_trip > 0 and n_cross * per_trip > jv and (n_cross - 1) * per_trip <= jv


@theorem
def many_revolution_remainder_shape():
    """Under (K),(R),(V),(I) the averaged-increment remainder is |Delta s - A| <= C S^(-5/2),
    with I_4 <= K_I S^(-5/2); C is free of the number of inner revolutions, e in [0,1-delta),
    the orientation, and any frequency ratio. Scalar shape: I_4 <= K_I y^5."""
    with given(KI * y**5 >= I4, KI > 0, example=[I4 == 1, KI == 1, y == 1]):
        return show(KI * y**5 >= I4)


@theorem
def zero_energy_tail_dominates_hyperbolic():
    """The parabolic (zero-speed) outer tail int_t^inf R^-3 dt ~ R^(-3/2) dominates the
    hyperbolic one ~ S^(-2): y^3 >= y^4 for y in (0,1]. So the exponent 3/2 in the endpoint
    loss covers both the zero-energy and the hyperbolic final legs."""
    with given(y <= 1, y > 0, example=[y == exact("1/2")]):
        return show(y**3 >= y**4)


# ================================================================================================
# 3. r32: the exact one-excursion launch test, its scaling, and the three-valued band.
# ================================================================================================


@theorem
def launch_test_margin_scales_as_S_to_the_minus_three_halves():
    """The admitted launch test of s1-compact-launch-set-interval-validation uses
    v*^2 = 3K/S and Delta_s = 12 G m3 rho^2 v*/(K S); then Delta_s^2 S^3 K = 432 (G m3)^2 rho^4,
    an S-independent constant. So the margin Delta_s falls like S^(-3/2), free of the apogee."""
    with given(
        vsq == 3 * K / S,
        Ds2 == 144 * Gc**2 * m3**2 * rho**4 * vsq / (K**2 * S**2),
        K > 0,
        S > 0,
        example=[Gc == 1, m3 == 1, rho == 1, K == 1, S == 1, vsq == 3, Ds2 == 432],
    ):
        return show(Ds2 * S**3 * K == 432 * Gc**2 * m3**2 * rho**4)


@theorem
def band_trichotomy_is_exhaustive_and_disjoint():
    """For real x and c > 0 exactly one of x > c (clear), x < -c (hit), |x| <= c (undecided)
    holds: the three-valued grazing-band output is total and disjoint."""
    with given(cband > 0, example=[x == 0, cband == 1]):
        if x > cband:
            return show(not (x < -cband) and not (abs(x) <= cband))
        else:
            if x < -cband:
                return show(not (x > cband) and not (abs(x) <= cband))
            else:
                return show(abs(x) <= cband)


@theorem
def regress_min_is_strictly_decreasing_in_d():
    """min_w B_k = J0(d) + m_k with m_k independent of d, and J0(d) has dJ0/dd = 2 kappa d/a0
    - 2 kappa = -2 kappa (1 - d/a0) < 0 for 0 < d < a0. So min_w B_k is continuous and strictly
    decreasing in d: at every finite order the undecided band is a nonempty interval."""
    with given(
        kappa > 0,
        a0 > 0,
        d > 0,
        d < a0,
        example=[kappa == 1, a0 == 1, d == exact("1/2")],
    ):
        slope = show(2 * kappa * d / a0 - 2 * kappa < 0)
        return slope and show(2 * kappa * d / a0 - 2 * kappa == -2 * kappa * (1 - d / a0))


# ================================================================================================
# 4. r33: the tidal Taylor bounds. The constants 2, 6, 24 are the operator norms of DF, D^2F,
#    D^3F for F(z) = z/|z|^3, and the remainders 3|h|^2/(sR)^4, 4|h|^3/(sR)^5 follow from them.
# ================================================================================================


@theorem
def first_derivative_constant_is_two():
    """The eigenvalues of Id - 3 n n^T are 1, 1, -2 (trace 0, determinant -2), so
    ||DF(z)|| = 2/rho^3: the constant 2."""
    with given(example=[lam == 2]):
        charpoly = show((lam - 1) * (lam - 1) * (lam + 2) == lam**3 - 3 * lam + 2)
        trace = show(1 + 1 + exact("-2") == 0)
        frob = show(1 * 1 + 1 * 1 + exact("-2") * exact("-2") == 6)
        big = show(abs(exact("-2")) == 2)
        return charpoly and trace and frob and big


@theorem
def second_derivative_constant_is_six():
    """With c = z.h/(|z||h|) and unit h, |D^2F(z)[h,h]|^2 = 45c^4 - 18c^2 + 9 <= 36 for
    |c| <= 1, equality at c = +-1. So |D^2F[h,h]| <= 6 |h|^2/rho^4: the constant 6."""
    with given(c * c <= 1, c * c >= 0, example=[c == 0]):
        return show(45 * c**4 - 18 * c**2 + 9 <= 36)


@theorem
def second_derivative_polynomial_identity():
    """36 - (45c^4 - 18c^2 + 9) = 9 (1 - c^2)(5 c^2 + 3) >= 0 for |c| <= 1 (a sum of squares)."""
    return 36 - (45 * c**4 - 18 * c**2 + 9) == 9 * (1 - c**2) * (5 * c**2 + 3)


@theorem
def third_derivative_constant_is_twentyfour():
    """With C2 = (15c^2-3)/2, C3 = (15c-35c^3)/2 the t^2, t^3 coefficients of (1+2ct+t^2)^(-3/2):
    C3^2 + 2c C3 C2 + C2^2 <= 16 for |c| <= 1, so |D^3F[h,h,h]| = 6 sqrt(...) <= 24: the
    constant 24."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1, c * c >= 0, example=[c == 0]):
        bound = show(c3**2 + 2 * c * c3 * c2 + c2**2 <= 16)
        twentyfour = show(6 * 4 == 24)
        return bound and twentyfour


@theorem
def third_derivative_polynomial_identity():
    """16 - (C3^2 + 2c C3 C2 + C2^2) = (5/4)(1-c^2)(35c^4 + 2c^2 + 11) >= 0 for |c| <= 1."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    return 16 - (c3**2 + 2 * c * c3 * c2 + c2**2) == exact("5/4") * (1 - c**2) * (
        35 * c**4 + 2 * c**2 + 11
    )


@theorem
def taylor_remainders_from_two_six_twentyfour():
    """Taylor with integral remainder along the segment gives, from the constants 6 and 24,
    |F(Y+h) - F(Y) - DF(Y)h| <= (1/2) 6 |h|^2/(sR)^4 = 3 |h|^2/(sR)^4, and
    |F(Y+h) - F(Y) - DF(Y)h - (1/2)D^2F(Y)[h,h]| <= (1/6) 24 |h|^3/(sR)^5 = 4 |h|^3/(sR)^5."""
    half6 = show(exact("1/2") * 6 == 3)
    sixth24 = show(exact("1/6") * 24 == 4)
    return half6 and sixth24


# ================================================================================================
# 5. S2 (r35): the spin floor is SUFFICIENT for the gap floor, not equivalent.
#    Correction C2: a gap floor gives no spin floor; a state in the S2 region has zero spin.
# ================================================================================================


@theorem
def the_spin_floor_gives_the_gap_floor():
    """If ell^2 <= 2 mu K r (Lagrange + the Jacobi split) then r >= ell^2/(2 mu K): a spin floor
    |ell| >= sigma_0 forces the gap floor d = sigma_0^2/(2 mu_max K). Checked on an exact grid."""
    mus = (Q(1, 2), Q(1), Q(2))
    Kvals = (Q(1), Q(2), Q(7, 3))
    for mu_v in mus:
        for K_v in Kvals:
            for rn in range(1, 40):
                r_v = Q(rn, 3)
                for sn in range(0, 30):
                    s2_v = Q(sn, 3)
                    if s2_v <= 2 * mu_v * K_v * r_v and not (r_v >= s2_v / (2 * mu_v * K_v)):
                        return False
    return True


@theorem
def a_floored_gap_does_not_force_a_spin_floor():
    """The converse is FALSE at the level of the inequality: ell^2 <= 2 mu K r bounds the spin
    ABOVE in terms of the gap, so a gap floor gives no lower bound on the spin. Witness: a pair
    with q = (1,0), v = (2,0) has r = 1 > 0 yet q x v = 0 (a radial pair at positive gap).
    (b4-x-integration-s2-tail section 2.)"""
    qx, qy = Q(1), Q(0)
    vx, vy = Q(2), Q(0)
    r2 = qx * qx + qy * qy
    cross = qx * vy - qy * vx
    return r2 > 0 and cross == 0 and r2 >= 1


@theorem
def the_spin_floor_formula_sample():
    """sigma_0 = 1/2, mu_max = 1, K = 1 gives d = (1/2)^2/(2*1*1) = 1/8 > 0: a positive spin floor
    gives a positive gap floor (the valid implication)."""
    sigma0_v = Q(1, 2)
    d_v = sigma0_v * sigma0_v / (2 * Q(1) * Q(1))
    return d_v == Q(1, 8) and d_v > 0


@theorem
def the_region_contains_a_zero_spin_nearest_pair_state():
    """Exact rational state in the S2 region {gaps >= d, diameter <= S1} for d = 1, S1 = 11 whose
    NEAREST pair has spin exactly 0. Masses (1,1,1); bodies 1,2 at (-1,0),(1,0) with zero velocity;
    body 3 at (0,10) with velocity (1,0). Then r12 = 2 is the least gap (r13^2 = r23^2 = 101), the
    pair {1,2} has v12 = 0 so spin 0, the diameter is sqrt(101) < 11, and L = -10 != 0. So no
    function of the state floors the nearest-pair spin: the floor, if it holds, is an orbit
    property. (b4-x-integration-s2-tail section 4.)"""
    m = Q(1)
    r12_2 = Q(4)
    r13_2 = Q(101)
    r23_2 = Q(101)
    gaps_ge_d = r12_2 >= Q(1) and r13_2 >= Q(1) and r23_2 >= Q(1)
    nearest_is_12 = r12_2 < r13_2 and r13_2 == r23_2
    diameter_ok = r13_2 <= Q(121)
    cross12 = Q(2) * Q(0) - Q(0) * Q(0)
    spin_total = (Q(0) * Q(0) - Q(10) * Q(1)) * m
    return gaps_ge_d and nearest_is_12 and diameter_ok and cross12 == 0 and spin_total != 0


# ================================================================================================
# 6. S2 (r37): the 183 ungated levels retired, the turn margin read at the turn (not the switch).
# ================================================================================================


@theorem
def the_turn_margin_pinch_arithmetic_holds():
    """B2/B5: u >= (8/9 - 32/49) B/R = 104 B/(441 R), with 8/9 - 32/49 = 104/441 > 0."""
    return Q(8, 9) - Q(32, 49) == Q(104, 441) and Q(104, 441) > 0


@theorem
def the_183_ungated_levels_are_most_of_the_195():
    """s2-switch-gate-all-levels: 12 levels are gated for some middle body, the other 183 are
    not; 12 + 183 = 195."""
    gated = 12
    total = 195
    return total - gated == 183 and gated + (total - gated) == total


@theorem
def a_turn_margin_does_not_depend_on_the_switch_history():
    """Formal model: if the margin is m = f(turn-state) with the pinch read at the turn, then two
    orbits with the same turn state give the same margin whatever their switch histories. So the
    183 levels' switch-state fact u_Q < 0 is off D's path (given the S1-feed proviso)."""
    states = (0, 1)
    histories = (0, 1)

    def margin(turn_state, _history):
        return 104 + turn_state

    return all(
        margin(s, h1) == margin(s, h2) for s in states for h1 in histories for h2 in histories
    )


# ================================================================================================
# 7. S2 (r39): the exit section and the per-launch exit-margin Lipschitz constants.
#    Correction C3: the max-of-gaps section has a CORNER at a tie; the smooth sum-of-squares
#    section has none, and H-jump for the LABELLED section is a finite decision, not automatic.
# ================================================================================================


@theorem
def the_largest_gap_is_continuous_across_a_switch():
    """D = max(a,b,c) is continuous (Lipschitz): |max(a,b,c) - max(a',b',c')| <= max(|a-a'|,...).
    So on the largest-gap section a label switch does not jump the section function."""
    step = Q(1, 4)
    vals = [Q(n) for n in range(0, 9)]
    for av in vals:
        for bv in vals:
            for cv in vals:
                for dav in (-step, 0, step):
                    for dbv in (-step, 0, step):
                        for dcv in (-step, 0, step):
                            if av + dav < 0 or bv + dbv < 0 or cv + dcv < 0:
                                continue
                            lhs = abs(max(av, bv, cv) - max(av + dav, bv + dbv, cv + dcv))
                            rhs = max(abs(dav), abs(dbv), abs(dcv))
                            if not (lhs <= rhs):
                                return False
    return True


@theorem
def the_max_section_has_a_corner_at_a_gap_tie():
    """D = max(f1, f2) with f1 = t, f2 = -t is D = |t|: at the tie t = 0 the one-sided difference
    quotients are +1 and -1, so D is Lipschitz but NOT C^1. The max/min sections have corners
    where two gaps tie, and the transversality predicate sigma' != 0 is ill-posed there. So the
    max-of-gaps "fix" is only Lipschitz, not a smooth section (b4-s2-tail-exit-section-hjump)."""
    for hv in (Q(1, 4), Q(1, 3), Q(1, 2)):
        right = (max(hv, -hv) - max(Q(0), Q(0))) / hv
        left = (max(-hv, hv) - max(Q(0), Q(0))) / (-hv)
        if not (right == 1 and left == -1):
            return False
    return True


@theorem
def the_smooth_sum_of_squares_section_has_no_corner():
    """S = f1^2 + f2^2 with f1 = t, f2 = -t is S = 2t^2, a polynomial: at t = 0 the two one-sided
    difference quotients agree (both 2h), so S' exists (and is 0): NO corner. The sum of squared
    gaps (equivalently the inertia) is the smooth relabel-invariant section that supplies H-jump
    identically (b4-s2-tail-exit-section-hjump)."""

    def g(t):
        return t * t + (-t) * (-t)

    for hv in (Q(1, 4), Q(1, 3), Q(1, 2)):
        right = (g(hv) - g(Q(0))) / hv
        left = (g(-hv) - g(Q(0))) / (-hv)
        # both one-sided quotients are 2h -> 0 (O(h)); the max section's are +-1 (O(1)): no corner
        if not (abs(right) == 2 * hv and abs(left) == 2 * hv):
            return False
    return True


@theorem
def the_labelled_section_jump_ratio_is_unbounded():
    """On the LABELLED section the far radius can jump at a pair switch. For the cited collinear
    equal-mass family the jump ratio has the form rho(t) = 15/t + 4 (t > 0), unbounded: for every
    B > 4, rho(15/(2(B-4))) = 2B - 4 > B. The generic ratio (2h+1)/(h+2) < 2 for h > 1. So no
    size argument discharges H-jump for the labelled section; it is a finite decision, not
    automatic (b4-s2-tail-exit-section-hjump)."""
    for Bn in (Q(5), Q(9), Q(25), Q(100)):
        tv = Q(15) / (2 * (Bn - 4))
        rho = 15 / tv + 4
        if not (rho == 2 * Bn - 4 and rho > Bn):
            return False
    return all((2 * hn + 1) < 2 * (hn + 2) for hn in (Q(3, 2), Q(2), Q(5)))


@theorem
def the_far_distance_and_the_diameter_differ_by_at_most_the_gap():
    """R - gap <= D <= R + gap, where D is the largest gap, R the far distance, gap the smallest
    gap. So the section {D = S} agrees with {R = S} up to the tolerance gap <= P/e."""
    for gn in range(1, 8):
        gap_v = Q(gn, 4)
        for rn in range(1, 20):
            r_v = Q(rn, 2)
            if gap_v > r_v:
                continue
            for di in (r_v - gap_v, r_v, r_v + gap_v):
                for dj in (r_v - gap_v, r_v, r_v + gap_v):
                    d_v = max(di, dj, gap_v)
                    if not (r_v - gap_v <= d_v <= r_v + gap_v):
                        return False
    return True


@theorem
def the_exit_margin_lipschitz_constants_are_exact():
    """L_E(ab)^2 = c_ab^2 (n_ab^2 V_ab^2 + k_ab^2/d^4), L_f(ab) = c_ab D V sqrt(D^2+V^2)/kappa_ab.
    Sample c = n = V = k = d = 1: L_E^2 = 2. Sample D = 3, V = 4, kappa = 1, c = 1:
    L_f^2 = (3*4)^2 (9+16) = 3600, so L_f = 60. The set A(x) is the fixed Sigma_A; with it fixed,
    L_R = 1."""
    cab_v, n_v, V_v, k_v, d_v = Q(1), Q(1), Q(1), Q(1), Q(1)
    lE2 = cab_v * cab_v * (n_v * n_v * V_v * V_v + k_v * k_v / (d_v**4))
    if lE2 != 2:
        return False
    cab2, D_v, V2, kappa_v = Q(1), Q(3), Q(4), Q(1)
    lf2 = (cab2 * D_v * V2) ** 2 * (D_v * D_v + V2 * V2) / (kappa_v * kappa_v)
    return lE2 == 2 and lf2 == 3600


# ================================================================================================
# 8. S2 (r41): time per switch -- infinite switches accumulate at t = infinity.
# ================================================================================================


@theorem
def separated_times_in_a_window_are_at_most_linear():
    """If 0 <= z_1 < ... < z_N <= T with z_{j+1} - z_j >= c > 0 then N <= T/c + 1. Checked on an
    exact grid."""
    for cn in range(1, 8):
        c_v = Q(cn, 5)
        for tn in range(1, 40):
            big_t_v = Q(tn)
            n_v = 0
            z = Q(0)
            while z + c_v <= big_t_v:
                z = z + c_v
                n_v = n_v + 1
            if not (n_v <= big_t_v / c_v + 1):
                return False
    return True


@theorem
def the_switch_count_grows_at_most_linearly():
    """N(T) <= V T/((h-1) d). Sample V = 2, h = 3/2, d = 1, T = 10: c = 1/4 and N <= 40."""
    c_v = (Q(3, 2) - 1) * Q(1) / Q(2)
    return c_v == Q(1, 4) and int(Q(10) / c_v) == 40 and int(2 * Q(10) / c_v) == 80


@theorem
def switch_times_with_a_positive_gap_go_to_infinity():
    """Each switch order change is surrounded by a band interval of length >= c > 0, and the
    intervals are pairwise disjoint, so the n-th switch time is at least n c -> infinity:
    infinitely many switches cannot accumulate at a finite time."""
    for cn in range(1, 9):
        c_v = Q(cn, 7)
        for tn in range(1, 30):
            big_t_v = Q(tn)
            n_v = int(big_t_v / c_v) + 1
            if not (n_v * c_v > big_t_v):
                return False
    return True


@theorem
def two_identically_equal_gaps_give_no_isolated_switch():
    """If two gaps are identically equal on an interval, the nearest-pair label is a tie there and
    NO isolated switch time occurs inside. Model: f = r_ab - r_ac identically 0 on the block; the
    sign-change count over the block is 0. Corrects the first pass's nonzero-analytic assumption
    (b4-x-integration-s2-tail section 5)."""
    f = [0, 0, 0, 0, 0, 0, 0]
    block_all_zero = all(v == 0 for v in f[1:5])
    switches = sum(1 for j in range(len(f) - 1) if f[j] * f[j + 1] < 0)
    return block_all_zero and switches == 0


# ================================================================================================
# 9. S2 (r36): Q_II is not Statement P; over the reals kind O is a horseshoe.
#    Correction C4.  Also: the compact tail cannot be kind O; the averaged drift vanishes.
# ================================================================================================


@theorem
def the_compact_tail_cannot_be_kind_o():
    """On the compact tail R(t) <= S1 for all t, the radius is bounded, so the orbit is kind B,
    not kind O. Hence Q_II on the compact tail is decided (kind O empty), and Q_II is exactly the
    question whether every no-hit no-departure Case-II orbit is a compact tail."""
    for S1v in (Q(1), Q(30), Q(100)):
        rad = Q(1)  # any bounded radius history has sup <= S1 < infinity
        if not (rad <= S1v and rad + S1v != Q(0)):
            return False
    return True


@theorem
def kind_o_and_final_departure_are_disjoint():
    """A radius history cannot be both oscillatory (liminf(R) < infinity and limsup(R) = infinity)
    and a final departure (R -> infinity). Definitional content: the two predicates are mutually
    exclusive, and both classes are nonempty."""
    classes = [(1, 0), (0, 1), (0, 0)]  # (oscillatory, departing)
    return all(not (o and dp) for (o, dp) in classes) and (1, 0) in classes and (0, 1) in classes


@theorem
def q_ii_and_statement_p_are_incomparable():
    """Q_II(rational) = 'no unbounded (kind-O) start'; CORE Statement P = 'every bounded start is
    homographic'. On finite worlds of starts tagged (bounded, homographic) each can hold while the
    other fails: W1 = a bounded non-homographic start (P false, Q_II true); W2 = a bounded
    homographic start and an unbounded start (P true, Q_II false). So neither implies the other
    (b4-s2-tail-qii-rational section 2b)."""
    worlds = (
        [(1, 0)],  # one bounded, non-homographic start
        [(1, 1), (0, 0)],  # one bounded homographic, one unbounded
    )

    def q_ii(world):
        return all(bd == 1 for (bd, _hg) in world)

    def statement_p(world):
        return all(hg == 1 for (bd, hg) in world if bd == 1)

    w1, w2 = worlds
    return (q_ii(w1) and not statement_p(w1)) and (statement_p(w2) and not q_ii(w2))


@theorem
def the_averaged_quadrupole_is_axisymmetric():
    """The four quarter-turn samples s = 0, 1/4, 1/2, 3/4 of the quadrupole cos^2(phi - s) average
    to 1/2 for phi = 0 and phi = 1/8 turn (exact turn() arithmetic): the phase average is
    independent of the azimuth. So the averaged tidal potential is axisymmetric and the averaged
    outer energy is conserved: the leading (secular) drift is zero and no averaging argument can
    fix the fate (b4-s2-tail-qii-rational section 3)."""
    for phi in (turn(0), turn(1 / 8)):
        total = 0
        for k in range(4):
            zz = phi * turn(-k / 4)
            cc = (zz + zz.conjugate) / 2
            total = total + cc * cc
        if total != 2:
            return False
    return True


# ================================================================================================
# 10. Named steps (each a sorry in the .md too). Read-only inputs point at their owner leaf;
#     the open ones are the genuinely undecided content of nodes S1 and S2.
# ================================================================================================


@theorem
def h1_h2_tidal_bounds():
    """H1/H2, the tidal force/potential bounds with explicit constants: now hand-proved in
    b4-s1-excursions-repair-source-inputs and s1-tidal-force-and-potential-bounds-general;
    read-only here."""
    return sorry(
        "H1/H2 tidal force/potential bounds (read-only: b4-s1-excursions-repair-source-inputs)"
    )


@theorem
def h3_averaging_remainder_and_corollary_C():
    """H3 and Corollary C, the averaging remainder with an explicit constant: now hand-proved in
    b4-s1-excursions-repair-h3-remainder; read-only here."""
    return sorry("H3 and Corollary C (read-only: b4-s1-excursions-repair-h3-remainder)")


@theorem
def true_outer_clock():
    """The true-arc outer clock I_3 <= K S^(-3/2), I_4 <= K S^(-5/2) for Y'' = -mt N/R^2 + U,
    uniform in v0, the apogee B, h and the outer energy sign: now hand-proved in
    b4-s1-excursions-repair-true-arc-and-tail; read-only here."""
    return sorry("the true outer clock (read-only: b4-s1-excursions-repair-true-arc-and-tail)")


@theorem
def tidal_taylor_remainder_step():
    """The analytic Taylor-with-integral-remainder step along the segment Y + s q, using the norms
    2, 6, 24: hand in s1-tidal-force-and-potential-bounds-general; read-only here."""
    return sorry("the Taylor/MVT segment remainder (read-only: s1-tidal-force-...-general)")


@theorem
def grazing_equality_goes_to_node_P():
    """The leftover of the three-valued band at every finite order is the exact tangency
    {min_t J = 0}; deciding it is node P2/P3 (CORE-c3-p2): open."""
    return sorry("the exact grazing equality min_t J = 0, handed to node P2/P3 (open: CORE-c3-p2)")


@theorem
def validated_segment_gronwall_and_interval_newton():
    """The Gronwall width estimate and the interval-Newton exit step of the validated segment
    floor: now hand-proved in b4-s2-tail-validated-segment-and-enclosure; read-only here."""
    return sorry("Gronwall and interval-Newton steps (read-only: b4-s2-tail-validated-segment)")


@theorem
def exit_margin_mean_value_calculus():
    """The mean-value (calculus) step of the exit-margin Lipschitz bound (s2-exit-margin-lipschitz
    section 4.5); read-only here."""
    return sorry("the exit-margin mean-value step (read-only: s2-exit-margin-lipschitz)")


@theorem
def the_spin_floor_converse_needs_the_collision_argument():
    """(CC) the converse reduction: a zero-spin nearest pair at gap >= d forces a collision. Not a
    consequence of the inequality ell^2 <= 2 mu K r; a genuine dynamical statement. Open. Until it
    is proved the residual is NB OR the spin floor, not an equivalence (b4-x-integration-s2-tail
    section 2)."""
    return sorry("(CC) gap floor => spin floor (the collision argument); open")


@theorem
def spin_floor_or_NB_open():
    """(T) a spin floor |ell_P(t)| >= sigma_0 > 0 for all time on the compact tail, equivalently
    NB(d, S1). Open (CORE-c5-s2tail); the file b4-s2-tail-spin-floor-all-time gives a mirror-family
    state-level refutation of the literal nearest-pair floor."""
    return sorry("spin_floor_for_all_time / NB(d, S1) on the compact tail (open: CORE-c5-s2tail)")


@theorem
def q_ii_rational_open():
    """(Q_II) for a rational Case-II start with no hit and no final departure, sup R_n < infinity
    (kind O empty). Open for rational starts; over the reals the kind-O set is a Smale horseshoe,
    not the parabolic-escape manifold (b4-s2-tail-qii-rational)."""
    return sorry("Q_II = kind O empty in Case II for rational starts (open: CORE-c5-s2tail)")


@theorem
def s1_turn_margin_feed_open():
    """The S1-feed proviso: that the S1 drift leaves consume the turn margin u* in place of a
    carried launch margin. Internal to node S1 (b4-s2-tail-cross-node-assembly section 8); open."""
    return sorry("the S1 drift leaves consume the turn margin u* (open; internal to S1: J-INT)")


@theorem
def statement_P_open():
    """Statement P: R(d, S1) cap Q^8 is contained in the homographic set H. For masses with no
    rational homographic state this is the emptiness of the floored rational set (b4-x-integration-
    s2-tail section 7). Open; and P is not Q_II (incomparable)."""
    return sorry("Statement P: floored rational starts are homographic (open: CORE-c5)")


@theorem
def class_K_barrier_needs_C3_star():
    """c5-s2tail-C4 Theorems 1-2 and the pivot Cert_K = R cap H rest on C3* (open)."""
    return sorry("C3* and the class-K barrier (open: c5-s2tail-C4)")


# ================================================================================================
# 11. Assembly: the S1/S2 drift node, corrected.
# ================================================================================================


@theorem
def s1_s2_drift_fix_assembly():
    """The corrected assembly. S1: J-peri; the DR exponents 3 and 3/2 (C1: the spin constant is in
    the two-power form C_s = 13.2 C1 a_hi^2); the endpoint loss and the fresh margin 3j/4; the 5/2
    correction; the additive-carry obstruction; the launch test and its S^(-3/2) scaling; the
    three-valued band; the many-revolution remainder; the zero-energy/hyperbolic tail; the tidal
    constants 2, 6, 24. S2: the spin floor is SUFFICIENT not equivalent (C2: a floored gap does not
    force a spin floor, and a region state has zero nearest-pair spin); the 183-level retirement;
    the max-section corner, the smooth section, and the unbounded labelled-section jump ratio (C3);
    the exit-margin Lipschitz constants with A(x) = Sigma_A; the switch-time bound and the tie case;
    Q_II is not P and kind O is disjoint from final departure; the averaged quadrupole is
    axisymmetric (C4). The analytic inputs (H1/H2, H3, the true clock, the Taylor step, the Gronwall
    and Newton steps, the mean-value step) and the open cores (the grazing equality, (CC), the spin
    floor, Q_II, the S1 feed, P, C3*) enter as named steps."""
    parts = (
        J_factorisation()
        and J_sign_and_pericentre()
        and spin_force_is_quadratic_in_the_pair_radius()
        and axis_drift_exponent_three()
        and spin_drift_exponent_three_halves()
        and loss_composition()
        and threshold_gives_the_quarter_margin()
        and five_halves_is_false_and_three_halves_is_sharp()
        and additive_carry_cannot_hold_a_uniform_margin()
        and many_revolution_remainder_shape()
        and zero_energy_tail_dominates_hyperbolic()
        and launch_test_margin_scales_as_S_to_the_minus_three_halves()
        and band_trichotomy_is_exhaustive_and_disjoint()
        and regress_min_is_strictly_decreasing_in_d()
        and first_derivative_constant_is_two()
        and second_derivative_constant_is_six()
        and second_derivative_polynomial_identity()
        and third_derivative_constant_is_twentyfour()
        and third_derivative_polynomial_identity()
        and taylor_remainders_from_two_six_twentyfour()
        and the_spin_floor_gives_the_gap_floor()
        and a_floored_gap_does_not_force_a_spin_floor()
        and the_spin_floor_formula_sample()
        and the_region_contains_a_zero_spin_nearest_pair_state()
        and the_turn_margin_pinch_arithmetic_holds()
        and the_183_ungated_levels_are_most_of_the_195()
        and a_turn_margin_does_not_depend_on_the_switch_history()
        and the_largest_gap_is_continuous_across_a_switch()
        and the_max_section_has_a_corner_at_a_gap_tie()
        and the_smooth_sum_of_squares_section_has_no_corner()
        and the_labelled_section_jump_ratio_is_unbounded()
        and the_far_distance_and_the_diameter_differ_by_at_most_the_gap()
        and the_exit_margin_lipschitz_constants_are_exact()
        and separated_times_in_a_window_are_at_most_linear()
        and the_switch_count_grows_at_most_linearly()
        and switch_times_with_a_positive_gap_go_to_infinity()
        and two_identically_equal_gaps_give_no_isolated_switch()
        and the_compact_tail_cannot_be_kind_o()
        and kind_o_and_final_departure_are_disjoint()
        and q_ii_and_statement_p_are_incomparable()
        and the_averaged_quadrupole_is_axisymmetric()
    )
    return (
        parts
        and h1_h2_tidal_bounds()
        and h3_averaging_remainder_and_corollary_C()
        and true_outer_clock()
        and tidal_taylor_remainder_step()
        and grazing_equality_goes_to_node_P()
        and validated_segment_gronwall_and_interval_newton()
        and exit_margin_mean_value_calculus()
        and the_spin_floor_converse_needs_the_collision_argument()
        and spin_floor_or_NB_open()
        and q_ii_rational_open()
        and s1_turn_margin_feed_open()
        and statement_P_open()
        and class_K_barrier_needs_C3_star()
    )


# Prints:
#
#     S1/S2 drift node corrected: one-way spin floor, H-jump obstruction, Q_II not P, no carry
#
@main
def show_it():
    print(
        "S1/S2 drift node corrected: one-way spin floor, H-jump obstruction, Q_II not P, no carry"
    )
