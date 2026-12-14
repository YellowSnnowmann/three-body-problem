"""Lemma b6-focus-p-p3-a1: an independent attack on child p3 of parent P.

The child: given the zero-speed departure (H1 to H5 of p3-limit-binary-exists), verify the floor
on the whole tail including the limiting-periapse equality rho_inf = d.

This program checks the exact rational and algebraic core of the reduction, self-contained:
the limit periapse is a fixed ellipse, the equality fixes the limit spin, the equality threshold is
fixed by the data, the circular case is a data equality, the gap sign is the sign of the leading
averaged drift, that sign is odd under a reflection that fixes H1 to H5, no uniform separation
exists at the face, the tail arithmetic, and the enclosure endpoints.

It does NOT check the analytic inputs. The hand proof is in the .md of the same stem; the analytic
inputs are there named as the precise blockers, not hidden as steps of these theorems.

Joins made by reading (no program checks them), numbered as in the .md:
  J-1  p3a (p3-limit-binary-exists): under H1 to H5 the elements eps, s, A converge with the
       R^(-3/2) rate and rho(t) -> rho_inf. A hand proof, not re-proved here.
  J-2  At a passage r(t_k) = rho_k and r(t) >= rho(t); the floor of r is the limit rho_inf. Hand.
  J-3  The leading drift G = C e sqrt(1-e^2) n_x n_y with C = (15/2) m3 a^(5/2) m^(-1/2) > 0
       (p3-limit-periapse-equality section 5). Used here as the model C n_x n_y, C > 0.
  J-4  The next coefficients D (order R^-2) and the octupole (order R^(-5/2)) are stated, not
       derived, for an escape (p3-limit-periapse-equality section 9). Not checked here.

Sources: b4-a-admission-p3-limit-clearance-total, b4-a-admission-p2-separation-certificate,
b4-x-integration-p-node, b4-x-integration-fix-poq-assembly, p3-limit-binary-exists,
p3-limit-periapse-equality, p3-strict-limit-clearance, p1-certified-prefix, LEAF_B (all read; the
.md records how much of each). No paper read. No float run is proof here.
"""

from chemlean import *

# A. The limit periapse is a fixed ellipse.


@theorem
def the_limiting_periapse_is_the_semi_major_axis_times_one_minus_eccentricity():
    """|s_inf|^2 = m a_inf (1 - e_inf^2) and rho_inf = |s_inf|^2/(m(1+e_inf)) give
    rho_inf = a_inf(1 - e_inf). On the tail the limit periapse is a fixed ellipse's periapse, not
    a flow limit: only a_inf and e_inf carry the dynamics, and rho_inf is their algebraic image."""
    m, a, s2, rho = [unknown(n, above=0) for n in ("m", "a", "s2", "rho")]
    e = unknown("e")
    EX = [m == 1, a == 1, e == 1 / 2, s2 == 3 / 4, rho == 1 / 2]
    with (
        given(m > 0, a > 0, e >= 0, e < 1, example=EX),
        given(s2 == m * a * (1 - e**2), rho == s2 / (m * (1 + e)), example=EX),
    ):
        return show(rho == a * (1 - e))


@theorem
def the_limit_periapse_increases_with_the_limit_spin():
    """a > 0 and e_lo <= e <= e_hi give a(1-e_hi) <= a(1-e) <= a(1-e_lo). So an enclosure of the
    limit eccentricity encloses the limit periapse, and rho_inf is monotone in the limit spin."""
    a = unknown("a", above=0)
    elo, e, ehi = [unknown(n) for n in ("elo", "e", "ehi")]
    EX = [a == 1, elo == 0, e == 1 / 2, ehi == 3 / 4]
    with given(a > 0, elo <= e, e <= ehi, example=EX):
        lower = show(a * (1 - ehi) <= a * (1 - e))
        upper = show(a * (1 - e) <= a * (1 - elo))
        return lower and upper


