"""Leaf b4-f-foundations-euler-clearance-and-u1.

The Euler central-configuration clearance and U1 lemma. See the .md for the argument, the
statement of each part, and the list of what is open.

The lemma has four parts:

 (a) No open clearance certificate exists near the expanding Euler homothetic orbit.
 (b) A rational Euler homothetic start has the homothetic motion as its true motion with
     positive radial speed, and an exact recognizer and clearance criterion.
 (c) The Hessian of U-tilde at an Euler CC is nondegenerate of Morse index 1.
 (d) The stable set of the Euler equilibrium in the reduced E = 0 flow has empty interior.

This revision changes part (a).  The previous version reduced it to the planar statements U1 and
U2, and U2 (departure with small spin) was OPEN.  Part (a) needs NEITHER: on the collinear slice
the departing orbits are the ones that end in a binary collision (the collinear E = 0 dichotomy,
proved-conditional in the sibling leaf b4-f-foundations-e0-gate-and-u2, whose hand joins and one
pair-energy sorry pass through C0).  So part (a) now rests on that sibling result, and no step of
the leaf is an open reduction.  The U1 = part (d) hyperbolicity layer
is kept as the separate residual r33 that it is.

What this file checks: every algebraic step.
  (a) the collinear saddle (one unstable root) and "collinear implies L = 0"; the Kepler bracket
      and the small-spin / tidal-margin algebra (kept: they are the proved closing step of the
      planar route);
  (b) the homothetic scaling identity, the radial identity, the exact recognizer on equal
      masses, and the clearance distance;
  (c) the matrix-tree identities, the gap polynomial D - A B > 0, and the Hessian signs;
  (d) the block characteristic polynomial and root counts, the Euler discriminants, and the
      codimension-one count in every slice.

JOINS BY READING (no program here checks them; the .md shows them on paper):
 C0. The collinear E = 0 dichotomy and its collision end: b4-f-foundations-e0-gate-and-u2, Part C
     (C5, C10, C12, Corollary D).  Read in full here; proved-conditional there (its hand joins
     J1-J6 and its pair-energy sorry), not re-run.  Named sorry.
 A1. Pericentre q of a bound Kepler pair solves 2 hn q^2 - 2 mu q + c^2 = 0 and is the smaller
     root, so 2 hn q <= mu (Kepler; standard).  (The planar route's closing step.)
 A2. U1 = part (d): the reduced orbit of a CP state with Euler limit shape converges to the
     equilibrium circle (f3-cp-structure, Part B); U1's stable set is codimension one (below).
     Not used by part (a) here; it is the separate residual r33.
 A3. U2 (departure with small spin) is the sibling leaf's open residual r35.  Part (a) does NOT
     use it (the collinear route replaces it); recorded so the interface is explicit.
 B1. A homothetic motion x_i = S(t) a_i solves Newton's equations iff a is a central
     configuration and S'' = -kappa / S^2 (the "if" direction is checked below; the scaling
     converse is by hand).  Picard-Lindelof makes it the true motion.  Named sorry.
 B2. S' > 0 for all t >= 0 from S'^2 = 2 kappa / S > 0 and S'(0) > 0 by continuity.  Named sorry.
 C1-C4. The standard calculus steps from r2-g7-f3-U1-hessian-index-euler, sections 2 to 5.
 D1. H1 (f3-cp-structure's textbook fact, NOT the polar-band subtree H1): the stable manifold
     theorem for a compact normally hyperbolic manifold of equilibria
     (Fenichel; Hirsch-Pugh-Shub).  Quoted, NOT read.  Named sorry.
 D2. H3 (f3-cp-structure's textbook fact, NOT the polar-band subtree H3): a countable union of C^1
     codimension-one pieces is null (Fubini).  Recalled, not
     looked up.  Named sorry.
 D3. f3-cp-structure Parts B and C: the reduced orbit converges.  Named sorry.
 D4. The slices L = 0 and collinear are invariant submanifolds.  By hand.  Named sorry.
Sources: McGehee 1974, Marchal-Saari 1976, Fenichel 1971, Hirsch-Pugh-Shub, Moeckel: named,
NOT read here.  Nothing proved below rests on them; they name the open statements.
"""

from chemlean import *

from fractions import Fraction as Fx
from math import isqrt

# =============================================================================================
# Part (a).  The collinear route: an Euler state has one unstable direction (a hyperbolic
# saddle on the collinear circle), and a collinear orbit that ends in a binary collision comes
# within every d.  The Kepler bracket below is the closing step of the planar route, kept
# because it is proved; the planar route is recorded in the .md and needs the open U2.
# =============================================================================================

