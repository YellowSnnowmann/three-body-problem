"""Scalar checks for the shared join h6-shared-join-12-h-kepler-global-flow (see the .md beside it).

The join is the global real Kepler flow on the negative-energy, nonradial surface.  For the inner
relative state (q,p) in R^n x R^n (n = 2 or 3), with

    E = |p|^2/(2 mu) - mu/|q|,     L = |q x p|,     q' = p/mu,     p' = -mu q/|q|^3,

the claim is: if E < 0 and L > 0, the real flow exists for all real time; the negative-energy
surface is bounded by |q| <= -mu/E = 2a, a = -mu/(2E); and the orbit obeys the two-sided radial
trap r_- <= |q| <= r_+, with r_- >= L^2/(2 mu^2) > 0.  Consequently, for a compact set K of real
states with E in [E_-, E_+] and L >= l_0 > 0, the image K_* = Phi_{[-T_*,T_*]}(K) of any finite
time window is compact and disjoint from {q = 0}.

This program checks only the finite scalar algebra of the proof:

  * the energy identity E >= -mu/|q| gives |q| <= -mu/E on E < 0;
  * the pointwise inequality E >= L^2/(2 mu r^2) - mu/r is A r^2 - mu r + L^2/(2 mu) <= 0,
    with A = -E > 0;
  * that quadratic factors as A (r - r_-)(r - r_+) with r_pm = (mu +- sqrt(D))/(2A),
    D = mu^2 - 2 A L^2/mu, and its roots have sum mu/A and product L^2/(2 mu A);
  * the rationalization r_- = L^2/(mu (mu + sqrt D)), the floor r_- >= L^2/(2 mu^2), the
    strict positivity r_- > 0 when L > 0, and the cap r_+ <= mu/A = -mu/E;
  * the uniform floor r >= l_0^2/(2 mu^2) on K and the speed cap |p|^2 <= 2 mu (E_+ + mu/r_0);
  * the degenerate sample L = 0 giving r_- = 0, which is why L > 0 is a hypothesis;
  * an exact eccentric sample with a = 5, e = 3/5 and turning points 2 and 8.

It proves no ODE, compactness or continuity statement.  Local existence, continuation, smooth
dependence on initial data and 'the continuous image of a compact set is compact' are the standard
analysis base stated in the .md, and the global-existence argument is the hand proof there.  No
float run is made.  There is no named sorry.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------- the energy caps the radius


@theorem
def the_energy_caps_the_radius():
    """On E = p2/(2 mu) - mu/r < 0, the kinetic term p2/(2 mu) >= 0 gives E >= -mu/r, hence
    r <= mu/(-E) = -mu/E = 2a with a = -mu/(2E).  No angular momentum is used here."""
    E, mu, r, p2 = (unknown(n) for n in ("E", "mu", "r", "p2"))
    ex = [E == -1, mu == 1, r == 1, p2 == 0]
    with given(mu > 0, r > 0, example=ex):  # noqa: SIM117
        with given(E < 0, p2 >= 0, p2 / (2 * mu) - mu / r == E, example=ex):
            return show(r <= -mu / E)


# ---------------------------------------------------------------- the pointwise radial trap


@theorem
def the_quadratic_comes_from_energy_and_angular_momentum():
    """At any state |p|^2 >= L^2/r^2 (the component of p along q contributes a square too), so
    E >= L^2/(2 mu r^2) - mu/r.  With A = -E > 0 this is A r^2 - mu r + L^2/(2 mu) <= 0."""
    A, mu, L, r = (unknown(n) for n in ("A", "mu", "L", "r"))
    ex = [A == 1, mu == 2, L == 1, r == 1]
    with given(A > 0, mu > 0, L > 0, r > 0, example=ex):  # noqa: SIM117
        with given(L**2 / (2 * mu * r**2) - mu / r <= -A, example=ex):
            return show(A * r**2 - mu * r + L**2 / (2 * mu) <= 0)


@theorem
def the_quadratic_factors_through_its_roots():
    """With s^2 = D = mu^2 - 2 A L^2/mu >= 0 and r_pm = (mu +- s)/(2A), the quadratic is
    A (r - r_-)(r - r_+).  This is the factorization used to read the trap off its sign."""
    A, mu, L, s, r = (unknown(n) for n in ("A", "mu", "L", "s", "r"))
    ex = [A == 1, mu == 2, L == 2, s == 0, r == 1]
    with given(A > 0, mu > 0, L > 0, s >= 0, example=ex):  # noqa: SIM117
        with given(s**2 == mu**2 - 2 * A * L**2 / mu, example=ex):
            r_minus = (mu - s) / (2 * A)
            r_plus = (mu + s) / (2 * A)
            return show(A * (r - r_minus) * (r - r_plus) == A * r**2 - mu * r + L**2 / (2 * mu))


@theorem
def vieta_sum_and_product_of_the_roots():
    """The roots r_pm = (mu +- s)/(2A) have sum mu/A and product L^2/(2 mu A); these are the
    coefficients of the quadratic, so no root formula beyond s^2 = D is used."""
    A, mu, L, s = (unknown(n) for n in ("A", "mu", "L", "s"))
    ex = [A == 1, mu == 2, L == 2, s == 0]
    with given(A > 0, mu > 0, L > 0, s >= 0, example=ex):  # noqa: SIM117
        with given(s**2 == mu**2 - 2 * A * L**2 / mu, example=ex):
            r_minus = (mu - s) / (2 * A)
            r_plus = (mu + s) / (2 * A)
            return show(r_minus + r_plus == mu / A) and show(
                r_minus * r_plus == L**2 / (2 * mu * A)
            )


@theorem
def the_lower_root_is_rationalized():
    """Rationalizing r_- = (mu - s)/(2A) with s^2 = mu^2 - 2 A L^2/mu gives
    r_- = L^2/(mu (mu + s)).  This is what makes the lower bound exact.  The identity is
    algebraic whenever mu + s != 0; here mu > 0 and s >= 0, so the denominator is positive."""
    A, mu, L, s = (unknown(n) for n in ("A", "mu", "L", "s"))
    ex = [A == 1, mu == 2, L == 2, s == 0]
    with given(A > 0, mu > 0, L > 0, s >= 0, example=ex):  # noqa: SIM117
        with given(s**2 == mu**2 - 2 * A * L**2 / mu, example=ex):
            return show((mu - s) / (2 * A) == L**2 / (mu * (mu + s)))


@theorem
def the_lower_root_is_at_least_l_squared_over_two_mu_squared():
    """0 <= s <= mu gives mu + s <= 2 mu, so r_- = L^2/(mu (mu + s)) >= L^2/(2 mu^2).  On K,
    L >= l_0 then gives the uniform floor r >= l_0^2/(2 mu^2) > 0."""
    mu, L, s = (unknown(n) for n in ("mu", "L", "s"))
    ex = [mu == 2, L == 1, s == 1]
    with given(mu > 0, L > 0, s >= 0, s <= mu, example=ex):
        return show(L**2 / (mu * (mu + s)) >= L**2 / (2 * mu**2))


@theorem
def the_lower_root_is_positive_when_l_is_positive():
    """With L > 0 one has D = mu^2 - 2 A L^2/mu < mu^2, hence s < mu and r_- = (mu - s)/(2A) > 0.
    This is the step that fails at L = 0, where s = mu."""
    A, mu, L, s = (unknown(n) for n in ("A", "mu", "L", "s"))
    ex = [A == 1, mu == 2, L == 2, s == 0]
    with given(A > 0, mu > 0, L > 0, s >= 0, s < mu, example=ex):
        return show((mu - s) / (2 * A) > 0)


@theorem
def the_upper_root_is_at_most_mu_over_a_minus_e():
    """0 <= s <= mu gives r_+ = (mu + s)/(2A) <= mu/A = -mu/E.  This is the same ceiling the
    energy alone gives, now read off the trap."""
    A, mu, s = (unknown(n) for n in ("A", "mu", "s"))
    ex = [A == 1, mu == 2, s == 1]
    with given(A > 0, mu > 0, s >= 0, s <= mu, example=ex):
        return show((mu + s) / (2 * A) <= mu / A)


# ---------------------------------------------------------------- the uniform bounds on K


@theorem
def the_uniform_collision_floor_on_k():
    """If L >= l_0 and r >= L^2/(2 mu^2) then r >= l_0^2/(2 mu^2).  This is the uniform positive
    distance from {q = 0} on the compact set K, without any ellipse-invariant bookkeeping."""
    mu, L, l0, r = (unknown(n) for n in ("mu", "L", "l0", "r"))
    ex = [mu == 2, L == 3, l0 == 2, r == 9]
    with given(mu > 0, l0 > 0, example=ex):  # noqa: SIM117
        with given(l0 <= L, r >= L**2 / (2 * mu**2), example=ex):
            return show(r >= l0**2 / (2 * mu**2))


@theorem
def the_speed_is_capped_by_the_energy_and_the_floor():
    """|p|^2 = 2 mu (E + mu/r) with E <= E_+ and r >= r_0 gives |p|^2 <= 2 mu (E_+ + mu/r_0),
    the velocity half of the compact confinement box."""
    mu, E, E_plus, r, r0, p2 = (unknown(n) for n in ("mu", "E", "E_plus", "r", "r0", "p2"))
    ex = [mu == 1, E == -1, E_plus == -1, r == 1, r0 == 1, p2 == 0]
    with given(mu > 0, r > 0, r0 > 0, example=ex):  # noqa: SIM117
        with given(E_plus >= E, E_plus < 0, r >= r0, example=ex):
            with given(p2 == 2 * mu * (E + mu / r), example=ex):
                return show(p2 <= 2 * mu * (E_plus + mu / r0))


# ------------------------------------------------ samples: sharpness and one ellipse


@theorem
def the_lower_bound_degenerates_when_l_is_zero():
    """L = 0 gives D = mu^2, s = mu and r_- = 0: the radial orbit reaches q = 0, so the hypothesis
    L > 0 cannot be dropped.  This is the exact reason the join is stated on the nonradial set."""
    mu = Fraction(1)
    A = Fraction(1, 2)
    s = Fraction(1)
    return show((mu - s) / (2 * A) == 0) and show(s == mu)


@theorem
def an_eccentric_sample_has_the_expected_turning_points():
    """mu = 1, a = 5, e = 3/5: L^2 = mu^2 a (1 - e^2) = 16/5, A = 1/10, D = 9/25, s = 3/5,
    so r_- = 2 = a(1-e) and r_+ = 8 = a(1+e).  An exact check that the root formula gives the
    Kepler turning points, with no float used."""
    mu = Fraction(1)
    a = Fraction(5)
    e = Fraction(3, 5)
    A = mu / (2 * a)
    L2 = mu**2 * a * (1 - e**2)
    D = mu**2 - 2 * A * L2 / mu
    return (
        show(Fraction(9, 25) == D)
        and show((mu - Fraction(3, 5)) / (2 * A) == 2)
        and show((mu + Fraction(3, 5)) / (2 * A) == 8)
    )