@theorem
def the_enclosure_endpoints_are_the_eccentricity_extremes():
    """w_lo^2 = m a (1 - e_hi^2) and w_hi^2 = m a (1 - e_lo^2) give
    w_lo^2 = m a (1 - e_hi)(1 + e_hi), likewise for hi. Hence the time enclosure rho_lo =
    w_lo^2/(m(1+e_hi)) equals a(1-e_hi) and rho_hi equals a(1-e_lo): the two-sided enclosure of
    rho_inf is the two eccentricity extremes, not a new estimate."""
    m, a = unknown("m", above=0), unknown("a", above=0)
    elo, ehi = [unknown(n) for n in ("elo", "ehi")]
    wlo2, whi2 = unknown("wlo2"), unknown("whi2")
    EX = [m == 1, a == 1, elo == 1 / 4, ehi == 1 / 2, wlo2 == 3 / 4, whi2 == 15 / 16]
    with (
        given(m > 0, a > 0, elo >= 0, ehi >= 0, ehi < 1, example=EX),
        given(wlo2 == m * a * (1 - ehi**2), whi2 == m * a * (1 - elo**2), example=EX),
    ):
        low = show(wlo2 == a * (1 - ehi) * m * (1 + ehi))
        high = show(whi2 == a * (1 - elo) * m * (1 + elo))
        return low and high


# B. The equality face, exactly.


@theorem
def the_equality_fixes_the_limit_spin_square():
    """rho_inf = d with d < a_inf gives e_inf = 1 - d/a_inf and |s_inf|^2 = m a_inf (1-e_inf^2)
    = m d(2 - d/a_inf). The face rho_inf = d is one scalar equation on the computable limit spin."""
    m, a, d, s2 = [unknown(n, above=0) for n in ("m", "a", "d", "s2")]
    e = unknown("e")
    EX = [m == 4, a == 4, d == 1, e == 3 / 4, s2 == 7]
    with (
        given(m > 0, a > 0, d > 0, d < a, example=EX),
        given(a * (1 - e) == d, s2 == m * a * (1 - e**2), example=EX),
    ):
        return show(s2 == m * d * (2 - d / a))


@theorem
def the_equality_threshold_is_fixed_by_the_masses_d_and_the_energy():
    """a_inf = m1 m2/(2|E|), so |s_inf|^2 = m d (2 - d/a_inf) = 2 m d - 2 m d^2 |E|/(m1 m2). The
    face is an algebraic equation fixed by the rational masses, d and the algebraic energy, with no
    flow limit left in it."""
    m, d = unknown("m", above=0), unknown("d", above=0)
    a, m1m2, nE = [unknown(n, above=0) for n in ("a", "m1m2", "nE")]
    EX = [m == 4, d == 1, a == 4, m1m2 == 8, nE == 1]
    with given(m > 0, d > 0, m1m2 > 0, nE > 0, example=EX), given(a == m1m2 / (2 * nE), example=EX):
        return show(m * d * (2 - d / a) == 2 * m * d - 2 * m * d**2 * nE / m1m2)


@theorem
def the_circular_limit_is_the_data_equality():
    """e_inf = 1 - d/a_inf = 1 - 2 d |E|/(m1 m2). e_inf = 0 exactly when 2 d |E| = m1 m2, so the
    circular limit is decided by the data and never by a flow limit."""
    d, nE, m1m2 = [unknown(n, above=0) for n in ("d", "nE", "m1m2")]
    e = unknown("e")
    EX = [d == 1, nE == 1, m1m2 == 2, e == 0]
    with given(m1m2 > 0, nE > 0, example=EX), given(e == 1 - 2 * d * nE / m1m2, example=EX):
        with given(2 * d * nE == m1m2, example=EX):
            forward = show(e == 0)
        with given(e == 0, example=EX):
            backward = show(2 * d * nE == m1m2)
        return forward and backward


# C. The sign of the gap is the sign of the leading averaged drift.


@theorem
def a_positive_leading_drift_forces_a_hit():
    """Gap_k = -G x_k + err with x_k > 0, G > 0, err <= eta x_k and eta < G. The gap is < 0 at
    every passage: the periapse passes below d, a hit, so the floor FAILS at this equality face."""
    G, x, eta = [unknown(n, above=0) for n in ("G", "x", "eta")]
    err = unknown("err")
    EX = [G == 2, x == 1, eta == 1, err == 1]
    with given(G > 0, x > 0, eta >= 0, eta < G, example=EX), given(err <= eta * x, example=EX):
        return show(-G * x + err < 0)