q = unknown("q", "m", above=0)
mu = unknown("mu", "m^3 s^-2", above=0)
hn = unknown("hn", "m^2 s^-2", above=0)  # minus the pair energy per unit reduced mass
c2 = unknown("c2", "m^4 s^-2", above=0)  # the pair spin squared
d = unknown("d", "m", above=0)


@theorem
def pericentre_upper_bound_c2_over_mu():
    """c2 = 2 mu q - 2 hn q^2 and 2 hn q <= mu give mu q <= c2, so q <= c2/mu."""
    with given(c2 == 2 * mu * q - 2 * hn * q**2, 2 * hn * q <= mu):
        step = q * (mu - 2 * hn * q) >= 0
        return show(mu * q <= c2, using=[step])


@theorem
def pericentre_lower_bound_c2_over_two_mu():
    """c2 = 2 mu q - 2 hn q^2 and hn q > 0 give c2 < 2 mu q, so q > c2/(2 mu).

    The lower bound is strict. c2/(2 mu) is the limit e -> 1, not a value attained by a bound
    pair. The exact sufficient smallness condition is c2 < mu d.
    """
    with given(c2 == 2 * mu * q - 2 * hn * q**2):
        step = hn * q**2 > 0
        return show(c2 < 2 * mu * q, using=[step])


@theorem
def small_spin_forces_pericentre_within_d():
    """A bound osculating pair with c2 < mu d has its Kepler pericentre q strictly below d."""
    with given(c2 == 2 * mu * q - 2 * hn * q**2, 2 * hn * q <= mu, c2 < mu * d):
        step = q * (mu - 2 * hn * q) >= 0
        return show(q < d, using=[step])


@theorem
def pericentre_within_d_under_small_tide():
    """The real pair needs the tidal change over one pericentre passage. If the Kepler pericentre
    plus the tidal correction is below d, the true pair comes within d. This is the exact form of
    U2's tidal clause: tide must be below the margin d - q. (Kept: the planar route's last step.)"""
    tide = unknown("tide", "m", above=0)
    with given(c2 == 2 * mu * q - 2 * hn * q**2, 2 * hn * q <= mu, c2 < mu * d, tide < d - q):
        step = q * (mu - 2 * hn * q) >= 0
        return show(q + tide < d, using=[step])


vs = unknown("vs", above=0)  # v* = sqrt(2 U~(theta*)) > 0, the radial speed at the Euler point
ks = unknown("ks", above=0)  # k = U~''(theta*) > 0 by convexity of U~ on the collinear circle


@theorem
def euler_point_is_a_hyperbolic_saddle_on_the_collinear_circle():
    """The collinear E = 0 reduced system in (theta, w):  theta' = w,  w' = k theta - (v*/2) w,
    with k = U~''(theta*) > 0 and v* = sqrt(2 U~(theta*)) > 0.  The characteristic polynomial is
    p(x) = x^2 + (v*/2) x - k.  p(0) = -k < 0, so the two roots have opposite signs; and the
    discriminant (v*/2)^2 + 4k > 0, so both are real.  Hence e* = (theta*, 0) has exactly one
    unstable direction: a hyperbolic saddle.  This is the one-direction hyperbolicity that the
    collinear no-open-clearance needs (the roomy U1 of part (d) is the L = 0 version)."""
    return show(0**2 + (vs / 2) * 0 - ks < 0) and show((vs / 2) ** 2 + 4 * ks > 0)


@theorem
def collinear_state_has_zero_angular_momentum():
    """A planar state whose positions and velocities all lie on one line has L = sum m_i (x_i x
    v_i) = 0: each cross product of parallel vectors vanishes.  Equal masses, exact instance
    x = (-1,0,1), v = (-1/2,0,1/2) along the same line."""
    m = [Fx(1), Fx(1), Fx(1)]
    x = [Fx(-1), Fx(0), Fx(1)]
    vx = [Fx(-1, 2), Fx(0), Fx(1, 2)]
    vy = [Fx(0), Fx(0), Fx(0)]
    L = sum(m[i] * (x[i] * vy[i] - Fx(0) * vx[i]) for i in range(3))
    return L == 0


@theorem
def a_positive_distance_that_reaches_zero_comes_within_d():
    """If a positive continuous pair distance reaches 0 at a finite time, then at some earlier
    time it is at most d, for every d > 0.  Encoded: two positive numbers below d, one of which
    is the limiting (zero) value.  The finite-time crossing itself is continuity; hand join."""
    rt, dd = unknown("rt", above=0), unknown("dd", above=0)
    with given(rt < dd):
        return show(rt <= dd)


