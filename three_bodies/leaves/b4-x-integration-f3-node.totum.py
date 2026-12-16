"""Leaf b4-x-integration-f3-node: the F3 node assembled (x-integration residuals r24-r28).

Node F3 of LEAF_B.md: zero-energy classification and clearance. Covers the inventory
residuals r24 (F3 clearance), r25 (Euler clearance), r26 (spin floor), r27 (U1/U2 near
Euler), r28 (F3 verdict) of B-NONH-AUDIT.md section 11. The full assembly, the joins and
the open residual are in b4-x-integration-f3-node.md.

What this file checks by exact arithmetic (nothing here is a float):

1.  Euler (collinear) central configurations (r25). For unknown masses and any positive
    ratio rho with Q(rho) = 0 (the Moulton quintic, derived here), the three
    central-configuration equations hold with kappa = A_p - A_b, and kappa = U1 / I > 0.
    This discharges the *hypothesis* a_is_a_central_configuration of
    f3-exact-homothetic-clearance.totum.py for a collinear configuration a. Section 1.
2.  The symmetric rational Euler family (equal end masses): Q(1) = 0 for every mass
    triple, with one explicit rational E = 0 homothetic start and its clearance. Section 2.
3.  The gate-free clearance inequality (r24, r26, part A): if p^2 > 2 q d^2 + 2 g d and on
    [t0, T) c >= p, h <= q, then r > d there. The sign of q is not used. Section 3.
4.  r26 resolved. At E = 0 a leaver with speed w and pair-leaver distance >= Lam forces the
    pair energy below a strictly negative ceiling, so the *pair* is bound (h < 0). Hence the
    `q > 0` branch of the never-near test is EMPTY at E = 0: the named sorry
    `spin_floor_for_q_positive` of the earlier pass was the wrong object. Section 4.
5.  The spin tail at E = 0 CONVERGES (r26, corrected). A bound pair has size <= mu/|h_inf|,
    while the leaver recedes at a positive rate, so the tidal spin integral is a finite
    closed form k2/(2 v L0^2). So c_inf exists; the crude bound is not the obstruction.
    Section 5.
6.  The angular-momentum split (r26, obstruction). Total angular momentum = pair spin +
    leaver angular momentum: L_tot = c + mu_R (R cross R'). So c_inf = L_tot - mu_R (R cross
    R')_inf is a scattering datum (the leaver's impact parameter), not a function of the
    conserved (E, L_tot) or of the finite-time state. Section 6.
7.  The clearance criterion at an E = 0 escape (r24): the pair clears d if its limiting
    spin has a uniform floor p with p^2 > 2 h_inf d^2 + 2 g d (with the pair bound h <= h_inf),
    the E = 0 analogue of the c3/c5 cores. Section 7.

The named sorries (hand joins and open statements; see the .md):

- conditional_report_is_sound, no_bounded_orbit_at_zero_energy: the verdict layer at
  E = 0, the implications F-a, F-b of fact_what_is_left.totum.py, with the not-ESC
  hypothesis matched by reading.
- c_inf_positive_at_zero_energy_escape: the real open spin floor (a scattering datum).
- f3_clearance_of_parabolic_orbits: the open statement of the node.

Joins by reading, not checked here (see the .md section "joins"): the three axes add up;
the scaling step x_i = s a_i resolves Newton's equations when s'' = -kappa/s^2 and the true
motion is that one by uniqueness; the closed form s^(3/2) = 1 + (3/2) l t lives for all
t >= 0; the Jacobi energy split; the polar split |x'|^2 = r'^2 + c^2/r^2; the tidal spin
rate |c'| <= r |f|; and the asymptotic Kepler limit at the pair's pericentre.
"""

from totum import *

# ============================================================ 1. The Euler (collinear) CC
# Bodies p, b, q left to right at 0, 1, 1 + rho (r_pb = 1, r_bq = rho, r_pq = 1 + rho).
# A_i is the pull on body i, Sum_j m_j (u_j - u_i) / r_ij^3, with the sign of the axis.

