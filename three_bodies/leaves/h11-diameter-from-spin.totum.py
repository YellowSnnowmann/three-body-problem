"""Scalar and vector steps of the leaf h11-diameter-from-spin (H1, note 184 section 1).

Joins by reading, not checked here:
  J1  Checked below since 2026-12-17 (`jacobi_energy_and_spin_are_the_notes`), for every masses
      and every positions and velocities. What is read is naming. (a) The units of note 95:
      length d = 1, masses in units of m1 + m2, and G (m1 + m2) = 1, so G = 1 and the unit of
      energy G m1 m2/d and of spin is mu12 = m1 m2/(m1 + m2). (b) The physical energy is
      sum m |v|^2/2 - sum G m_i m_j/r_ij and the physical spin is sum m x cross v, in the
      centre-of-mass frame (x_c = v_c = 0), where note 95 works. (c) The plain names of
      `the_energy_over_mu12_is_the_note_95_form` are u2 = |u|^2, V2 = |V|^2, r = |q| = r12,
      R = |Y|, r13 = |x3 - x1| = |Y + beta q| and r23 = |x3 - x2| = |Y - alpha q| (the vector
      identities are `the_jacobi_vectors_give_the_other_two_gaps`), and its kinetic energy
      mu12 (u2 + rho V2)/2 is the first identity of
      `the_kinetic_energy_and_the_spin_over_mu12_are_the_jacobi_forms` at v_c = 0.
  J3  The three gaps are continuous in time on the prefix (the motion is continuous, and a gap
      is a continuous function of the positions), so D = min(g13, g23) - g12 is continuous.
      If pair 12 is the unique nearest pair at t = 0 and another pair is the unique nearest at
      t1, then D(0) > 0 > D(t1). The intermediate value theorem, J5 of
      b4-f-foundations-validated-tracking (a named textbook sorry, already in the tree), gives
      s with D(s) = 0. Then g12(s) is the least of the other two gaps: two gaps tie for least.
      So the nearest pair changes only through a tie (`nearest_pair_tie_is_an_interval_crossing`).
  J2 (cross-product norms, the pair centre inside the diameter) and the
      triangle-inequality half of J3 are now checked below with vectors.
"""

from totum import *

_tracking = use("b4-f-foundations-validated-tracking")


@theorem
def speeds_are_bounded_by_the_total_weight():
    """T = E + sum w_i x_i, E <= 0, 0 < x_i <= 1 (gaps >= 1) give T <= W."""
    w1, w2, w3, x1, x2, x3, E, T = (
        unknown(n) for n in ("w1", "w2", "w3", "x1", "x2", "x3", "E", "T")
    )
    with given(w1 > 0, w2 > 0, w3 > 0, x1 > 0, x2 > 0, x3 > 0,
               x1 <= 1, x2 <= 1, x3 <= 1, E <= 0, T == E + w1 * x1 + w2 * x2 + w3 * x3,
               example=[w1 == 1, w2 == 1, w3 == 1, x1 == 1, x2 == 1, x3 == 1, E == exact("-1/2"), T == exact("5/2")]):
        return show(T <= w1 + w2 + w3)


@theorem
def nearest_gap_is_bounded():
    """-E <= sum w_i x_i <= W xm, with xm the largest 1/gap and E <= -1/3."""
    w1, w2, w3, x1, x2, x3, xm, E, T = (
        unknown(n) for n in ("w1", "w2", "w3", "x1", "x2", "x3", "xm", "E", "T")
    )
    with given(w1 > 0, w2 > 0, w3 > 0, x1 > 0, x2 > 0, x3 > 0,
               x1 <= xm, x2 <= xm, x3 <= xm, T >= 0, E <= exact("-1/3"),
               T == E + w1 * x1 + w2 * x2 + w3 * x3,
               example=[w1 == 1, w2 == 1, w3 == 1, x1 == 1, x2 == 1, x3 == 1, xm == 1, E == exact("-1/2"), T == exact("5/2")]):
        # 1/3 <= -E <= sum w x <= W xm, i.e. the nearest gap 1/xm is <= 3 W
        return show(3 * (w1 + w2 + w3) * xm >= 1)


@theorem
def cauchy_step_for_the_spin_sum():
    """(a + rho b)^2 <= (1+rho)(a^2 + rho b^2)."""
    a, b, rho = unknown("a"), unknown("b"), unknown("rho")
    with given(rho > 0, example=[a == 1, b == 1, rho == 1]):
        return show((1 + rho) * (a**2 + rho * b**2) - (a + rho * b) ** 2 >= 0)


