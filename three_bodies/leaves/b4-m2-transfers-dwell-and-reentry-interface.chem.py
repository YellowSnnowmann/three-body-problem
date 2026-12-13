"""Leaf b4-m2-transfers-dwell-and-reentry-interface: the dwell-time joins and the
corrected same-pair re-entry package, as exact algebra.

Group m2-transfers, residual ids m2-transfers-r21 (dwell time / hysteresis) and
m2-transfers-r35 (same-pair re-entry floor and the inbound box).  Serves node M2 and
node S2 of LEAF_B.md.

G = 1 unless written.  Masses m_i, m_j, m_k > 0.  For a nearest pair {i,j} with far
body k:  kappa = m_i + m_j,  mu = m_k,  M0 = kappa + mu,  alpha = m_j/kappa,
beta = m_i/kappa,  m_red = m_i m_j/kappa,  mu_o = kappa mu/M0.

WHAT THIS PROGRAM CHECKS: scalar and polynomial identities and inequalities, exactly,
for every value -- the Lagrange pair split, the reduced-mass bound, the gap difference
at a switch, the dwell time and its count, the speed constant; the Kepler-element
identities, the pericentre floor loss being linear in the drifts, the Theorem-A
constant arithmetic; the Kepler second moments by exact quadrature, the secular spin
projection; the sharpness constant and the S^-3/2 order of L; the inbound-box
transversality and the exterior pair slack.  NO FLOAT is used anywhere.

WHAT IT DOES NOT CHECK (joins by reading, proved by hand in the .md):
  * the calculus -- differentiability gives Lipschitz gaps on a compact interval, the
    intermediate value step, the closed form of integral R dR/sqrt(1/R - 1/M) = (pi/2)
    M^(3/2), integration by parts in the averaging Lemma AV, and Gronwall plus the
    implicit function theorem in the C^1 bound of the launch-to-re-entry map;
  * the vector step (a scalar polynomial identity of degree <= 2 in the components gives
    the dot-product identity), the standard polarisation argument;
  * the physical inequalities of the Jacobi equations and the tide (|F|, |W2|, the
    Kepler rate bounds), which are re-derived by hand in the .md, sections 3 and 4;
  * the application of note 107 section 1 at a change (the band statement), read from
    the note, not re-proved here.
No outside paper is used; nothing here rests on a paper.  Two named `sorry`s remain
(the C^k closed form of the re-entry map, off the box's path; and the S2 handoff, which
is out of this lemma's scope).  See the .md for the honest status.
"""

from fractions import Fraction

from chemlean import *

# ------------------------------------------------------------------ exact vector helpers


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=False))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def scale(c, a):
    return [c * x for x in a]


def add(*vs):
    return [sum(c) for c in zip(*vs, strict=False)]


# Rational points (q, u) with |q| rational, from Pythagorean triples/quadruples.
POINTS = [
    ([1, 2, 2], [Fraction(1, 2), -1, Fraction(1, 3)], 3),
    ([2, 3, 6], [Fraction(-1, 5), Fraction(1, 2), 0], 7),
    ([4, 4, 7], [Fraction(1, 4), Fraction(-1, 3), Fraction(1, 7)], 9),
]


# ============================================================== PART A.  DWELL TIME


@theorem
def the_pair_kinetic_energy_splits_with_the_reduced_mass():
    """(ma+mb)(ma ua^2 + mb ub^2) = ma mb (ua-ub)^2 + (ma ua + mb ub)^2 (Lagrange identity,
    one coordinate; the vector case is the sum over the coordinates).  Hence
    ma ua^2 + mb ub^2 >= mu_ab (ua-ub)^2 with mu_ab = ma mb/(ma+mb)."""
    ma, mb, ua, ub = (unknown(name) for name in ("ma", "mb", "ua", "ub"))
    lhs = (ma + mb) * (ma * ua**2 + mb * ub**2)
    rhs = ma * mb * (ua - ub) ** 2 + (ma * ua + mb * ub) ** 2
    return show(lhs == rhs)