mp = unknown("mp", "kg", above=0)
mb = unknown("mb", "kg", above=0)
mq = unknown("mq", "kg", above=0)
rho = unknown("rho", "", above=0)
M = mp + mb + mq

Ap = mb + mq / (1 + rho) ** 2
Ab = -mp + mq / rho**2
Aq = -mp / (1 + rho) ** 2 - mb / rho**2
c_cm = (mb + mq * (1 + rho)) / M
ap, ab, aq = -c_cm, 1 - c_cm, 1 + rho - c_cm
kappa = Ap - Ab
F = rho * (Ap - Ab) - (Ab - Aq)
quintic = (
    (mb + mp) * rho**5
    + (2 * mb + 3 * mp) * rho**4
    + (mb + 3 * mp) * rho**3
    - (mb + 3 * mq) * rho**2
    - (2 * mb + 3 * mq) * rho
    - (mb + mq)
)
inertia = mp * ap**2 + mb * ab**2 + mq * aq**2
u1 = mp * mb + mp * mq / (1 + rho) + mb * mq / rho


@theorem
def the_quintic_is_the_cleared_gap():
    """rho^2 (1 + rho)^2 F = Q(rho). Q is the Moulton quintic (derived, not quoted)."""
    return show(rho**2 * (1 + rho) ** 2 * F == quintic)


@theorem
def the_centre_is_at_zero():
    """mp a_p + mb a_b + mq a_q = 0."""
    return show(mp * ap + mb * ab + mq * aq == 0)


@theorem
def euler_data_is_a_central_configuration():
    """Given Q(rho) = 0: A_i + kappa a_i = 0 for i = p, b, q, with kappa = A_p - A_b.

    This is the hypothesis `a_is_a_central_configuration` of
    f3-exact-homothetic-clearance.totum.py, met for a collinear configuration.
    """
    with given(quintic == 0):
        return (
            show(Ap + kappa * ap == 0) and show(Ab + kappa * ab == 0) and show(Aq + kappa * aq == 0)
        )


@theorem
def kappa_times_inertia_minus_u1():
    """kappa I - U1 = mq a_q F, so F = 0 (Q = 0) gives kappa I = U1."""
    return show(kappa * inertia - u1 == mq * aq * F)


@theorem
def the_lagrange_identity_for_the_line():
    """M I = mp mb + mp mq (1 + rho)^2 + mb mq rho^2 > 0, so I > 0."""
    return show(M * inertia == mp * mb + mp * mq * (1 + rho) ** 2 + mb * mq * rho**2) and show(
        M * inertia > 0
    )


@theorem
def u1_is_positive():
    """U1 = mp mb + mp mq / (1 + rho) + mb mq / rho > 0."""
    return show(u1 > 0)


@theorem
def a_multiple_of_zero_is_zero():
    """Abstract step: z = 0 and y = w z give y = 0 (used with z = F)."""
    w, z = unknown("w", "kg"), unknown("z", "kg")
    with given(z == 0):
        return show(w * z == 0)


@theorem
def a_positive_product_has_a_positive_factor():
    """Abstract step: k I = U with I > 0 and U > 0 gives k > 0 (used with k = kappa)."""
    ka = unknown("ka", "kg")
    ii, uu = unknown("ii", "kg", above=0), unknown("uu", "kg^2", above=0)
    with given(ka * ii == uu):
        return show(ka > 0)


@theorem
def kappa_is_positive_on_the_quintic():
    """On Q = 0: kappa I - U1 = mq a_q F = 0, so kappa I = U1 and kappa = U1 / I > 0."""
    return (
        kappa_times_inertia_minus_u1()
        and a_multiple_of_zero_is_zero()
        and the_lagrange_identity_for_the_line()
        and u1_is_positive()
        and a_positive_product_has_a_positive_factor()
    )


# ============================================================ 2. The symmetric rational family