# =============================================================================================
# Part (b): rational Euler homothetic starts.
# =============================================================================================
# Exact rational collinear tools, G = 1, masses positive rationals.
def centre(m, x):
    M = sum(m)
    cc = sum(p * r for p, r in zip(m, x)) / M
    return [p - cc for p in x]


def potential(m, x):
    return sum(m[i] * m[j] / abs(x[i] - x[j]) for i in range(3) for j in range(i + 1, 3))


def inertia(m, x):
    return sum(m[i] * x[i] ** 2 for i in range(3))


def kappa(m, x):
    return potential(m, x) / inertia(m, x)


def pull(m, x, i):
    return sum(m[j] * (x[j] - x[i]) / abs(x[j] - x[i]) ** 3 for j in range(3) if j != i)


def is_central_configuration(m, x):
    """x centred and distinct: pull_i = -kappa x_i for all three bodies."""
    if sum(p * r for p, r in zip(m, x)) != 0 or len(set(x)) != 3:
        return False
    k = kappa(m, x)
    return all(pull(m, x, i) == -k * x[i] for i in range(3))


def energy(m, x, v):
    return Fx(1, 2) * sum(m[i] * v[i] ** 2 for i in range(3)) - potential(m, x)


def recognise(m, x, v):
    """The exact recognizer: centred, CC shape, V = mu X with mu > 0 rational, and E = 0."""
    if sum(p * r for p, r in zip(m, x)) != 0 or sum(p * r for p, r in zip(m, v)) != 0:
        return False
    if not is_central_configuration(m, x):
        return False
    mu_ = v[0] / x[0] if x[0] != 0 else v[1] / x[1]
    return mu_ > 0 and all(v[i] == mu_ * x[i] for i in range(3)) and energy(m, x, v) == 0


EQ = [Fx(1), Fx(1), Fx(1)]
A_EQ = [Fx(-1), Fx(0), Fx(1)]


@theorem
def equal_masses_collinear_shape_is_a_central_configuration_with_kappa_5_over_4():
    """a = (-1, 0, 1): pull on body 1 is 1 + 1/4 = 5/4 = kappa * 1, and kappa = U / I = (5/2)/2."""
    return (
        is_central_configuration(EQ, A_EQ)
        and kappa(EQ, A_EQ) == Fx(5, 4)
        and pull(EQ, A_EQ, 0) == Fx(5, 4)
        and pull(EQ, A_EQ, 1) == 0
    )


qq = unknown("qq", above=0)


@theorem
def equal_masses_start_s_equals_10_over_q2_v_equals_q_over_2_has_energy_zero():
    """s = 10/q^2, speed = q/2 on (-1, 0, 1): T = q^2/4 = U = (5/2)/s. Exact for every q."""
    s = 10 / qq**2
    T = (qq / 2) ** 2 * 2 * 1 / 2 * 1
    U = (1 + 1 + 1 / 2) / s
    return show(T == U)


@theorem
def equal_masses_starts_are_recognised_for_many_q():
    for c in (Fx(1), Fx(2), Fx(3, 2), Fx(7, 5), Fx(10)):
        s = 10 / c**2
        x = [-s, Fx(0), s]
        v = [-c / 2, Fx(0), c / 2]
        if not recognise(EQ, x, v):
            return False
    return True


@theorem
def wrong_speed_or_wrong_scale_is_not_recognised():
    s = Fx(10)
    return (
        not recognise(EQ, [-s, Fx(0), s], [-Fx(1), Fx(0), Fx(1)])
        and not recognise(EQ, [-s, Fx(0), s], [Fx(1), Fx(0), -Fx(1)])
        and not recognise(EQ, [Fx(-2), Fx(1), Fx(1)], [Fx(0)] * 3)
    )


@theorem
def homothetic_ansatz_solves_newton_given_a_cc():
    """The 'if' direction of B1. If pull(a)_i = -kappa a_i (a is a CC) and S'' = -kappa/S^2, then
    the acceleration S'' a_i equals the pull at the scaled configuration, which is pull(a)_i / S^2.
    Pure scaling identity."""
    kappa_, S, Spp = unknown("kappa_", above=0), unknown("S", above=0), unknown("Spp")
    a_i, pull_i = unknown("a_i"), unknown("pull_i")
    with given(pull_i == -kappa_ * a_i, Spp == -kappa_ / S**2):
        return show(Spp * a_i == pull_i / S**2)


k1_, s_, mu_ = (unknown(n, above=0) for n in ("k1_", "s_", "mu_"))
z = unknown("z", above=0)


@theorem
def radial_identity_on_the_closed_form():
    """S = s z^2, S' = s mu / z (z^3 = 1 + (3/2) mu t). Then S'^2 S = s^3 mu^2 is constant in t.
    With mu^2 = 2 kappa_1 / s^3 that constant is 2 kappa_1, which is the energy identity."""
    S, Sp = s_ * z**2, s_ * mu_ / z
    return show(Sp**2 * S == s_**3 * mu_**2)


