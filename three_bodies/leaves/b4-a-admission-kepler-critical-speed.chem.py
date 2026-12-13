"""Leaf b4-a-admission-kepler-critical-speed: the Kepler critical-speed comparison.

Serves node A (admission), residual a-admission-r5: the a5 Kepler table and the critical speed
v*.  It supersedes a5-kepler-state-table (two statement faults), sharpens
b4-a-admission-kepler-total-table (which left v* a bare call), and sharpens the previous version
of this leaf, which proved only one direction of the equality reduction.  This version adds the
OBSTRUCTION (the three-way comparison is the P2 separation core, both directions) and a
DIOPHANTINE class where the comparison is decided outright.

  * eps = 0 / eps >= 0 are exact radical-free rational tests (section 2 of the .md).
  * the degenerate branches Y = 0, h2 = 0, eps = 0 carry a value or a verdict (section 3).
  * v* is a computable real by the note 16 trisection; the two strict outcomes are semi-decidable
    and the strict comparison is decided whenever a separation phi is known (section 5).
  * OBSTRUCTION: {Delta = 0} is Pi^0_1 and the comparison is decidable iff a computable
    separation exists -- it is the open P2 core, both directions (section 6).  Not a table fact.
  * DIOPHANTINE: off the square locus and above the threshold, a rational section state has
    Delta != 0 by the exact floor |F| >= 1/(b2 d q) against the work bound |F| <= C_F/S^2; the
    side then follows from the guaranteed finite open witness.  So the comparison is DECIDED
    there with no separation and no value of v* (section 7).
  * the table fields are matched to a3's field F = Q(r_ij, r_ik, r_jk): E_in, L_in^2, e^2 and the
    distances are a3-class; Rdot is a depth-1 radical in Q(|Y|); e and the apsides are the
    depth-2 tower Q(r_ij)(e) of a4, NOT a3 in general; the floor tests stay in a3 (section 4).
    (a3 writes its field K; the Kepler parameter K_in = G Mp of eps, a, e is a rational scalar.)

Joins made by reading (no program checks them), listed again in the .md:
  J1. Centre-frame energy, read from what_could_be_kept_map.energy; Jacobi algebra checked in
      b4-a-admission-kepler-total-table.
  J2. Kepler facts (textbook, not looked up): eps = |u|^2/2 - K/r; apsides 2 eps rho^2 + 2 K rho
      - h^2 = 0; e is the length of the Laplace-Runge-Lenz vector.
  J3. The sign procedures a1 (sqrt independence), a2 (radical_sign), a4 (tower sign), used as
      stated in their .md files; radical_sign is b_radical_sign.
  J4. The reader set S, R, M, P of LEAF_B.md; the bookkeeping is checked in total-table.
  J5. H16 (note 16): one critical speed, the two open searches halt off the critical graph, v* is
      C^1 with a computable Lipschitz constant on the compact family.  A hand proof under review:
      a NAMED assumption, not a sorry of this file.
  J6. Proposition W of p2-rational-start-diophantine: on the critical shot |F| <= C_F/S^2, C_F
      explicit.  Its dynamical joins J1-J4 there are read; a named assumption.
  J7. The rational-square criterion (valuation parity); J-SF of b4-a-admission-p2-diophantine-exact.
  JO. The obstruction hand argument (.md sections 5-6): the two strict outcomes are Sigma^0_1
      (H16 section 2, J5); Theorem L1 of c3-p2-s2-l1 (read) gives both directions.
No float run is used.  No new proof rule is added; the only open steps are the two named sorries.
"""

import sys
from fractions import Fraction as Q
from math import gcd, isqrt
from pathlib import Path

from chemlean import *

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from b_radical_sign import radical_sign


