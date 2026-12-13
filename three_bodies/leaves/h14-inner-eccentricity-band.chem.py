"""Scalar checks for lemma h14-inner-eccentricity-band (see h14-inner-eccentricity-band.md).

Joins by reading, not checked here:
  J1  Note 89 (3) is true as written (only its algebra is used here, not its proof).
  J2  The definitions of note 95 section 1: E = eps + rho B - Psi with eps the physical inner
      energy, and the energy bounds of note 95 section 2 (r closest gap, |u| bounded).
  (J3 of an earlier draft is gone: the tide bound is derived in section 4, step 1, of the note.)
  J4  The window of 20 physical time units (7 axis units, a <= 2) on one side of each point of the traverse.
This file checks only the arithmetic that joins those facts. A float run is not used.
"""

from chemlean import *


@theorem
def taylor_weights_give_the_tide_constant():
    """alpha, beta > 0 with alpha + beta = 1: (alpha beta^2 + beta alpha^2)/2 * 2 = alpha beta <= 1/4."""
    al, be = unknown("al"), unknown("be")
    with given(al > 0, be > 0, al + be == 1):
        weights = (al * be * be + be * al * al) / 2 * 2
        return show(weights == al * be) and show(al * be <= exact("1/4"))


@theorem
def tide_constant_after_halving_the_distance():
    """With r <= R/2 the second derivative of 1/|x| is at most 2/(R/2)^3 = 16/R^3 on the segment.

    So |Psi| <= Lambda * (1/4) * ... is covered by the safe round bound 8 gamma r^2 / R^3:
    Lambda * nu = gamma, and alpha beta <= 1/4 gives gamma r^2 / (R - r)^3 <= 8 gamma r^2 / R^3.
    """
    R, r = unknown("R"), unknown("r")
    with given(R > 0, r > 0, 2 * r <= R):
        # (R - r) >= R/2, so 1/(R-r)^3 <= 8/R^3, written without division
        return show(R - r >= R / 2) and show((R - r) ** 3 * 8 >= R**3)


@theorem
def the_constant_of_note_89_section_5():
    """157 * 16 = 2512, the factor in p >= d - 2512 gamma a^4 / R^3."""
    return 157 * 16 == 2512


@theorem
def the_explicit_tail_constant():
    """kappa1 = gamma (1024 r_max^2 + 1286144) from 2 * 8 * 64 and 2512 * 8 * 64."""
    return 2 * 8 * 64 == 1024 and 2512 * 8 * 64 == 1286144


@theorem
def the_outer_distance_floor():
    """If y = S p / (rho sqrt K) <= 29/100 then (1-y)^2 >= 1/2, so R >= (1-y)^2/(2 p^2) >= 1/(4 p^2)."""
    y = unknown("y")
    with given(y >= 0, y <= exact("29/100")):
        return show((1 - y) ** 2 >= exact("1/2"))


@theorem
def a_closest_gap_bound_from_energy():
    """r * (-E) <= 1 + Lambda and -E >= 1/3 give r <= 3 (1 + Lambda)."""
    r, mE, Lam = unknown("r"), unknown("mE"), unknown("Lam")
    with given(r > 0, Lam >= 0, mE >= exact("1/3"), r * mE <= 1 + Lam):
        return show(r <= 3 * (1 + Lam))


@theorem
def inverse_axis_from_energy_identity():
    """eps = E - rho B + Psi.  With E = -1/2 + D P, -rho B = x P, sigma = eps + 1/2:
    sigma = (x + D) P + Psi and 1/a = -2 eps = 1 - 2 sigma."""
    x, D, P, Psi, eps = (unknown(n) for n in ("x", "D", "P", "Psi", "eps"))
    with given(eps == -exact("1/2") + D * P + x * P + Psi):
        sigma = eps + exact("1/2")
        return show(sigma == (x + D) * P + Psi) and show(-2 * eps == 1 - 2 * sigma)