def quintic_at(mp_, mb_, mq_, r):
    return (
        (mb_ + mp_) * r**5
        + (2 * mb_ + 3 * mp_) * r**4
        + (mb_ + 3 * mp_) * r**3
        - (mb_ + 3 * mq_) * r**2
        - (2 * mb_ + 3 * mq_) * r
        - (mb_ + mq_)
    )


@theorem
def the_symmetric_euler_family_is_central():
    """Equal end masses m, middle mu, ratio 1: Q(1) = 0 for every m, mu > 0."""
    m = unknown("m", "kg", above=0)
    mu = unknown("mu", "kg", above=0)
    return show(quintic_at(m, mu, m, exact("1")) == 0)


@theorem
def the_rational_symmetric_start():
    """Masses 2, 1, 2 at -3, 0, 3, velocities -1, 0, 1: E = 0 and lambda^2 = 2 kappa, exactly.

    a = (-3, 0, 3), v = (-1, 0, 1) = lambda a with lambda = 1/3. U = T = 2, I = 36,
    kappa = U / I = 1/18, lambda^2 = 1/9 = 2 kappa.
    """
    three, two, one = exact("3"), exact("2"), exact("1")
    places = [exact("-3"), exact("0"), exact("3")]
    masses = [two, one, two]
    speeds = [exact("-1"), exact("0"), exact("1")]
    lam = one / three
    kinetic = sum(m * v**2 for m, v in zip(masses, speeds, strict=True)) / 2
    u_pot = (
        masses[0] * masses[1] / (places[1] - places[0])
        + masses[0] * masses[2] / (places[2] - places[0])
        + masses[1] * masses[2] / (places[2] - places[1])
    )
    inertia_v = sum(m * x**2 for m, x in zip(masses, places, strict=True))
    kap = u_pot / inertia_v
    homothetic = speeds[0] == lam * places[0] and speeds[2] == lam * places[2]
    return (
        kinetic == exact("2")
        and u_pot == exact("2")
        and kinetic - u_pot == 0
        and inertia_v == exact("36")
        and kap == exact("1/18")
        and lam**2 == 2 * kap
        and homothetic
        and quintic_at(two, one, two, exact("1")) == 0
    )


@theorem
def the_instance_clears_a_hit_distance_below_three():
    """r_ij(0) = 3, 3, 6; with s >= 1 the clearance is r_ij(0) > d for every d < 3."""
    d = unknown("d", above=0)
    with given(d < exact("3")):
        return show(exact("3") > d) and show(exact("6") > d)


# ============================================================ 3. The gate-free inequality

dd = unknown("dd", "m", above=0)
g = unknown("g", "m^3 s^-2", above=0)
cc = unknown("cc", "m^2 s^-1", above=0)
pp = unknown("pp", "m^2 s^-1", above=0)
hh = unknown("hh", "m^2 s^-2")
qq = unknown("qq", "m^2 s^-2")  # any sign
rp2 = unknown("rp2", "m^2 s^-2", above=0)  # r'^2 >= 0


@theorem
def at_distance_d_the_inequality_would_fail():
    """At r = d: 2 h d^2 = d^2 r'^2 + c^2 - 2 g d. With c >= p > 0, h <= q: p^2 <= 2 q d^2 + 2 g d.

    No fact about the sign of q is used, so the sign gate q < 0 is unnecessary.
    """
    with given(
        2 * hh * dd**2 == dd**2 * rp2 + cc**2 - 2 * g * dd,
        cc >= pp,
        hh <= qq,
    ):
        c_sq = cc**2 - pp**2 >= 0
        h_gap = dd**2 * (qq - hh) >= 0
        r_term = dd**2 * rp2 >= 0
        return show(pp**2 <= 2 * qq * dd**2 + 2 * g * dd, using=[c_sq, h_gap, r_term])


@theorem
def the_clearance_test_is_the_opposite():
    """With p^2 > 2 q d^2 + 2 g d the inequality at r = d cannot hold, for any sign of q."""
    with given(pp**2 > 2 * qq * dd**2 + 2 * g * dd):
        return show(not (pp**2 <= 2 * qq * dd**2 + 2 * g * dd))


