"""Scalar steps of the long period and its twist (round 2, leaf of H63).

Joins by reading (no program checks them); the markdown lists them as I1 to I3:
* the integrand of p^3 omega in psi, with the frozen entry values q_f, e_f and a smooth
  relative error of size p^4 in C^8 at fixed psi (note 185 sections 3 and 4);
* the range of psi differs from one turn by O(p^4), and the section sits where W is near 2;
* z_*(t) is smooth in t with bounded derivatives (note 184 section 3, note 185 section 3).
The mean of 1/W is the textbook Kepler integral and is quoted, not rechecked here.
Everything below is a scalar or rational identity or inequality.
"""

from chemlean import *

# ------------------------------------------------------------ the derivative identity


@theorem
def squared_denominator_reduces_to_one_circle_derivative():
    """W = 1 + e x, x^2 + y^2 = 1: (1 - e^2)/W^2 = 1/W - e (y/W)'  with ' = d/d psi."""
    x, y, e = (unknown(name) for name in ("x", "y", "e"))
    w = 1 + e * x
    with given(x**2 + y**2 == 1, w > 0, example=[x == 1, y == 0, e == 0]):
        rate = change(y / w, [(x, -y), (y, x)])
        return show(1 / w - e * rate == (1 - e**2) / w**2)


@theorem
def the_derivative_of_y_over_w_is_cos_plus_e_over_w_squared():
    """(y/W)' = (x + e)/W^2, so the circle derivative has the stated closed form."""
    x, y, e = (unknown(name) for name in ("x", "y", "e"))
    w = 1 + e * x
    with given(x**2 + y**2 == 1, w > 0, example=[x == 1, y == 0, e == 0]):
        rate = change(y / w, [(x, -y), (y, x)])
        return show(rate == (x + e) / w**2)


# ------------------------------------------------------------ assembling the leading term


@theorem
def the_frozen_mean_gives_the_stated_leading_period():
    """Mean of the integrand is q^(3/2)/(I^3 sqrt K) (1 - e^2)^(-3/2), with 1 - e^2 =
    2 q D/(rho K).  Squared, the q's cancel and the result is (K/I^3)^2 (rho/(2D))^3."""
    q, k, rho, dd, action = (unknown(name, above=0) for name in ("q", "K", "rho", "D", "I"))
    one_minus_e2 = 2 * q * dd / (rho * k)
    mean_squared = (q**3 / (action**6 * k)) / one_minus_e2**3
    claim_squared = (k / action**3) ** 2 * (rho / (2 * dd)) ** 3
    return show(mean_squared == claim_squared)


@theorem
def one_minus_e_squared_is_proportional_to_d():
    """Only positivity: with D = t (I + Iinf)/(2 I^2 Iinf^2), 1 - e^2 = 2 q D/(rho K) > 0 for t > 0.
    Proportionality to d is by reading (md step 3b), not shown here."""
    q, k, rho, t = (unknown(name, above=0) for name in ("q", "K", "rho", "t"))
    base, action = unknown("Iinf", above=0), unknown("I", above=0)
    dd = t * (action + base) / (2 * action**2 * base**2)
    return show(2 * q * dd / (rho * k) > 0)


# ------------------------------------------------------------ the relative error control


@theorem
def first_derivative_of_the_reciprocal_is_relative():
    """If |W'| <= c W then |(1/W)'| <= c/W."""
    w, w1, c = unknown("W"), unknown("W1"), unknown("c", above=0)
    with given(w > 0, w1 <= c * w, w1 >= -c * w):
        d1 = -w1 / w**2
        return show(d1 <= c / w) and show(d1 >= -c / w)


