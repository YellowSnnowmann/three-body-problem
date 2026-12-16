"""Leaf s1-tidal-force-and-potential-bounds-general: the exact polynomial and mass-fraction steps.

The scalar algebra of the hand proof is checked here, with the segment bound and grad_q Phi = T.
The rest of the analysis (Taylor with remainder along the segment, the Gegenbauer expansion of
(1+2ct+t^2)^(-3/2), the integrals of items 1 to 6) is in the .md file, and two named sorries.

Joins made by reading (no program here checks them):
- J1. That the vector formulas written in the two derivative-norm theorems are D^2F[h,h] and
  D^3F[h,h,h]/6 for F(z) = z/|z|^3 is a hand computation (differentiation and the Gegenbauer
  expansion). The programs now write those vector formulas and check their squared norms, but the
  identification of the formulas with the derivatives stays a read join.
- J1b. The derivative norms are checked at the representative unit pair z = e1,
  h = (c, sqrt(1-c^2), 0). Every unit pair z, h with z.h = c is a rotation of that one, and both
  the dot product and the norm are rotation invariant; that invariance is a read join.
- J2. The Taylor integral remainders are hand, a named sorry. The segment geometry
  |Y+sq| >= (1-theta) R and grad_q Phi = T are now checked (2026-12-16), each for every vector,
  every s with s^2 <= 1 and every direction. That these two, the sorry for (A) and (B), and the
  sorry for items 1 to 6 together make the analytic part of the .md is read.
- J3. Mass fractions: l1 = m2/M, l2 = m1/M, l1 + l2 = 1, delta = l2 - l1 = (m1-m2)/M.
Sources: textbook Taylor and Gegenbauer generating function; not read in a text, derived by hand.
"""

from totum import *

_c = unknown("c")
_l1 = unknown("l1")
_l2 = unknown("l2")


@theorem
def second_derivative_norm_squared_is_at_most_36():
    """|D^2F[h,h]|^2 = 45c^4 - 18c^2 + 9 <= 36 for |c| <= 1 (z, h unit), equality at c = +-1."""
    with given(_c * _c <= 1, _c * _c >= 0):
        # The representative unit pair z = e1, h = c e1 + sqrt(1-c^2) e2 has z.h = c.
        z = vector(1, 0, 0)
        h = vector(_c, sqrt(1 - _c * _c), 0)
        d2 = h * (-6 * _c) + z * (15 * _c * _c - 3)
        show(norm_squared(d2) == 45 * _c**4 - 18 * _c**2 + 9)
        return show(45 * _c**4 - 18 * _c**2 + 9 <= 36)


@theorem
def second_derivative_polynomial_identity():
    """36 - (45c^4 - 18c^2 + 9) = 9 (1 - c^2)(5 c^2 + 3)."""
    return 36 - (45 * _c**4 - 18 * _c**2 + 9) == 9 * (1 - _c**2) * (5 * _c**2 + 3)


@theorem
def third_derivative_polynomial_identity():
    """With C2 = (15c^2-3)/2 and C3 = (15c-35c^3)/2 (coefficients of t^2, t^3 of (1+2ct+t^2)^(-3/2)):
    16 - (C3^2 + 2c C3 C2 + C2^2) = (5/4)(1-c^2)(35c^4 + 2c^2 + 11)."""
    c2 = (15 * _c**2 - 3) / 2
    c3 = (15 * _c - 35 * _c**3) / 2
    return 16 - (c3**2 + 2 * _c * c3 * c2 + c2**2) == exact("5/4") * (1 - _c**2) * (
        35 * _c**4 + 2 * _c**2 + 11
    )


@theorem
def third_derivative_norm_squared_is_at_most_16():
    """C3^2 + 2c C3 C2 + C2^2 <= 16 for |c| <= 1, so |D^3F[h,h,h]| = 6 sqrt(...) <= 24."""
    with given(_c * _c <= 1, _c * _c >= 0):
        # Same representative unit pair; the t^3 coefficient of F(z+th) is C3 z + C2 h.
        z = vector(1, 0, 0)
        h = vector(_c, sqrt(1 - _c * _c), 0)
        c2 = (15 * _c**2 - 3) / 2
        c3 = (15 * _c - 35 * _c**3) / 2
        d3 = z * c3 + h * c2
        show(norm_squared(d3) == c3**2 + 2 * _c * c3 * c2 + c2**2)
        return show(c3**2 + 2 * _c * c3 * c2 + c2**2 <= 16)