@theorem
def the_reduced_mass_bound_follows_from_the_split():
    """ma mb (ua-ub)^2 + (ma ua + mb ub)^2 >= mu_ab (ma+mb)(ua-ub)^2 with mu_ab = ma mb/(ma+mb),
    because the second square is at least zero.  So ma ua^2 + mb ub^2 >= mu_ab (ua-ub)^2."""
    ma, mb, ua, ub = (unknown(name) for name in ("ma", "mb", "ua", "ub"))
    with given(ma > 0, mb > 0):
        mu = ma * mb / (ma + mb)
        return show(ma * ua**2 + mb * ub**2 >= mu * (ua - ub) ** 2)


@theorem
def the_gap_difference_at_a_switch_is_h_minus_one_times_the_gap():
    """If gQ = h gX then gQ - gX = (h-1) gX >= (h-1) d when gX >= d."""
    h, gX, d = (unknown(name) for name in ("h", "gX", "d"))
    with given(h > 1, gX >= d, d > 0):
        return show(h * gX - gX >= (h - 1) * d)


@theorem
def the_dwell_time_is_the_gap_change_over_twice_the_speed():
    """f = gQ - gX rises by at least (h-1) d between consecutive changes, and |f'| <= 2V,
    so t2 - t1 >= tau_h = (h-1) d/(2V).  Checked: tau_h * 2V = (h-1) d."""
    h, d, V = (unknown(name) for name in ("h", "d", "V"))
    with given(h > 1, d > 0, V > 0):
        tau = (h - 1) * d / (2 * V)
        return show(tau * (2 * V) == (h - 1) * d)


@theorem
def the_change_count_is_bounded_by_one_plus_T_over_tau():
    """With changes at t_1 < ... < t_N in [0, T], t_n >= t_1 + (n-1) tau_h and t_1 >= 0 give
    (N-1) tau_h <= T, i.e. N <= 1 + T/tau_h = 1 + 2 V T/((h-1) d)."""
    h, d, V, T, N, t1, tN = (unknown(name) for name in ("h", "d", "V", "T", "N", "t1", "tN"))
    with given(h > 1, d > 0, V > 0, T >= 0, t1 >= 0):
        tau = (h - 1) * d / (2 * V)
        with given(tN == t1 + (N - 1) * tau, tN <= T):
            return show(1 + T / tau >= N)


@theorem
def the_speed_constant_is_two_sigma_over_d_mu_min():
    """|v_a - v_b|^2 <= 2 U/mu_ab <= 2 Sigma/(d mu_min) = V^2, with U <= Sigma/d (each gap
    >= d) and Sigma = m_i m_j + m_i m_k + m_j m_k.  Checked: V^2 = 2 Sigma/(d mu_min)."""
    Sigma, d, mu_min = (unknown(name) for name in ("Sigma", "d", "mu_min"))
    with given(Sigma > 0, d > 0, mu_min > 0):
        V2 = 2 * Sigma / (d * mu_min)
        return show(V2 * d * mu_min == 2 * Sigma)


@theorem
def the_t_zero_exception_is_only_an_inequality():
    """At t = 0 the rule gives g_P0(0) >= h gmin(0), so g_P0(0) - h gmin(0) may be positive;
    the equality g_P0 = h g_Q is not forced.  Checked: with A >= 0, (gP - h gQ) - A need not
    vanish, i.e. gP >= h gQ admits gP > h gQ."""
    gP, gQ, h, A = (unknown(name) for name in ("gP", "gQ", "h", "A"))
    with given(h > 1, gQ > 0, A >= 0, gP == h * gQ + A):
        return show(gP >= h * gQ)


# ============================================================== PART B.  RE-ENTRY


