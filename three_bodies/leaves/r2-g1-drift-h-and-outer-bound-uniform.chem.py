from chemlean import *

# Lemma r2-g1-drift-h-and-outer-bound-uniform.  See the .md beside this file.
#
# Scalar and component checks of the proof that |h| = |Y x V| is bounded at every
# launch by h_max(L, masses, a_hi), and that the Lambda estimate follows.
#
# Joins by reading, NOT checked here:
#  J1. Total angular momentum about the centre of mass is conserved (Newton, central
#      pair forces). Textbook.
#  J2. Vector facts: the triangle inequality for |L - mu_in s|, and that the three
#      components of a cross product satisfy the identities below. Only one component
#      (z) of the angular momentum split is checked here; the others are the same
#      identity with the axes permuted.
#  J3. Osculating elements: eps = |u|^2/2 - kappa/r = -kappa/(2a), e = |b|, with
#      b = u x s/kappa - q/r. The identity |b|^2 = 1 + 2 eps |s|^2/kappa^2 is checked
#      below in components. Hence |s|^2 = kappa a (1 - e^2).
#  J4. H1 of s1-spin-and-energy-drift-whole-excursion: |U| <= 60/R^4 while the
#      inner element bounds hold, with no dependence on h.
#  J5. The constants of the s1 theorems as functions of the bound H on |h| are NOT
#      tracked by s1. They are the named sorry at the end.

# ------------------------------------------------ (a) angular momentum split, z component

x1, x2, y1, y2 = [unknown(n) for n in ("x1", "x2", "y1", "y2")]
a1, a2, b1, b2 = [unknown(n) for n in ("a1", "a2", "b1", "b2")]  # velocities (x, y)
m1, m2, m3 = [unknown(n, above=0) for n in ("m1", "m2", "m3")]


@theorem
def angular_momentum_split_z():
    """In the centre-of-mass frame, sum m_i (x_i vy_i - y_i vx_i) =
    mu_in (qx uy - qy ux) + mu_out (Yx Vy - Yy Vx), with mu_in = m1 m2/m,
    mu_out = m m3/M. Body 3 is eliminated by the centre-of-mass condition."""
    m = m1 + m2
    M = m1 + m2 + m3
    x3, y3 = -(m1 * x1 + m2 * x2) / m3, -(m1 * y1 + m2 * y2) / m3
    a3, b3 = -(m1 * a1 + m2 * a2) / m3, -(m1 * b1 + m2 * b2) / m3
    qx, qy, ux, uy = x2 - x1, y2 - y1, a2 - a1, b2 - b1
    Yx, Yy = x3 - (m1 * x1 + m2 * x2) / m, y3 - (m1 * y1 + m2 * y2) / m
    Vx, Vy = a3 - (m1 * a1 + m2 * a2) / m, b3 - (m1 * b1 + m2 * b2) / m
    lhs = (m1 * (x1 * b1 - y1 * a1) + m2 * (x2 * b2 - y2 * a2) + m3 * (x3 * b3 - y3 * a3))
    rhs = m1 * m2 / m * (qx * uy - qy * ux) + m * m3 / M * (Yx * Vy - Yy * Vx)
    return show(lhs == rhs)


# ------------------------------------------------ (b) |s|^2 = kappa a (1 - e^2), exact

q1, q2, q3 = [unknown(n) for n in ("q1", "q2", "q3")]
u1, u2, u3 = [unknown(n) for n in ("u1", "u2", "u3")]
kap, rr = unknown("kap", above=0), unknown("rr", above=0)

_s = (q2 * u3 - q3 * u2, q3 * u1 - q1 * u3, q1 * u2 - q2 * u1)  # s = q x u
_uxs = (u2 * _s[2] - u3 * _s[1], u3 * _s[0] - u1 * _s[2], u1 * _s[1] - u2 * _s[0])
_s2 = _s[0] ** 2 + _s[1] ** 2 + _s[2] ** 2
_u2 = u1**2 + u2**2 + u3**2
_q2 = q1**2 + q2**2 + q3**2


@theorem
def cross_cross_norm():
    """|u x s|^2 = |u|^2 |s|^2 for s = q x u (u . s = 0)."""
    return show(_uxs[0] ** 2 + _uxs[1] ** 2 + _uxs[2] ** 2 == _u2 * _s2)


@theorem
def cross_cross_dot_q():
    """(u x s) . q = |s|^2."""
    return show(_uxs[0] * q1 + _uxs[1] * q2 + _uxs[2] * q3 == _s2)


@theorem
def laplace_runge_lenz_norm():
    """With r^2 = |q|^2 and b = u x s/kappa - q/r:  |b|^2 = 1 + 2 eps |s|^2/kappa^2,
    eps = |u|^2/2 - kappa/r. Expanded from the two checks above."""
    with given(rr**2 == _q2):
        b = [_uxs[i] / kap - qq / rr for i, qq in enumerate((q1, q2, q3))]
        bb = b[0] ** 2 + b[1] ** 2 + b[2] ** 2
        eps = _u2 / 2 - kap / rr
        return show(bb == 1 + 2 * eps * _s2 / kap**2)


@theorem
def spin_below_kappa_a():
    """From |b|^2 = 1 + 2 eps s2/kappa^2, eps = -kappa/(2a), 0 <= |b|^2:
    s2 = kappa a (1 - |b|^2) <= kappa a <= kappa a_hi."""
    s2, bb, a, ahi = [unknown(n, above=0) for n in ("s2", "bb", "a", "ahi")]
    with given(bb == 1 - s2 / (kap * a), a <= ahi, bb >= 0):
        return show(s2 <= kap * ahi, using=[s2 == kap * a * (1 - bb)])