@theorem
def mass_fraction_facts():
    """l1,l2 > 0, l1+l2 = 1 give: l1 l2 <= 1/4, l1^2+l2^2 = 1-2 l1 l2 <= 1, l1^3+l2^3 = 1-3 l1 l2 <= 1,
    l2^2 - l1^2 = delta = l2 - l1, |delta| < 1, l2 l1^2 + l1 l2^2 = l1 l2."""
    with given(_l1 > 0, _l2 > 0, _l1 + _l2 == 1):
        a = show(_l1 * _l2 <= exact("1/4"))
        b = show(_l1**2 + _l2**2 <= 1)
        d = show(_l1**3 + _l2**3 <= 1)
        e = show(_l2**2 - _l1**2 == _l2 - _l1)
        f = show(_l2 * _l1**2 + _l1 * _l2**2 == _l1 * _l2)
        g = show(_l2 - _l1 < 1)
        h = show(_l1 - _l2 < 1)
    return a and b and d and e and f and g and h


@theorem
def constants_at_theta_one_half():
    """With theta = 1/2, 1/(1-theta)^k = 2^k: C1 = 2*8 = 16, C2 = 3*16 = 48, C3 = (3/4)*16 = 12,
    C4 = 8, C5 = 48, C2oct = 4*32 = 128 (times m3 or m_tot)."""
    th = exact("1/2")
    return (
        2 / (1 - th) ** 3 == 16
        and 3 / (1 - th) ** 4 == 48
        and exact("3/4") / (1 - th) ** 4 == 12
        and 1 / (1 - th) ** 3 == 8
        and 4 / (1 - th) ** 5 == 128
    )


# --- The analytic part (md sections 3 to 6), split into four pieces. Two are shown here. ---
# Y is the far body from the pair's centre, q the pair vector, dq any direction, s a point of the
# segment and theta the cone constant. P and E are any vectors.


def _space(name):
    """A vector of three numbers that nobody has chosen."""
    return vector(*(unknown(f"{name}{axis}") for axis in "123"))


_Y, _q, _dq, _P, _E = (_space(x) for x in ("Y", "q", "dq", "P", "E"))
_s, _theta, _m3 = unknown("s"), unknown("theta"), unknown("m3")
_R, _r = sqrt(norm_squared(_Y)), sqrt(norm_squared(_q))
_at_s, _step = sqrt(norm_squared(_Y + _q * _s)), sqrt(norm_squared(_q * _s))


def _field(z):
    """F(z) = z / |z|^3. Only called where |z| > 0 is given."""
    return z / (norm_squared(z) * sqrt(norm_squared(z)))


def _inverse_distance(z):
    """phi(z) = 1 / |z|, so that F = -grad phi. Only called where |z| > 0 is given."""
    return 1 / sqrt(norm_squared(z))


@theorem
def the_triangle_inequality_backwards():
    """|P| <= |P + E| + |E| for any vectors P, E."""
    return show(sqrt(norm_squared(_P)) <= sqrt(norm_squared(_P + _E)) + sqrt(norm_squared(_E)))


@theorem
def the_far_vector_is_at_most_the_segment_point_and_the_step():
    """|Y| <= |Y + s q| + |s q|: the theorem above with P = Y, E = s q, put in by `where`."""
    backwards = the_triangle_inequality_backwards.where(
        [(_P[axis], _Y[axis]) for axis in range(3)]
        + [(_E[axis], (_q * _s)[axis]) for axis in range(3)]
    )
    return show(_at_s + _step >= _R, using=[backwards])


@theorem
def the_step_is_at_most_q():
    """|s q| <= |q| when s^2 <= 1."""
    with given(_s * _s <= 1):
        return show(_step <= _r, using=[norm_squared(_q * _s) <= norm_squared(_q)])


