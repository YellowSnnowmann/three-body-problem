"""Lemma m1o-trip-net-signed-invariant (node M1, kind new-math).

See m1o-trip-net-signed-invariant.md.  Circular, coplanar inner binary; first order in the
outer mass c.  Notation: rho = 1/R, c2 = cos 2g, s2 = sin 2g with g = phi - psi the angle
between the inner body and the outer direction.

Joins by reading (no program checks them):
  J1. The quadrupole tide is U = -c a^2 P2(cos g) / R^3 per unit reduced mass, and the
      energy of the pair obeys eps' = -u . grad U.  Textbook.  Sources not read.
  J2. First order in c: the inner path is the unperturbed circle and the outer path is
      the unperturbed Kepler leg.  The remainder is O(c^2) and is not bounded here.
  J3. The size of the boundary term (named sorry `boundary_term_dominates`).
Every number below is exact rational.  No float is used.
"""

from fractions import Fraction as Q

from chemlean import *

c, s, rho, v, n, w = (unknown(k) for k in ("c", "s", "rho", "v", "n", "w"))
X, Y = unknown("X"), unknown("Y")


@theorem
def quadrupole_in_double_angle():
    """P2(cos g) = (1 + 3 cos 2g)/4, with cos 2g = 2 c^2 - 1 and c = cos g."""
    return (3 * c**2 - 1) / 2 == (1 + 3 * (2 * c**2 - 1)) / 4


@theorem
def derivative_of_cos_2g():
    """d/dg cos 2g = -2 sin 2g.  With cos' = -sin and sin' = cos: d(2c^2-1) = -4 c s = -2 (2 c s)."""
    return -4 * c * s == -2 * (2 * c * s)


@theorem
def torque_energy_ratio_for_circular_orbit():
    """For a circular unperturbed orbit u = n z x q, so u . F = n z . (q x F).

    Take q = a (c, s, 0), F = (F1, F2, 0): u = n a (-s, c, 0).  Then
    u . F = n (q x F)_z, so eps' = n j_z'.  Checked as a polynomial identity.
    """
    a, F1, F2 = unknown("a"), unknown("F1"), unknown("F2")
    u_dot_F = n * a * (-s * F1 + c * F2)
    qxF_z = a * c * F2 - a * s * F1
    return u_dot_F == n * qxF_z


@theorem
def product_rule_for_the_boundary_term():
    """d/dt (rho^3 c2) = -3 rho^4 v c2 - 2 rho^3 (n - w) s2, with rho' = -rho^2 v, c2' = -2 (n - w) s2.

    Hence n rho^3 s2 = -(1/2) d/dt(rho^3 c2) - (3/2) rho^4 v c2 + w rho^3 s2.  Exact in the symbols.
    """
    lhs_derivative = 3 * rho**2 * (-(rho**2) * v) * c - 2 * rho**3 * (n - w) * s
    # here c stands for cos 2g and s for sin 2g
    return n * rho**3 * s == -Q(1, 2) * lhs_derivative - Q(3, 2) * rho**4 * v * c + w * rho**3 * s


@theorem
def a_sign_change_needs_only_Z_nonzero():
    """Delta(phi0) is -K (X sin 2phi0 + Y cos 2phi0), K > 0, with Z = Y + i X.

    The linear form L(cos, sin) = Y cos + X sin takes the value +(X^2+Y^2) at (Y, X) and
    -(X^2+Y^2) at (-Y, -X).  Scaled to the unit circle by a positive factor, both signs occur
    whenever (X, Y) != (0, 0), and the two values sum to zero (zero mean over the phase).
    """
    plus = Y * Y + X * X
    minus = Y * (-Y) + X * (-X)
    return plus + minus == 0 and plus == X**2 + Y**2


# Exact rational sample: the Pythagorean pair (X, Y) = (3, 4): the two extremes are +25 and -25.
assert (Q(4) * Q(4) + Q(3) * Q(3), -(Q(4) * Q(4) + Q(3) * Q(3))) == (25, -25)


@theorem
def sqrt_a_follows_energy():
    """eps = -m/(2a) gives d(sqrt a) = a^(3/2) d eps / m, so the signs agree.

    Squared form to stay rational: (d sqrt a)^2 = a^3 (d eps)^2 / m^2, and d a = 2 a^2 d eps/m,
    d sqrt a = d a / (2 sqrt a):  (da)^2 / (4 a) = 4 a^4 (d eps)^2/(4 a m^2) = a^3 (d eps)^2 / m^2.
    """
    a, m, de, da = unknown("a"), unknown("m"), unknown("de"), unknown("da")
    with given(a > 0), given(m > 0), given(m * da == 2 * a**2 * de):
        return show(m**2 * da**2 == 4 * a**4 * de**2)


@theorem
def boundary_term_dominates():
    """W = S^-3 sin(theta_f)/theta_f' + O(S^-3 rho): the remainder is bounded by a second
    integration by parts, with rho = sup (|f'|/f + |theta''|/theta')/theta'."""
    return sorry("explicit constant in the second integration by parts, hand step, not written out")


@theorem
def normalised_action_net_change_is_exponentially_small():
    """The net change of the optimal normal form action is O(exp(-c/rho)) (Neishtadt)."""
    return sorry("Neishtadt 1981/84 recalled, NOT read; endpoints at finite S are not covered")


@main
def show():
    print("first order net change = -K Im(e^(2 i phi0) Z); both signs unless Z = 0")