# ------------------------------------------------ (c) the bound on |h|

@theorem
def h_bound_from_conservation():
    """mu_out |h| <= |L| + mu_in |s| and |s| <= sqrt(kappa a_hi) give
    mu_out |h| <= |L| + mu_in k, where k^2 = kappa a_hi, k >= 0."""
    mo, mi, h, s, L, k = [unknown(n, above=0) for n in ("mo", "mi", "h", "s", "L", "k")]
    with given(mo * h <= L + mi * s, s <= k):
        return show(mo * h <= L + mi * k, using=[mi * s <= mi * k])


@theorem
def sqrt_step():
    """s^2 <= k^2 with s, k >= 0 gives s <= k."""
    s, k = unknown("s", above=0), unknown("k", above=0)
    with given(s**2 <= k**2):
        return show(s <= k)


@theorem
def bound_does_not_use_energy_or_apogee():
    """The constant is the same for any value of the outer energy: it is a function
    of (L, mu_in, mu_out, kappa, a_hi) alone. Shown as a scalar: two states with the
    same inputs and different outer energies satisfy the same inequality."""
    mo, mi, L, k, h1, h2 = [unknown(n, above=0) for n in ("mo", "mi", "L", "k", "h1", "h2")]
    with given(mo * h1 <= L + mi * k, mo * h2 <= L + mi * k):
        return show(h1 <= (L + mi * k) / mo) and show(h2 <= (L + mi * k) / mo)


# ------------------------------------------------ (d) R'' and Lambda

R = unknown("R", above=0)
hh, nu, Lam, Rpp = [unknown(n) for n in ("hh", "nu", "Lam", "Rpp")]


@theorem
def radial_equation_identity():
    """R'' = h^2/R^3 - 1/R^2 + N.U and Lambda = 1 - h^2/R - R^2 N.U give R'' = -Lambda/R^2.
    (R'' = (|V|^2 - v^2)/R + N.Y'' with |V|^2 - v^2 = h^2/R^2 is the join J2.)"""
    with given(R > 0, Rpp == hh / R**3 - 1 / R**2 + nu, Lam == 1 - hh / R - R**2 * nu):
        return show(Rpp == -Lam / R**2)


Hh, S = unknown("Hh", above=0), unknown("S", above=0)


@theorem
def lambda_estimate_for_any_h():
    """For |h|^2 <= Hh, |N.U| <= 60/R^4, R >= S >= 60:  |Lambda - 1| <= (Hh + 1)/S.
    With Hh = 25 this is the 26/S of s1."""
    with given(R >= S, S >= 60, hh >= 0, hh <= Hh, nu <= 60 / R**4, nu >= -60 / R**4,
               Lam == 1 - hh / R - R**2 * nu,
               example=[R == 100, S == 60, hh == 0, Hh == 25, nu == 0, Lam == 1]):
        up = hh / R <= Hh / S
        small = R**2 * nu <= 60 / R**2
        smaller = 60 / R**2 <= 1 / S
        lo = Lam - 1 >= -(Hh + 1) / S
        hi = Lam - 1 <= (Hh + 1) / S
        return show(lo, using=[up, small, smaller]) and show(hi, using=[up])


@theorem
def lambda_is_positive():
    """If (Hh + 1)/S <= 1/2 then Lambda >= 1/2: every leg is monotone, one turn at most."""
    with given(S > 0, Lam - 1 >= -(Hh + 1) / S, (Hh + 1) / S <= exact("1/2")):
        return show(Lam >= exact("1/2"))


@theorem
def s1_literal_constants_need_h_at_most_five():
    """26/S is (Hh+1)/S with Hh = 25: it is exactly the |h| <= 5 case. For Hh > 25
    the constant 26 is false in general: the bound (Hh+1)/S is larger."""
    with given(Hh > 25, S > 0):
        return show((Hh + 1) / S > 26 / S)


# ------------------------------------------------ (e) unit change

a0, hn, hg = unknown("a0", above=0), unknown("hn", above=0), unknown("hg", above=0)


@theorem
def normalised_h_bound():
    """|h| in the units where the launch semi-major axis is 1 is |h|/sqrt(a0). With
    a0 >= a_lo this is at most h_max/sqrt(a_lo). Scalar form: hn^2 a0 = hg^2."""
    alo, hmax = unknown("alo", above=0), unknown("hmax", above=0)
    with given(hn**2 * a0 == hg**2, a0 >= alo, hg <= hmax):
        return show(hn**2 * alo <= hmax**2, using=[hn**2 * alo <= hn**2 * a0, hg**2 <= hmax**2])


# ------------------------------------------------ (f) what is not shown


@theorem
def s1_constants_as_function_of_H():
    """Theorems A, B and Lemma I of s1 hold with constants uniform for |h0| <= H,
    for each fixed H, with S >= S*(H). s1 proves this only for H = 4."""
    return sorry(
        "s1 constants (S*=10^12, 270, 10^5, 3.3, ...) re-derived with 26 replaced by H^2+1 "
        "and 5 by H+1; each is a monotone explicit function of H in the proofs read but "
        "the numbers are not recomputed here"
    )


@main
def show_it():
    print("r2-g1-drift-h-and-outer-bound-uniform: scalar checks done")
