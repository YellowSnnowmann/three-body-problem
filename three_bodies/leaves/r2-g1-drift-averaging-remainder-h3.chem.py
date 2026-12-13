from chemlean import *

# Lemma r2-g1-drift-averaging-remainder-h3.  See the .md beside this file.
#
# Only SCALAR arithmetic is checked. y = S^(-1/2), so 1/S = y^2, and S >= 10^12 gives y <= 10^-6.
#
# Joins by reading or by hand, NOT checked here:
#  J1. Note 87 section 2 force bounds (H1 of s1-spin): Lambda, |T - quadrupole| <= 300/R^4,
#      |s'| <= 48/R^3, |b'| <= 7680/R^3, |eps'| <= 240/R^3. Read, not re-derived.
#  J2. Eccentric-anomaly moments of the Kepler mean <q q^T> (note 87 s.3). Read.
#  J3. Lemma I (outer integrals) from s1-spin leaf, re-derived by hand in the .md section 2.
#  J4. The primitive W of q q^T - mean is smooth on a compact set (hand, section 4).

y = unknown("y", above=0)
e = unknown("e")
X = unknown("X")
Y1 = unknown("Y1")
mu = unknown("mu")
s0 = unknown("s0")
W = unknown("W", above=0)
v0 = unknown("v0", above=0)
c = unknown("c", above=0)


@theorem
def diagonal_moment_gap():
    """(1/2 + 2 e^2) - (1 - e^2)/2 = (5/2) e^2. The k-component of the mean tensor is 0 (planar orbit)."""
    return (exact("1/2") + 2 * e**2) - (1 - e**2) / 2 == exact("5/2") * e**2


@theorem
def torque_component_along_spin():
    """k . ((M0 N) x N) = (alpha X) Y1 - (beta Y1) X = (alpha - beta) X Y1, with alpha, beta the diagonal moments."""
    al = exact("1/2") + 2 * e**2
    be = (1 - e**2) / 2
    return (al * X) * Y1 - (be * Y1) * X == (al - be) * X * Y1


@theorem
def coefficient_fifteen():
    """2 (from |s|^2 = |s0|^2 + 2 s0.Ds) times 3 mu (from B) times (5/2) e^2 |s0| = 15 mu |s0| e^2."""
    return 2 * (3 * mu) * (exact("5/2") * e**2) * s0 == 15 * mu * s0 * e**2


@theorem
def speed_drop_uniform_in_launch_speed():
    """No turn: W <= v0 and W v0 <= c/S (c ~ 2) give W^2 <= c y^2, whatever v0 is.
    So W <= sqrt(c) y: a fast launch has a small drop, a slow one a small launch speed."""
    with given(W <= v0, W * v0 <= c * y**2, example=[W == exact("1/10"), v0 == exact("1/5"), c == 1, y == 1]):
        sq = W**2 <= W * v0
        return show(W**2 <= c * y**2, using=[sq])


@theorem
def clock_bound_constants():
    """With c = 2.01 (2 + 52/S) the return trip has W <= 2 sqrt(c) y <= 2.85 y; dividing by
    Lambda >= 1 - 26/S gives I2 <= 2.9 y."""
    with given(y <= exact("1e-6"), W <= exact("285/100") * y,
               example=[y == exact("1e-7"), W == exact("1e-7")]):
        # (1 - 26 y^2) * 2.9 y - 2.85 y = y (0.05 - 75.4 y^2) >= 0 since y^2 <= 10^-12
        small = 754 * y**2 <= exact("1/2") * exact("1") / 10
        return show(W <= (1 - 26 * y**2) * exact("29/10") * y, using=[small])


@theorem
def fourth_moment_clock():
    """R >= S gives int dt/R^4 <= S^-2 I2 <= 2.9 S^(-5/2): y^4 * 2.9 y = 2.9 y^5."""
    return y**4 * (exact("29/10") * y) == exact("29/10") * y**5


@theorem
def lower_orders_are_dominated():
    """S^-3 = y^6 <= y^5 and S^(-9/2) = y^9 <= y^5, for y <= 1."""
    with given(y <= 1):
        a = show(y**6 <= y**5)
        b = show(y**9 <= y**5)
    return a and b


@theorem
def squared_increment():
    """|Ds| <= 48 int dt/R^3 <= 48 y^2 * 2.9 y = 139.2 y^3, so |Ds|^2 <= 2e4 y^6 <= 2e4 y^5."""
    with given(y <= exact("1e-6")):
        a = (exact("1392/10") * y**3) ** 2 <= exact("20000") * y**6
        return show(a and exact("20000") * y**6 <= exact("20000") * y**5)


@theorem
def freezing_cost_order():
    """|Mbar(t) - Mbar(0)| <= L (sum of bounds) * y^2 * 2.9 y, times int R^-3 <= 2.9 y^3: order y^6."""
    return (y**3) * (y**3) == y**6


@theorem
def compact_primitive_W():
    """Named sorry (hand, section 4): g = q q^T - Mbar has zero mean over the Kepler period; its
    primitive W is smooth on Omega (negative energy, s != 0); K = {a in [1/2,2], e in [.05,.95],
    kappa in [1/4,1]} is compact in Omega, so |W| and |D_u W| are bounded on K."""
    return sorry("smoothness of the Kepler flow and period on Omega, compactness of K: textbook, hand")


@theorem
def note87_force_bounds_H1():
    """Named sorry: the force bounds of note 87 section 2 (J1). Read in the s1-spin leaf, not re-derived."""
    return sorry("note 87 section 2: |U|<=60/R^4, |T - tidal|<=300/R^4, |s'|,|b'|,|eps'| bounds; bootstrap")


@main
def show_it():
    print("scalar arithmetic of r2-g1-drift-averaging-remainder-h3 checked")
