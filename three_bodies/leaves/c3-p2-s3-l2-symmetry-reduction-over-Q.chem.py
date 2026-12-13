"""Exact algebra behind c3-p2-s3-l2-symmetry-reduction-over-Q.md (planar case).

Setting: reduced planar state x = (q, Y, u, V), four complex numbers (Jacobi positions and
velocities, centre of mass at rest). G = rotations (z -> g z, |g| = 1) and scaling
(positions -> mu^2 z, velocities -> z / mu, mu > 0). N = |Y|^2, W = V conj(Y), T = u conj(Y).

Checked here, as identities on unknowns:
  - rotation leaves N, Y.V, Y x V (the real and imaginary parts of W) and the same for T fixed;
  - scaling sends N -> mu^4 N and W -> mu W, so W^4 / N is fixed (weight zero);
  - every weight-zero monomial has even degree in the velocities, so it cannot see V -> -V;
    the sign of Y.V is the only thing that tells x from its time reversal;
  - a rational orbit mate has rational mu (mu = mu^4 / mu^3) and rational g;
  - the section family of a rotation orbit is a circle (an algebraic arc).
Checked here on one exact rational state (evidence, not proof): the 37 invariants are
unchanged by a rational rotation and a rational scaling, and by V -> -V, u -> -u together.
Dimension count: 8 - 1 - 2 = 5.

NOT checked (named sorries): AN (analyticity of Sigma); that K is semialgebraic; scale
covariance of v*; that Sigma/G injects by pi; the count of rational mates; the spatial case.
No float is used. No outside source was needed by the program.
"""

from fractions import Fraction as Q  # F is fluorine in chemlean
from itertools import combinations_with_replacement
from math import prod

from chemlean import *


@theorem
def rotation_fixes_dot_and_cross_of_two_vectors():
    """With c^2 + s^2 = 1, rotating both vectors fixes a.b and a x b (SO(2) invariants)."""
    y1, y2, v1, v2, c, s = (unknown(n) for n in ("y1", "y2", "v1", "v2", "c", "s"))
    with given(c * c + s * s == 1):
        a1, a2 = c * y1 - s * y2, s * y1 + c * y2
        b1, b2 = c * v1 - s * v2, s * v1 + c * v2
        return show(a1 * b1 + a2 * b2 == y1 * v1 + y2 * v2) and show(
            a1 * b2 - a2 * b1 == y1 * v2 - y2 * v1
        )


@theorem
def a_rotation_orbit_of_the_outer_vector_is_a_circle():
    """The orbit of Y stays on N = |Y|^2: an algebraic arc. So without a quotient every point of
    Sigma lies on a semialgebraic arc inside Sigma (Sigma is rotation invariant)."""
    y1, y2, c, s = (unknown(n) for n in ("y1", "y2", "c", "s"))
    with given(c * c + s * s == 1):
        a1, a2 = c * y1 - s * y2, s * y1 + c * y2
        return show(a1 * a1 + a2 * a2 == y1 * y1 + y2 * y2)


@theorem
def scaling_has_weights_four_and_one_and_the_fourth_power_has_weight_zero():
    """Y -> mu^2 Y, V -> V / mu: N -> mu^4 N, W components -> mu W, so (Y.V)^4 / N is fixed.
    (Y.V)^4 / N = v^4 S^2 with v = Y.V / S, S = |Y|."""
    y1, y2, v1, v2, m = (unknown(n) for n in ("y1", "y2", "v1", "v2", "m"))
    n = y1 * y1 + y2 * y2
    with given(m > 0, n > 0):
        a1, a2, b1, b2 = m * m * y1, m * m * y2, v1 / m, v2 / m
        n2 = a1 * a1 + a2 * a2
        w = y1 * v1 + y2 * v2
        w2 = a1 * b1 + a2 * b2
        return show(n2 == m**4 * n) and show(w2 == m * w) and show(w2**4 / n2 == w**4 / n)