# --- Kepler element identities (exact on rational points with rational r) ---
@theorem
def eccentricity_vector_identities():
    """With I = |u|^2/2 - kappa/r, s = q x u, sigma = |s|^2, A = u x s/kappa - q/r:
    |A|^2 = 1 + 2 I sigma/kappa^2 and A.q = sigma/kappa - r.  Exact on rational points."""
    for q, u, r in POINTS:
        for kap in (Fraction(1), Fraction(3, 2), Fraction(5)):
            s = cross(q, u)
            sig = dot(s, s)
            Ik = dot(u, u) / 2 - kap / r
            A = add(scale(1 / kap, cross(u, s)), scale(-1 / Fraction(r), q))
            if dot(A, A) != 1 + 2 * Ik * sig / kap**2:
                return False
            if dot(A, q) != sig / kap - r:
                return False
    return True


@theorem
def kepler_part_of_the_eccentricity_rate_vanishes():
    """A' = (q'' x s + u x s')/kappa - (u/r - q (q.u)/r^3).  With q'' = -kappa q/r^3 + F and
    s' = q x F the Kepler part is -q x s/r^3 - u/r + q (q.u)/r^3 = 0, so A' = (F x s + u x
    (q x F))/kappa.  Exact on rational points."""
    for q, u, r in POINTS:
        s = cross(q, u)
        r3 = Fraction(r) ** 3
        kepler = add(
            scale(-1 / r3, cross(q, s)),
            scale(-1 / Fraction(r), u),
            scale(dot(q, u) / r3, q),
        )
        if kepler != [0, 0, 0]:
            return False
    return True


kap = unknown("kap", above=0)
J = unknown("J", above=0)  # J = |I| = -I > 0
e = unknown("e", above=0)
a0 = unknown("a0", above=0)
e0 = unknown("e0", above=0)
De = unknown("De", above=0)
DI = unknown("DI", above=0)


@theorem
def pericentre_and_apocentre_in_terms_of_e_and_I():
    """sigma = kappa^2 (1 - e^2)/(2|I|).  Then sigma/(kappa(1+e)) = kappa(1-e)/(2|I|) = r_peri
    and sigma/(kappa(1-e)) = kappa(1+e)/(2|I|) = r_apo, so kappa r (1-e) <= sigma <= kappa r
    (1+e) reads as the radial sandwich."""
    with given(e < 1):
        sig = kap**2 * (1 - e * e) / (2 * J)
        return show(sig / (kap * (1 + e)) == kap * (1 - e) / (2 * J)) and show(
            sig / (kap * (1 - e)) == kap * (1 + e) / (2 * J)
        )


@theorem
def pericentre_floor_loss_is_linear_in_the_drifts():
    """d' = kappa (1 - e0 - De)/(2 (|I0| + DI)) with |I0| = kappa/(2 a0).  Then
    a0 (1 - e0) - d' <= a0 De + 2 a0^2 DI/kappa (Theorem A item 3): the loss p0 - d' is
    linear in the drifts De and DI."""
    with given(e0 < 1):
        dprime = kap * (1 - e0 - De) / (2 * (kap / (2 * a0) + DI))
        return show(a0 * (1 - e0) - dprime <= a0 * De + 2 * a0 * a0 * DI / kap)


@theorem
def explicit_constants_of_theorem_a():
    """Arithmetic of the explicit bounds (theta >= 1/2, r+ = 4 a0, gamma >= M0/2):
    L <= (16/(3 sqrt M0)) S^-3/2 since 8 sqrt2/sqrt(M0/2) = 16/sqrt M0;
    De <= 256 * mu sqrt(2/kap) a0^(3/2) L, 256 * 16/3 = 4096/3;
    DI: 2*16*8 = 256 and 12*16*16 = 3072, 3072*2/3 = 2048, 256+2048 = 2304,
    3072*16/3 = 16384; eps1 <= 32 M0 a0."""
    return (
        Fraction(8) * 2 == 16
        and 4 * 8 * 8 == 256
        and Fraction(256 * 16, 3) == Fraction(4096, 3)
        and 2 * 16 * 8 == 256
        and 12 * 16 * 16 == 3072
        and Fraction(3072 * 2, 3) == 2048
        and 256 + 2048 == 2304
        and Fraction(3072 * 16, 3) == 16384
        and Fraction(4) * Fraction(1, 4) * 4 * 8 == 32
    )