@theorem
def diameter_is_at_least_spin_over_speed():
    """Lc <= D (a + rho b), a^2 + rho b^2 <= 2W, Lc p = rho sqrtK give
    2 W (1+rho) D^2 p^2 >= rho^2 K.  Here k stands for sqrtK."""
    a, b, rho, D, Lc, p, W, k = (
        unknown(n) for n in ("a", "b", "rho", "D", "Lc", "p", "W", "k")
    )
    with given(a >= 0, b >= 0, rho > 0, D > 0, Lc > 0, p > 0, W > 0, k > 0,
               Lc <= D * (a + rho * b), a**2 + rho * b**2 <= 2 * W,
               Lc * p == rho * k,
               example=[a == 1, b == 0, rho == 1, D == 1, Lc == 1, p == 1, W == 1, k == 1]):
        S2 = (a + rho * b) ** 2
        step = cauchy_step_for_the_spin_sum()
        return step and show(S2 <= (1 + rho) * 2 * W) and show(
            2 * W * (1 + rho) * D**2 * p**2 >= rho**2 * k**2
        )


@theorem
def two_small_gaps_cap_the_diameter():
    """A tie g1 = g2 = m of the nearest gaps gives max gap <= 2m."""
    g1, g2, g3, m = (unknown(n) for n in ("g1", "g2", "g3", "m"))
    with given(g1 == m, g2 == m, g3 <= g1 + g2, g1 > 0,
               example=[g1 == 1, g2 == 1, g3 == 1, m == 1]):
        return show(g3 <= 2 * m)


@theorem
def inner_spin_is_bounded_by_the_norms():
    """J2a: |q x u| <= |q||u|, the inner pair's spin bounded by its lengths."""
    q = vector(unknown("qx"), unknown("qy"), unknown("qz"))
    u = vector(unknown("ux"), unknown("uy"), unknown("uz"))
    return show(
        sqrt(norm_squared(cross(q, u)))
        <= sqrt(norm_squared(q)) * sqrt(norm_squared(u))
    )


@theorem
def outer_spin_is_bounded_by_the_norms():
    """J2b: |Y x V| <= |Y||V|, the outer pair's spin about the pair centre."""
    Y = vector(unknown("Yx"), unknown("Yy"), unknown("Yz"))
    V = vector(unknown("Vx"), unknown("Vy"), unknown("Vz"))
    return show(
        sqrt(norm_squared(cross(Y, V)))
        <= sqrt(norm_squared(Y)) * sqrt(norm_squared(V))
    )


@theorem
def pair_centre_lies_inside_the_diameter():
    """J2c: Y = x3 - (alpha x1 + beta x2), alpha,beta >= 0, alpha+beta = 1,
    and |x3-x1|, |x3-x2| <= D give |Y|^2 <= D^2; r = |x1-x2| <= D is a gap."""
    x1 = vector(unknown("x1x"), unknown("x1y"), unknown("x1z"))
    x2 = vector(unknown("x2x"), unknown("x2y"), unknown("x2z"))
    x3 = vector(unknown("x3x"), unknown("x3y"), unknown("x3z"))
    al, be, D = unknown("al"), unknown("be"), unknown("D")
    Y = x3 - (x1 * al + x2 * be)
    with given(al >= 0, be >= 0, al + be == 1, D >= 0,
               norm_squared(x3 - x1) <= D**2, norm_squared(x3 - x2) <= D**2):
        return show(norm_squared(Y) <= D**2)


@theorem
def a_bounded_square_gives_a_bounded_length():
    """J2d: R >= 0, D >= 0 and R^2 <= D^2 give R <= D, so r <= D and R <= D."""
    R, D = unknown("R"), unknown("D")
    with given(R >= 0, D >= 0, R**2 <= D**2):
        return show(R <= D)


@theorem
def gaps_obey_the_triangle_inequality():
    """J3a: with a = x2-x1 and b = x1-x3, |a+b| <= |a|+|b|, so g23 <= g12+g13."""
    a = vector(unknown("ax"), unknown("ay"), unknown("az"))
    b = vector(unknown("bx"), unknown("by"), unknown("bz"))
    return show(
        sqrt(norm_squared(a + b)) <= sqrt(norm_squared(a)) + sqrt(norm_squared(b))
    )