@theorem
def a_negative_ceiling_makes_the_distance_test_cheap():
    """For q < 0: 2 q d^2 + 2 g d <= g^2/(-2q) for every d, from (g + 2 q d)^2 >= 0."""
    with given(qq < 0):
        return show(2 * qq * dd**2 + 2 * g * dd <= g**2 / (-2 * qq))


# ============================================================ 3b. r25: no rational equilateral
# The shoelace doubled area of a triangle is the polynomial (x2-x1)(y3-y1)-(x3-x1)(y2-y1) in the
# coordinates, so a rational triangle has rational (doubled) area. An equilateral triangle of
# side s has doubled area (sqrt3/2) s^2, so rational vertices would force sqrt3 rational. One
# exact rational instance is checked here; the general statement is the hand proof
# in the .md, with "sqrt3 is irrational" named (textbook).

qa1, qb1 = unknown("qa1", ""), unknown("qb1", "")
qa2, qb2 = unknown("qa2", ""), unknown("qb2", "")
qa3, qb3 = unknown("qa3", ""), unknown("qb3", "")
dbl_area = unknown("dbl_area", "")


@theorem
def a_rational_triangle_has_a_rational_doubled_area():
    """Shoelace at the rational triangle (0,0), (3,0), (0,4): doubled area = 12 (rational)."""
    with given(
        dbl_area == (qa2 - qa1) * (qb3 - qb1) - (qa3 - qa1) * (qb2 - qb1),
        qa1 == exact("0"),
        qb1 == exact("0"),
        qa2 == exact("3"),
        qb2 == exact("0"),
        qa3 == exact("0"),
        qb3 == exact("4"),
    ):
        return show(dbl_area == 12)


# ============================================================ 4. r26: the q > 0 branch is empty
# Jacobi split at E = 0: 0 = E = mu_ab h + mu_R V^2/2 + Uc, V = |R'| the leaver speed about the
# pair centre, Uc = -m3 (m1/e1 + m2/e2) with e_i the leaver-to-body distances, Uc >= -m3 Mtot/Lam.

# (These are dimensionless, in the units where the potential term m3 Mtot/Lam is written as a
# mass times a length squared over a time squared. The point is the algebra of the inequality.)
mu_ab = unknown("mu_ab", "", above=0)
mu_R = unknown("mu_R", "", above=0)
m3 = unknown("m3", "", above=0)
Mtot = unknown("Mtot", "", above=0)
Lam = unknown("Lam", "", above=0)
ww = unknown("ww", "", above=0)
V2 = unknown("V2", "", above=0)
hpair = unknown("hpair", "")  # pair Kepler energy per unit reduced mass
Uc = unknown("Uc", "")


@theorem
def the_escape_forces_a_pair_energy_ceiling():
    """0 = mu_ab h + mu_R V^2/2 + Uc, V^2 >= w^2, Uc >= -m3 Mtot/Lam
    => mu_ab h <= -mu_R w^2/2 + m3 Mtot/Lam.
    """
    with given(
        mu_ab * hpair == -mu_R * V2 / 2 - Uc,
        ww**2 <= V2,
        Uc >= -m3 * Mtot / Lam,
        mu_R > 0,
        m3 > 0,
        Mtot > 0,
        Lam > 0,
        mu_ab > 0,
    ):
        gain = mu_R * (V2 - ww**2) / 2 >= 0
        slack = Uc + m3 * Mtot / Lam >= 0
        return show(mu_ab * hpair <= -mu_R * ww**2 / 2 + m3 * Mtot / Lam, using=[gain, slack])


@theorem
def the_pair_ceiling_is_negative_beyond_the_threshold():
    """-mu_R w^2/2 + m3 Mtot/Lam < 0 exactly when Lam > 2 m3 Mtot / (mu_R w^2)."""
    with given(Lam > 2 * m3 * Mtot / (mu_R * ww**2), mu_R > 0, m3 > 0, Mtot > 0, ww > 0):
        return show(-mu_R * ww**2 / 2 + m3 * Mtot / Lam < 0)


