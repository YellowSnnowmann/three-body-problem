"""Exact checks for shared join h6-shared-join-26-h-r-plus-d-free
(see the .md beside this file).

The shared statement is that on the safe prefix the physical inner separation `r` is bounded by
an explicit constant `r_+ = 4` that carries no band width `d`. The one unproved input is the
note 185 section 2 sentence (read):

    the physical inner energy eps = |u|^2/2 - 1/r lies between -1 and -1/2 + O(p),

so for p <= p_0 with O(p) <= 1/4 it lies at most -1/4:

    eps <= -1/4.                                                            (E)

Everything else is exact algebra, checked here for arbitrary reals:

  * eps = u2/2 - 1/r with u2 = |u|^2 >= 0 and r > 0 gives 1/r >= -eps, hence r <= -1/eps
    (`the_radius_is_at_most_minus_one_over_the_inner_energy`);
  * with (E), r <= 4 (`eps_at_most_minus_a_quarter_gives_radius_at_most_four`): this is the
    explicit d-free constant r_+ = 4;
  * the consumer substitution: r <= r_+ and xi p^2 R = 1 give r^2/R^3 <= r_+^2 p^6 xi^3, hence
    G m3 M r^2/R^3 <= G m3 M r_+^2 p^6 xi^3 (`the_tide_factor_substitution`);
  * the same bound with an arbitrary d > 0 adjoined, recording that d is not a parameter of the
    constant (`the_substitution_does_not_use_d`).

The program proves no dynamics and no estimate from note 185. The energy bound (E) is the read
join; the two radius theorems are conditional on it (`with given(...)`).
"""

from chemlean import *


@theorem
def the_radius_is_at_most_minus_one_over_the_inner_energy():
    """Let u2 = |u|^2 >= 0, r > 0 and eps = u2/2 - 1/r < 0. Then 1/r >= -eps, so r <= -1/eps.

    This is the exact algebra behind the note 185 section 2 sentence "r = O(1)": the kinetic
    term u2/2 is not negative, so the inner energy eps cannot be smaller than -1/r.
    """
    u2, r, eps = unknown("u2"), unknown("r"), unknown("eps")
    with given(
        u2 >= 0,
        r > 0,
        eps * r == u2 * r / 2 - 1,
        eps < 0,
        example=[u2 == 0, r == 2, eps == exact("-1/2")],
    ):
        return show(r * (-eps) <= 1)


@theorem
def eps_at_most_minus_a_quarter_gives_radius_at_most_four():
    """If in addition eps <= -1/4, then r <= 4. This is the explicit constant r_+ = 4.

    The hypothesis eps <= -1/4 is the note 185 section 2 bound (E): the physical inner energy is
    at most -1/2 + O(p) <= -1/4 for small p. The conclusion is free of d, since (E) is.
    """
    u2, r, eps = unknown("u2"), unknown("r"), unknown("eps")
    with given(
        u2 >= 0,
        r > 0,
        eps * r == u2 * r / 2 - 1,
        eps <= -1 / 4,
        example=[u2 == 0, r == 4, eps == exact("-1/4")],
    ):
        return show(r <= 4)


@theorem
def the_tide_factor_substitution():
    """Consumer substitution: r <= r_+ and xi p^2 R = 1 imply r^2/R^3 <= r_+^2 p^6 xi^3.

    Consequently G m3 M r^2/R^3 <= G m3 M r_+^2 p^6 xi^3. This is exactly the algebra of
    `the_tidal_potential_bound` in h4-k4-cnew-mean-tide-bound after its mass step 3 mu <= M,
    with the consumer's `r_+` supplied by the explicit constant 4 of this leaf.
    """
    G, m3, M, r, rplus, R, p, xi = (
        unknown("G"),
        unknown("m3"),
        unknown("M"),
        unknown("r"),
        unknown("rplus"),
        unknown("R"),
        unknown("p"),
        unknown("xi"),
    )
    with given(
        G > 0,
        m3 > 0,
        M > 0,
        r >= 0,
        rplus >= 0,
        r <= rplus,
        R > 0,
        p > 0,
        xi > 0,
        xi * p * p * R == 1,
        example=[
            G == 1,
            m3 == 1,
            M == 1,
            r == 4,
            rplus == 4,
            R == 1,
            p == 1,
            xi == 1,
        ],
    ):
        return show(r * r / R**3 <= rplus**2 * p**6 * xi**3) and show(
            G * m3 * M * r * r / R**3 <= G * m3 * M * rplus**2 * p**6 * xi**3
        )


@theorem
def the_substitution_does_not_use_d():
    """The same substitution with an arbitrary d > 0 adjoined.

    The band width d does not appear in the radius bound r <= r_+ or in the chart relation
    xi p^2 R = 1, so it cannot appear in the conclusion. This records the d-freeness at the
    level of the algebra: changing d alone leaves the bound unchanged.
    """
    G, m3, M, r, rplus, R, p, xi, d = (
        unknown("G"),
        unknown("m3"),
        unknown("M"),
        unknown("r"),
        unknown("rplus"),
        unknown("R"),
        unknown("p"),
        unknown("xi"),
        unknown("d"),
    )
    with given(
        G > 0,
        m3 > 0,
        M > 0,
        r >= 0,
        rplus >= 0,
        r <= rplus,
        R > 0,
        p > 0,
        xi > 0,
        xi * p * p * R == 1,
        d > 0,
        example=[
            G == 1,
            m3 == 1,
            M == 1,
            r == 4,
            rplus == 4,
            R == 1,
            p == 1,
            xi == 1,
            d == 1,
        ],
    ):
        return show(G * m3 * M * r * r / R**3 <= G * m3 * M * rplus**2 * p**6 * xi**3)
