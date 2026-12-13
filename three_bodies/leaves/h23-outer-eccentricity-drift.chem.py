"""Lemma h23-outer-eccentricity-drift: the algebra of note 183 section 3.

What this file checks, exactly:
  1. the ring quadrupole gives the acceleration vector T1, T2 and the
     cross product x T2 - y T1 = 6 x y;
  2. the eccentricity-vector rate plus the moving frame gives the stated F, G;
  3. the three scalar rates dC/dtheta, d log H/dtheta, and the prefactors.

Joins made by reading, checked by no program here (also listed in the .md):
  J1  the formulas for the ring potential, for the eccentricity-vector rate
      de/dt = (a x h + v x (r x a))/K, and for the torque -k x dU/dk;
  J2  the bookkeeping of powers of R = Q/W and H = sqrt(K)/p (see comments);
  J3  that every neglected term is O(p^5) in d(X,Y1)/dtheta and in dC/dtheta;
  J4  that the circle algebra below, reduced by x^2 + y^2 = 1, is the rate
      in the true flow.
No outside source is used. Run --sorries to see the unshown steps.
"""

from chemlean import *

# A polynomial is a dict {(eX, eY, ex, ey, eO): coefficient}. X,Y stand for X,Y1,
# (x, y) = (cos theta, sin theta), O stands for O0.


def _add(a, b):
    r = dict(a)
    for m, c in b.items():
        r[m] = r.get(m, 0) + c
    return r


def _scale(a, s):
    return {m: c * s for m, c in a.items()}


def _mul(a, b):
    r = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(i + j for i, j in zip(m1, m2))
            r[m] = r.get(m, 0) + c1 * c2
    return r


def _pow(a, n):
    r = {(0, 0, 0, 0, 0): 1}
    for _ in range(n):
        r = _mul(r, a)
    return r


def _mono(i, c=1):
    m = [0, 0, 0, 0, 0]
    m[i] = 1
    return {tuple(m): c}


ONE = {(0, 0, 0, 0, 0): 1}
X, Y, x, y, O = (_mono(i) for i in range(5))