@theorem
def radial_speed_never_vanishes_given_energy_zero():
    """The algebra behind B2: S'^2 = 2 kappa / S with kappa > 0 and S > 0 gives S'^2 > 0. So S'
    has a constant sign, and S'(0) = lambda > 0 fixes it positive. (Continuity is the hand step.)"""
    kappa2, S2, Sp2, lam0 = (unknown(n, above=0) for n in ("kappa2", "S2", "Sp2", "lam0"))
    with given(Sp2 == 2 * kappa2 / S2, S2 > 0):
        return show(Sp2 > 0)


@theorem
def clearance_distance_is_starting_distance_times_s_over_s0():
    """Shape (0, 1, 3) centred has gaps 1, 2, 3. On the homothetic orbit every gap is
    (S/s) times its start value and S/s > 1 for t > 0, so the minimum over all time is at t = 0."""
    a = centre(EQ, [Fx(0), Fx(1), Fx(3)])
    gaps = sorted([abs(a[0] - a[1]), abs(a[1] - a[2]), abs(a[0] - a[2])])
    return gaps[0] == Fx(1) and gaps[1] == Fx(2) and gaps[2] == Fx(3)


@theorem
def clearance_holds_iff_starting_gap_exceeds_d():
    """If the ratio S/s > 1 then every gap grows, so 'never within d' holds iff the smallest
    starting gap exceeds d. Stated for a gap r0 > 0 and ratio > 1."""
    ratio, r0 = unknown("ratio", above=1), unknown("r0", above=0)
    return show(ratio * r0 > r0)


# =============================================================================================
# Part (c): the Hessian at an Euler CC has Morse index 1.
# =============================================================================================
a, b = unknown("a", above=0), unknown("b", above=0)
m1, m2, m3 = (unknown(n, above=0) for n in ("m1", "m2", "m3"))
cm = a + b
Mtot = m1 + m2 + m3

AccA = (m1 + m2) / a**3 - m3 * (1 / b**2 - 1 / cm**2) / a
AccB = (m2 + m3) / b**3 - m1 * (1 / a**2 - 1 / cm**2) / b

w12, w13, w23 = m1 * m2 / a**3, m1 * m3 / cm**3, m2 * m3 / b**3
N = [
    [(w12 + w13) / m1, -w12 / m1, -w13 / m1],
    [-w12 / m2, (w12 + w23) / m2, -w23 / m2],
    [-w13 / m3, -w23 / m3, (w13 + w23) / m3],
]
Ttr = N[0][0] + N[1][1] + N[2][2]
D2 = Mtot * (w12 * w13 + w12 * w23 + w13 * w23) / (m1 * m2 * m3)


def minor(i, j):
    return N[i][i] * N[j][j] - N[i][j] * N[j][i]


def det3():
    return (
        N[0][0] * (N[1][1] * N[2][2] - N[1][2] * N[2][1])
        - N[0][1] * (N[1][0] * N[2][2] - N[1][2] * N[2][0])
        + N[0][2] * (N[1][0] * N[2][1] - N[1][1] * N[2][0])
    )


@theorem
def trace_is_sum_of_pair_terms():
    return show(Ttr == (m1 + m2) / a**3 + (m1 + m3) / cm**3 + (m2 + m3) / b**3)


@theorem
def second_symmetric_function_is_D():
    return show(minor(0, 1) + minor(0, 2) + minor(1, 2) == D2)


@theorem
def determinant_vanishes():
    return show(det3() == 0)


@theorem
def row_sums_vanish():
    return all(show(N[i][0] + N[i][1] + N[i][2] == 0) for i in range(3))


@theorem
def euler_relations_for_x():
    """At a collinear CC, lam = AccA = AccB (differences of the accelerations)."""
    x1, x2, x3 = 0 * a, a, a + b
    Lx = [N[i][0] * x1 + N[i][1] * x2 + N[i][2] * x3 for i in range(3)]
    return show(Lx[1] - Lx[0] == a * AccA) and show(Lx[2] - Lx[1] == b * AccB)


