"""Scalar checks for the shared join h6-shared-join-8-h-kepler-ellipse-invariant.

The join is the Kepler ellipse invariant for the inner relative problem

    H = |p|^2/(2 mu) - mu/|q|,      L = |q x p|,      q = (qx, qy), p = (px, py),

in the normalization of the consumer (relative acceleration ddot q = -q/|q|^3, i.e. Kepler
parameter one).  With the Laplace-Runge-Lenz vector A = p x L - mu^2 q/|q|, the eccentricity
e = |A|/mu^2 obeys

    e^2 = 1 + 2 H L^2 / mu^3       and       1 - e^2 = 2 |H| L^2 / mu^3 = L^2/(mu^2 a),

where a = -mu/(2H) is the semimajor axis.  This is equation (E) of
h4-k3-twist-fixed-tube-majorant.md section 1, which records it as read from "standard Kepler
theory".  The .md beside this file derives it from the LRL vector; this program checks the finite
exact algebra of that derivation:

  * (p x L).q = L^2 and |p x L|^2 = |p|^2 L^2 (the two vector identities used for |A|^2);
  * Ldot = 0 and Hdot = 0 under the Kepler ODE (so L and H are constant on an orbit);
  * |A|^2 = |p|^2 L^2 - 2 mu^2 L^2/r + mu^4, written in components with r^2 = q.q;
  * |A|^2 = mu^4 + 2 mu H L^2;
  * A is conserved (Adot = 0) by the Kepler ODE, in components;
  * the conic equation A.q = L^2 - mu^2 r, which makes |A|/mu^2 the eccentricity;
  * e^2 = 1 + 2 H L^2/mu^3, and 1-e^2 = L^2/(mu^2 a) for a = -mu/(2H), H < 0;
  * the semilatus rectum a(1-e^2) = L^2/mu^2;
  * the exact arithmetic mu^2 a, not mu a (the consumer's fourth-pass repair), and one fully
    concrete exact inner Kepler state (mu=2, q=(3,0), p=(0,1)) checking every identity at once.

No ODE, vector-calculus or Kepler-orbit statement is *proved* here: the component identities are
polynomial identities, the conservation is a finite cancellation under the ODE definitions, and
the derivation is the hand proof in the .md.  No float run is made.  There is no named sorry.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------- vector algebra in components


@theorem
def cross_second_factor_is_L_squared():
    """With L = qx py - qy px and p x L = (py L, -px L), the dot with q is L^2."""
    qx = unknown("qx")
    qy = unknown("qy")
    px = unknown("px")
    py = unknown("py")
    L = qx * py - qy * px
    return show(py * L * qx + (-px * L) * qy == L * L)


@theorem
def norm_square_of_p_cross_L():
    """|p x L|^2 = |p|^2 L^2, because p is perpendicular to L."""
    px = unknown("px")
    py = unknown("py")
    L = unknown("L")
    norm2 = (py * L) * (py * L) + (-px * L) * (-px * L)
    return show(norm2 == (px * px + py * py) * (L * L))


@theorem
def angular_momentum_is_conserved():
    """With qdot = p/mu and pdot = -mu q/r^3, Ldot = d(qx py - qy px)/dt = 0."""
    qx = unknown("qx")
    qy = unknown("qy")
    px = unknown("px")
    py = unknown("py")
    mu = unknown("mu", above=0)
    r = unknown("r", above=0)
    qdot_x = px / mu
    qdot_y = py / mu
    pdot_x = -mu * qx / r**3
    pdot_y = -mu * qy / r**3
    Ldot = qdot_x * py + qx * pdot_y - qdot_y * px - qy * pdot_x
    return show(Ldot == 0)


@theorem
def energy_is_conserved():
    """With qdot = p/mu, pdot = -mu q/r^3 and rdot = (q.p)/(mu r), Hdot = 0."""
    qx = unknown("qx")
    qy = unknown("qy")
    px = unknown("px")
    py = unknown("py")
    mu = unknown("mu", above=0)
    r = unknown("r", above=0)
    rdot = (qx * px + qy * py) / (mu * r)
    pdot_x = -mu * qx / r**3
    pdot_y = -mu * qy / r**3
    Hdot = (px * pdot_x + py * pdot_y) / mu + mu * rdot / r**2
    return show(Hdot == 0)


# ---------------------------------------------------------------- the LRL vector and |A|^2


@theorem
def lrl_norm_identity_components():
    """|A|^2 = |p|^2 L^2 - 2 mu^2 L^2/r + mu^4 for A = p x L - mu^2 q/r, r^2 = q.q."""
    qx = unknown("qx")
    qy = unknown("qy")
    px = unknown("px")
    py = unknown("py")
    mu = unknown("mu", above=0)
    r = unknown("r", above=0)
    L = qx * py - qy * px
    A0 = py * L - mu**2 * qx / r
    A1 = -px * L - mu**2 * qy / r
    norm2 = A0 * A0 + A1 * A1
    p2 = px * px + py * py
    with given(r * r == qx * qx + qy * qy):
        return show(norm2 == p2 * L**2 - 2 * mu**2 * L**2 / r + mu**4)


@theorem
def lrl_norm_is_mu4_plus_two_mu_H_L2():
    """|A|^2 = mu^4 + 2 mu H L^2 with H = |p|^2/(2 mu) - mu/r."""
    qx = unknown("qx")
    qy = unknown("qy")
    px = unknown("px")
    py = unknown("py")
    mu = unknown("mu", above=0)
    r = unknown("r", above=0)
    L = qx * py - qy * px
    A0 = py * L - mu**2 * qx / r
    A1 = -px * L - mu**2 * qy / r
    norm2 = A0 * A0 + A1 * A1
    H = (px * px + py * py) / (2 * mu) - mu / r
    with given(r * r == qx * qx + qy * qy):
        return show(norm2 == mu**4 + 2 * mu * H * L * L)


@theorem
def lrl_vector_is_conserved():
    """With qdot = p/mu, pdot = -mu q/r^3, r^2 = q.q and r rdot = q.qdot, Adot = 0.

    A = p x L - mu^2 q/r and L is constant, so only the displayed components are needed.  The
    cancellation is exact: rdot is substituted explicitly as (q.p)/(mu r)."""
    qx = unknown("qx")
    qy = unknown("qy")
    px = unknown("px")
    py = unknown("py")
    mu = unknown("mu", above=0)
    r = unknown("r", above=0)
    rdot = (qx * px + qy * py) / (mu * r)
    L = qx * py - qy * px
    qdot_x = px / mu
    qdot_y = py / mu
    pdot_x = -mu * qx / r**3
    pdot_y = -mu * qy / r**3
    Adot0 = pdot_y * L - mu**2 * (qdot_x / r - qx * rdot / r**2)
    Adot1 = -pdot_x * L - mu**2 * (qdot_y / r - qy * rdot / r**2)
    with given(r * r == qx * qx + qy * qy):
        return show(Adot0 == 0) and show(Adot1 == 0)


@theorem
def conic_equation_components():
    """A.q = L^2 - mu^2 r, the conic equation that makes |A|/mu^2 the eccentricity."""
    qx = unknown("qx")
    qy = unknown("qy")
    px = unknown("px")
    py = unknown("py")
    mu = unknown("mu", above=0)
    r = unknown("r", above=0)
    L = qx * py - qy * px
    A0 = py * L - mu**2 * qx / r
    A1 = -px * L - mu**2 * qy / r
    with given(r * r == qx * qx + qy * qy):
        return show(A0 * qx + A1 * qy == L * L - mu**2 * r)


# ---------------------------------------------------------------- eccentricity, a, semilatus


@theorem
def eccentricity_squared_is_one_plus_two_H_L2_over_mu3():
    """e^2 = |A|^2/mu^4 = 1 + 2 H L^2/mu^3, after dividing |A|^2 = mu^4 + 2 mu H L^2 by mu^4."""
    mu = unknown("mu", above=0)
    H = unknown("H")
    L2 = unknown("L2", above=0)
    A2 = mu**4 + 2 * mu * H * L2
    e2 = A2 / mu**4
    return show(e2 == 1 + 2 * H * L2 / mu**3)


@theorem
def ellipse_invariant_uses_mu_squared():
    """With H < 0 and a = -mu/(2H): 1 - e^2 = -2 H L^2/mu^3 = L^2/(mu^2 a).

    This is equation (E) of the consumer, section 1, with mu^2 a and not mu a."""
    mu = unknown("mu", above=0)
    Hn = unknown("Hn", above=0)
    H = -Hn
    L2 = unknown("L2", above=0)
    e2 = 1 + 2 * H * L2 / mu**3
    a = -mu / (2 * H)
    return (
        show(1 - e2 == -2 * H * L2 / mu**3)
        and show(1 - e2 == L2 / (mu**2 * a))
        and show(a == mu / (2 * Hn))
        and show(a > 0)
    )


@theorem
def semilatus_rectum_is_L2_over_mu2():
    """a(1-e^2) = L^2/mu^2, the semilatus rectum p of the ellipse r = p/(1+e cos theta)."""
    mu = unknown("mu", above=0)
    Hn = unknown("Hn", above=0)
    H = -Hn
    L2 = unknown("L2", above=0)
    e2 = 1 + 2 * H * L2 / mu**3
    a = -mu / (2 * H)
    return show(a * (1 - e2) == L2 / mu**2)


# ---------------------------------------------------------------- exact samples


@theorem
def the_power_is_mu_squared_not_mu():
    """A circular check of the power: mu=2, a=3, e=0 gives L^2 = mu^2 a = 12, while mu a = 6.
    The consumer's fourth pass repaired mu a to mu^2 a; the two differ."""
    mu = 2
    a = 3
    e = Fraction(0)
    L2 = mu * mu * a * (1 - e * e)
    mu_times_a = mu * a * (1 - e * e)
    return show(L2 == 12) and show(mu_times_a == 6) and show(mu_times_a != L2)


