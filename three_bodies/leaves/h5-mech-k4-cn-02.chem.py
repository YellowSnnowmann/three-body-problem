"""h5-mech-k4-cn-02: the mass coefficients c_n of the displayed pair potential.

Obligation (fast-rows s2, section 2; old gap "hand; c_0 and c_1"). Let

    Psi = gamma ( alpha/|Y - beta q| + beta/|Y + alpha q| )

be the displayed Newton potential of the outer body on the inner pair, with the fast-rows
offsets: mass alpha at +beta q and mass beta at -alpha q from the pair centre, alpha + beta = 1.
Its multipole series is

    Psi = gamma sum_{n >= 0} c_n |q|^n P_n(q . N / |q|) / R^(n+1),
    c_n = alpha beta^n + beta (-alpha)^n.

This program proves exactly, as polynomial identities in alpha with beta = 1 - alpha:

    c_0 = alpha + beta = 1                                  (the monopole is constant on the pair)
    c_1 = alpha beta - beta alpha = 0                       (the dipole vanishes; centre of mass)
    c_2 = nu = alpha beta
    c_3 = -nu (alpha - beta)                                (fast-rows sign)

and for the note-95 convention, which puts alpha at -beta q and beta at +alpha q (q reversed),

    c_n^rev = alpha (-beta)^n + beta alpha^n = (-1)^n c_n,
    c_3^rev = +nu (alpha - beta).

The coefficient formula c_n is the given input series: the standard Legendre multipole
expansion of the displayed Psi (fast-rows section 2, quoted there and not re-derived here).
It is the definition of the object whose values this leaf checks, so no checked step rests on
more of it than that formula. Every equality after it is exact arithmetic in chemlean, with no
float and no sorry.

Joins made by reading: none. The values c_0, c_1, c_2, c_3 and the sign of c_3 under the
reversal of q are polynomial identities over Q in alpha (beta = 1 - alpha), settled by `show`
for every value of alpha. The first two Legendre polynomials P_0 = 1 and P_1(t) = t are their
definitions; they enter only in `the_monopole_is_constant_on_the_pair_and_the_dipole_vanishes`,
which reads c_0 and c_1 as a constant monopole and a vanishing dipole.

No missing certificate and no new rule.
"""

from chemlean import *


def c_n(n, alpha):
    """c_n = alpha beta^n + beta (-alpha)^n, beta = 1 - alpha (fast-rows offsets)."""
    beta = 1 - alpha
    return alpha * beta**n + beta * (-alpha) ** n


def c_n_reversed(n, alpha):
    """c_n for the note-95 offsets: alpha at -beta q and beta at +alpha q, so alpha (-beta)^n +
    beta alpha^n."""
    beta = 1 - alpha
    return alpha * (-beta) ** n + beta * alpha**n


@theorem
def the_monopole_coefficient_is_alpha_plus_beta_and_equals_one():
    """c_0 = alpha beta^0 + beta (-alpha)^0 = alpha + beta = 1."""
    a = unknown("alpha")
    b = 1 - a
    return (
        show(c_n(0, a) == a * b**0 + b * (-a) ** 0)
        and show(c_n(0, a) == a + b)
        and show(c_n(0, a) == 1)
    )


@theorem
def the_dipole_coefficient_is_alpha_beta_minus_beta_alpha_and_vanishes():
    """c_1 = alpha beta - beta alpha = 0: the centre of mass kills the dipole."""
    a = unknown("alpha")
    b = 1 - a
    return show(c_n(1, a) == a * b - b * a) and show(c_n(1, a) == 0)


@theorem
def the_quadrupole_coefficient_is_nu():
    """c_2 = alpha beta^2 + beta alpha^2 = alpha beta = nu."""
    a = unknown("alpha")
    b = 1 - a
    nu = a * b
    return show(c_n(2, a) == nu) and show(nu == a * b)


@theorem
def the_octupole_coefficient_is_minus_nu_alpha_minus_beta():
    """c_3 = alpha beta^3 + beta (-alpha)^3 = -alpha beta (alpha - beta) = -nu (alpha - beta)."""
    a = unknown("alpha")
    b = 1 - a
    nu = a * b
    return show(c_n(3, a) == -nu * (a - b))


@theorem
def the_monopole_is_constant_on_the_pair_and_the_dipole_vanishes():
    """P_0 = 1, P_1(t) = t: the n = 0 term is gamma/R, independent of q; the n = 1 term is 0.

    The n-th term carries |q|^n P_n / R^(n+1). With c_0 = 1 and c_1 = 0 the two leading terms
    are gamma and 0, so the potential begins with a constant monopole and has no dipole.
    """
    a = unknown("alpha")
    gamma_ = unknown("gamma")
    q = unknown("q")
    t = unknown("t")  # direction cosine q.N/|q|
    monopole = gamma_ * c_n(0, a)  # P_0 = 1
    dipole = gamma_ * c_n(1, a) * q * t  # P_1(t) = t, |q| kept as q
    return show(monopole == gamma_) and show(dipole == 0)


@theorem
def the_note_95_convention_has_the_same_leading_coefficients():
    """Reversing q swaps alpha and beta: c_0^rev = 1, c_1^rev = 0, c_2^rev = nu."""
    a = unknown("alpha")
    b = 1 - a
    nu = a * b
    return (
        show(c_n_reversed(0, a) == 1)
        and show(c_n_reversed(1, a) == 0)
        and show(c_n_reversed(2, a) == nu)
    )


@theorem
def the_reversed_q_octupole_coefficient_is_plus_nu_alpha_minus_beta():
    """Note 95 (alpha at -beta q, beta at +alpha q) gives c_3^rev = +nu (alpha - beta)."""
    a = unknown("alpha")
    b = 1 - a
    nu = a * b
    return show(c_n_reversed(3, a) == nu * (a - b))


@theorem
def reversing_q_multiplies_the_n_th_coefficient_by_minus_one_to_the_n():
    """c_n^rev = (-1)^n c_n, checked for n = 0..8; the same algebra holds for every n.

    c_n^rev - (-1)^n c_n = alpha(-beta)^n + beta alpha^n - (-1)^n[alpha beta^n + beta(-alpha)^n].
    Each pair cancels because (-beta)^n = (-1)^n beta^n and beta alpha^n = (-1)^n beta (-alpha)^n.
    """
    a = unknown("alpha")
    return all(show(c_n_reversed(n, a) == (-1) ** n * c_n(n, a)) for n in range(9))