@theorem
def a_negative_ceiling_over_a_positive_is_negative():
    """mu h <= cel < 0 and mu > 0 give h < 0."""
    cel = unknown("cel", "")
    with given(hpair * mu_ab <= cel, cel < 0, mu_ab > 0):
        return show(hpair < 0)


@theorem
def the_pair_energy_is_negative_at_zero_energy_escape():
    """At E = 0 with a leaver of speed >= w beyond the threshold, h < 0: the pair is bound.

    So the never-near test's q < 0 gate holds automatically, and the q > 0 branch (the
    earlier named sorry `spin_floor_for_q_positive`) cannot occur at E = 0.
    """
    return (
        the_escape_forces_a_pair_energy_ceiling()
        and the_pair_ceiling_is_negative_beyond_the_threshold()
        and a_negative_ceiling_over_a_positive_is_negative()
    )


# ============================================================ 5. r26: the spin tail converges
# Pair spin c, |c'| <= r |f|, |f| <= kappa r / L^3, L >= L0 + v t, and (from section 4, a bound
# pair) r <= r_max. Then |c'| <= kappa r_max^2 / (L0 + v t)^3, whose integral converges.

k2 = unknown("k2", "", above=0)  # kappa * r_max^2
L0 = unknown("L0", "", above=0)
vsp = unknown("vsp", "", above=0)  # recession speed of the leaver
tt = unknown("tt", "", above=0)


@theorem
def the_spin_tail_has_the_closed_form():
    """d/dt[ -k2 / (2 vsp (L0 + vsp t)^2) ] = k2 / (L0 + vsp t)^3."""
    antiderivative = -k2 / (2 * vsp * (L0 + vsp * tt) ** 2)
    return show(change(antiderivative, [(tt, exact("1"))]) == k2 / (L0 + vsp * tt) ** 3)


@theorem
def the_spin_tail_integral_is_finite_and_positive():
    """The integral of the rate over [0, inf) is k2 / (2 vsp L0^2), finite and positive."""
    total = k2 / (2 * vsp * L0**2)
    return show(total > 0) and show(
        change(-k2 / (2 * vsp * (L0 + vsp * tt) ** 2), [(tt, exact("1"))])
        == k2 / (L0 + vsp * tt) ** 3
    )


# ============================================================ 6. r26: the angular-momentum split
# L_tot = c + mu_R (R cross R'): total angular momentum about the system centre = the pair spin
# about the pair centre + the leaver's angular momentum about the pair centre. Two dimensions,
# cross(p, q) = p_x q_y - p_y q_x. Checked symbolically under the centre-of-mass conditions, and
# in one exact rational instance.

m1 = unknown("m1", "", above=0)
m2 = unknown("m2", "", above=0)
m3u = unknown("m3u", "", above=0)
x1a, x1b = unknown("x1a", ""), unknown("x1b", "")
x2a, x2b = unknown("x2a", ""), unknown("x2b", "")
x3a, x3b = unknown("x3a", ""), unknown("x3b", "")
v1a, v1b = unknown("v1a", ""), unknown("v1b", "")
v2a, v2b = unknown("v2a", ""), unknown("v2b", "")
v3a, v3b = unknown("v3a", ""), unknown("v3b", "")


def cross(pa, pb, qa, qb):
    return pa * qb - pb * qa


def angular_momentum_split():
    mab = m1 + m2
    Msys = m1 + m2 + m3u
    mu12 = m1 * m2 / mab
    muR = m3u * mab / Msys
    Ltot = (
        m1 * cross(x1a, x1b, v1a, v1b)
        + m2 * cross(x2a, x2b, v2a, v2b)
        + m3u * cross(x3a, x3b, v3a, v3b)
    )
    spin = mu12 * cross(x2a - x1a, x2b - x1b, v2a - v1a, v2b - v1b)
    Xa = (m1 * x1a + m2 * x2a) / mab
    Xb = (m1 * x1b + m2 * x2b) / mab
    Va = (m1 * v1a + m2 * v2a) / mab
    Vb = (m1 * v1b + m2 * v2b) / mab
    LR = muR * cross(x3a - Xa, x3b - Xb, v3a - Va, v3b - Vb)
    return Ltot, spin, LR


