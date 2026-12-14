"""Micro-obligation g0476 for consumer R-E01 (see m2-g0476.md).

The task: with masses m_i, m_j, m_k > 0, M_p = m_i + m_j, M = M_p + m_k, n = m_i m_j / M_p,
f = m_k M_p / M, q = x_j - x_i, Y = x_k - (m_i x_i + m_j x_j) / M_p, and velocities
u_a = x_a' obeying the centre-of-mass condition m_i u_i + m_j u_j + m_k u_k = 0, show

    m_i |u_i|^2 + m_j |u_j|^2 + m_k |u_k|^2 = n |q'|^2 + f |Y'|^2.

Vectors are carried by their three Cartesian components, as in `joins_motion.chem.py`: |v|^2 is
the sum of the squares of the three components, and q' and Y' are the velocity differences

    q'  = u_j - u_i,        Y' = u_k - (m_i u_i + m_j u_j) / M_p,

which is what differentiating the stated position definitions gives under u_a = x_a'. That is
notation from the micro-obligation's own antecedents about q, Y and u; the identity itself is a
polynomial identity in the velocities, with no calculus, exactly as the step says.

Joins made by reading: none. The whole claim is one polynomial identity over the reals in the
nine velocity components, with the three scalar centre-of-mass conditions given. No flow, no
normal form, no remainder estimate, no cited source, no A06 integral, no A15 trigonometry, no
wave composition, no `sorry`, and no hand join. No float run is used; every step is exact.
"""

from chemlean import *


def _vector(name):
    """The three Cartesian components of one body's velocity, with no sign or size condition."""
    return [unknown(f"{name}{axis}") for axis in (1, 2, 3)]


def _square(vector):
    """The squared length of a vector carried by its three components."""
    return sum(component * component for component in vector)


@theorem
def the_masses_make_the_denominators_positive():
    """With m_i, m_j, m_k > 0: M_p = m_i + m_j > 0 and M = M_p + m_k > 0.

    The two divisions in n = m_i m_j / M_p and f = m_k M_p / M have a positive denominator for
    every case the micro-implication admits, so n and f are defined in every case.
    """
    mi, mj, mk = (unknown(name) for name in ("mi", "mj", "mk"))
    Mp = mi + mj
    M = Mp + mk
    with given(mi > 0, mj > 0, mk > 0):
        return show(Mp > 0) and show(M > 0)


@theorem
def the_jacobi_split_of_the_motion():
    """The micro-obligation: under the centre-of-mass condition, sum_a m_a|u_a|^2 = n|q'|^2+f|Y'|^2.

    The exact antecedents are the three positivities, the definitions of M_p, M, n, f, q, Y and
    the velocities u_a = x_a', and the three componentwise centre-of-mass conditions
    m_i u_i + m_j u_j + m_k u_k = 0. Expanding both sides in the three components, the cross term
    vanishes by the centre-of-mass condition and the quadratic-form coefficients agree; the whole
    identity is checked by `show(lhs == rhs)` with the centre-of-mass condition given.
    """
    mi, mj, mk = (unknown(name) for name in ("mi", "mj", "mk"))
    ui, uj, uk = _vector("ui"), _vector("uj"), _vector("uk")
    with given(mi > 0, mj > 0, mk > 0):
        Mp = mi + mj
        M = Mp + mk
        n = mi * mj / Mp
        f = mk * Mp / M
        q = [uj[axis] - ui[axis] for axis in range(3)]
        Y = [uk[axis] - (mi * ui[axis] + mj * uj[axis]) / Mp for axis in range(3)]
        left = mi * _square(ui) + mj * _square(uj) + mk * _square(uk)
        right = n * _square(q) + f * _square(Y)
        centre = [mi * ui[axis] + mj * uj[axis] + mk * uk[axis] for axis in range(3)]
        with given(
            *(equation == 0 for equation in centre),
            example=[
                mi == 1,
                mj == 1,
                mk == 1,
                ui[0] == 1,
                ui[1] == 0,
                ui[2] == 0,
                uj[0] == -1,
                uj[1] == 0,
                uj[2] == 0,
                uk[0] == 0,
                uk[1] == 0,
                uk[2] == 0,
            ],
        ):
            return show(left == right)
