"""Algebra of the leaf r3-k7-clock-regularised-ode (the regularised inner equation).

Setting: q' = u, u' = -q/r^3 + T, r = |q| > 0, rho = 2/r - |u|^2, y = q.u, B = q.T,
f = (1 - rho) r + r B, and d/dtau = r d/dt.  Write U = |u|^2.

Joins by reading, not checked here (each is a named sorry below):
  J1  Calculus: r^2 = q.q gives r r' = q.u, so r' = y/r and dr/dtau = r r' = y.
  J2  Calculus: y' = |u|^2 + q.u' = U - 1/r + B, from u' = -q/r^3 + T and q.q = r^2.
  J3  Regularity: y is C^1 in t, t(tau) is C^1, so r_tau = y is C^1 in tau.
  J4  Linear ODE: k'' + k = 1 with k(0) = r0, k'(0) = y0 is solved by the closed form,
      and subtracting two C^2 functions keeps the equation (linearity).
The program checks the scalar identities built on these.
"""

from chemlean import *


@theorem
def second_derivative_in_the_clock():
    """r_tautau = r * y' = U r - 1 + r B, with y' r = U r - 1 + B r (that is y' = U - 1/r + B).
    Then, with rho r = 2 - U r (that is rho = 2/r - U): r_tautau + r = 1 + (1 - rho) r + r B."""
    r, U, B, rho, yp = (unknown(n) for n in ("r", "U", "B", "rho", "yp"))
    with given(r > 0, rho * r == 2 - U * r, yp * r == U * r - 1 + B * r,
               example=[r == 1, U == 1, B == 0, rho == 1, yp == 0]):
        rtt = r * yp
        return show(rtt == U * r - 1 + r * B) and show(
            rtt + r == 1 + (1 - rho) * r + r * B
        )


@theorem
def sign_of_the_forcing_term():
    """The opposite sign convention (-r B) would give a different f unless B is negated:
    the identity above holds for +rB with B = q.T, and fails for -rB when B != 0."""
    r, U, B, rho, yp = (unknown(n) for n in ("r", "U", "B", "rho", "yp"))
    with given(r > 0, B > 0, rho * r == 2 - U * r, yp * r == U * r - 1 + B * r,
               example=[r == 1, U == 1, B == 1, rho == 1, yp == 1]):
        rtt = r * yp
        return show(rtt + r - (1 + (1 - rho) * r - r * B) == 2 * r * B) and show(
            2 * r * B > 0
        )


@theorem
def kepler_closed_form_solves_the_linear_equation():
    """k = 1 + (r0-1) c + y0 s with c' = -s, s' = c: k'' = -(r0-1) c - y0 s, k'' + k = 1;
    k(0) = r0 (c=1, s=0), k'(0) = y0 (k' = -(r0-1) s + y0 c)."""
    r0, y0, c, s = (unknown(n) for n in ("r0", "y0", "c", "s"))
    with given(example=[r0 == 2, y0 == 1, c == 1, s == 0]):
        k = 1 + (r0 - 1) * c + y0 * s
        kpp = -(r0 - 1) * c - y0 * s
        return show(kpp + k == 1)


@theorem
def initial_data_of_the_difference():
    """delta = r - k: delta(0) = r0 - r0 = 0, delta'(0) = y0 - y0 = 0; and
    delta'' + delta = (1 + f) - 1 = f.  No use of rho0 = 1 is needed here."""
    r0, y0, rtt, r, f, kpp, k = (
        unknown(n) for n in ("r0", "y0", "rtt", "r", "f", "kpp", "k")
    )
    with given(rtt + r == 1 + f, kpp + k == 1, example=[rtt == 0, r == 1, f == 0, kpp == 0, k == 1]):
        return show((rtt - kpp) + (r - k) == f)


@theorem
def calculus_joins():
    """J1 to J4 above."""
    return (
        sorry("J1: chain rule, r^2 = q.q gives r r' = q.u and dr/dtau = r r' = y")
        and sorry("J2: y' = |u|^2 + q.u' = U - 1/r + B, product rule and u' = -q/r^3 + T")
        and sorry("J3: y C^1 in t and t(tau) C^1 give r C^2 in tau")
        and sorry("J4: the closed form of k solves k'' + k = 1, linearity of the equation for delta")
    )


@theorem
def clock_regularised_ode():
    """(i) to (iii) of the leaf."""
    return (
        second_derivative_in_the_clock()
        and sign_of_the_forcing_term()
        and kepler_closed_form_solves_the_linear_equation()
        and initial_data_of_the_difference()
        and calculus_joins()
    )