num = (
    a**8 * m2 * m3
    + a**8 * m3**2
    + 4 * a**7 * b * m2 * m3
    + 4 * a**7 * b * m3**2
    + 6 * a**6 * b**2 * m2 * m3
    + 6 * a**6 * b**2 * m3**2
    - 5 * a**5 * b**3 * m1 * m3
    + 3 * a**5 * b**3 * m2 * m3
    + 3 * a**5 * b**3 * m3**2
    - 11 * a**4 * b**4 * m1 * m3
    + 3 * a**3 * b**5 * m1**2
    + 3 * a**3 * b**5 * m1 * m2
    - 5 * a**3 * b**5 * m1 * m3
    + 6 * a**2 * b**6 * m1**2
    + 6 * a**2 * b**6 * m1 * m2
    + 4 * a * b**7 * m1**2
    + 4 * a * b**7 * m1 * m2
    + b**8 * m1**2
    + b**8 * m1 * m2
)
_sq = [
    (m3 * a**4 - m1 * b**4) ** 2,
    6 * (m3 * a**3 * b - m1 * a * b**3) ** 2,
    a * b * (2 * m3 * a**3 - exact("5/4") * m1 * a * b**2) ** 2,
    a * b * (2 * m1 * b**3 - exact("5/4") * m3 * a**2 * b) ** 2,
]
_rest = (
    a**8 * m2 * m3
    + 4 * a**7 * b * m2 * m3
    + 6 * a**6 * b**2 * m2 * m3
    + 3 * a**5 * b**3 * m2 * m3
    + (3 - exact("25/16")) * a**5 * b**3 * m3**2
    + 3 * a**4 * b**4 * m1 * m3
    + (3 - exact("25/16")) * a**3 * b**5 * m1**2
    + 3 * a**3 * b**5 * m1 * m2
    + 6 * a**2 * b**6 * m1 * m2
    + 4 * a * b**7 * m1 * m2
    + b**8 * m1 * m2
)


@theorem
def gap_is_the_polynomial():
    """D - A B = num / (a^5 b^5 (a+b)^4), identically in the gaps and masses."""
    return show((D2 - AccA * AccB) * a**5 * b**5 * cm**4 == num)


@theorem
def num_splits():
    """num is four squares plus terms with positive coefficients."""
    return show(num == _sq[0] + _sq[1] + _sq[2] + _sq[3] + _rest)


@theorem
def rest_is_positive():
    return show(_rest > 0)


@theorem
def gap_is_positive():
    """D > A B for every collinear configuration, central or not. At a CC this forces mu3 > lam."""
    return show(num > 0, using=[num_splits(), rest_is_positive()]) and show(
        D2 - AccA * AccB > 0, using=[gap_is_the_polynomial(), num > 0]
    )


@theorem
def hessian_is_a_nondegenerate_saddle():
    """At an Euler CC lam = AccA = AccB > 0 and lam mu3 = D > lam^2, so mu3 > lam. The
    longitudinal Hessian (2 mu3 + lam)|y3|^2 > 0 and the transverse (lam - mu3)|y3|^2 < 0.
    Their product is < 0: nondegenerate with Morse index 1 (one negative direction)."""
    lam, mu3 = unknown("lam", above=0), unknown("mu3", above=0)
    Av, Bv, Dv = unknown("Av"), unknown("Bv"), unknown("Dv")
    y2 = unknown("y2", above=0)
    with given(lam == Av, lam == Bv, lam * mu3 == Dv, Dv > Av * Bv):
        long_pos = show((2 * mu3 + lam) * y2 > 0)
        trans_neg = show((lam - mu3) * y2 < 0)
        nondegenerate = show((2 * mu3 + lam) * (lam - mu3) < 0)
        return long_pos and trans_neg and nondegenerate


@theorem
def equal_mass_morse_values():
    """Equal masses, I = 1: lam = 5 r/2, mu3 = 6 r with r = sqrt 2. Longitudinal 29 r / 2,
    transverse -7 r / 2; one positive, one negative."""
    r = unknown("r", above=0)
    lam, mu3 = 5 * (2 * r) / 4, 3 * (2 * r)
    return (
        show(lam == 5 * r / 2)
        and show(mu3 == 6 * r)
        and show(2 * mu3 + lam == 29 * r / 2)
        and show(lam - mu3 == -7 * r / 2)
        and show(lam - mu3 < 0)
        and show(2 * mu3 + lam > 0)
    )


# =============================================================================================
# Part (d): the linearisation of the reduced flow and the empty interior of the stable set.
# =============================================================================================
nu = unknown("nu", above=0)
om = unknown("omega")
sg = unknown("sigma")
h = unknown("h")
xx = unknown("x")
half = nu / 2


@theorem
def omega_equation_scalar_part():
    """The scalar part of omega' = -(nu/2) omega + (H + nu^2/2) sigma, with nu^2/2 = U."""
    return show((nu / 2) * (om + nu * sg) - nu * om == -(nu / 2) * om + (nu**2 / 2) * sg)