def must(claim: bool) -> bool:
    """Exact arithmetic claim.  `show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ---------------------------------------------------------------- helpers (exact arithmetic)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def _sample(seed):
    import random

    rng = random.Random(seed)
    m = [Q(rng.randint(1, 9), rng.randint(1, 5)) for _ in range(3)]
    x = [[Q(rng.randint(-20, 20), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
    v = [[Q(rng.randint(-9, 9), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
    return m, x, v, Q(rng.randint(1, 5), rng.randint(1, 5))


def _kepler_block(m, x, v, G, k):
    """The rational scalars of the start for far body k (inner pair the other two)."""
    i, j = [b for b in range(3) if b != k]
    Mp = m[i] + m[j]
    n = m[i] * m[j] / Mp
    q, u = sub(x[j], x[i]), sub(v[j], v[i])
    s_r = dot(q, q)  # r_ij^2
    h2 = dot(cross(q, u), cross(q, u))
    K = G * Mp  # the inner Kepler parameter K_in
    return dict(n=n, uu=dot(u, u), s_r=s_r, h2=h2, K=K)


# ================================================================ 1. the eps = 0 boundary


@theorem
def eps_zero_forward():
    """eps = |u|^2/2 - K/r = 0 with r > 0, r^2 = s, |u|^2 >= 0, K > 0 gives |u|^2 r = 2K and so
    (|u|^2)^2 s = 4K^2.  Multiplying eps = 0 by 2r > 0 gives the first; squaring two nonnegative
    sides gives the second."""
    uu = unknown("uu", above=0)
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    K = unknown("K", above=0)
    with given(
        r > 0,
        r * r == s,
        uu >= 0,
        K > 0,
        uu / 2 - K / r == 0,
        example=[uu == 2, r == 2, s == 4, K == 2],
    ):
        return show(uu * r == 2 * K) and show((uu * uu) * s == 4 * K * K)


@theorem
def eps_zero_backward():
    """Conversely, with r > 0, r^2 = s, |u|^2 > 0, K > 0 and (|u|^2)^2 s = 4K^2, we get
    |u|^2 r = 2K, i.e. eps = 0.  So eps = 0 is the radical-free rational test
    (|u|^2)^2 |q|^2 = 4K^2 with |u|^2 > 0; when |u|^2 = 0, eps = -K/r < 0."""
    uu = unknown("uu", above=0)
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    K = unknown("K", above=0)
    with given(
        r > 0,
        r * r == s,
        uu > 0,
        K > 0,
        (uu * uu) * s == 4 * K * K,
        example=[uu == 2, r == 2, s == 4, K == 2],
    ):
        return show(uu * r == 2 * K)


@theorem
def eps_sign_forward():
    """eps = |u|^2/2 - K/r >= 0 with r > 0, r^2 = s, |u|^2 >= 0, K > 0 gives |u|^2 r >= 2K and so
    (|u|^2)^2 s >= 4K^2.  The clearing 2r > 0 turns the sign test into a rational comparison.
    NEW here: the previous version checked this only on samples."""
    uu = unknown("uu", above=0)
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    K = unknown("K", above=0)
    with given(
        r > 0,
        r * r == s,
        uu >= 0,
        K > 0,
        uu / 2 - K / r >= 0,
        example=[uu == 2, r == 2, s == 4, K == 2],
    ):
        return show(uu * r >= 2 * K) and show((uu * uu) * s >= 4 * K * K)


@theorem
def eps_sign_backward():
    """Conversely, with r > 0, r^2 = s, |u|^2 >= 0, K > 0 and (|u|^2)^2 s >= 4K^2, we get
    |u|^2 r >= 2K, i.e. eps >= 0.  Both sides of the square are nonnegative, so the comparison
    survives squaring.  This closes a5's 'eps >= 0 is hand only' gap as an actual theorem."""
    uu = unknown("uu", above=0)
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    K = unknown("K", above=0)
    with given(
        r > 0,
        r * r == s,
        uu >= 0,
        K > 0,
        (uu * uu) * s >= 4 * K * K,
        example=[uu == 2, r == 2, s == 4, K == 2],
    ):
        return show(uu / 2 - K / r >= 0)


@theorem
def eps_zero_is_decided_by_radical_sign_and_by_the_rational_test():
    """On rational start data the two tests agree exactly: sign(eps) = 0 (an exact zero test in
    Q(r) by a2) iff (|u|^2 > 0 and (|u|^2)^2 |q|^2 = 4K^2) (radical-free rational test).  Checked
    for every far body of 300 rational starts: evidence for the identity proved above."""
    ok, checked = True, 0
    for seed in range(300):
        m, x, v, G = _sample(seed)
        for k in range(3):
            t = _kepler_block(m, x, v, G, k)
            uu, s, K = t["uu"], t["s_r"], t["K"]
            eps_sign = radical_sign([(uu / 2, Q(1)), (-K / s, s)])  # eps = uu/2 - (K/s) sqrt(s)
            rational_zero = (uu > 0) and (uu * uu * s == 4 * K * K)
            ok = ok and ((eps_sign == 0) == rational_zero)
            checked += 1
    return ok and checked == 900


@theorem
def eps_sign_matches_the_rational_inequality():
    """eps >= 0 iff (|u|^2)^2 |q|^2 >= 4K^2, with eps = |u|^2/2 - K/r, r^2 = |q|^2 > 0, K > 0.
    This decides the bound branch eps < 0 and the unbound branch eps >= 0 by a rational comparison
    with no radical.  Checked against the exact Q(r) sign on every far body of 300 rational starts:
    evidence for the two implications eps_sign_forward / eps_sign_backward."""
    ok, checked = True, 0
    for seed in range(300):
        m, x, v, G = _sample(seed)
        for k in range(3):
            t = _kepler_block(m, x, v, G, k)
            uu, s, K = t["uu"], t["s_r"], t["K"]
            eps_sign = radical_sign([(uu / 2, Q(1)), (-K / s, s)])
            ok = ok and ((eps_sign >= 0) == (uu * uu * s >= 4 * K * K))
            checked += 1
    return ok and checked == 900