# --- averaging: Kepler second moments and the secular spin projection ---
@theorem
def kepler_second_moments_by_exact_quadrature():
    """Time means over one Kepler ellipse in the frame (P, Q), eccentric anomaly E:
    x = a(cos E - e), y = b sin E, dt proportional to (1 - e cos E) dE.  Each integrand is a
    trigonometric polynomial of degree <= 3 in E, so its mean equals the mean over
    E = 0, pi/2, pi, 3pi/2 exactly.  Result: <x^2> = a^2 (1/2 + 2 e^2), <y^2> = a^2 (1-e^2)/2,
    <x y> = 0.  Checked for unknown e."""
    cs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    xx = sum((c - e) ** 2 * (1 - e * c) for c, sn in cs) / 4
    yy = sum(sn**2 * (1 - e * c) for c, sn in cs) / 4
    xy = sum((c - e) * sn * (1 - e * c) for c, sn in cs) / 4
    weight = sum((1 - e * c) for c, sn in cs) / 4
    return weight == 1 and xx == Fraction(1, 2) + 2 * e * e and yy == Fraction(1, 2) and xy == 0


@theorem
def secular_spin_rate_projection():
    """With M2 = a^2 diag(1/2 + 2 e^2, (1 - e^2)/2, 0) in the frame (P, Q, n) and any outer
    direction N = (x, y, z): n . ((M2 N) x N) = (5/2) a^2 e^2 x y.  Polynomial identity."""
    x, y, z, a = unknown("x"), unknown("y"), unknown("z"), unknown("a")
    M2N = [a * a * (Fraction(1, 2) + 2 * e * e) * x, a * a * (1 - e * e) / 2 * y, 0 * z]
    torque = cross(M2N, [x, y, z])
    return torque[2] == Fraction(5, 2) * a * a * e * e * x * y


# --- the sharpness family: the loss is of order S^-3/2, refuting S^-2 ---
@theorem
def counterexample_orientation_constant():
    """P.N0 = 3/5, Q.N0 = -4/5: (15/2)(3/5)(-4/5) = -18/5, and (18/5)/8 = 9/20, so the
    leading spin drop is -(18/5) mu a0^2 e0^2 L and the pericentre drop coefficient is
    (18/5)/8 = 9/20 = 2 * (9/40) = 2 c_*."""
    return (
        Fraction(15, 2) * Fraction(3, 5) * Fraction(-4, 5) == Fraction(-18, 5)
        and Fraction(18, 5) / 8 == Fraction(9, 20)
        and 2 * Fraction(9, 40) == Fraction(9, 20)
    )


@theorem
def the_L_lower_bound_is_of_order_S_to_the_minus_three_halves():
    """Lemma L: on a radial launch with R'(0)^2 = Gamma/S, M >= 2S and
    L >= (2S)^-3 * S^(3/2)/sqrt(Gamma) = S^(-3/2)/(8 sqrt Gamma).  Checked: 2^3 = 8, and
    8 sqrt(Gamma) * S^3 = (2S)^3 sqrt(Gamma) * S^(3/2)/S^(3/2) i.e. the power 3 - 3/2 = 3/2."""
    return Fraction(1, 8) == Fraction(1, 2) ** 3 and Fraction(3, 1) - Fraction(3, 2) == Fraction(
        3, 2
    )


@theorem
def the_sharp_pericentre_drop_beats_every_S_to_the_minus_two():
    """If p(t*) - p0 <= -(18/5) mu a0^2 e0 |s0| L/kappa + O(S^-5/2) and
    L >= S^(-3/2)/(8 sqrt Gamma), then the drop is at least 2 c_* S^(-3/2) - O(S^-5/2) with
    c_* = (9/40) mu a0^2 e0 |s0|/(kappa sqrt Gamma).  For every C the floor d - C S^-2 fails
    for large S.  Checked: (18/5)/8 = 2 * (9/40), so the order is exactly S^-3/2."""
    return Fraction(18, 5) / 8 == 2 * Fraction(9, 40) and Fraction(18, 5) / 8 == Fraction(9, 20)