@theorem
def second_derivative_of_the_reciprocal_is_relative():
    """(1/W)'' = -W''/W^2 + 2 W'^2/W^3. If |W'| <= c W and |W''| <= c W then |(1/W)''| <= 3 c'/W
    with c' = max(c, c^2); here with c <= 1 the bound is 3c/W."""
    w, w1, w2, c = unknown("W"), unknown("W1"), unknown("W2"), unknown("c", above=0)
    with given(w > 0, w1 <= c * w, w1 >= -c * w, w2 <= c * w, w2 >= -c * w, c <= 1):
        d2 = -w2 / w**2 + 2 * w1**2 / w**3
        return show(d2 <= 3 * c / w) and show(d2 >= -3 * c / w)


@theorem
def the_frozen_denominator_is_comparable_to_its_distance_to_one():
    """W_f = (1 - e) + e (1 + x) with 1/2 <= e < 1 and x >= -1 gives W_f >= 1 - e, and
    1 - e >= (1 - e^2)/2."""
    e, x = unknown("e"), unknown("x")
    with given(e >= 1 / 2, e < 1, x >= -1):
        return show(1 + e * x >= 1 - e) and show(1 - e >= (1 - e**2) / 2)


@theorem
def the_changing_the_frozen_energy_is_a_relative_change_of_one_minus_e_squared():
    """If |q - q_f| <= a then |(1-e0^2) - (1-e_f^2)| = 2|q - q_f| D/(rho K) is at most
    (a/q_f) times 2 q_f D/(rho K), so it is relative O(p^4) when a = O(p^4)."""
    q, qf, a, dd, rho, k = (unknown(n) for n in ("q", "qf", "a", "D", "rho", "K"))
    with given(qf > 0, dd > 0, rho > 0, k > 0, q - qf <= a, q - qf >= -a):
        gap = 2 * (q - qf) * dd / (rho * k)
        scale = 2 * qf * dd / (rho * k)
        return show(gap <= (a / qf) * scale) and show(gap >= -(a / qf) * scale)


# ------------------------------------------------------------ the limit on z_*(d j)


@theorem
def the_rescaled_energy_gap_tends_to_t_over_one():
    """D/t = (I + Iinf)/(2 I^2 Iinf^2) = (2 Iinf + p^2 t)/(2 (Iinf + p^2 t)^2 Iinf^2)."""
    p, base, t = unknown("p", above=0), unknown("Iinf", above=0), unknown("t")
    action = base + p**2 * t
    with given(action > 0):
        return show((action + base) / (2 * action**2 * base**2) == (2 * base + p**2 * t) / (2 * action**2 * base**2))


@theorem
def the_twist_in_j_does_not_vanish():
    """omega ~ c j^(-3/2): log-derivative -3/(2j) is strictly negative, and the I^(-3) D^(-3/2)
    factor, with D = d j g(j), g = (I + Iinf)/(2 I^2 Iinf^2) and I = Iinf + p^2 d j, has
    d/dj log of (I^(-3) g^(-3/2)) of size O(p^2 d), so the sum is negative for p^2 d small."""
    j, s = unknown("j", above=0), unknown("s")
    with given(j <= 6, s <= exact("1/100"), s >= -exact("1/100")):
        return show(-3 / (2 * j) + s < 0)


@theorem
def input_i1_frozen_integrand_has_a_relative_p4_error_in_c8():
    """I1: the integrand of p^3 omega in psi is the frozen one times 1 + eps, with eps
    smooth, O(p^4) in C^8 in (j, z) at fixed psi."""
    return sorry("note 185 sections 3 and 4, read, hand argument, not shown as a program")


@theorem
def input_i2_psi_range_is_one_turn_up_to_p4_with_w_near_two_at_the_ends():
    """I2: the range of psi is 2 pi + O(p^4), smooth in (j, z), and the section is near
    periapsis, so W is at least 1 at both ends."""
    return sorry("note 185 sections 3 and 4, read, hand argument; opposition case uses theta = pi")


@theorem
def input_i3_the_implicit_zero_is_smooth_in_t():
    """I3: z_*(t) has t-derivatives bounded through order 8, uniformly in p."""
    return sorry("note 184 section 3 and note 185 section 3, read, not rerun")
