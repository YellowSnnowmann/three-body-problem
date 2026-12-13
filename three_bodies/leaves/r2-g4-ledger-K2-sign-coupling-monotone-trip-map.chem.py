"""Exact finite checks for r2-g4-ledger-K2-sign-coupling-monotone-trip-map (node M1, margin).

Joins by reading (no program checks them; they are listed in the .md, section 0):
  J-K. The coupling R_n >= k1 / u_n between the turn radius and the margin (outer Kepler
       apocentre is at least the semi-major axis), with tide correction. Hand join.
  J-C. The per-trip bound |d_n| <= C R_n^-3 of note 108, read and not rechecked.
  J-T. What the averaged trip map T0 is. The repo defines no object named T0 for the trip map.
No float is used. Iterates of the cubic map are rounded DOWN to a dyadic grid. The map
g(u) = u - K u^3 is increasing on [0, 1/(2 sqrt K)], so a rounded-down iterate is a rigorous
lower bound of the exact iterate.
"""

from fractions import Fraction as Q

from chemlean import *

K = Q(1)
GRID = 2**80


def g(u):
    return u - K * u**3


def down(u):
    return Q((u * GRID).__floor__(), GRID)


def lower_orbit(m0, n):
    """Rounded-down lower bounds psi_0..psi_n of the iterates g^k(m0)."""
    out = [m0]
    for _ in range(n):
        out.append(down(g(out[-1])))
    return out


@theorem
def one_step_polynomial_inequality_on_a_grid():
    """(1-x)^2 (1+4x) >= 1 for 0 <= x <= 1/4, i.e. (1-x)^-2 <= 1 + 4x. Grid check, x = j/1000."""
    return all((1 - x) ** 2 * (1 + 4 * x) >= 1 for x in (Q(j, 1000) for j in range(0, 251)))


@theorem
def one_step_polynomial_inequality_for_all_x():
    """x (2 - 7x + 4x^2) >= 0 on [0,1/4] since 2 - 7x + 4x^2 >= 1/2 there (it decreases)."""
    return sorry("universal x in [0,1/4]; hand proof md section 3: the quadratic is decreasing and equals 1/2 at 1/4")


@theorem
def cubic_drift_orbit_stays_above_the_rate_bound():
    """K = 1, m0 = 1/4 (K m0^2 = 1/16 <= 1/4). For n <= 3000: psi_n > 0 and
    1/psi_n^2 <= 1/m0^2 + 4 K n. Rigorous because the lower orbit is a lower bound of the exact one."""
    m0 = Q(1, 4)
    psi = lower_orbit(m0, 3000)
    return all(p > 0 and 1 / (p * p) <= 1 / (m0 * m0) + 4 * K * n for n, p in enumerate(psi))


@theorem
def induction_step_of_the_comparison_on_the_grid():
    """For m in (0, u1], u1 = 1/(2 sqrt K) = 1/2: g(m) <= u1, and g'(m) = 1 - 3 K m^2 >= 1/4 > 0.
    Checked at rational m = j/200, j = 1..100 (g increasing: g(m) <= g(m') for m <= m')."""
    pts = [Q(j, 200) for j in range(1, 101)]
    return all(g(a) <= g(b) for a, b in zip(pts, pts[1:])) and all(g(m) <= Q(1, 2) for m in pts)


@theorem
def the_extremal_orbit_lies_in_the_error_class():
    """d_n = -K u_n^3 with R_n = k1 / u_n (k1 = 1) satisfies c R^-3 <= |d_n| <= C R^-3 with
    c = C = K. Exact for the first 8 iterates (no rounding)."""
    u = Q(1, 4)
    for _ in range(8):
        d = -K * u**3
        R = 1 / u
        if not (K * R**-3 <= abs(d) <= K * R**-3):
            return False
        u = u + d
    return u > 0


@theorem
def extremal_orbit_decays_to_zero_with_the_upper_rate():
    """1/u_{n+1}^2 >= 1/u_n^2 + 2K, so u_n <= (1/u_0^2 + 2 K n)^(-1/2) -> 0. Exact for n <= 7."""
    u = Q(1, 4)
    u0 = u
    for n in range(8):
        if 1 / (u * u) < 1 / (u0 * u0) + 2 * K * n:
            return False
        u = g(u)
    return True


@theorem
def decay_to_zero_for_every_n():
    """The universal-n statements of the two rate bounds, from (1+2x) <= (1-x)^-2 <= 1+4x. Hand, md section 3."""
    return sorry("induction on n for both rate bounds from the one-step inequalities; md section 3")


@theorem
def kepler_turn_radius_bounds_margin_from_above():
    """J-K itself: outer Kepler orbit with energy -u (units GM mu = 1) has apocentre >= a = 1/(2u). Not checked.
    The tide correction O(R^-3) to u, and the equality R u in [1/2, 1], are a hand join of md section 2."""
    return sorry("R_n >= k1 / u_n with tide correction; hand join, not shown here")


@theorem
def true_map_has_the_coboundary_form():
    """NOT claimed. Whether the true drift is w(z_{n+1}) - w(z_n) + rho_n with |rho_n| <= K2 u_n^q, q > 3.
    Standard first order averaging gives it with q = 6, but the compact segment between trips is not
    covered by it. Open. See md section 5."""
    return sorry("coboundary form of the true drift across the compact segment; deliberately open")