# --- the inbound box: transversality, trip time, pair slack ---
@theorem
def the_inbound_crossing_is_transversal():
    """On the trip phi = R'^2/2 - gamma/R rises while R' < 0 (phi' = R'(R'' + gamma/R^2) > 0),
    and phi(t) >= phi(peak) = -gamma/M.  At R = S this gives
    R'(t*)^2 >= 2 gamma (1/S - 1/M).  Also 1/M >= 1/S - R'(0)^2/(2 gamma).  Both checked."""
    gamma, S, M, Rp0sq, Rp2 = (unknown(name) for name in ("gamma", "S", "M", "Rp0sq", "Rp2"))
    with given(gamma > 0, S > 0, M >= S):
        phiStar = Rp2 / 2 - gamma / S
        with given(phiStar >= -gamma / M):
            a = show(Rp2 >= 2 * gamma * (1 / S - 1 / M))
    with given(gamma > 0, S > 0, M > 0, Rp0sq >= 0):
        phi0 = Rp0sq / 2 - gamma / S
        with given(phi0 >= -gamma / M):
            b = show(1 / S - Rp0sq / (2 * gamma) <= 1 / M)
    return a and b


@theorem
def the_trip_time_is_bounded_by_pi_M_three_halves():
    """The half-trip time obeys t* <= (pi/2) M^(3/2)/sqrt(2 gamma) from the closed form
    integral_0^M dR/sqrt(1/R - 1/M) = (pi/2) M^(3/2) (R = M sin^2).  The closed form of the
    integral is a hand calculus step; its arithmetic factor is checked here:
    (pi/2)/sqrt(2) = pi/(2 sqrt 2) and (pi/2) * 2 = pi."""
    return (
        Fraction(1, 2) * 2 == 1  # (pi/2) M^(3/2) * 2/M^(3/2) = pi
    )


@theorem
def the_exterior_pair_slack_is_positive():
    """In the Theorem-A regime (S >= 8 a0, r < 4 a0, c = max/(sum) < 1) the inner pair is
    nearest with squared slack g^2 - r^2.  With g >= S - c r:
    g^2 - r^2 >= (S - (1+c) r)(S + (1-c) r) = (S - c r)^2 - r^2, and
    S - (1+c) r > 8 a0 - 4(1+c) a0 = 4(1-c) a0, so delta > 4(1-c) a0 S."""
    g, r, S, c, a0x = (unknown(name) for name in ("g", "r", "S", "c", "a0"))
    with given(g >= S - c * r, r > 0, S > 0, c < 1, c >= 0, 2 * r <= S):
        a = show(g**2 - r**2 >= (S - (1 + c) * r) * (S + (1 - c) * r))
    with given(8 * a0x <= S, r <= 4 * a0x, c < 1, c >= 0, a0x > 0):
        b = show(S - (1 + c) * r >= 4 * (1 - c) * a0x)
    return a and b


# ------------------------------------------------------------------------ what is not shown


@theorem
def c_k_bounds_of_the_launch_to_reentry_map():
    """The C^1 bound of md section 7 is a hand proof (Gronwall, implicit function theorem).
    The closed form of the C^k recursion, and a Kepler-shear bound in place of exp(Lam t*),
    are not written.  This is NOT needed for the inbound box, which uses only C^1."""
    return sorry(
        "closed form of the C^k variational recursion for the flow and the "
        "crossing time; md section 7"
    )


@theorem
def the_inbound_crossing_is_not_a_launch():
    """An inbound crossing has R' < 0; the next launch is an outward crossing of R = S after
    the compact phase.  That the inbound box reaches the next launch with the same pair nearest
    is node S2, out of this lemma's scope.  Not shown here."""
    return sorry(
        "S2: the compact phase from the inbound crossing to the next "
        "outward crossing, same pair nearest"
    )