@theorem
def the_radial_quartic_is_v_to_the_fourth_times_S_squared():
    """(Y.V)^4 / N = v^4 S^2 when v S = Y.V and S^2 = N. This is the weight-zero stand-in for v."""
    w, n, v, s = (unknown(x) for x in ("W", "N", "v", "S"))
    with given(s > 0, n == s * s, w == v * s):
        return show(w**4 / n == v**4 * s**2)


@theorem
def flipping_all_velocities_flips_only_the_sign_of_the_radial_speed():
    """Under V -> -V (time reversal tau) Y.V -> -(Y.V), while (Y.V)^4 / N is fixed. Every
    weight-zero monomial has even velocity degree, so no invariant over Q separates x from tau x.
    On the escape side Y.V > 0, and tau x has Y.V < 0, so the two never meet inside Sigma."""
    y1, y2, v1, v2 = (unknown(n) for n in ("y1", "y2", "v1", "v2"))
    n = y1 * y1 + y2 * y2
    w = y1 * v1 + y2 * v2
    w_rev = y1 * (0 - v1) + y2 * (0 - v2)
    with given(n > 0, w > 0):
        return show(w_rev == 0 - w) and show(w_rev < 0) and show(w_rev**4 / n == w**4 / n)


@theorem
def velocity_degree_of_a_weight_zero_monomial_is_twice_the_position_degree():
    """Weights: position 2, velocity -1. A monomial with p position and r velocity factors has
    weight 2 p - r. Weight zero gives r = 2 p, even. (Integer check of the bookkeeping.)"""
    return all(2 * p - r != 0 or r % 2 == 0 for p in range(0, 40) for r in range(0, 80))


@theorem
def two_rational_states_in_one_orbit_differ_by_a_rational_scale_and_a_rational_rotation():
    """If c1 = mu^2 g and c2 = g / mu are both rational complex numbers (ratios of the rational
    Y's and the rational V's), then mu^3 = c1 / c2 and mu^4 = |c1|^2 are rational, so
    mu = mu^4 / mu^3 is rational, and g = c2 mu is rational. Identity part only."""
    m, a, b = (unknown(n) for n in ("mu", "a", "b"))
    with given(m > 0, a == m**3, b == m**4):
        return show(b / a == m) and show(m * (m**2) == a)


@theorem
def the_real_fourth_root_of_unity_step_gives_plus_or_minus():
    """x^4 = y^4 for reals gives (x - y)(x + y)(x^2 + y^2) = 0, so y = x or y = -x. This is the
    one-variable case of 'a real vector with the same fourth tensor is the vector or its
    negative', used to separate orbits up to tau."""
    x, y = unknown("x"), unknown("y")
    return show((x**4 - y**4) == (x - y) * (x + y) * (x * x + y * y))


# ------------------------------------------------------------ exact rational sample


def _cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _conj(a):
    return (a[0], -a[1])


def invariants(q, y, u, v):
    """p = q / Y, and all 35 quartic monomials in (Re W, Im W, Re T, Im T) divided by N."""
    n = y[0] ** 2 + y[1] ** 2
    pq = _cmul(q, _conj(y))
    w, t = _cmul(v, _conj(y)), _cmul(u, _conj(y))
    r = [w[0], w[1], t[0], t[1]]
    mons = [prod(r[i] for i in idx) / n for idx in combinations_with_replacement(range(4), 4)]
    return (pq[0] / n, pq[1] / n, *mons)


_q, _y, _u, _v = (Q(1, 2), Q(3)), (Q(5), Q(12)), (Q(-1), Q(2, 3)), (Q(1, 7), Q(2, 5))
_g, _mu = (Q(3, 5), Q(4, 5)), Q(2, 3)


def _act(z, scale):
    z = _cmul(_g, z)
    return (z[0] * scale, z[1] * scale)


@theorem
def the_37_invariants_are_fixed_by_a_rational_rotation_and_scaling():
    """Evidence on one state (S = 13, Y.V > 0), rotation (3/5, 4/5), mu = 2/3."""
    moved = (
        _act(_q, _mu * _mu),
        _act(_y, _mu * _mu),
        _act(_u, 1 / _mu),
        _act(_v, 1 / _mu),
    )
    return len(invariants(_q, _y, _u, _v)) == 37 and invariants(*moved) == invariants(
        _q, _y, _u, _v
    )


