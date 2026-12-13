"""K3 margin from a diameter bound: the mechanical vector and arithmetic steps.

These are the hand steps of three_bodies/leaves/r2-g4-ledger-K3-margin-from-diameter-bound.md
that the old program left as prose: the Jacobi split (F1), the distance bound (F2), the
potential (F5) and kinetic (K) bounds feeding the 104/441 margin, the radial-acceleration
identity at a turn, and the direction-B radius excess.  Direction A's final arithmetic is
already in r2-g4-ledger-K3-margin-from-diameter-bound.chem.py; it is not repeated here.

What is checked: exact algebra and exact rational inequalities, with `change` for the
second-derivative identity.  What is NOT checked, and is the join:
  * the centre-frame kinetic-energy split behind (F1), taken as the leaf's input;
  * the triangle inequality |Y + alpha q| <= |Y| + |q| for |alpha| <= 1 (K3 (F2)),
    a norm fact the proof search cannot derive; only its squared form with
    |Y.q| <= R r (Cauchy-Schwarz, itself checked as the Lagrange identity in the
    K7 derivative file) is checked here;
  * a turn is a smooth local maximum of R for the fixed pair, so R' = 0 and h = R|V|;
  * H and RETURN are not used by any theorem below.

No float is used.  No `sorry`, no new rule, no claim weakened.
"""

from chemlean import *


@theorem
def f1_jacobi_margin_split():
    """E = E_pair + (f/2)|Y'|^2 - W and u = E_pair - E give u = W - (f/2)|Y'|^2,
    where W = m_k (m_i/d_i + m_j/d_j).  This is the algebra of (U) in K3 section 1.
    """
    Epair, E, f, VV, W, u = (unknown(n) for n in ("Epair", "E", "f", "VV", "W", "u"))
    with given(
        Epair + (f / 2) * VV - W == E,
        u == Epair - E,
        example=[Epair == 0, E == 0, f == 2, VV == 1, W == 1, u == 0],
    ):
        return show(u == W - (f / 2) * VV)


@theorem
def f2_distance_upper_squared():
    """|Y + alpha q|^2 <= (R + r)^2, given R^2 = |Y|^2, r^2 = |q|^2, |Y.q| <= R r,
    |alpha| <= 1.  This is the squared form of the upper side of K3 (F2).

    Cauchy-Schwarz supplies |Y.q| <= R r; it is checked as t02_lagrange_identity_plane.
    """
    Y1, Y2, q1, q2, a, R, r = (unknown(n) for n in ("Y1", "Y2", "q1", "q2", "a", "R", "r"))
    with given(
        a <= 1,
        a >= -1,
        R >= 0,
        r >= 0,
        R * R == Y1 * Y1 + Y2 * Y2,
        r * r == q1 * q1 + q2 * q2,
        Y1 * q1 + Y2 * q2 <= R * r,
        -(Y1 * q1 + Y2 * q2) <= R * r,
        example=[Y1 == 1, Y2 == 0, q1 == 1, q2 == 0, a == 1, R == 1, r == 1],
    ):
        d2 = (Y1 + a * q1) ** 2 + (Y2 + a * q2) ** 2
        return show(d2 <= (R + r) ** 2)


@theorem
def f5_potential_lower_bound():
    """d_i, d_j <= R + r and positive masses give m_i/d_i + m_j/d_j >= (m_i+m_j)/(R+r).

    This is step 1 of K3 direction A: m_k(m_i/d_i + m_j/d_j) >= B_k/(R+r).
    """
    di, dj, R, r, mi, mj = (unknown(n) for n in ("di", "dj", "R", "r", "mi", "mj"))
    with given(
        di > 0,
        dj > 0,
        R > 0,
        r >= 0,
        di <= R + r,
        dj <= R + r,
        mi > 0,
        mj > 0,
        example=[di == 1, dj == 1, R == 1, r == 0, mi == 1, mj == 1],
    ):
        return show(mi / di + mj / dj >= (mi + mj) / (R + r))


@theorem
def k_turn_kinetic_upper_bound():
    """f h^2/R^3 <= B/(R-r)^2 gives (f/2)|Y'|^2 = f h^2/(2R^2) <= B R/(2(R-r)^2).

    This is step 2 of K3 direction A, the bound (K) at a turn.
    """
    f, h, R, r, B = (unknown(n) for n in ("f", "h", "R", "r", "B"))
    with given(
        r < R,
        r >= 0,
        f > 0,
        h >= 0,
        B >= 0,
        f * h * h * (R - r) ** 2 <= B * R**3,
        example=[f == 1, h == 1, R == 2, r == 1, B == 1],
    ):
        return show(f * h * h / (2 * R * R) <= B * R / (2 * (R - r) ** 2))


@theorem
def a3_margin_constant_is_104_over_441():
    """8/9 - 32/49 = 104/441: the constant of K3 direction A, step 3.

    Exact: 8/9 - 32/49 = (392 - 288)/441 = 104/441.
    """
    return exact("8/9") - exact("32/49") == exact("104/441")


@theorem
def radial_acceleration_at_a_turn():
    """At a turn R' = 0 and h = R|V|, so R'' = h^2/R^3 + (Yhat.Y'')/R.

    The identity R'' R = |V|^2 + Y.Y'' with R' = 0 is the scalar-radius second
    derivative (K3 section 2, and K7-D07); |V|^2 = h^2/R^2.
    """
    R, VV, YY2, h, Rpp = (unknown(n) for n in ("R", "VV", "YY2", "h", "Rpp"))
    with given(
        R > 0,
        h * h == R * R * VV,
        Rpp * R == VV + YY2,
        example=[R == 1, VV == 1, YY2 == 0, h == 1, Rpp == 1],
    ):
        return show(Rpp == h * h / R**3 + YY2 / R)


@theorem
def direction_b_radius_excess():
    """u (R-r) <= B, u >= u* > 0 and R > r give R - r <= B/u*.

    This is the turn-radius bound of K3 direction B, before adding the confinement
    r <= P/e.  Exact.
    """
    u, R, r, B, us = (unknown(n) for n in ("u", "R", "r", "B", "us"))
    with given(
        u * (R - r) <= B,
        u >= us,
        us > 0,
        r < R,
        example=[u == 1, R == 2, r == 1, B == 1, us == 1],
    ):
        return show(R - r <= B / us, using=[(u - us) * (R - r)])


# Prints:
#
#     h5-k3-turn-margin: 7 exact vector/algebra steps checked
#
@main
def main():
    print("h5-k3-turn-margin: 7 exact vector/algebra steps checked")