@theorem
def the_angular_momentum_splits():
    """With the centre of mass at rest, L_tot = c + mu_R (R cross R')."""
    Ltot, spin, LR = angular_momentum_split()
    with given(
        m1 * x1a + m2 * x2a + m3u * x3a == 0,
        m1 * x1b + m2 * x2b + m3u * x3b == 0,
        m1 * v1a + m2 * v2a + m3u * v3a == 0,
        m1 * v1b + m2 * v2b + m3u * v3b == 0,
    ):
        return show(Ltot == spin + LR)


@theorem
def the_split_holds_on_an_exact_instance():
    """Masses all 1; x = (-1, 0), (0, 0), (1, 0); v = (0, -1), (0, 0), (0, 1).

    L_tot = 1 + 0 + 1 = 2; spin = (1/2) cross((1,0),(0,1)) = 1/2;
    R = (3/2, 0), R' = (0, 3/2), mu_R = 2/3, so LR = (2/3)(9/4) = 3/2. Split: 1/2 + 3/2 = 2.
    """
    one, two = exact("1"), exact("2")
    Ltot = (
        one * cross(exact("-1"), exact("0"), exact("0"), exact("-1"))
        + one * cross(exact("0"), exact("0"), exact("0"), exact("0"))
        + one * cross(one, exact("0"), exact("0"), one)
    )
    spin = (one / two) * cross(one, exact("0"), exact("0"), one)
    LR = (two / exact("3")) * cross(exact("3") / two, exact("0"), exact("0"), exact("3") / two)
    return Ltot == two and spin == one / two and exact("3") / two == LR and spin + LR == Ltot


@theorem
def c_inf_is_the_total_minus_the_leaver():
    """If L_tot = c + mu_R (R cross R') and (R cross R') -> b_inf then c_inf = L_tot - mu_R b_inf.

    So the spin floor is a scattering datum: it needs the leaver's impact parameter b_inf,
    which is a limit of the motion, not a function of the finite-time state or of (E, L_tot).
    """
    Ltot = unknown("Ltot", "")
    c_now = unknown("c_now", "")
    muR = unknown("muR", "", above=0)
    LR_now = unknown("LR_now", "")
    b_inf = unknown("b_inf", "")
    with given(Ltot == c_now + muR * LR_now, LR_now == b_inf):
        return show(c_now == Ltot - muR * b_inf)


# ============================================================ 7. The E = 0 clearance criterion
# A bound pair has size r <= mu/|h_inf| (its osculating apocentre). With the spin floor c >= p and
# the test p^2 > 2 h_inf d^2 + 2 g d (section 3 under q = h_inf < 0), the pair clears d.

mu_b = unknown("mu_b", "", above=0)  # G (m1 + m2)
h_inf = unknown("h_inf", "")
p_floor = unknown("p_floor", "", above=0)


@theorem
def the_bound_pair_size_is_at_most_mu_over_abs_h():
    """For a bound pair with h <= h_inf < 0: on r > 0, r'^2/2 = h + mu/r - c^2/(2r^2) <= h_inf
    + mu/r, so r' = 0 forces mu/r >= -h_inf, i.e. r <= mu/(-h_inf)."""
    rr = unknown("rr", "", above=0)
    rp2b = unknown("rp2b", "", above=0)
    cb2 = unknown("cb2", "", above=0)
    with given(
        2 * hpair * rr**2 == rr**2 * rp2b + cb2 - 2 * mu_b * rr,
        hpair <= h_inf,
        h_inf < 0,
        mu_b > 0,
    ):
        return show(mu_b / (-h_inf) >= rr, using=[rp2b >= 0, cb2 >= 0])


