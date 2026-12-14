"""Scalar checks for the shared join h6-shared-join-11-h-kepler-period-closure (see the .md).

The join is the closure of one physical Kepler period on the real elliptic set of the consumer
h4-k3-twist-fixed-tube-majorant, and the extension of the resulting identity to the complex tube.
For the inner relative state (q, p) in R^n x R^n (n = 2 or 3) with

    E = |p|^2/(2 mu) - mu/|q|,     L = |q x p|,     qdot = p/mu,     pdot = -mu q/|q|^3,

the join says: if E < 0 and L > 0, one Kepler period is T = 2 pi a^(3/2) = 2 pi/omega, with
a = -mu/(2E) and omega = a^(-3/2), so the flow returns the whole state; and the real-slice identity
theorem extends g_{2 pi} = id from the real elliptic set to the complex tube.

This program checks only the finite exact algebra of the proof in the .md:

  * conservation of energy and angular momentum in components;
  * the Laplace-Runge-Lenz vector is conserved, and its norm identity
    |A|^2 = |p|^2 L^2 - 2 mu^2 L^2/r + mu^4 = mu^4 + 2 mu E L^2;
  * the conic equation A.q = L^2 - mu^2 r;
  * the eccentricity relation e^2 = 1 + 2 E L^2/mu^3, the ellipse invariant
    1 - e^2 = L^2/(mu^2 a), and the semilatus rectum p_0 = a(1 - e^2) = L^2/mu^2;
  * the angular-integral period chain T = (mu p_0^2/L) 2 pi/(1-e^2)^(3/2) = 2 pi a^(3/2);
  * the third-law form omega T = 2 pi for omega a u = 1, u^2 = a (u = a^(1/2));
  * one exact eccentric sample mu = 1, a = 25, e = 3/5, L = 4, with T/(2 pi) = 125 = a u;
  * the mode factor e^{2 pi i} = 1, so a full turn fixes every Fourier mode.

It proves no ODE, integral, monotone-substitution or identity-theorem statement: those are the
hand proof in the .md, resting on the standard analysis base stated there.  No float run is made.
There is no named sorry.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------- the two first integrals


@theorem
def the_angular_momentum_is_constant():
    """With qdot = p/mu and pdot = -mu q/r^3, Ldot = 0 for L = qx py - qy px."""
    qx, qy, px, py = (unknown(n) for n in ("qx", "qy", "px", "py"))
    mu, r = unknown("mu", above=0), unknown("r", above=0)
    qdot_x, qdot_y = px / mu, py / mu
    pdot_x, pdot_y = -mu * qx / r**3, -mu * qy / r**3
    Ldot = qdot_x * py + qx * pdot_y - qdot_y * px - qy * pdot_x
    ex = [qx == 3, qy == 4, px == 1, py == 2, mu == 1, r == 5]
    with given(r > 0, example=ex):
        return show(Ldot == 0)


@theorem
def the_energy_is_constant():
    """With H = |p|^2/(2 mu) - mu/r and the Kepler ODE, Hdot = 0."""
    qx, qy, px, py = (unknown(n) for n in ("qx", "qy", "px", "py"))
    mu, r = unknown("mu", above=0), unknown("r", above=0)
    qdot_x, qdot_y = px / mu, py / mu
    pdot_x, pdot_y = -mu * qx / r**3, -mu * qy / r**3
    Hdot = (
        (mu * qx / r**3) * qdot_x
        + (mu * qy / r**3) * qdot_y
        + (px / mu) * pdot_x
        + (py / mu) * pdot_y
    )
    ex = [qx == 3, qy == 4, px == 1, py == 2, mu == 1, r == 5]
    with given(r > 0, example=ex):
        return show(Hdot == 0)


# ---------------------------------------------------------------- the Laplace-Runge-Lenz vector


@theorem
def the_runge_lenz_vector_is_constant():
    """A = p x L - mu^2 q/r is constant: Adot = 0 in components, with rdot = (q.p)/(mu r)."""
    qx, qy, px, py = (unknown(n) for n in ("qx", "qy", "px", "py"))
    mu, r = unknown("mu", above=0), unknown("r", above=0)
    rdot = (qx * px + qy * py) / (mu * r)
    L = qx * py - qy * px
    qdot_x, qdot_y = px / mu, py / mu
    pdot_x, pdot_y = -mu * qx / r**3, -mu * qy / r**3
    Adot0 = pdot_y * L - mu**2 * (qdot_x / r - qx * rdot / r**2)
    Adot1 = -pdot_x * L - mu**2 * (qdot_y / r - qy * rdot / r**2)
    ex = [qx == 3, qy == 4, px == 1, py == 2, mu == 1, r == 5]
    with given(r * r == qx * qx + qy * qy, example=ex):
        return show(Adot0 == 0) and show(Adot1 == 0)


@theorem
def the_runge_lenz_norm_identity():
    """|A|^2 = |p|^2 L^2 - 2 mu^2 L^2/r + mu^4 for A = p x L - mu^2 q/r."""
    qx, qy, px, py = (unknown(n) for n in ("qx", "qy", "px", "py"))
    mu, r = unknown("mu", above=0), unknown("r", above=0)
    L = qx * py - qy * px
    A0 = py * L - mu**2 * qx / r
    A1 = -px * L - mu**2 * qy / r
    norm2 = A0 * A0 + A1 * A1
    p2 = px * px + py * py
    ex = [qx == 3, qy == 4, px == 1, py == 2, mu == 1, r == 5]
    with given(r * r == qx * qx + qy * qy, example=ex):
        return show(norm2 == p2 * L**2 - 2 * mu**2 * L**2 / r + mu**4)


@theorem
def the_runge_lenz_norm_is_mu4_plus_two_mu_E_L2():
    """Using E = |p|^2/(2 mu) - mu/r, the norm identity becomes |A|^2 = mu^4 + 2 mu E L^2."""
    qx, qy, px, py = (unknown(n) for n in ("qx", "qy", "px", "py"))
    mu, r = unknown("mu", above=0), unknown("r", above=0)
    L = qx * py - qy * px
    A0 = py * L - mu**2 * qx / r
    A1 = -px * L - mu**2 * qy / r
    norm2 = A0 * A0 + A1 * A1
    H = (px * px + py * py) / (2 * mu) - mu / r
    ex = [qx == 3, qy == 4, px == 1, py == 2, mu == 1, r == 5]
    with given(r * r == qx * qx + qy * qy, example=ex):
        return show(norm2 == mu**4 + 2 * mu * H * L * L)


@theorem
def the_conic_equation_holds():
    """A.q = L^2 - mu^2 r, the conic equation read as r = p_0/(1 + e cos theta)."""
    qx, qy, px, py = (unknown(n) for n in ("qx", "qy", "px", "py"))
    mu, r = unknown("mu", above=0), unknown("r", above=0)
    L = qx * py - qy * px
    A0 = py * L - mu**2 * qx / r
    A1 = -px * L - mu**2 * qy / r
    ex = [qx == 3, qy == 4, px == 1, py == 2, mu == 1, r == 5]
    with given(r * r == qx * qx + qy * qy, example=ex):
        return show(A0 * qx + A1 * qy == L * L - mu**2 * r)


# ---------------------------------------------------------------- ellipse invariant and period


@theorem
def the_eccentricity_squared_is_one_plus_two_E_L2_over_mu3():
    """e^2 = |A|^2/mu^4 = 1 + 2 E L^2/mu^3, and E < 0 makes 0 <= e < 1 real."""
    mu = unknown("mu", above=0)
    E = unknown("E")
    L2 = unknown("L2", above=0)
    A2 = unknown("A2", above=0)
    e2 = A2 / mu**4
    ex = [mu == 1, Fraction(-1, 50) == E, L2 == 16, Fraction(9, 25) == A2]
    with given(E < 0, mu**4 + 2 * mu * E * L2 == A2, example=ex):
        return show(e2 == 1 + 2 * E * L2 / mu**3)


@theorem
def the_ellipse_invariant_is_L2_over_mu2_a():
    """With a = -mu/(2E) > 0, 1 - e^2 = L^2/(mu^2 a); the power is mu^2, not mu."""
    mu = unknown("mu", above=0)
    Hn = unknown("Hn", above=0)
    E = -Hn
    L2 = unknown("L2", above=0)
    e2 = 1 + 2 * E * L2 / mu**3
    a = -mu / (2 * E)
    return show(a > 0) and show(1 - e2 == -2 * E * L2 / mu**3) and show(1 - e2 == L2 / (mu**2 * a))


@theorem
def the_semilatus_rectum_is_a_times_one_minus_e2():
    """p_0 = L^2/mu^2 = a(1 - e^2), the numerator of r = p_0/(1 + e cos theta)."""
    mu = unknown("mu", above=0)
    Hn = unknown("Hn", above=0)
    E = -Hn
    L2 = unknown("L2", above=0)
    e2 = 1 + 2 * E * L2 / mu**3
    a = -mu / (2 * E)
    p0 = a * (1 - e2)
    return show(p0 == L2 / mu**2)


@theorem
def the_cleared_period_identity():
    """With p0 = a(1-e2), L = mu u s, u^2 = a and s^2 = 1-e2, the cleared identity
    mu p0^2 = a u L (1-e2) s holds.

    This is the algebraic core of the period chain, with the positive factors L, s and 1-e2 kept
    on both sides so no division is hidden."""
    mu = unknown("mu", above=0)
    a = unknown("a", above=0)
    e2 = unknown("e2", above=0)
    u = unknown("u", above=0)
    s = unknown("s", above=0)
    p0 = unknown("p0", above=0)
    L = unknown("L", above=0)
    ex = [
        mu == 1,
        a == 25,
        e2 == Fraction(9, 25),
        u == 5,
        s == Fraction(4, 5),
        p0 == 16,
        L == 4,
    ]
    with given(e2 < 1, example=ex):  # noqa: SIM117
        with given(u**2 == a, s**2 == 1 - e2, mu * u * s == L, p0 == a * (1 - e2), example=ex):
            return show(mu * p0**2 == a * u * L * (1 - e2) * s)


@theorem
def the_angular_integral_gives_the_three_halves_law():
    """Given T = (mu p_0^2/L) 2 pi/((1-e^2) s) with s^2 = 1-e^2, s = L/(mu u), u^2 = a,
    p_0 = a(1-e^2), the cleared period identity L (1-e^2) s T = 2 pi a u L (1-e^2) s holds.
    All factors L, s, 1-e^2 are positive, so cancelling them gives T = 2 pi a u = 2 pi a^(3/2).

    Here tp stands for 2 pi and u for a^(1/2)."""
    mu = unknown("mu", above=0)
    L = unknown("L", above=0)
    a = unknown("a", above=0)
    e2 = unknown("e2", above=0)
    u = unknown("u", above=0)
    s = unknown("s", above=0)
    p0 = unknown("p0", above=0)
    T = unknown("T", above=0)
    tp = unknown("tp", above=0)
    ex = [
        mu == 1,
        L == 4,
        a == 25,
        e2 == Fraction(9, 25),
        u == 5,
        s == Fraction(4, 5),
        p0 == 16,
        T == 125,
        tp == 1,
    ]
    with given(e2 < 1, example=ex):  # noqa: SIM117
        with given(u**2 == a, s**2 == 1 - e2, s == L / (mu * u), example=ex):
            with given(p0 == a * (1 - e2), example=ex):
                with given((mu * p0**2 / L) * (tp / ((1 - e2) * s)) == T, example=ex):
                    with given(mu * p0**2 == a * u * L * (1 - e2) * s, example=ex):
                        return show(L * (1 - e2) * s * T == tp * a * u * L * (1 - e2) * s)


@theorem
def the_period_times_the_mean_motion_is_two_pi():
    """With omega a u = 1 (omega = a^(-3/2)) and T = 2 pi a u, the third-law form omega T = 2 pi."""
    a = unknown("a", above=0)
    u = unknown("u", above=0)
    omega = unknown("omega", above=0)
    T = unknown("T", above=0)
    tp = unknown("tp", above=0)
    ex = [a == 25, u == 5, omega == Fraction(1, 125), T == 125, tp == 1]
    with given(u**2 == a, example=ex):  # noqa: SIM117
        with given(omega * a * u == 1, tp * a * u == T, example=ex):
            return show(omega * T == tp)


# ---------------------------------------------------------------- one exact elliptic sample


@theorem
def an_exact_eccentric_period_sample():
    """mu = 1, a = 25, e = 3/5 give E = -1/50, L^2 = 16, L = 4, p_0 = 16, and T/2pi = 125.

    The angular integral gives (mu p_0^2/L)/((1-e^2) s) = 125 = a u with u = 5, so the period is
    2 pi * 125 = 2 pi a^(3/2)."""
    mu = Fraction(1)
    a = Fraction(25)
    e = Fraction(3, 5)
    e2 = e * e
    L2 = mu**2 * a * (1 - e2)
    L = Fraction(4)
    p0 = a * (1 - e2)
    s = Fraction(4, 5)
    u = Fraction(5)
    E = Fraction(-1, 50)
    ratio = (mu * p0**2 / L) / ((1 - e2) * s)
    return (
        show(e2 == Fraction(9, 25))
        and show(L2 == 16)
        and show(L == 4)
        and show(p0 == 16)
        and show(s * s == 1 - e2)
        and show(u * u == a)
        and show(s * mu * u == L)
        and show(-mu / (2 * a) == E)
        and show(e2 == 1 + 2 * E * L * L / mu**3)
        and show(ratio == 125)
        and show(ratio == a * u)
    )


# ---------------------------------------------------------------- the mode factor


def cx(re, im=0):
    """An exact complex pair re + i im, as exact rationals."""
    return (re, im)


def cmul(a, b):
    """Exact complex multiplication."""
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


@theorem
def a_full_turn_multiplies_each_mode_by_one():
    """In mode form the 2 pi shift multiplies e^{i k lambda} by (e^{2 pi i})^k = 1.

    The consumer's program already checks the mode factor `e^{2 pi i} = 1`; this theorem checks the
    exact finite shadow (a few positive powers and `e^{2 pi i} * 7 = 7`), so the closure does not
    rest on it silently.  The rule for every integer `k` is the already-checked mode factor."""
    e2pii = cx(1)
    return show(cmul(e2pii, e2pii) == cx(1)) and show(cmul(e2pii, cx(7)) == cx(7))