# ================================================================ 2. the degenerate branches


@theorem
def branch_Y_zero_is_the_no_far_body_case():
    """Y = 0 means the far body sits at the inner centre of mass.  Then R = |Y| = 0 and
    Rdot = (Y.V)/|Y| is undefined.  The table must return the verdict 'no far body', not a number.
    The test is the rational Y.Y = 0, which forces every component to vanish."""
    Yx = unknown("Yx")
    Yy = unknown("Yy")
    Yz = unknown("Yz")
    YY = Yx * Yx + Yy * Yy + Yz * Yz
    with given(YY == 0, example=[Yx == 0, Yy == 0, Yz == 0]):
        return show(Yx == 0) and show(Yy == 0) and show(Yz == 0)


@theorem
def branch_h2_zero_is_the_radial_orbit():
    """h^2 = |q x u|^2 = 0 means q and u are parallel, the pair spin vanishes, and
    e^2 = 1 + 2 eps h^2/K^2 = 1: a degenerate radial (collision) orbit.  The apsis equation
    collapses to rho(2 eps rho + 2K) = 0 with roots 0 and -K/eps.  The test is the rational
    h^2 = 0, so the branch is decided, with value e = 1."""
    h2 = unknown("h2")
    eps = unknown("eps")
    K = unknown("K", above=0)
    rho = unknown("rho")
    with given(h2 == 0, example=[h2 == 0, eps == 1, K == 1, rho == 1]):
        return show(1 + 2 * eps * h2 / (K * K) == 1) and show(
            2 * eps * rho * rho + 2 * K * rho - h2 == rho * (2 * eps * rho + 2 * K)
        )


@theorem
def branch_eps_zero_gives_the_linear_apsis_value():
    """eps = 0: the semi-major axis a = -K/(2 eps) is undefined (division by zero), but the
    periapse is not: the apsis equation is the line 2K rho - h^2 = 0, root rho = h^2/(2K).
    The floor test 'periapse >= d' becomes the rational comparison h^2 >= 2Kd.  So the branch
    has a value, not 'no value'."""
    K = unknown("K", above=0)
    h2 = unknown("h2", above=0)
    d = unknown("d", above=0)
    rho = h2 / (2 * K)
    with given(K > 0, d > 0, h2 >= 2 * K * d, example=[K == 1, h2 == 4, d == 1]):
        return show(2 * K * rho - h2 == 0) and show(rho >= d)


# ================================================================ 3. v* as a computable real


@theorem
def the_two_trisection_points_are_distinct():
    """For a bracket a < b, the trisection points t1 = a + (b-a)/3 and t2 = a + 2(b-a)/3 are
    distinct (t2 - t1 = (b-a)/3 > 0).  So not both can equal the single critical speed v*: at
    least one trial is strictly off the graph and resolved by the two-outcome test.  This is
    the combinatorial content of note 16 section 5's trisection."""
    a = unknown("a")
    b = unknown("b")
    t1 = a + (b - a) / 3
    t2 = a + 2 * (b - a) / 3
    with given(b > a, example=[a == 0, b == 3]):
        return show(t2 - t1 > 0)


@theorem
def trisection_step_shrinks_the_bracket():
    """The three subintervals [a,t1], [t1,t2], [t2,b] all have width (b-a)/3, so [a,t2] and
    [t1,b] have width 2(b-a)/3.  At least one trisection point is off the graph (they are
    distinct), so at least one endpoint is replaced by an interior trisection point.  The
    retained interval is one or two adjacent thirds, of width at most 2(b-a)/3: a contraction by
    3/2 in the worst case (by 3 when both points resolve)."""
    a = unknown("a")
    b = unknown("b")
    t1 = a + (b - a) / 3
    t2 = a + 2 * (b - a) / 3
    with given(b > a, example=[a == 0, b == 3]):
        return (
            show(t1 - a == (b - a) / 3)
            and show(t2 - t1 == (b - a) / 3)
            and show(b - t2 == (b - a) / 3)
            and show(t2 - a == 2 * (b - a) / 3)
            and show(b - t1 == 2 * (b - a) / 3)
        )


