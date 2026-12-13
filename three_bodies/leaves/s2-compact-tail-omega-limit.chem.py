"""Algebra behind the compact-tail leaf (s2-compact-tail-omega-limit.md).

Checked here: the scalar steps of the Sundman-type lower bound for the
moment of inertia I (section 3 of the markdown file).  Joins by reading:
everything about regularisation, omega-limit sets and the robustness
argument (sections 2, 4, 5) is by hand.  The three named `sorry`s are the
textbook facts that the markdown file lists.
"""

from chemlean import *


@theorem
def i_to_the_three_quarters_is_convex_when_i_i2_beats_a_quarter_of_i1_squared():
    """With s = I^(1/4), p = I', q = I'' and u = I^(3/4):
    u'' * s^5 = (3/4) (I q - p^2 / 4), where I = s^4."""
    s, p, q = (unknown(name) for name in ("s", "p", "q"))
    with given(s > 0):
        u2 = (3 / 4) * q / s - (3 / 16) * p**2 / s**5
        return show(u2 * s**5 == (3 / 4) * (s**4 * q - p**2 / 4))


@theorem
def a_small_i_gives_half_the_spin_term():
    """If 4 w I <= L2 (w = -E > 0) and I I'' >= L2 + p^2/4 - 2 w I,
    then I I'' >= L2/2 + p^2/4."""
    big_i, w, l2, p, ipp = (unknown(name) for name in ("I", "w", "L2", "p", "Ipp"))
    with given(big_i > 0, w > 0, 4 * w * big_i <= l2, big_i * ipp >= l2 + p**2 / 4 - 2 * w * big_i):
        return show(big_i * ipp >= l2 / 2 + p**2 / 4)


@theorem
def the_dip_depth_bound_from_the_decreasing_energy_like_sum():
    """If (3k/2) m <= a^2/2 + (3k/2) n and k > 0 then m <= n + a^2/(3k).
    Here m = u_min^(-2/3), n = u0^(-2/3), a = |u'| at entry."""
    k, m, n, a = (unknown(name) for name in ("k", "m", "n", "a"))
    with given(k > 0, 3 * k / 2 * m <= a**2 / 2 + 3 * k / 2 * n):
        return show(m <= n + a**2 / (3 * k))


@theorem
def lagrange_identity_in_the_plane():
    """(q.v)^2 + (q x v)^2 = |q|^2 |v|^2, the scalar step of Sundman's inequality."""
    qx, qy, vx, vy = (unknown(name) for name in ("qx", "qy", "vx", "vy"))
    dot = qx * vx + qy * vy
    cross = qx * vy - qy * vx
    return show(dot**2 + cross**2 == (qx**2 + qy**2) * (vx**2 + vy**2))


@theorem
def a_sup_step_is_a_gap_of_one_more_than_d_at_the_witness():
    """The recurrence step of part (b): if g <= d and d < d1 then g < d1.
    (A point of Omega with gap <= d cannot lie in {g >= d1}.)"""
    g, d, d1 = (unknown(name) for name in ("g", "d", "d1"))
    with given(g <= d, d < d1):
        return show(g < d1)


@theorem
def tail_lemma_needs_compactness():
    return sorry("omega-limit of a bounded orbit in a compact metric space: nonempty, compact, invariant, dist(x(t), Omega) -> 0 (textbook)")


@theorem
def regularised_space_facts():
    return sorry("the regularised phase space with triple collision removed is a manifold, the regularised flow is smooth, complete and volume-preserving up to the time change, and g_min is continuous on it (Levi-Civita/KS, textbook, not read)")


@theorem
def inertia_stays_away_from_zero():
    return sorry("H_I: inf_t I(t) > 0 along the orbit. Section 3 reduces it to a bound on |I'| at entry into {I < I0}; not derived")