@theorem
def the_pair_size_and_its_spin_are_bounded():
    """Item 4: r = 1/xm with 3 W xm >= 1 (`nearest_gap_is_bounded`), T <= W
    (`speeds_are_bounded_by_the_total_weight`), T = u2/2 + rho V2/2 and |s| <= r |u|
    (`inner_spin_is_bounded_by_the_norms`) give r <= 3 W, u2 <= 2 W and |s|^2 <= 18 W^3.
    With W >= 1 also r^2 <= 18 W^3, so r and |s| are at most C0 = 3 W sqrt(2 W)."""
    r, xm, w, t, u2, v2, rho, s = (
        unknown(n) for n in ("r", "xm", "W", "T", "u2", "V2", "rho", "s")
    )
    with given(
        r > 0,
        xm > 0,
        r * xm == 1,
        3 * w * xm >= 1,
        w >= 1,
        t <= w,
        rho > 0,
        v2 >= 0,
        u2 >= 0,
        t == u2 / 2 + rho * v2 / 2,
        s >= 0,
        example=[r == 1, xm == 1, w == 1, t == 1, rho == 1, v2 == 0, u2 == 2, s == 0],
    ):
        small = show(r <= 3 * w)
        slow = show(u2 <= 2 * w)
        example = [r == 1, xm == 1, w == 1, t == 1, rho == 1, v2 == 0, u2 == 2, s == 0]
        with given(s <= r * sqrt(u2), example=example):
            spun = show(s**2 <= 18 * w**3, using=[r <= 3 * w, u2 <= 2 * w])
        return small and slow and spun and show(r**2 <= 18 * w**3, using=[r <= 3 * w])


# J1: the Jacobi forms of note 95, for three bodies of any masses at any positions and velocities.
_m1, _m2, _m3 = unknown("m1"), unknown("m2"), unknown("m3")
_x1 = vector(unknown("x1a"), unknown("x1b"), unknown("x1c"))
_x2 = vector(unknown("x2a"), unknown("x2b"), unknown("x2c"))
_x3 = vector(unknown("x3a"), unknown("x3b"), unknown("x3c"))
_v1 = vector(unknown("v1a"), unknown("v1b"), unknown("v1c"))
_v2 = vector(unknown("v2a"), unknown("v2b"), unknown("v2c"))
_v3 = vector(unknown("v3a"), unknown("v3b"), unknown("v3c"))


def _ratios():
    """alpha, beta, gamma, lambda and rho of note 95, from the masses."""
    alpha = _m1 / (_m1 + _m2)
    beta = _m2 / (_m1 + _m2)
    gamma = _m3 / (_m1 + _m2)
    lam = gamma / (alpha * beta)
    return alpha, beta, gamma, lam, lam / (1 + gamma)


@theorem
def the_jacobi_vectors_give_the_other_two_gaps():
    """q = x2 - x1 and Y = x3 - (alpha x1 + beta x2) give Y + beta q = x3 - x1,
    Y - alpha q = x3 - x2 and Y = alpha (x3 - x1) + beta (x3 - x2)."""
    with given(_m1 > 0, _m2 > 0, _m3 > 0):
        alpha, beta, _gamma, _lam, _rho = _ratios()
        q = _x2 - _x1
        y = _x3 - (_x1 * alpha + _x2 * beta)
        return (
            show(y + q * beta == _x3 - _x1)
            and show(y - q * alpha == _x3 - _x2)
            and show(y == (_x3 - _x1) * alpha + (_x3 - _x2) * beta)
        )


@theorem
def the_kinetic_energy_and_the_spin_over_mu12_are_the_jacobi_forms():
    """With u = q', V = Y', the centre x_c of the three masses M = m1 + m2 + m3 and v_c = x_c':
    sum m |v|^2/mu12 = |u|^2 + rho |V|^2 + (M/mu12) |v_c|^2 and
    sum m x cross v/mu12 = q x u + rho Y x V + (M/mu12) x_c x v_c = s + rho h + (M/mu12) x_c x v_c.
    """
    with given(_m1 > 0, _m2 > 0, _m3 > 0):
        alpha, beta, _gamma, _lam, rho = _ratios()
        mu12 = _m1 * _m2 / (_m1 + _m2)
        total = _m1 + _m2 + _m3
        q, u = _x2 - _x1, _v2 - _v1
        y = _x3 - (_x1 * alpha + _x2 * beta)
        v = _v3 - (_v1 * alpha + _v2 * beta)
        xc = (_x1 * _m1 + _x2 * _m2 + _x3 * _m3) / total
        vc = (_v1 * _m1 + _v2 * _m2 + _v3 * _m3) / total
        twice_kinetic = _m1 * norm_squared(_v1) + _m2 * norm_squared(_v2) + _m3 * norm_squared(_v3)
        spin = cross(_x1, _v1) * _m1 + cross(_x2, _v2) * _m2 + cross(_x3, _v3) * _m3
        return show(
            twice_kinetic / mu12
            == norm_squared(u) + rho * norm_squared(v) + total / mu12 * norm_squared(vc)
        ) and show(spin / mu12 == cross(q, u) + cross(y, v) * rho + cross(xc, vc) * (total / mu12))