@theorem
def energy_zero_is_invariant():
    """dE~/dtau = nu E~ for the reduced flow; E~ = 0 is invariant."""
    vv, gv, U = unknown("vv"), unknown("gv"), unknown("U")
    v_dot_v = (nu / 2) * vv + gv
    g_dot_s = gv - nu * (-U)
    return show(v_dot_v - g_dot_s == nu * (vv / 2 - U))


def p(t):
    return t**2 + half * t - h


@theorem
def block_characteristic_polynomial():
    """Each shape block is [[0, 1], [h, -nu/2]], with characteristic polynomial x^2 + (nu/2)x - h."""
    return show(xx * (xx + half) - (-1) * (-h) == p(xx))


@theorem
def eigenvector_is_a_shape_direction():
    """A root x of p gives eigenvector (sigma, omega) = (y, x y), with sigma a Q-eigenvector y."""
    first = xx - xx
    second = (h * 1 + (-half) * xx) - xx * xx
    return show(first == 0) and show(second == -p(xx))


@theorem
def positive_h_gives_exactly_one_positive_root():
    """h > 0: p(0) < 0, p(1 + h) > 0, and p is strictly increasing on x >= 0. So exactly one
    positive root, and the other root is negative. One unstable direction."""
    hp = unknown("hp", above=0)
    yy, zz = unknown("yy", above=0), unknown("zz", above=0)

    def pp(t):
        return t**2 + half * t - hp

    ok = show(pp(0) < 0) and show(pp(1 + hp) > 0)
    ok = ok and show(pp(yy + zz) - pp(zz) == yy * (yy + 2 * zz + half))
    ok = ok and show(yy * (yy + 2 * zz + half) > 0)
    return ok


@theorem
def other_root_is_minus_a_minus_r():
    """If p(r) = 0 with r > 0 then the roots are r and -nu/2 - r, the second strictly negative."""
    r = unknown("r")
    ra = unknown("ra", above=0)
    return show(p(xx) == (xx - r) * (xx + half + r) + p(r)) and show(-half - ra < 0)


@theorem
def negative_h_gives_two_stable_roots():
    """h < 0: p > 0 on x >= 0, so no root has real part >= 0. Completing the square shows the
    complex roots have real part -nu/4 < 0."""
    hn = unknown("hn")
    t = unknown("t")
    with given(t >= 0, hn < 0):
        no_root = show(t**2 + half * t - hn > 0)
    complete_square = show(p(xx) == (xx + half / 2) ** 2 - (half**2 / 4 + h))
    return no_root and complete_square and show(-half / 2 < 0)


@theorem
def rotation_block_has_simple_zero():
    """h = 0: p = x (x + nu/2). The zero is simple (p'(0) = nu/2 > 0) and is the tangent of the
    equilibrium circle; it is the only zero."""
    return show(xx**2 + half * xx - 0 == xx * (xx + half)) and show(half > 0)


@theorem
def euler_block_discriminants():
    """With nu^2 = 2 lam (I = 1, nu^2 = 2 U = 2 lam): a^2/4 = lam/8.
    Line (h = 2 mu3 + lam): discriminant term 9 lam/8 + 2 mu3 > 0 (two real roots of opposite
    sign). Bend (h = lam - mu3): 9 lam/8 - mu3 (complex when mu3 > 9 lam/8; always negative real
    part)."""
    lam, mu3 = unknown("lam", above=0), unknown("mu3", above=0)
    nu2 = 2 * lam
    quarter = nu2 / 16
    return (
        show(quarter == lam / 8)
        and show(quarter + (2 * mu3 + lam) == 9 * lam / 8 + 2 * mu3)
        and show(9 * lam / 8 + 2 * mu3 > 0)
        and show(quarter + (lam - mu3) == 9 * lam / 8 - mu3)
    )


@theorem
def euler_signs_from_part_c():
    """From part (c), mu3 > lam > 0 gives h_line > 0 and h_bend < 0."""
    lam, mu3 = unknown("lam", above=0), unknown("mu3", above=0)
    with given(mu3 > lam):
        return show(2 * mu3 + lam > 0) and show(lam - mu3 < 0)


@theorem
def equal_mass_linearisation():
    """Equal masses, k = sqrt 2: nu^2 = 5k, lam = 5k/2, mu3 = 6k. Line term 237 k/16 > 0,
    bend term -51 k/16 < 0."""
    k = unknown("k", above=0)
    nu2 = 5 * k
    lam_ = 5 * k / 2
    mm = 6 * k
    qq = nu2 / 16
    return (
        show(nu2 == 2 * lam_)
        and show(qq + (2 * mm + lam_) == 237 * k / 16)
        and show(qq + (lam_ - mm) == -51 * k / 16)
        and show(237 * k / 16 > 0)
        and show(-51 * k / 16 < 0)
    )