@theorem
def one_exact_inner_kepler_state():
    """The exact state mu=2, q=(3,0), p=(0,1) checks every identity at once.

    r=3, L=3, H=1/4-2/3=-5/12, A=(-1,0), |A|^2=1, e=1/4, a=12/5.
    Then e^2 = 1 + 2 H L^2/mu^3 = 1/16 and 1-e^2 = L^2/(mu^2 a) = 15/16."""
    mu = Fraction(2)
    qx, qy = Fraction(3), Fraction(0)
    px, py = Fraction(0), Fraction(1)
    r = Fraction(3)
    L = qx * py - qy * px
    A0 = py * L - mu**2 * qx / r
    A1 = -px * L - mu**2 * qy / r
    norm2 = A0 * A0 + A1 * A1
    H = (px * px + py * py) / (2 * mu) - mu / r
    e2 = norm2 / mu**4
    a = -mu / (2 * H)
    H_expected = Fraction(-5, 12)
    return (
        show(r * r == qx * qx + qy * qy)
        and show(L == 3)
        and show(H_expected == H)
        and show(A0 == -1)
        and show(A1 == 0)
        and show(norm2 == 1)
        and show(e2 == Fraction(1, 16))
        and show(e2 == 1 + 2 * H * L * L / mu**3)
        and show(a == Fraction(12, 5))
        and show(1 - e2 == L * L / (mu**2 * a))
        and show(1 - e2 == Fraction(15, 16))
        and show(a * (1 - e2) == L * L / mu**2)
    )