@theorem
def a_spin_floor_above_the_threshold_clears_d():
    """If c >= p > 0 on the whole future and p^2 > 2 h_inf d^2 + 2 g d with h <= h_inf, then no
    future time has r = d (section 3). So the pair clears d."""
    d2 = unknown("d2", "", above=0)
    g2 = unknown("g2", "", above=0)
    c2v = unknown("c2v", "", above=0)
    p2v = unknown("p2v", "", above=0)
    h2v = unknown("h2v", "")
    with given(
        p2v**2 > 2 * h_inf * d2**2 + 2 * g2 * d2,
        c2v >= p2v,
        h2v <= h_inf,
    ):
        return show(p2v**2 > 2 * h2v * d2**2 + 2 * g2 * d2)


# ============================================================ 8. Verdict and open statements


@theorem
def conditional_report_is_sound():
    """CP(x): E = 0, NOHIT, and not ESC imply all three part and the speeds tend to 0.

    The not-ESC hypothesis is carried: F-b (what_is_left_at_zero_energy) needs it, and F-c
    (at_zero_energy_all_speeds_shrink_with_the_distances) only supplies the speeds under
    F-b's part-all. The docstring of F-c omits it, so the report is written with both.
    """
    return sorry(
        "hand join: fact_what_is_left.what_is_left_at_zero_energy (E = 0, no hit, no one leaves "
        "with speed to spare => all three part) and at_zero_energy_all_speeds_shrink_with_the_"
        "distances are `.totum.py` theorems with no sorry; that the report carries the same "
        "hypotheses, including not ESC, is read, not checked"
    )


@theorem
def no_bounded_orbit_at_zero_energy():
    """E = 0 => not (the motion exists for all time and is bounded). Needs only the sign of E."""
    return sorry(
        "hand join: a hit leaves no all-time solution; under NOHIT, "
        "fact_what_is_left.at_zero_energy_the_size_grows_for_ever (no sorry) gives an unbounded "
        "size. The case split is read, not checked"
    )


@theorem
def c_inf_positive_at_zero_energy_escape():
    """OPEN. The corrected spin floor: at an E = 0 escape the bound pair's limiting spin c_inf
    must satisfy c_inf^2 > 2 mu d (for clearance). By section 6, c_inf = L_tot - mu_R b_inf is a
    scattering datum, so this is not a function of the finite-time state."""
    return sorry(
        "open: c_inf > 0 (indeed c_inf^2 > 2 mu d) is not derived and c_inf = 0 is not excluded "
        "for a rational start. The q > 0 floor (the earlier sorry `spin_floor_for_q_positive`) is "
        "empty at E = 0 (section 4); the honest open floor is c_inf, a scattering datum (section 6)"
    )


@theorem
def f3_clearance_of_parabolic_orbits():
    """OPEN. E = 0, NOHIT unknown, no escape with speed to spare, not homothetic: decide NOHIT.

    By f3-cp-structure the residual R0-orbits are completely parabolic; the strict speed test
    cannot certify them (their margin is 0). A timeout cannot either (the collapsing homothetic
    family hits after any horizon). Not covered by what_is_left_is_open, which lists kinds for
    E < 0 and does not ask for clearance.
    """
    return sorry(
        "open: a finite certificate of NOHIT (or of a hit) for every exact E = 0 start with no "
        "positive-speed escape. Equivalent (f3-pair-tail / b4-f-foundations) to deciding m(x) > d, "
        "i.e. to (rational parabolic membership r38) and (the boundary tie r37)"
    )


# Prints:
#
#     Euler CC discharged; q>0 floor empty at E=0; spin tail converges; angular momentum splits;
#     clearance criterion checked; three open steps named as sorries
#
@main
def show_it():
    print(
        "Euler CC discharged; q>0 floor empty at E=0; spin tail converges; angular momentum "
        "splits; clearance criterion checked; three open steps named as sorries"
    )
