"""Leaf r2-g10-textbook-taylor-remainder-force: the derivative norms of F(z) = z/|z|^3, scalar part.

What is checked here: the t^1, t^2, t^3 coefficients of F(z+th) for |z| = |h| = 1 and c = z.h,
and the three polynomial bounds in c that give the constants 2, 6, 24.

Joins made by reading (no program here checks them):
- J1. F(z+th) = (z+th) p(t)^(-3/2) with p = 1 + 2ct + t^2 (hand, from |z+th|^2).
- J2. The power series of p^(-3/2) at t = 0 is the unique series S with S^2 p^3 = 1 + O(t^4)
  and S(0) = 1 (analytic uniqueness). Here only the identity S^2 p^3 - 1 = t^4 Q is checked.
- J3. D^kF(z)[h,...,h] = k! times the t^k coefficient of F(z+th) (Taylor coefficients of a
  real-analytic function of t), and homogeneity of degree -(k+2) of D^kF to pass from |z| = 1.
- J4. Taylor's theorem with integral remainder, and the segment bound |z+th| >= (1-theta)|z|
  (reverse triangle inequality). Both are the named sorry below.
Sources: textbook Taylor and the repo note s1-tidal-force-and-potential-bounds-general.md
(read). No paper used.
"""

from chemlean import *

_c = unknown("c")
_t = unknown("t")


def _s(c):
    return 1 - 3 * c * _t + (15 * c**2 - 3) / 2 * _t**2 + (15 * c - 35 * c**3) / 2 * _t**3


def _p(c):
    return 1 + 2 * c * _t + _t**2


@theorem
def gegenbauer_series_is_correct_to_order_three():
    """S^2 p^3 - 1 = t^4 Q(t,c): the coefficients of t^1, t^2, t^3 vanish, so S is the series of
    p^(-3/2) through t^3 (uniqueness of the series is join J2)."""
    q = (
        9800 * _c**9 * _t**5
        + 14700 * _c**8 * _t**6
        + 6300 * _c**8 * _t**4
        + 7350 * _c**7 * _t**7
        - 6300 * _c**7 * _t**5
        - 90 * _c**7 * _t**3
        + 1225 * _c**6 * _t**8
        - 15225 * _c**6 * _t**6
        - 8505 * _c**6 * _t**4
        + 105 * _c**6 * _t**2
        - 7350 * _c**5 * _t**7
        - 2160 * _c**5 * _t**5
        + 210 * _c**5 * _t**3
        - 252 * _c**5 * _t
        - 1050 * _c**4 * _t**8
        + 4155 * _c**4 * _t**6
        + 3525 * _c**4 * _t**4
        - 315 * _c**4 * _t**2
        - 315 * _c**4
        + 2010 * _c**3 * _t**7
        + 1660 * _c**3 * _t**5
        - 150 * _c**3 * _t**3
        + 225 * _c**2 * _t**8
        - 135 * _c**2 * _t**6
        - 435 * _c**2 * _t**4
        + 135 * _c**2 * _t**2
        + 210 * _c**2
        - 90 * _c * _t**7
        - 120 * _c * _t**5
        + 30 * _c * _t**3
        + 60 * _c * _t
        + 9 * _t**6
        + 15 * _t**4
        - 5 * _t**2
        - 15
    ) / 4
    return _s(_c) ** 2 * _p(_c) ** 3 - 1 == _t**4 * q


@theorem
def first_derivative_norm_squared():
    """t^1 coefficient of (z+th) S is h - 3c z. Its squared norm (|z|=|h|=1, z.h=c) is
    1 - 6c^2 + 9c^2 = 1 + 3c^2 <= 4: |DF(z)h| <= 2 |h|/|z|^3, equality at c = +-1."""
    with given(_c * _c <= 1, _c * _c >= 0):
        a = show(1 + 3 * _c**2 <= 4)
        b = show(1 + (-3 * _c) ** 2 + 2 * _c * (-3 * _c) == 1 + 3 * _c**2)
    return a and b


@theorem
def second_derivative_norm_squared():
    """t^2 coefficient is C2 z - 3c h; D^2F[h,h] is twice that: (15c^2-3) z - 6c h.
    Squared norm (|z|=|h|=1): (15c^2-3)^2 + 2c(15c^2-3)(-6c) + 36c^2 = 45c^4 - 18c^2 + 9 <= 36."""
    a2 = 15 * _c**2 - 3
    with given(_c * _c <= 1, _c * _c >= 0):
        a = show(a2**2 + 2 * _c * a2 * (-6 * _c) + 36 * _c**2 == 45 * _c**4 - 18 * _c**2 + 9)
        b = show(45 * _c**4 - 18 * _c**2 + 9 <= 36)
        d = show(36 - (45 * _c**4 - 18 * _c**2 + 9) == 9 * (1 - _c**2) * (5 * _c**2 + 3))
    return a and b and d


@theorem
def third_derivative_norm_squared():
    """t^3 coefficient is C3 z + C2 h (the -3c term of S times h gives C2 h; z gets C3).
    Squared norm C3^2 + 2c C3 C2 + C2^2 <= 16, so |D^3F[h,h,h]| = 6 sqrt(.) <= 24."""
    c2 = (15 * _c**2 - 3) / 2
    c3 = (15 * _c - 35 * _c**3) / 2
    with given(_c * _c <= 1, _c * _c >= 0):
        a = show(
            16 - (c3**2 + 2 * _c * c3 * c2 + c2**2)
            == exact("5/4") * (1 - _c**2) * (35 * _c**4 + 2 * _c**2 + 11)
        )
        b = show(c3**2 + 2 * _c * c3 * c2 + c2**2 <= 16)
    return a and b


@theorem
def constants_are_attained_at_c_equal_one():
    """At c = 1 (h parallel to z) the three squared norms are 4, 36, 16*36/36: the constants
    2, 6, 24 are sharp. Check: 1+3 = 4; 45-18+9 = 36; C2 = 6, C3 = -10, C3 + C2 = -4 so
    |C3 z + C2 h| = 4 and 6*4 = 24."""
    c2 = (15 - 3) / exact("2")
    c3 = (15 - 35) / exact("2")
    return 1 + 3 == 4 and 45 - 18 + 9 == 36 and c2 == 6 and c3 == -10 and (c3 + c2) ** 2 == 16


@theorem
def segment_and_integral_remainder_steps():
    """Named sorry. (i) |z+sh| >= |z| - s|h| >= (1-theta)|z| for s in [0,1], |h| <= theta|z|.
    (ii) Taylor with integral remainder for g(s) = F(z+sh), vector valued, done componentwise:
    g(1) - g(0) - g'(0) = int_0^1 (1-s) g''(s) ds, and the next order with (1-s)^2/2 g'''(s),
    with |int v| <= int |v| for vector integrals. (iii) g^(k)(s) = D^kF(z+sh)[h^k]."""
    return sorry("Taylor theorem with integral remainder and the norm of a vector integral")