@theorem
def bracketing_modulus_is_two_thirds_to_the_n():
    """After n rounds the bracket width is at most (2/3)^n (b-a): the worst case moves one
    endpoint by one third.  So the midpoint is within (b-a)/2 (2/3)^n of v* and the nesting
    converges to the single point v*.  Checked exactly (rational recursion w_{n+1} = (2/3) w_n)
    for n = 0..60."""
    w = Q(7, 5)
    widths = [w]
    for _ in range(60):
        w = w * 2 / 3
        widths.append(w)
    return all(widths[n] == Q(7, 5) * Q(2, 3) ** n for n in range(61))


@theorem
def the_bracketing_is_monotone():
    """Each trisection replaces an endpoint by an interior point, so the left ends a_n are
    nondecreasing and the right ends b_n nonincreasing, with a_n <= v* <= b_n throughout.
    Checked as the sign of every endpoint change on a concrete bracket, for 40 steps."""
    lo, hi = Q(1), Q(4)
    ok, a_prev, b_prev = True, lo, hi
    for _ in range(40):
        t1 = a_prev + (b_prev - a_prev) / 3
        t2 = a_prev + 2 * (b_prev - a_prev) / 3
        # a fixed v* = 5/2 in (1,4); the outcome is read exactly.
        if Q(5, 2) < t1:
            a_new, b_new = a_prev, t1
        elif Q(5, 2) > t2:
            a_new, b_new = t2, b_prev
        else:
            a_new, b_new = t1, t2
        ok = ok and a_new >= a_prev and b_new <= b_prev and a_new <= Q(5, 2) <= b_new
        a_prev, b_prev = a_new, b_new
    return ok


@theorem
def an_algebraic_value_above_vstar_is_decided_by_a_separation():
    """Rdot is algebraic (an element of Q(|Y|), section 4).  Suppose Rdot - v* >= phi > 0 and
    A, B are rational enclosures with |Rdot - A| <= phi/3 and |v* - B| <= phi/3.  Then
    A - B = (A - Rdot) + (Rdot - v*) + (v* - B) >= -phi/3 + phi - phi/3 = phi/3 > 0.  So
    sign(A - B) = +1 = sign(Rdot - v*): once a separation phi above v* is known, the comparison
    is decided in finitely many exact steps."""
    Rdot = unknown("Rdot")
    vstar = unknown("vstar")
    A = unknown("A")
    B = unknown("B")
    phi = unknown("phi", above=0)
    with given(
        A - Rdot >= -phi / 3,
        Rdot - A >= -phi / 3,
        B - vstar >= -phi / 3,
        vstar - B >= -phi / 3,
        Rdot - vstar >= phi,
        phi > 0,
        example=[Rdot == 2, vstar == 1, A == 2, B == 1, phi == 1],
    ):
        return show(phi / 3 <= A - B) and show(phi / 3 > 0)


@theorem
def an_algebraic_value_below_vstar_is_decided_by_a_separation():
    """Symmetric direction: if v* - Rdot >= phi > 0 with the same phi/3 enclosures, then
    B - A >= phi/3 > 0, so sign(A - B) = -1 = sign(Rdot - v*).  Together with the direction
    above, the strict comparison Rdot vs v* is decided whenever a separation phi exists."""
    Rdot = unknown("Rdot")
    vstar = unknown("vstar")
    A = unknown("A")
    B = unknown("B")
    phi = unknown("phi", above=0)
    with given(
        A - Rdot >= -phi / 3,
        Rdot - A >= -phi / 3,
        B - vstar >= -phi / 3,
        vstar - B >= -phi / 3,
        vstar - Rdot >= phi,
        phi > 0,
        example=[Rdot == 1, vstar == 2, A == 1, B == 2, phi == 1],
    ):
        return show(phi / 3 <= B - A) and show(phi / 3 > 0)


# ============================================ 4. the table fields and a3's field representation


@theorem
def e_in_lives_in_the_a3_field():
    """E_in = (n/2)|u|^2 - G m_i m_j / r_ij.  With r = r_ij, s = r^2 > 0, we have
    1/r = r/s, so E_in = (n|u|^2/2) + (-G m_i m_j / s) r: a Q-linear combination of 1 and r,
    an element of Q(r_ij) subset a3's field K."""
    n = unknown("n", above=0)
    G = unknown("G", above=0)
    mi = unknown("mi", above=0)
    mj = unknown("mj", above=0)
    uu = unknown("uu", above=0)
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    with given(
        r > 0,
        r * r == s,
        example=[n == 1, G == 1, mi == 1, mj == 1, uu == 1, r == 2, s == 4],
    ):
        return show((n / 2) * uu - G * mi * mj / r == (n / 2) * uu + (-G * mi * mj / s) * r)