@theorem
def the_energy_over_mu12_is_the_note_95_form():
    """With G (m1 + m2) = 1 and the kinetic energy mu12 (|u|^2 + rho |V|^2)/2:
    E/mu12 = T - U = eps + rho B - Psi, where T = |u|^2/2 + rho |V|^2/2,
    U = 1/r12 + lambda alpha/r13 + lambda beta/r23, eps = |u|^2/2 - 1/r, B = |V|^2/2 - K/R and
    Psi = lambda (alpha/r13 + beta/r23 - 1/R). The weights are 1, lambda alpha = m3/m2 and
    lambda beta = m3/m1, with sum W = 1 + lambda."""
    u2, v2, r, big, r13, r23 = (unknown(n) for n in ("u2", "V2", "r", "R", "r13", "r23"))
    with given(_m1 > 0, _m2 > 0, _m3 > 0, r > 0, big > 0, r13 > 0, r23 > 0):
        alpha, beta, gamma, lam, rho = _ratios()
        mu12 = _m1 * _m2 / (_m1 + _m2)
        pull = (_m1 * _m2 / r + _m1 * _m3 / r13 + _m2 * _m3 / r23) / (_m1 + _m2)
        energy = mu12 * (u2 + rho * v2) / 2 - pull
        kinetic = u2 / 2 + rho * v2 / 2
        potential = 1 / r + lam * alpha / r13 + lam * beta / r23
        eps = u2 / 2 - 1 / r
        bind = v2 / 2 - (1 + gamma) / big
        tide = lam * (alpha / r13 + beta / r23 - 1 / big)
        return (
            show(energy / mu12 == kinetic - potential)
            and show(kinetic - potential == eps + rho * bind - tide)
            and show(lam * alpha == _m3 / _m2)
            and show(lam * beta == _m3 / _m1)
            and show(1 + lam * alpha + lam * beta == 1 + lam)
        )


@theorem
def jacobi_energy_and_spin_are_the_notes():
    """J1: E and L of notes 95/183 are the total energy and spin over mu12, with weights
    1, m3/m2, m3/m1. Checked for every masses, positions and velocities by the three
    theorems above. The units, the centre-of-mass frame and the names are read (J1 at the top)."""
    return (
        the_jacobi_vectors_give_the_other_two_gaps()
        and the_kinetic_energy_and_the_spin_over_mu12_are_the_jacobi_forms()
        and the_energy_over_mu12_is_the_note_95_form()
    )


@theorem
def nearest_pair_tie_is_an_interval_crossing():
    """J3: the gaps are continuous, so the nearest pair changes only through a tie of the
    nearest gaps. This is the intermediate value theorem (J5 of
    b4-f-foundations-validated-tracking, a named textbook sorry) for D = min(g13, g23) - g12,
    which is continuous; the reading is at the top of the program."""
    return _tracking.intermediate_value_theorem_for_a_continuous_crossing()


@theorem
def h11_chain():
    """Speeds, nearest gap, diameter and uniqueness of the nearest pair, from J1 to J3."""
    return (
        speeds_are_bounded_by_the_total_weight()
        and nearest_gap_is_bounded()
        and diameter_is_at_least_spin_over_speed()
        and two_small_gaps_cap_the_diameter()
        and inner_spin_is_bounded_by_the_norms()
        and outer_spin_is_bounded_by_the_norms()
        and pair_centre_lies_inside_the_diameter()
        and a_bounded_square_gives_a_bounded_length()
        and gaps_obey_the_triangle_inequality()
        and the_pair_size_and_its_spin_are_bounded()
        and jacobi_energy_and_spin_are_the_notes()
        and nearest_pair_tie_is_an_interval_crossing()
    )