@theorem
def semi_major_axis_at_most_two():
    """a (1 - 2 sigma) = 1 and sigma <= 1/4 give a <= 2 (and a > 0)."""
    a, s = unknown("a"), unknown("s")
    with given(a > 0, a * (1 - 2 * s) == 1, s <= exact("1/4")):
        return show(a <= 2)


@theorem
def pericentre_floor_gives_the_eccentricity_bound():
    """Note 89 (3) contrapositive in unit-axis form: 1 - e >= inv - mu with inv = 1/a = 1 - 2 sigma.
    Then e <= 2 sigma + mu."""
    e, s, mu, inv = (unknown(n) for n in ("e", "s", "mu", "inv"))
    with given(inv == 1 - 2 * s, 1 - e >= inv - mu):
        return show(e <= 2 * s + mu)


@theorem
def the_eccentricity_constant_is_fifteen():
    """x <= 6d, |D| <= d, P >= 0, |Psi| <= psi, mu + 2 psi <= d P  imply  e <= 2 sigma + mu <= 15 d P.

    Here sigma = (x + D) P + Psi.  No division by d occurs."""
    x, D, d, P, Psi, psi, mu, e = (unknown(n) for n in ("x", "D", "d", "P", "Psi", "psi", "mu", "e"))
    with given(d > 0, P >= 0, x >= 0, x <= 6 * d, D <= d, D >= -d, Psi <= psi, Psi >= -psi, mu >= 0, mu + 2 * psi <= d * P):
        sigma = (x + D) * P + Psi
        with given(e <= 2 * sigma + mu):
            return show((x + D) * P <= 7 * d * P) and show(e <= 15 * d * P)


@theorem
def the_sigma_range_when_energy_clearance_is_at_most_d():
    """x in [d, 6d], |D| <= d, 2|Psi| <= d P: sigma in [-dP/2, 7dP + dP/2], hence |sigma| <= 8 d P."""
    x, D, d, P, Psi = (unknown(n) for n in ("x", "D", "d", "P", "Psi"))
    with given(d > 0, P >= 0, x >= d, x <= 6 * d, D <= d, D >= -d, 2 * Psi <= d * P, -2 * Psi <= d * P):
        sigma = (x + D) * P + Psi
        return show(sigma <= 8 * d * P) and show(sigma >= -8 * d * P)


@theorem
def a_fixed_clearance_eta_gives_a_constant_with_one_over_d():
    """If |D| <= eta only, the same chain gives e <= (12 + 2 eta/d + 1) d P.  For eta fixed the factor
    (12 + 2 eta/d) is unbounded as d -> 0: it is the 1/d that the note asks about."""
    d, eta = unknown("d"), unknown("eta")
    with given(d > 0, eta > 0):
        return show((12 * d + 2 * eta) / d == 12 + 2 * eta / d) and show(2 * eta / d > 0)


@theorem
def traverse_of_x_gives_traverse_of_t_when_the_offset_is_at_most_d():
    """x = t - D with |D| <= d: x = 6d gives t >= 5d, x = d gives t <= 2d (note 184 section 1)."""
    t, D, d = unknown("t"), unknown("D"), unknown("d")
    with given(d > 0, D <= d, D >= -d):
        return show(6 * d + D >= 5 * d) and show(d + D <= 2 * d)


@theorem
def safe_in_physical_units_is_safe_in_axis_units():
    """A gap g >= 1 in units of length is g/a >= 1/a in units of a, for any a > 0."""
    g, a = unknown("g"), unknown("a")
    with given(g >= 1, a > 0):
        return show(g / a >= 1 / a)


@theorem
def band_dynamics_joins_are_open():
    """The steps that rest on reading, named so --sorries lists them."""
    return (
        sorry("J1: note 89 (3) as a sufficient hit condition, with its hypothesis (1) at D = R/(2a), is read, not rechecked")
        and sorry("J2: E = eps + rho B - Psi, r <= (1+Lambda)/(-E), and |u|^2/2 <= 1 + Lambda are read from note 95 sections 1 and 2")
        and sorry("J4: a window of 20 physical units (7 axis units) on one side of every point of the traverse: |dx/dt| = O(p^7) from the O(p^8) outer perturbation")
    )