@theorem
def l_in_squared_is_rational():
    """L_in^2 = n^2 |q x u|^2 = n^2 h^2, and h^2 = |q|^2|u|^2 - (q.u)^2 is rational by the
    Lagrange identity.  So L_in^2 lies in Q, a fortiori in a3's K."""
    n = unknown("n", above=0)
    qx = unknown("qx")
    qy = unknown("qy")
    qz = unknown("qz")
    ux = unknown("ux")
    uy = unknown("uy")
    uz = unknown("uz")
    q, u = (qx, qy, qz), (ux, uy, uz)
    lhs = n * n * dot(cross(q, u), cross(q, u))
    rhs = n * n * (dot(q, q) * dot(u, u) - dot(q, u) ** 2)
    return show(lhs == rhs)


@theorem
def e_squared_lives_in_the_a3_field():
    """e^2 = 1 + 2 eps h^2/K^2 with eps = |u|^2/2 - K/r = |u|^2/2 - (K/s) r (s = r^2).  So
    e^2 = (1 + h^2|u|^2/K^2) + (-2 h^2/(K s)) r: a Q-linear combination of 1 and r_ij, an
    element of Q(r_ij) subset a3's K.  So e^2 is decided by the linear-radical sign, never a
    tower."""
    uu = unknown("uu", above=0)
    h2 = unknown("h2", above=0)
    K = unknown("K", above=0)
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    with given(
        r > 0,
        r * r == s,
        K > 0,
        example=[uu == 2, h2 == 1, K == 1, r == 2, s == 4],
    ):
        eps = uu / 2 - K / r
        return show(1 + 2 * eps * h2 / (K * K) == (1 + h2 * uu / (K * K)) + (-2 * h2 / (K * s)) * r)


@theorem
def distance_reciprocals_live_in_the_a3_field():
    """For each pair, 1/r_ab = r_ab / r_ab^2 = (1/s_ab) r_ab with s_ab = r_ab^2 rational, a
    Q-multiple of r_ab.  So every inverse distance (hence the potential, E and u) is in a3's K."""
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    with given(r > 0, r * r == s, example=[r == 2, s == 4]):
        return show(1 / r == (1 / s) * r)


@theorem
def rdot_lives_in_a_depth_one_radical_field():
    """Rdot = (Y.V)/|Y| = (Y.V)/(Y.Y) * sqrt(Y.Y) with Y.Y > 0: a rational multiple of the single
    square root sqrt(Y.Y), so Rdot lies in Q(sqrt(Y.Y)), a depth-1 linear-radical field decided by
    a2, and Rdot^2 = (Y.V)^2/(Y.Y) is rational.  This field need not sit inside a3's K (generated
    by the three gap square roots); it is still an a2-class number, not a tower and not a limit."""
    Yx = unknown("Yx")
    Yy = unknown("Yy")
    Yz = unknown("Yz")
    Vx = unknown("Vx")
    Vy = unknown("Vy")
    Vz = unknown("Vz")
    Y = (Yx, Yy, Yz)
    V = (Vx, Vy, Vz)
    YY = dot(Y, Y)
    YV = dot(Y, V)
    with given(YY > 0, example=[Yx == 1, Yy == 0, Yz == 0, Vx == 2, Vy == 1, Vz == 3]):
        return show((YV / YY) * YY == YV) and show((YV / YY) * (YV / YY) * YY == YV * YV / YY)


@theorem
def e_is_one_quadratic_step_above_the_a3_field():
    """e = sqrt(e^2) with e^2 in Q(r_ij) subset K, so e is a root of X^2 - e^2 = 0: the program
    proves exactly the quadratic relation e^2 - e2 = 0.  Hence e lies in the at-most-quadratic
    extension K(e) = Q(r_ij)(e) -- at most one step above a3's K.  That e is NOT in K in general
    (the step is genuinely needed) is NOT a program step: it is the reading of a3 section 7 (a3
    has only the polynomial/d-form class and no sqrt), join J3.  So e is represented by the
    depth-2 tower of a4, not by an a3 element, by that read."""
    e = unknown("e", above=0)
    e2 = unknown("e2", above=0)
    with given(e * e == e2, e2 >= 0, example=[e == 2, e2 == 4]):
        return show(e * e - e2 == 0)


@theorem
def apsides_are_depth_two_over_the_a3_field():
    """periapse = a(1-e), apoapse = a(1+e), with a = -K/(2 eps) in Q(r_ij) subset K (eps != 0)
    and e of depth two.  So each apse is a Q(r_ij)-linear combination a -+ a e of 1 and e: it
    lies in the depth-2 tower Q(r_ij)(e) (a4), not in K."""
    a = unknown("a")
    e = unknown("e")
    return show(a * (1 - e) == a - a * e) and show(a * (1 + e) == a + a * e)


