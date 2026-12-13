"""Algebra of the secular alignment residual (leaf h321, serves H32).

Joins by reading, checked by no program here:
  * the frozen-limit model: m and A constant, A orthogonal to m, A nonzero,
    k a unit vector with c = k.m constant, and k' = c k x m (note 100 sec 3);
  * the residual k x [F A + (5/2)(k.A)(k - c m)], F = (1-5c^2)/4 (note 184 sec 2);
  * the angle bookkeeping: in coordinates with m = e3 and A = alpha e1, put
    k = (x, y, c), x = l cos(d), y = l sin(d), l^2 = 1-c^2, and d(t) = d0 - c t;
  * the trigonometric steps (two-point sum, concavity of sin on [0, pi/2]).
    They are proved by hand in the markdown file next to this one.
This file checks the real-algebra steps only. It does not check the limit model,
the use of the lemma in the orbit argument, or any float.
"""

from chemlean import *

BETA = 5 / 2


def cross(p, q):
    return (
        p[1] * q[2] - p[2] * q[1],
        p[2] * q[0] - p[0] * q[2],
        p[0] * q[1] - p[1] * q[0],
    )


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]


@theorem
def residual_vector_in_coordinates():
    """With m=e3, A=alpha e1, k=(x,y,c), |k|=1: residual = alpha*(-B c x y, c(F+B x^2), -F y)."""
    x, y, c, al = (unknown(n) for n in ("x", "y", "c", "alpha"))
    F = (1 - 5 * c**2) / 4
    A = (al, 0, 0)
    k = (x, y, c)
    m = (0, 0, 1)
    kA = dot(k, A)
    W = tuple(F * A[i] + BETA * kA * (k[i] - c * m[i]) for i in range(3))
    R = cross(k, W)
    return (
        show(R[0] == -al * BETA * c * x * y)
        and show(R[1] == al * c * (F + BETA * x**2))
        and show(R[2] == -al * F * y)
    )


@theorem
def residual_norm_in_rotating_angle():
    """With s = sin^2 d, x^2 = (1-c^2)(1-s), y^2 = (1-c^2)s: |R|^2/alpha^2 = F^2 s + c^2 G^2 (1-s)."""
    c, s = unknown("c"), unknown("s")
    F = (1 - 5 * c**2) / 4
    G = (11 - 15 * c**2) / 4
    x2 = (1 - c**2) * (1 - s)
    y2 = (1 - c**2) * s
    norm2 = BETA**2 * c**2 * x2 * y2 + c**2 * (F + BETA * x2) ** 2 + F**2 * y2
    return show(norm2 == F**2 * s + c**2 * G**2 * (1 - s))


@theorem
def multipliers_differ_by_the_outer_weight():
    """G - F = (5/2)(1-c^2), so F and G cannot both vanish when |c|<1."""
    c = unknown("c")
    F = (1 - 5 * c**2) / 4
    G = (11 - 15 * c**2) / 4
    return show(G - F == BETA * (1 - c**2))


@theorem
def the_two_multiplier_sum_has_a_floor():
    """16 (F^2 + c^2 G^2) = 1 + c^2 (111 - 305 c^2 + 225 c^4) >= 1 for every real c."""
    c = unknown("c")
    F = (1 - 5 * c**2) / 4
    G = (11 - 15 * c**2) / 4
    x = c**2
    return (
        show(16 * (F**2 + c**2 * G**2) == 1 + x * (111 - 305 * x + 225 * x**2))
        and show(225 * x**2 - 305 * x + 111 > 0)
    )


@theorem
def floor_of_the_multiplier_sum_when_c_is_not_small():
    """F^2 + c^2 G^2 >= 1/16 for every real c."""
    c = unknown("c")
    F = (1 - 5 * c**2) / 4
    G = (11 - 15 * c**2) / 4
    x = c**2
    return show(F**2 + c**2 * G**2 >= 1 / 16, using=[x * (225 * x**2 - 305 * x + 111)])


@theorem
def near_the_target_the_residual_dominates_the_distance():
    """If c^2 <= 1/10 and 0 <= s <= 1 then F^2 s + c^2 G^2 (1-s) >= (c^2 + (1-c^2) s)/64."""
    c, s = unknown("c"), unknown("s")
    F = (1 - 5 * c**2) / 4
    G = (11 - 15 * c**2) / 4
    with given(c**2 <= 1 / 10, s >= 0, s <= 1):
        return (
            show(F >= 1 / 8)
            and show(G >= 1 / 8)
            and show(F**2 * s + c**2 * G**2 * (1 - s) >= (c**2 + (1 - c**2) * s) / 64)
        )


@theorem
def distance_to_the_line_of_A_is_c_squared_plus_y_squared():
    """|k x a|^2 = c^2 + y^2 for k = (x,y,c), a = e1, m = e3, and it is (c^2 + (1-c^2) s)."""
    x, y, c, s = (unknown(n) for n in ("x", "y", "c", "s"))
    k = (x, y, c)
    ka = cross(k, (1, 0, 0))
    with given(y**2 == (1 - c**2) * s):
        return show(dot(ka, ka) == y**2 + c**2) and show(dot(ka, ka) == c**2 + (1 - c**2) * s)


@theorem
def two_point_sum_of_sin_squares():
    """If d2 = d1 + D then s1^2 + s2^2 = 1 - cos(D) cos(d1 + d2), and |cos(d1+d2)| <= 1."""
    s1, c1, sD, cD = (unknown(n) for n in ("s1", "c1", "sD", "cD"))
    with given(s1**2 + c1**2 == 1, sD**2 + cD**2 == 1):
        s2 = s1 * cD + c1 * sD
        c2 = c1 * cD - s1 * sD
        mixed = c1 * c2 - s1 * s2
        return (
            show(s2**2 + c2**2 == 1)
            and show(s1**2 + s2**2 == 1 - cD * mixed)
            and show(mixed**2 + (c1 * s2 + s1 * c2) ** 2 == 1)
            and show(mixed**2 <= 1, using=[c1 * s2 + s1 * c2])
        )


@theorem
def two_point_residual_bound():
    """If 0<=g<=1, 1-g <= s1+s2 <= 1+g, then Q1 + Q2 >= (1-g)(F^2+P), Q_i = F^2 s_i + P (1-s_i)."""
    f2, p, s1, s2, g = (unknown(n) for n in ("f2", "p", "s1", "s2", "g"))
    with given(f2 >= 0, p >= 0, g >= 0, g <= 1, s1 + s2 >= 1 - g, s1 + s2 <= 1 + g):
        q1 = f2 * s1 + p * (1 - s1)
        q2 = f2 * s2 + p * (1 - s2)
        return show(q1 + q2 >= (1 - g) * (f2 + p))


@theorem
def secular_alignment_algebra():
    """Qualitative lemma: residual zero on a window forces c=0 and k parallel to A.

    The quantitative form (see the markdown file) rests on the theorems above and on the
    hand trigonometry. The step from 'sin y >= 2y/pi' and the window geometry is by hand.
    """
    return (
        residual_vector_in_coordinates()
        and residual_norm_in_rotating_angle()
        and the_two_multiplier_sum_has_a_floor()
        and near_the_target_the_residual_dominates_the_distance()
        and two_point_sum_of_sin_squares()
        and two_point_residual_bound()
    )