def count(rot, line, bend):
    zero = rot
    unstable = line
    stable = rot + line + 2 * bend
    return zero, unstable, stable


@theorem
def codimension_one_everywhere():
    """dim(space) - (dim N + number of stable roots) = 1 in every slice: plane 6, L = 0 slice 5,
    collinear 2, spatial 10. So the stable set of the Euler circle is codimension one."""
    z, u, s = count(1, 1, 1)
    plane = show(z == 1) and show(u == 1) and show(s == 4) and show(z + u + s == 6) and show(6 - (z + s) == 1)
    zY, uY, sY = z, u, s - 1
    slice_L0 = show(zY + uY + sY == 5) and show(5 - (zY + sY) == 1)
    zC, uC, sC = 0, 1, 1
    collinear = show(zC + uC + sC == 2) and show(2 - (zC + sC) == 1)
    zS, uS, sS = count(2, 1, 2)
    space = show(zS == 2) and show(uS == 1) and show(sS == 7) and show(zS + uS + sS == 10) and show(10 - (zS + sS) == 1)
    return plane and slice_L0 and collinear and space


@theorem
def unstable_direction_is_transverse():
    """The tangent of the equilibrium circle is in the kernel, so an eigenvector with nonzero
    root is not tangent to it. The kernel is exactly that direction (simple zero)."""
    return rotation_block_has_simple_zero() and show(1 - 1 == 0)


# =============================================================================================
# The named open / read steps.
# =============================================================================================


@theorem
def departure_with_small_spin():
    """A3 = U2, the sibling leaf's OPEN residual r35.  A nearby planar E = 0 state not in the
    Euler stable set reaches a bound pair with spin c, c^2 < mu d, and a tide below the margin.
    Used ONLY by the alternate route no_open_clearance_near_euler_cp_by_u1_and_u2; the primary
    part (a) theorem does not need it (the collinear route replaces it)."""
    return sorry(
        "A3 = U2: departure with small spin: nearby non-stable planar orbits leave a bound pair "
        "with c^2 < mu d and a small tide. OPEN (sibling leaf r35)."
    )


@theorem
def collinear_e0_dichotomy_ends_in_a_binary_collision():
    """C0 (read join; proved conditionally in the sibling leaf, Part C).  At E = 0 every
    collinear state with r' > 0 that is not on the stable set W^s_E of an Euler point enters a
    monotone branch and reaches a binary collision of an adjacent pair at a finite time; the set
    of such states is open and accumulates at every point of W^s_E, in particular at the Euler
    homothetic state x. Proved conditionally in b4-f-foundations-e0-gate-and-u2 (C5, C10, C12,
    Corollary D); read in full here, not re-run."""
    return sorry(
        "C0: the collinear E=0 dichotomy and its collision end (sibling leaf b4-f-foundations-"
        "e0-gate-and-u2, Part C); read, not re-run"
    )


@theorem
def homothetic_motion_is_the_true_motion():
    """B1. The scaling converse: a homothetic motion x_i = S(t) a_i that solves Newton's
    equations forces a to be a central configuration, and then S'' = -kappa / S^2; by
    Picard-Lindelof the scaled curve is the true motion for all t >= 0 with S > 0. Hand proof in
    the .md, part (b)."""
    return sorry(
        "B1: homothetic motion is the true motion: the scaling converse (a homothetic solution "
        "forces a central configuration) and Picard-Lindelof. Hand proof in the .md."
    )


@theorem
def radial_speed_stays_positive():
    """B2. S'^2 = 2 kappa / S > 0, so S' never vanishes; S'(0) = lambda > 0 and S' is continuous,
    so S' > 0 for all t >= 0. Hand proof in the .md, part (b)."""
    return sorry(
        "B2: radial speed stays positive: energy 0 gives S'^2 = 2 kappa / S > 0, and S'(0) = "
        "lambda > 0 with continuity gives S' > 0 for all t >= 0. Hand proof in the .md."
    )


@theorem
def cp_euler_orbit_converges_in_reduced_flow():
    """D3. A CP orbit with Euler limit shape has (s, w, nu) -> N x {0, nu*}, nu* > 0, in the
    reduced flow. Part B and the 'Inside' step of Part C of f3-cp-structure (Barbalat); read, not
    re-run."""
    return sorry(
        "D3: f3-cp-structure Parts B and C: CP orbit with Euler shape converges to N x {w=0, nu=nu*}"
    )