@theorem
def periapse_floor_test_is_decided_in_the_a3_field():
    """The value of the periapse is depth 2, but the floor test 'periapse >= d' is depth 1: for
    eps < 0 it is d <= a and q(d) = 2 eps d^2 + 2Kd - h^2 <= 0 (a5 section 6), with
    eps, a, q(d) in Q(r_ij) subset K; for eps = 0 it is the rational h^2 >= 2Kd; for eps > 0 it
    is q(d) <= 0.  So the decision stays in a3's field; only the value leaves it."""
    eps = unknown("eps")
    K = unknown("K", above=0)
    h2 = unknown("h2")
    d = unknown("d")
    rm = unknown("rm")
    rp = unknown("rp")
    with given(
        eps < 0,
        eps * (rp + rm) == -K,
        2 * eps * rp * rm == -h2,
        example=[eps == -1, K == 3, h2 == 4, rm == 1, rp == 2, d == 1],
    ):
        return show(2 * eps * d * d + 2 * K * d - h2 == 2 * eps * (d - rm) * (d - rp))


# ================================================================ 5. the Diophantine decision
#
# At an outward section state R = S the outer speed is V = Rdot e + b/S, so w = |V|^2 is rational.
# With K_M = G M (the far-body mass factor) put F = S w - 2 K_M (Prop. W of p2-rational-start:
# on the critical shot |F| <= C_F/S^2).  The exact floor of F gives the off-locus exclusion.


def numerator_N(a2, b2, n, d, p, q):
    return b2 * n * p - a2 * d * q


def F_exact(a2, b2, n, d, p, q):
    return Q(n, d) * Q(p, q) - Q(a2, b2)


@theorem
def F_is_the_whole_number_over_the_denominator():
    """(n/d)(p/q) - a/b = (b n p - a d q)/(b d q): an exact rational identity, the basis of the
    Diophantine floor."""
    n, d, p, q = (unknown(x, above=0) for x in ("n", "d", "p", "q"))
    a, b = unknown("a", above=0), unknown("b", above=0)
    return show((n / d) * (p / q) - a / b == (b * n * p - a * d * q) / (b * d * q))


@theorem
def diophantine_floor_on_cases():
    """If N is a nonzero whole number then |N| >= 1, so |F| >= 1/(b d q).  Exact on cases: masses
    1, 3, 2 (K_M = 6, 2K_M = 12), S = 7/1, w = 1/1 gives N = -5; S = 7/3, w = 5/2 gives N = -37.
    The general statement is the whole-number fact |N| >= 1."""
    a2, b2, n, d, p, q = 12, 1, 7, 1, 1, 1
    N = numerator_N(a2, b2, n, d, p, q)
    F = F_exact(a2, b2, n, d, p, q)
    must(N == -5 and Q(-5, 1) == F and Q(N, b2 * d * q) == F)
    must(abs(N) >= 1 and abs(F) >= Q(1, b2 * d * q))
    a2, b2, n, d, p, q = 12, 1, 7, 3, 5, 2
    N = numerator_N(a2, b2, n, d, p, q)
    F = F_exact(a2, b2, n, d, p, q)
    must(N == -37 and Q(-37, 6) == F and Q(N, b2 * d * q) == F)
    must(abs(F) >= Q(1, b2 * d * q) == Q(1, 6))
    return True


@theorem
def the_floor_beats_the_work_bound_at_the_stated_threshold():
    """Floor 1/(b d q) against the work bound C/S^2: if S^2 > C b d q then 1/(b d q) > C/S^2.
    This is the exact threshold of Theorem D of the .md."""
    S, b, d, q = (unknown(x, above=0) for x in ("S", "b", "d", "q"))
    C = unknown("C", above=0)
    with given(C * b * d * q < S**2):
        return show(1 / (b * d * q) > C / S**2)


@theorem
def off_the_floor_the_critical_shot_is_contradicted():
    """The decision, as an inequality: if |F| >= g and g > C/S^2 while the critical shot would
    force |F| <= C/S^2, the two cannot both hold, so the shot is not critical and Delta != 0.
    PROVED on both signs of F (previously only F >= g was formal, the mirror being only noted
    in prose): on the positive side F >= g and g > C/S^2 give F > C/S^2; on the negative side
    -F >= g and g > C/S^2 give -F > C/S^2.  Together the two cases give |F| > C/S^2 whenever
    |F| >= g > C/S^2."""
    F = unknown("F")
    g = unknown("g", above=0)
    C = unknown("C", above=0)
    S = unknown("S", above=0)
    with given(g <= F, g > C / S**2, example=[F == 5, g == 1, C == 12, S == 7]):
        positive_side = show(F > C / S**2)
    with given(g <= -F, g > C / S**2, example=[F == -5, g == 1, C == 12, S == 7]):
        negative_side = show(-F > C / S**2)
    return positive_side and negative_side


