"""Scalar steps of the lemma r2-g6a-units-dictionary (see the markdown beside it).

Joins by reading, which no program here checks: (1) Newton's equations for three point masses and the
vector algebra of the barycentre (x1 - xc = m2/M (x1 - x2), and so on); (2) that the unit change is
the chain rule for q(t) = a q~(t~) with t = T t~; (3) the reading of notes 89 and 95 for what each
symbol means. Each theorem checks only the real-number step that follows from such facts. Nothing
here is a sorry: the vector steps are by hand in the markdown.
"""

from chemlean import *


@theorem
def tide_coefficient_is_gamma():
    """The tide, scaled: (a^2/mu) * (G m3 / a^2) = m3/(m1+m2) = gamma, with mu = G (m1+m2)."""
    a, G, m1, m2, m3 = (unknown(n) for n in ("a", "G", "m1", "m2", "m3"))
    with given(a > 0, G > 0, m1 > 0, m2 > 0, m3 > 0):
        return show((a**2 / (G * (m1 + m2))) * (G * m3 / a**2) == m3 / (m1 + m2))


@theorem
def kepler_term_coefficient_is_one():
    """The Kepler term, scaled: (a^2/mu) * (mu a / a^3) = 1, so q~'' = -q~/r~^3 + ... has parameter one."""
    a, mu = unknown("a"), unknown("mu")
    with given(a > 0, mu > 0):
        return show((a**2 / mu) * (mu * a / a**3) == 1)


@theorem
def inner_energy_is_minus_one_half():
    """With a = -mu/(2 eps), the scaled energy (a/mu) eps equals -1/2, so rho = -2 eps~ = 1."""
    eps, mu = unknown("eps"), unknown("mu")
    with given(eps < 0, mu > 0):
        a = -mu / (2 * eps)
        return show((a / mu) * eps == -1 / 2)


@theorem
def centre_offsets_add_to_one():
    """alpha + beta = 1, so the two offsets from the pair centre add to the separation q."""
    m1, m2 = unknown("m1"), unknown("m2")
    with given(m1 > 0, m2 > 0):
        return show(m1 / (m1 + m2) + m2 / (m1 + m2) == 1)


@theorem
def outer_pull_has_mass_K_alpha():
    """In Y'', body 1 enters with m1 + alpha m3 = alpha (m1+m2) (1+gamma); so K = 1+gamma, weight alpha."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2
        return show(m1 + (m1 / M) * m3 == (m1 / M) * M * (1 + m3 / M)) and show(
            m2 + (m2 / M) * m3 == (m2 / M) * M * (1 + m3 / M)
        )


@theorem
def mass_ratio_of_outer_to_inner_is_rho():
    """(outer reduced mass)/(inner reduced mass) = (gamma/nu)/(1+gamma) = rho of note 95."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2
        gamma, nu = m3 / M, (m1 / M) * (m2 / M)
        outer = m3 * M / (M + m3)
        inner = m1 * m2 / M
        return show(outer / inner == (gamma / nu) / (1 + gamma))


@theorem
def coupling_prefactor_is_lambda():
    """The coupling G m3 M, over the centre energy G m1 m2, is m3 M/(m1 m2) = gamma/nu = lambda (note 95)."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2
        gamma, nu = m3 / M, (m1 / M) * (m2 / M)
        return show(m3 * M / (m1 * m2) == gamma / nu)


@theorem
def outer_energy_coefficient_is_K():
    """m_out * G (M+m3) / R = G m3 M / R, so the outer Kepler term is B = |V|^2/2 - K/R at mu = 1."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2
        return show((m3 * M / (M + m3)) * (M + m3) == m3 * M)


@theorem
def velocity_scale_is_sqrt_mu_over_a():
    """Length a over time sqrt(a^3/mu): with a = sa^2, mu = sm^2 this is sm/sa = sqrt(mu/a)."""
    sa, sm = unknown("sa"), unknown("sm")
    with given(sa > 0, sm > 0):
        return show(sa**2 / (sa**3 / sm) == sm / sa)


@theorem
def floor_and_units_compose():
    """Units of 95 then 89 give units of 89: d * a95 = a, and sqrt(d^3/mu) * a95^(3/2) = sqrt(a^3/mu).

    With d = sd^2... squares: (d^3/mu) a95^3 = (d a95)^3/mu.
    """
    d, a95, mu = unknown("d"), unknown("a95"), unknown("mu")
    with given(d > 0, a95 > 0, mu > 0):
        return show((d**3 / mu) * a95**3 == (d * a95) ** 3 / mu)


@theorem
def floor_in_axis_units():
    """A physical gap g >= d is g~ = g/a >= d/a = 1/a95 where a = d a95."""
    d, a95, g = unknown("d"), unknown("a95"), unknown("g")
    with given(d > 0, a95 > 0, g >= d):
        return show(g / (d * a95) >= 1 / a95)


@theorem
def seven_axis_units_are_below_twenty_for_axis_at_most_two():
    """7 a^(3/2) < 20 when 0 < a <= 2. Put b = sqrt(a): b^2 <= 2, so b < 1.4143 and 7 b^3 <= 14 b < 20."""
    b = unknown("b")
    with given(b > 0, b * b <= 2):
        small = show(b < exact("1.4143"))
        return small and show(7 * b * b * b < 20)


@theorem
def seven_times_two_to_three_halves_is_below_twenty():
    """The boundary case a = 2, x = 2^(3/2): x^2 = 8 (used as x^2 <= 8), so 7x < 20 since 49*8 = 392 < 400."""
    x = unknown("x")
    with given(x > 0, x * x <= 8):
        return show(7 * x < 20)


@theorem
def the_dictionary_checks_that_can_be_checked():
    """All scalar steps together. The vector steps (tide, barycentre, Y'') are by hand."""
    return (
        tide_coefficient_is_gamma()
        and kepler_term_coefficient_is_one()
        and inner_energy_is_minus_one_half()
        and centre_offsets_add_to_one()
        and outer_pull_has_mass_K_alpha()
        and mass_ratio_of_outer_to_inner_is_rho()
        and coupling_prefactor_is_lambda()
        and outer_energy_coefficient_is_K()
        and velocity_scale_is_sqrt_mu_over_a()
        and floor_and_units_compose()
        and floor_in_axis_units()
        and seven_axis_units_are_below_twenty_for_axis_at_most_two()
        and seven_times_two_to_three_halves_is_below_twenty()
    )