@theorem
def q_is_at_most_theta_R():
    """|q| <= theta |Y| from |q|^2 <= theta^2 |Y|^2 and theta > 0."""
    with given(_theta > 0, norm_squared(_q) <= _theta**2 * norm_squared(_Y)):
        return show(_r <= _theta * _R, using=[sqrt(_theta**2 * norm_squared(_Y)) == _theta * _R])


@theorem
def the_segment_stays_beyond_one_minus_theta_of_R():
    """Md section 3: |s| <= 1 and r <= theta R with 0 < theta < 1 give |Y + s q| >= (1 - theta) R.

    For every point of the segment, with no case left out: s is any number with s^2 <= 1."""
    near = [_theta > 0, _theta < 1, _s * _s <= 1, norm_squared(_q) <= _theta**2 * norm_squared(_Y)]
    with given(*near):
        return show(
            _at_s >= (1 - _theta) * _R,
            using=[
                the_far_vector_is_at_most_the_segment_point_and_the_step,
                the_step_is_at_most_q,
                q_is_at_most_theta_R,
            ],
        )


@theorem
def the_tide_is_the_q_gradient_of_the_potential():
    """Md section 5: grad_q Phi = T. For every direction dq, the rate of
    Phi = m3 (phi(Y - l2 q)/l2 + phi(Y + l1 q)/l1) as q moves at dq is T.dq, with
    T = m3 (F(Y - l2 q) - F(Y + l1 q)). Wherever both points are off the origin; l1, l2 > 0."""
    with given(_l1 > 0, _l2 > 0, norm_squared(_Y - _q * _l2) > 0, norm_squared(_Y + _q * _l1) > 0):
        potential = _m3 * (
            _inverse_distance(_Y - _q * _l2) / _l2 + _inverse_distance(_Y + _q * _l1) / _l1
        )
        tide = (_field(_Y - _q * _l2) - _field(_Y + _q * _l1)) * _m3
        rate = change(potential, [(_q[axis], _dq[axis]) for axis in range(3)])
        return show(rate == dot(tide, _dq))


@theorem
def taylor_remainders_A_and_B_along_the_segment():
    """Md sections 2 and 3, open here: (A) and (B), Taylor with integral remainder for the vector
    map t -> F(Y + t h) on [0, 1], with the derivative norms of section 2 at every point of it."""
    return sorry(
        "(A) and (B) of md section 3: Taylor with integral remainder for t -> F(Y + t h) on "
        "[0, 1], with |D^2F(z)[h,h]| <= 6 |h|^2/|z|^4 and |D^3F(z)[h,h,h]| <= 24 |h|^3/|z|^5 "
        "at every z of the segment, for every z, h (the program checks the norms only at the "
        "representative unit pair, J1 and J1b)"
    )


@theorem
def the_bounds_one_to_six_from_the_remainders():
    """Md sections 4 to 6, open here: items 1 to 6 from (A), (B), the segment bound and grad_q Phi
    = T. Items 1 and 4 to 6 need integrals of vector fields along the segment."""
    return sorry(
        "md sections 4 to 6: item 1 from T = -m3 int DF(Y + s q) q ds over [-l2, l1] with "
        "||DF(z)|| = 2/|z|^3; items 2, 2' and 3 from (A) and (B) at h = -l2 q and h = l1 q; "
        "Psi* = Phi(q,Y) - Phi(0,Y) along t q and the integrals of items 4 and 6; the Y-gradient "
        "of Psi* and its remainder, item 5"
    )


@theorem
def taylor_remainder_and_segment_steps():
    """The analytic part of the .md (sections 3 to 6): the Taylor remainders along the segment,
    the bound |Y+sq| >= (1-theta)R, the potential Phi, and Banach-free gradient estimate for Psi*.

    A conjunction of four pieces that together cover it: the segment bound and grad_q Phi = T are
    shown above; the Taylor remainders (A), (B) and the integrated bounds of items 1 to 6 are the
    two named sorries. That the four make the analytic part is joined by reading (J2)."""
    return (
        the_segment_stays_beyond_one_minus_theta_of_R()
        and the_tide_is_the_q_gradient_of_the_potential()
        and taylor_remainders_A_and_B_along_the_segment()
        and the_bounds_one_to_six_from_the_remainders()
    )