@theorem
def F_vanishes_exactly_when_two_KS_is_a_square():
    """With w = u^2 (u = |V| rational so u may be taken of either sign), F = S u^2 - 2 K_M and
    (S u)^2 - 2 K_M S = S (S u^2 - 2 K_M) = S F.  For S > 0 the factor S is positive, so F = 0
    iff S F = 0 iff (S u)^2 = 2 K_M S, i.e. iff 2 K_M S is the rational square (S u)^2.  PROVED
    both directions here (previously only the identity was shown): the forward direction
    F = 0 => (S u)^2 = 2 K_M S, and the backward direction (S u)^2 = 2 K_M S => F = 0.  So off
    the rational-square locus F is never zero (and, since F = N/(b2 d q) with positive
    denominator, N is never zero)."""
    S, K, u = unknown("S", above=0), unknown("K", above=0), unknown("u")
    with given(S > 0, S * u**2 - 2 * K == 0, example=[S == 2, K == 1, u == 1]):
        forward = show((S * u) ** 2 - 2 * K * S == 0)
    with given(S > 0, (S * u) ** 2 - 2 * K * S == 0, example=[S == 2, K == 1, u == 1]):
        backward = show(S * u**2 - 2 * K == 0)
    return forward and backward


def squarefree_part(n):
    """The squarefree part s of a positive whole number n, with n = s m^2."""
    s, p = 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2 == 1:
            s *= p
        p += 1
    return s * n


def is_rational_square(num, den):
    """Whether the positive rational num/den is the square of a rational (lowest terms)."""
    must(num > 0 and den > 0)
    return squarefree_part(num) == 1 and squarefree_part(den) == 1


@theorem
def the_rational_square_test_is_exact_on_a_grid():
    """num/den, in lowest terms, is a rational square iff num and den are each perfect squares.
    Checked on a grid against integer square roots, no hypothesis.  The criterion for all inputs
    is valuation parity (J-SF of b4-a-admission-p2-diophantine-exact)."""
    for num in range(1, 60):
        for den in range(1, 60):
            if gcd(num, den) != 1:
                continue
            rn, rd = isqrt(num), isqrt(den)
            exact_square = rn * rn == num and rd * rd == den
            if is_rational_square(num, den) != exact_square:
                return False
    return True


@theorem
def twelve_is_not_a_rational_square_but_16_is():
    """2 K_M S = 12 is not a rational square (3-adic parity, hand J7); 16 = 4^2 and 36 = 6^2 are."""
    return (
        show(not is_rational_square(12, 1))
        and show(is_rational_square(16, 1))
        and show(is_rational_square(36, 1))
    )


@theorem
def a_square_locus_state_has_F_zero():
    """Masses (1/2, 1/2, 1): K_M = 2, 2 K_M = 4 = 2^2.  At S = 4, w = 1: 2 K_M S = 16 is a square
    and F = 4*1 - 4 = 0 exactly, with rational speed 1.  On the square locus the floor is silent:
    the Diophantine route stops here, at the P2 core."""
    K = Q(1, 2) + Q(1, 2) + 1
    F = Q(4) * Q(1) - 2 * K
    must(K == 2)
    must(is_rational_square(16, 1))  # 2 K_M S = 4 * 4 = 16
    return show(F == 0)


@theorem
def off_the_locus_start_is_excluded_above_the_threshold():
    """Masses 1, 3, 2: K_M = 6, 2 K_M = 12.  S = 36 (an integer square), w = 1: 2 K_M S = 432 is
    not a rational square, so N != 0 on every rational state; here N = 24, |F| = 24.  With the
    explicit work bound C_F = 122400/169 = 12*(17/6)*(60/13)^2 of this example (note 16 section 8;
    p2-rational-start Prop. W, C_F/(2K) = (17/6)(60/13)^2) the floor 1/(b2 d q) = 1 exceeds
    C_F/S^2 = 850/1521, so |F| > C_F/S^2 and Delta != 0 by Theorem D.  This instance is genuine:
    S^2 = 1296 > C_F = 122400/169.  (An earlier draft used S = 7 with C = 12; that C is NOT the
    work bound of these masses, whose C_F is about 724, so it did not meet the threshold.)"""
    a2, b2 = 12, 1
    n, d, p, q = 36, 1, 1, 1
    N = numerator_N(a2, b2, n, d, p, q)
    F = F_exact(a2, b2, n, d, p, q)
    C = Q(122400, 169)
    must(not is_rational_square(2 * 6 * 36 * 1, 1))  # 2 K_M S = 432
    must(N == 24 and abs(F) == 24)
    must(Q(1, b2 * d * q) == 1 and C / Q(n, d) ** 2 == Q(850, 1521))
    return show(abs(F) > C / Q(n, d) ** 2 and Q(n, d) ** 2 > C * b2 * d * q)