@theorem
def a_negative_leading_drift_gives_a_grazing_floor():
    """Gap_k = -G x_k + err with x_k > 0, G < 0, err >= -eta x_k and eta < -G. The gap is > 0 at
    every passage: the periapse approaches d from above and never attains it. Clearance with
    infimum d, not attained."""
    G = unknown("G")
    x = unknown("x", above=0)
    eta = unknown("eta", above=0)
    err = unknown("err")
    EX = [G == -2, x == 1, eta == 1, err == -1]
    with given(G < 0, x > 0, eta >= 0, eta < -G, example=EX), given(err >= -eta * x, example=EX):
        return show(-G * x + err > 0)


@theorem
def the_leading_coefficient_is_odd_in_the_transverse_direction():
    """The leading coefficient is G = C e sqrt(1-e^2) n_x n_y with C > 0 (J-3). A reflection of the
    outer configuration in the plane through the periapse line reverses one transverse component of
    the limit direction (n_y -> -n_y) and takes G -> -G. So the sign of G, and with it the hit /
    grazing verdict at rho_inf = d, is odd under a symmetry that fixes H1 to H5: those hypotheses
    do not decide the floor, and no argument from them alone can."""
    C = unknown("C", above=0)
    nx, ny = unknown("nx"), unknown("ny")
    EX = [C == 1, nx == 1, ny == 1]
    with given(C > 0, nx > 0, ny > 0, example=EX):
        positive = show(C * nx * ny > 0)
        reflected = show(C * nx * (-ny) < 0)
        return positive and reflected


# D. No uniform separation at the face.


@theorem
def no_uniform_separation_exists_at_the_equality_face():
    """The nonzero values |rho_inf - d| accumulate at 0 on the closure of the family: model them by
    1/n. For every rational phi > 0 there is n with 1/n < phi. So no positive phi bounds the
    nonzero gap from below, and the equality test is not decidable by any robust (enclosure)
    method without a computable separation (b4-a-admission-p2-separation-certificate, Theorem S)."""
    phi, n = unknown("phi", above=0), unknown("n", above=0)
    EX = [phi == 1, n == 2]
    with given(phi > 0, n > 0, n > 1 / phi, example=EX):
        return show(1 / n < phi)


# E. Tail arithmetic (the strict case, and the order comparison).


@theorem
def a_positive_limit_clearance_clears_the_floor_against_any_tail_error():
    """rho_inf - d = delta > 0; the tail periapse error is at most eta x with x -> 0. For eta x <
    delta the gap is > 0. This is the strict case, and it needs no sign of any drift coefficient."""
    delta, eta, x = [unknown(n, above=0) for n in ("delta", "eta", "x")]
    EX = [delta == 2, eta == 1, x == 1]
    with given(delta > 0, eta > 0, x > 0, x * eta < delta, example=EX):
        return show(delta - eta * x > 0)


@theorem
def the_tail_time_for_a_rate_K_over_t_is_two_K_over_delta():
    """K > 0, delta > 0, t >= 2K/delta give K/t <= delta/2. The tail time is a computable rational
    once K and delta are."""
    K, delta, t = [unknown(n, above=0) for n in ("K", "delta", "t")]
    EX = [K == 1, delta == 1, t == 2]
    with given(K > 0, delta > 0, t > 0, t >= 2 * K / delta, example=EX):
        return show(K / t <= delta / 2)


@theorem
def the_higher_orders_are_smaller_in_the_tail():
    """For R > 1, R^(-2) < R^(-1). The leading average R^(-3/2) dominates R^(-2) dominates the
    octupole R^(-5/2), so the first nonzero averaged coefficient sets the sign of the tail."""
    R = unknown("R")
    EX = [R == 4]
    with given(R > 1, example=EX):
        return show(R ** (-2) < R ** (-1))