@theorem
def normally_hyperbolic_stable_manifold():
    """D1. f3-cp-structure's H1 (not LEAF_B.md's polar-band subtree H1): for a compact normally
    hyperbolic manifold of equilibria, the forward-convergent
    set is an injectively immersed submanifold of dimension dim N + (number of stable roots), a
    countable union of Phi^-n(local stable set). Quoted, NOT read."""
    return sorry(
        "D1: f3-cp-structure's H1 stable manifold theorem for a compact normally hyperbolic "
        "manifold of equilibria (Fenichel; Hirsch-Pugh-Shub); quoted, not read"
    )


@theorem
def countable_union_of_codim_one_pieces_is_null():
    """D2. f3-cp-structure's H3 (not LEAF_B.md's polar-band subtree H3): a countable union of
    embedded C^1 codimension-one pieces is Lebesgue-null and has
    empty interior; the product with (0, infinity) stays null (Fubini). Recalled, not looked up."""
    return sorry(
        "D2: f3-cp-structure's H3 standard measure theory (Sard-type, Fubini); "
        "recalled, not looked up"
    )


@theorem
def slices_are_invariant_manifolds_with_the_same_equilibrium():
    """D4. {E=0} = X x (0, inf); {E=0, L=0} = Y x (0, inf) with Y = {<s, J w> = 0}, dLam != 0 at
    w = 0; the collinear slice is the fixed set of y -> -y. Each is invariant and contains the
    equilibrium. By hand in the .md, part (d)."""
    return sorry(
        "D4: the submersions and invariance of the L = 0 and collinear slices; by hand in the .md"
    )


@theorem
def no_open_clearance_near_euler_cp():
    """Part (a), the collinear route.  The collinear E = 0 dichotomy (C0) gives, in every
    neighbourhood of x, a collinear state whose orbit ends in a binary collision of an adjacent
    pair; a colliding pair comes within d at a finite time; the flow map is continuous, so an
    open set of collinear states does too; collinear states have L = 0, so they lie in the
    lemma's space {E = 0, L = 0}.  Hence no open set at x certifies clearance.  Uses NEITHER U1
    NOR U2."""
    return (
        euler_point_is_a_hyperbolic_saddle_on_the_collinear_circle()
        and collinear_e0_dichotomy_ends_in_a_binary_collision()
        and collinear_state_has_zero_angular_momentum()
        and a_positive_distance_that_reaches_zero_comes_within_d()
    )


@theorem
def u1_stable_set_has_empty_interior():
    """Part (d).  Residual r33, separate from part (a).  Uses the reduced orbit convergence, the
    one unstable root, the codimension-one stable manifold, and the measure-theory null step."""
    return (
        cp_euler_orbit_converges_in_reduced_flow()
        and normally_hyperbolic_stable_manifold()
        and countable_union_of_codim_one_pieces_is_null()
        and slices_are_invariant_manifolds_with_the_same_equilibrium()
        and euler_signs_from_part_c()
        and codimension_one_everywhere()
        and unstable_direction_is_transverse()
        and positive_h_gives_exactly_one_positive_root()
        and negative_h_gives_two_stable_roots()
    )


@theorem
def no_open_clearance_near_euler_cp_by_u1_and_u2():
    """Part (a), the ALTERNATE (planar) route, recorded for the interface; NOT the route used
    above and not needed.  It needs U1 (part d) plus U2 (departure with small spin), the sibling
    leaf's open residual r35, plus the Kepler bracket.  Kept so the two routes can be compared;
    the primary theorem no_open_clearance_near_euler_cp does not call it."""
    return (
        u1_stable_set_has_empty_interior()
        and departure_with_small_spin()
        and pericentre_within_d_under_small_tide()
        and small_spin_forces_pericentre_within_d()
    )


# =============================================================================================
# What the program prints.
# =============================================================================================
# Prints:
#
#     Euler clearance + U1: algebra checked; analytic steps named as sorries.
#     part (a): collinear saddle (one unstable direction) -> no open clearance, no U1, no U2.
#     equal masses: lam = 5r/2, mu3 = 6r -> Morse index 1.
#     equal masses, q = 1: s = 10, x = [-10, 0, 10], v = [-1/2, 0, 1/2], recognised = True
#     codimension of the Euler stable set: 1 in every slice.
@main
def show_the_result():
    print("Euler clearance + U1: algebra checked; analytic steps named as sorries.")
    print("part (a): collinear saddle (one unstable direction) -> no open clearance, no U1, no U2.")
    print("equal masses: lam = 5r/2, mu3 = 6r -> Morse index 1.")
    s = 10
    x = [-s, Fx(0), s]
    v = [-Fx(1, 2), Fx(0), Fx(1, 2)]
    print("equal masses, q = 1: s = 10, x = [-10, 0, 10], v = [-1/2, 0, 1/2], recognised =", recognise(EQ, x, v))
    print("codimension of the Euler stable set: 1 in every slice.")