# ================================================================ 6. the open steps (P2 core)


@theorem
def the_square_locus_equality_is_the_open_p2_core():
    """On {N = 0} (the square locus, 2 K_M S a rational square) F = 0 is attainable
    (a_square_locus_state_has_F_zero), the Diophantine floor is silent, and the state is in Sigma
    iff Phi = 0 with Phi = d_4/S^2 + ... (b4-a-admission-p2-diophantine-exact).  d_4 is the
    orbit-averaged quadrupole; its zero set is the magic angle cos^2 i = 1/3 for a circular inner
    orbit.  This is EXACTLY the P2 separation core: by the obstruction (.md section 6) the
    three-way comparison is decidable iff a computable separation exists, so no work inside node A
    closes this step.  Named sorry."""
    return sorry(
        "N2 / the P2 core: on the square locus F = 0 and the equality Delta = 0 is the second-"
        "order test Phi = d_4/S^2 + ... = 0 on the inner family; by the obstruction (the "
        "comparison is decidable iff a computable separation exists) this is equivalent to the "
        "open P2 core and cannot be closed by a table read"
    )


@theorem
def the_later_crossing_comparison_needs_a_height_bound():
    """At a later crossing the state is P^{k-1} of a rational start, not rational and with no
    known height, so N is undefined and the floor of Theorem D cannot run (p2-rational-start
    section 5; b4-a-admission-p2-diophantine-exact section 6).  For real starts a later crossing
    can satisfy Delta = 0 (the IVT criterion, conditional on H16, NICE, SIGN); for rational starts
    it needs an effective height bound L2.  Named sorry."""
    return sorry(
        "LATER / L2: an effective height bound for the F-value at the k-th crossing; without it a "
        "rational start can sit within C_F/S^2 of 0 by accident and the comparison is not decided "
        "at a later crossing.  Open."
    )


# ================================================================ 7. the assembly


@theorem
def the_kepler_family_test_is_decided_where_it_can_be():
    """Assembly of the leaf (rests on J1-J7 and the two named sorries):
    (i) eps < 0 / = 0 / > 0 is an exact radical-free rational test (sections 1);
    (ii) the degenerate branches Y = 0, h^2 = 0, eps = 0 return a decided value or verdict;
    (iii) E_in, L_in^2, e^2 and the distances are in a3's K; e and the apsides are the depth-2
    tower Q(r_ij)(e) (a4); the floor tests are decided in K;
    (iv) v* is a computable real (trisection) and the strict comparison is decided given a
    separation phi;
    (v) OBSTRUCTION: the three-way comparison is decidable iff a computable separation exists, so
    the equality is the open P2 core, not a table fact;
    (vi) DIOPHANTINE: off the square locus above the threshold, a rational section state has
    Delta != 0, and the comparison is decided with no separation and no value of v*.
    The two sorries are exactly (v): the square locus and the later crossing.  No float."""
    return (
        eps_zero_forward()
        and eps_zero_backward()
        and eps_sign_forward()
        and eps_sign_backward()
        and eps_zero_is_decided_by_radical_sign_and_by_the_rational_test()
        and eps_sign_matches_the_rational_inequality()
        and branch_Y_zero_is_the_no_far_body_case()
        and branch_h2_zero_is_the_radial_orbit()
        and branch_eps_zero_gives_the_linear_apsis_value()
        and the_two_trisection_points_are_distinct()
        and trisection_step_shrinks_the_bracket()
        and bracketing_modulus_is_two_thirds_to_the_n()
        and the_bracketing_is_monotone()
        and an_algebraic_value_above_vstar_is_decided_by_a_separation()
        and an_algebraic_value_below_vstar_is_decided_by_a_separation()
        and e_in_lives_in_the_a3_field()
        and l_in_squared_is_rational()
        and e_squared_lives_in_the_a3_field()
        and distance_reciprocals_live_in_the_a3_field()
        and rdot_lives_in_a_depth_one_radical_field()
        and e_is_one_quadratic_step_above_the_a3_field()
        and apsides_are_depth_two_over_the_a3_field()
        and periapse_floor_test_is_decided_in_the_a3_field()
        and F_is_the_whole_number_over_the_denominator()
        and diophantine_floor_on_cases()
        and the_floor_beats_the_work_bound_at_the_stated_threshold()
        and off_the_floor_the_critical_shot_is_contradicted()
        and F_vanishes_exactly_when_two_KS_is_a_square()
        and the_rational_square_test_is_exact_on_a_grid()
        and a_square_locus_state_has_F_zero()
        and off_the_locus_start_is_excluded_above_the_threshold()
    )