@theorem
def a_rational_state_has_rational_invariants_but_the_time_reversed_state_shares_them():
    """The map is over Q: Fractions in, Fractions out. And x, tau x give the same point of
    the image (evidence). Y.V > 0 for x and < 0 for tau x, which is what keeps Sigma apart."""
    rev = (_q, _y, (-_u[0], -_u[1]), (-_v[0], -_v[1]))
    yv = _y[0] * _v[0] + _y[1] * _v[1]
    yv_rev = _y[0] * rev[3][0] + _y[1] * rev[3][1]
    return invariants(*rev) == invariants(_q, _y, _u, _v) and yv > 0 and yv_rev < 0


@theorem
def the_base_without_v_cannot_tell_u_b_from_minus_u_minus_b():
    """Base data (q, Y, u, b) with b = Im W = Y x V. The base invariants are the weight-zero
    quartics in (Re T, Im T, b) over N and p. They are even in (T, b), so (u, b) and (-u, -b)
    have the same base image, while v (Re W) is kept. Hence Sigma_red is NOT a graph over
    the base image B: it is a double cover there (corrected statement, section 4)."""
    n = _y[0] ** 2 + _y[1] ** 2
    t = _cmul(_u, _conj(_y))
    b = _y[0] * _v[1] - _y[1] * _v[0]
    quartics = lambda tt, bb: [x**4 / n for x in (tt[0], tt[1], bb)]  # noqa: E731
    return quartics(t, b) == quartics((-t[0], -t[1]), -b)


@theorem
def dimension_count_planar():
    """n = 8 (q, Y, u, V in R^2), base (d, S) has dimension n - 1 = 7, G = SO(2) x R_+ has
    dimension 2, a free action: B = base / G has dimension 5 = n - 1 - dim G."""
    n, dim_g = 8, 2
    return (n - 1) - dim_g == 5


# ------------------------------------------------------------ steps that are not shown


@theorem
def sigma_is_real_analytic_at_finite_S():
    """AN. The parent claim (BFM parametrization, transported by the analytic finite-time flow).
    Not shown here: the hypothesis A_p > b_p of Baldoma-Fontich-Martin for the three-body
    parabolic infinity is not checked, and the transport step is not written."""
    return sorry("AN: Sigma is a real-analytic hypersurface on an open set containing K x [S0, S1]")


@theorem
def the_compact_family_K_is_semialgebraic_and_sigma_is_equivariant():
    """K is cut out by polynomial inequalities (energy, spin, r <= a). v* commutes with rotation
    and (with the bracket 3 / sqrt S scaling like v) with scaling, by uniqueness of the
    unresolved-forever speed (H16 c, e). Not shown."""
    return sorry("K semialgebraic; v*(g x) = g.v*(x) from H16 (c), (e) and the bracket scaling")


@theorem
def the_quotient_map_is_injective_on_sigma_mod_G_and_an_immersion_of_it():
    """Orbit separation (up to tau) is shown by hand in section 2 of the note from the identities
    above. That Sigma/G -> R^N is an immersion (so Sigma_red is an analytic manifold, not only
    an image) is not shown."""
    return sorry("d(pi) is injective on the tangent space of Sigma/G (needs Sigma analytic)")


@theorem
def number_of_rational_mates_of_height_at_most_H_is_polynomial_in_H():
    """Rational states in one rational orbit are g.mu-images with mu in Q_+, g in U(1)(Q); a
    height bound H bounds the heights of mu and g by a power of H, hence O(H^k) mates. Not
    written out with an exponent."""
    return sorry("count of (mu, g) in Q_+ x U(1)(Q) with height(g.mu.x) <= H is <= C H^k")


@theorem
def spatial_case_so3_invariants_and_orbit_separation():
    """Weyl: SO(3) invariants of four vectors are dot products and triple products. Orbit
    separation modulo scaling and tau, and freeness off collinear states, are not shown."""
    return sorry("spatial analogue of orbit separation; n = 12, dim G = 4, dim B = 7")