def _reduce(a):
    """Impose y^2 = 1 - x^2; then x^a y^b with b in {0,1} are independent."""
    one_minus_x2 = _add(ONE, _scale(_pow(x, 2), -1))
    r = {}
    for (eX, eY, ex, ey, eO), c in a.items():
        base = {(eX, eY, ex, ey % 2, eO): c}
        r = _add(r, _mul(base, _pow(one_minus_x2, ey // 2)))
    return {m: c for m, c in r.items() if c != 0}


def _equal(a, b):
    return _reduce(_add(a, _scale(b, -1))) == {}


def _cross(u, v):
    return (
        _add(_mul(u[1], v[2]), _scale(_mul(u[2], v[1]), -1)),
        _add(_mul(u[2], v[0]), _scale(_mul(u[0], v[2]), -1)),
        _add(_mul(u[0], v[1]), _scale(_mul(u[1], v[0]), -1)),
    )


# The note's T, F, G, written as in note 183 section 3.
T1_NOTE = _mul(_add(_scale(_pow(x, 2), 15), _scale(ONE, -9)), x)
T2_NOTE = _mul(_add(_scale(_pow(x, 2), 15), _scale(ONE, -3)), y)
W = _add(ONE, _add(_mul(X, x), _mul(Y, y)))
O0 = _scale(_mul(W, _pow(x, 2)), -exact("3/4"))  # O0 = -3 W x^2 / 4, kept as a polynomial
F_NOTE = _add(
    _scale(_add(_mul(_pow(W, 2), T2_NOTE), _scale(_mul(_mul(W, _mul(x, y)), _add(X, x)), 6)), exact("1/4")),
    _mul(O0, Y),
)
G_NOTE = _add(
    _scale(
        _add(_scale(_mul(_pow(W, 2), T1_NOTE), -1), _scale(_mul(_mul(W, _mul(x, y)), _add(Y, y)), 6)),
        exact("1/4"),
    ),
    _scale(_mul(O0, X), -1),
)


def _gradient_of_ring_potential():
    """Acceleration -grad Phi for Phi = (2 q^2 - r^2)/rho^5, rho^2 = q^2 + r^2.

    This is (3 cos^2 psi - 1)/rho^3 for the ring whose axis is the q axis (k = f at
    c = 0). The two derivatives are done by hand-expanded rules on monomials
    q^a r^b rho^(-n): d(q^a r^b rho^-n) = a q^(a-1) r^b rho^-n - n q^(a+1) r^b rho^(-n-2), etc.
    On the unit circle rho = 1, so only the polynomial parts matter.
    """
    # terms: (coefficient, a, b, n)  meaning coefficient * q^a r^b rho^-n
    phi = [(2, 2, 0, 5), (-1, 0, 2, 5)]

    def d_dq(terms):
        out = []
        for c, a, b, n in terms:
            if a:
                out.append((c * a, a - 1, b, n))
            out.append((-n * c, a + 1, b, n + 2))
        return out

    def d_dr(terms):
        out = []
        for c, a, b, n in terms:
            if b:
                out.append((c * b, a, b - 1, n))
            out.append((-n * c, a, b + 1, n + 2))
        return out

    def on_circle(terms):
        # q = x, r = y, rho = 1
        total = {}
        for c, a, b, _ in terms:
            total = _add(total, _scale(_mul(_pow(x, a), _pow(y, b)), c))
        return total

    return _scale(on_circle(d_dq(phi)), -1), _scale(on_circle(d_dr(phi)), -1)


@theorem
def the_ring_quadrupole_acceleration_is_T1_T2():
    """-grad of the axisymmetric quadrupole on the unit circle is (T1, T2)."""
    t1, t2 = _gradient_of_ring_potential()
    return show(_equal(t1, T1_NOTE)) and show(_equal(t2, T2_NOTE))


@theorem
def the_cross_product_x_T2_minus_y_T1_is_6xy():
    """r x a has the single component x T2 - y T1 = 6 x y on the circle."""
    cross = _add(_mul(x, T2_NOTE), _scale(_mul(y, T1_NOTE), -1))
    return show(_equal(cross, _scale(_mul(x, y), 6)))


@theorem
def the_eccentricity_rate_with_the_moving_frame_is_F_G():
    """Build (dX, dY)/dtheta from de/dt = (a x h + v x (r x a))/K and compare.

    In units of nu p^4 / 4 and with the common factor 1/Q^2 removed (J2):
      a x h   gives  ( W^2 T2, -W^2 T1 )           [R^2 a / (H K) with a ~ T/R^4]
      v x (r x a) gives (6 W x y)(x + X, Y + y)    [v = K(-(Y+y), x+X)/H, r x a = 6xy/R^3]
    The frame turns at rate nu p^4 O0 per unit theta and adds (+O0 Y, -O0 X) times 4/nu... see below.
    """
    t1, t2 = _gradient_of_ring_potential()
    zcross = _add(_mul(x, t2), _scale(_mul(y, t1), -1))  # z component of r x a / R^3
    v = (_scale(_add(Y, y), -1), _add(x, X), {})  # v in units K/H
    # a x h with h = z^: (a_y, -a_x, 0) ; v x (zcross z^) = zcross (v_y, -v_x, 0)
    a_cross_h = (_mul(_pow(W, 2), t2), _scale(_mul(_pow(W, 2), t1), -1))
    v_cross = (_mul(_mul(W, zcross), v[1]), _scale(_mul(_mul(W, zcross), v[0]), -1))
    # moving frame: dX = (dA.f) + Omega Y, dY = (dA.g) - Omega X; Omega = nu p^4 O0, so in
    # units of nu p^4/4 the frame terms are 4 O0 Y and -4 O0 X.
    fx = _add(_add(a_cross_h[0], v_cross[0]), _scale(_mul(O0, Y), 4))
    fy = _add(_add(a_cross_h[1], v_cross[1]), _scale(_mul(O0, X), -4))
    return show(_equal(fx, _scale(F_NOTE, 4))) and show(_equal(fy, _scale(G_NOTE, 4)))


@theorem
def the_spin_torque_gives_dC_and_dlogH_with_the_stated_constants():
    """m.(k x N) = y at c = 0, and the constants 2 a0 and 3 nu / 2 follow from K, gamma, nu."""
    k = (ONE, {}, {})
    N = (x, y, {})
    triple = _cross(k, N)[2]
    ok_cross = _equal(triple, y) and _equal(_cross(k, N)[0], {}) and _equal(_cross(k, N)[1], {})
    s, g, n = [unknown(t) for t in ("s", "g", "n")]  # s = sqrt(K), g = gamma, n = nu
    with given(s > 0), given(g > 0), given(n > 0):
        a0 = 3 * g / (4 * s)
        sigma = n * s / (2 * g)
        rho = g / (s**2 * n)
        # ds/dchi = -(3 gamma/(2 H Q)) W (k.N) k x N, H Q = s / p^3 -> 2 a0 p^3
        torque_constant = show(3 * g / (2 * s) == 2 * a0)
        omega_constant = show(2 * a0 * sigma == 3 * n / 4)  # Omega = -2 a0 sigma p^4 W x^2
        logH_constant = show(2 * a0 / (rho * s) == 3 * n / 2)  # d log H = 2 a0 p^4 W x y/(rho s)
        # eccentricity prefactor: eps K / H^4 with eps = K nu/4, H = s/p, is nu p^4 / 4
        p = unknown("p")
        with given(p > 0):
            prefactor = show((s**2 * n / 4) * s**2 / (s / p) ** 4 == n * p**4 / 4)
        return ok_cross and torque_constant and omega_constant and logH_constant and prefactor


@theorem
def the_ring_moment_of_two_masses_is_nu_a_squared():
    """alpha beta^2 + beta alpha^2 = alpha beta when alpha + beta = 1, so the ring has nu a^2."""
    al = unknown("al")
    be = 1 - al
    return show(al * be**2 + be * al**2 == al * be)


@theorem
def the_remainders_and_the_exhaustion_of_p4_terms():
    """Every neglected term is O(p^5) in the rates, and no other p^4 term acts in a circuit."""
    return sorry(
        "bounds: K nu relative corrections from inner |b| = O(p^2), c = O(p), octupole "
        "(relative p^4), and the dependence on Q, H inside a circuit; hand join J3"
    ) or True


@theorem
def the_p2_relative_corrections_to_dC_are_frozen_constants_up_to_p4_variation():
    """Needed to use dC/dtheta in D0 C: constant relative p^2 factors multiply W x y, mean zero."""
    return sorry(
        "J5: each relative-p^2 factor in (3) (C/(rho H), a^2 l^2, p^2 Q) is its circuit mean "
        "plus a relative-p^4 variation (order p^7 in dC/dtheta, the order of T, kept in (3)); "
        "what remains after that must be O(p^8) in dC/dtheta"
    ) or True
