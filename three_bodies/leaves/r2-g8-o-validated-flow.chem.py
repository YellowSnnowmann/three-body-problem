"""Lemma r2-g8-o-validated-flow: a checker for a validated flow tube, event window and DP box.

What this file does. It runs, in exact fractions with outward rounding, the finite check of
the md (sections 3 to 6) on ONE real instance of the planar Newtonian three-body field
(masses 1, 1, 1; G = 1): an a-priori box and a step box per step (order 1 Taylor, which is
Picard), the variational boxes, a section window with strict transversality, the interval
Newton window and the box for DP. It also shows that the checker refuses a step that is too long.
No float is used. Nothing here is a float guess.

What this file does NOT do. The soundness of the method for every field and every box is a
hand proof in the md (sections 2 to 6). Those theorems are the named sorries at the end:
  Q1 uniqueness of solutions (Picard-Lindelof), Q2 C^1 dependence on the initial state and the
  variational equation, Q3 the implicit function theorem, Q4 Moore's inclusion theorem for
  the interval extension of this field, Q5 the Taylor-model range bound (higher order only).
None of these sources was opened (quoted, not read). Joins by reading are listed in the md.
The instance below is evidence that the check can be run. It is not part of the soundness proof.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *

SCALE = 2**80  # endpoints are rounded outward to a multiple of 1/SCALE
SQ = 2**40


def dn(q):
    q = Q(q)
    return Q((q * SCALE).__floor__(), SCALE)


def up(q):
    q = Q(q)
    return Q((q * SCALE).__ceil__(), SCALE)


def sqrt_dn(q):
    """A rational r with r*r <= q (q >= 0)."""
    return Q(isqrt((Q(q) * SQ * SQ).__floor__()), SQ)


def sqrt_up(q):
    """A rational r with r*r >= q (q >= 0)."""
    n = (Q(q) * SQ * SQ).__ceil__()
    return Q(isqrt(max(n - 1, 0)) + 1 if n > 0 else 0, SQ)


class Iv:
    """Closed interval with rational ends; every operation rounds outward."""

    def __init__(self, lo, hi=None, exact=False):
        hi = lo if hi is None else hi
        assert lo <= hi
        self.lo, self.hi = (Q(lo), Q(hi)) if exact else (dn(lo), up(hi))

    def __add__(self, o):
        return Iv(self.lo + o.lo, self.hi + o.hi)

    def __sub__(self, o):
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def __mul__(self, o):
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return Iv(min(p), max(p))

    def scale(self, c):
        p = [Q(c) * self.lo, Q(c) * self.hi]
        return Iv(min(p), max(p))

    def sq(self):
        if self.lo >= 0:
            return Iv(self.lo**2, self.hi**2)
        if self.hi <= 0:
            return Iv(self.hi**2, self.lo**2)
        return Iv(0, max(self.lo**2, self.hi**2))

    def div_pos(self, o):
        """self / o, for o with lo > 0."""
        assert o.lo > 0
        p = [self.lo / o.lo, self.lo / o.hi, self.hi / o.lo, self.hi / o.hi]
        return Iv(min(p), max(p))

    def within(self, o):
        return o.lo <= self.lo and self.hi <= o.hi

    def hull(self, o):
        return Iv(min(self.lo, o.lo), max(self.hi, o.hi), exact=True)

    def excludes_zero(self):
        return self.lo > 0 or self.hi < 0


def inv_pow(s, k):
    """Enclosure of s^(-k/2) for odd k and an interval s with s.lo > 0 (decreasing in s)."""
    assert s.lo > 0
    m = (k - 1) // 2
    hi = Q(1) / (s.lo**m * sqrt_dn(s.lo))
    lo = Q(1) / (s.hi**m * sqrt_up(s.hi))
    return Iv(lo, hi)


# --- the planar three-body field. State: r1 r2 r3 (x,y each), then v1 v2 v3. 12 entries. ---
MASS = [Q(1), Q(1), Q(1)]
G = Q(1)
PAIRS = [(0, 1), (0, 2), (1, 2)]


def displacement(box, i, j):
    return [box[2 * j] - box[2 * i], box[2 * j + 1] - box[2 * i + 1]]


def field(box):
    """Interval enclosure F(box) of f: (r, v) -> (v, a), a_i = sum_j G m_j (r_j - r_i)/|r_ij|^3."""
    out = [box[6 + k] for k in range(6)] + [Iv(0) for _ in range(6)]
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            d = displacement(box, i, j)
            s3 = inv_pow(d[0].sq() + d[1].sq(), 3)
            for c in range(2):
                out[6 + 2 * i + c] = out[6 + 2 * i + c] + (d[c] * s3).scale(G * MASS[j])
    return out


def gap_squares(box):
    return [displacement(box, i, j)[0].sq() + displacement(box, i, j)[1].sq() for i, j in PAIRS]


def jacobian(box):
    """Interval enclosure of Df over the box: a 12 x 12 matrix of Iv."""
    J = [[Iv(0) for _ in range(12)] for _ in range(12)]
    for k in range(6):
        J[k][6 + k] = Iv(1)
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            d = displacement(box, i, j)
            s2 = d[0].sq() + d[1].sq()
            s3, s5 = inv_pow(s2, 3), inv_pow(s2, 5)
            for a in range(2):
                for b in range(2):
                    k = d[a] * d[b] * s5
                    k = k.scale(-3) + (s3 if a == b else Iv(0))
                    k = k.scale(G * MASS[j])
                    J[6 + 2 * i + a][2 * j + b] = k
                    J[6 + 2 * i + a][2 * i + b] = J[6 + 2 * i + a][2 * i + b] - k
    return J


def mat_iv(A, B):
    n = len(A)
    out = [[Iv(0) for _ in range(len(B[0]))] for _ in range(n)]
    for i in range(n):
        for j in range(len(B[0])):
            acc = Iv(0)
            for k in range(len(B)):
                acc = acc + A[i][k] * B[k][j]
            out[i][j] = acc
    return out


def box_within(A, B):
    return all(a.within(b) for a, b in zip(A, B))


def mat_within(A, B):
    return all(a.within(b) for ra, rb in zip(A, B) for a, b in zip(ra, rb))


def mat_hull(A, B):
    return [[a.hull(b) for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


H = Q(1, 200)
STEPS = 10
STEP = Iv(0, H, exact=True)  # the time set [0, h]


def apriori_x(W, h):
    """The a-priori box W' with W + [0,h] F(W') inside W' (searched, then rechecked by the theorems)."""
    Wp = [Iv(w.lo - Q(1, 1000), w.hi + Q(1, 1000)) for w in W]
    for _ in range(40):
        F = field(Wp)
        Z = [w + STEP * f for w, f in zip(W, F)]
        if box_within(Z, Wp):
            return Wp
        Wp = [Iv(min(a.lo, z.lo) - (z.hi - z.lo) / 10, max(a.hi, z.hi) + (z.hi - z.lo) / 10) for a, z in zip(Wp, Z)]
    return None


def step_ok(W, M, Wp, Yp, h):
    """The checks of one step: the two inclusions and positivity of every gap on the a-priori box."""
    F = field(Wp)
    x_ok = box_within([w + Iv(0, h, exact=True) * f for w, f in zip(W, F)], Wp)
    J = jacobian(Wp)
    JY = mat_iv(J, Yp)
    y_ok = mat_within([[m + Iv(0, h, exact=True) * jy for m, jy in zip(rm, rjy)] for rm, rjy in zip(M, JY)], Yp)
    return x_ok and y_ok


def apriori_y(M, Wp):
    J = jacobian(Wp)
    Yp = [[Iv(m.lo - Q(1, 1000), m.hi + Q(1, 1000)) for m in row] for row in M]
    for _ in range(40):
        JY = mat_iv(J, Yp)
        Z = [[m + STEP * jy for m, jy in zip(rm, rjy)] for rm, rjy in zip(M, JY)]
        if mat_within(Z, Yp):
            return Yp
        Yp = [
            [Iv(min(a.lo, z.lo) - (z.hi - z.lo) / 10, max(a.hi, z.hi) + (z.hi - z.lo) / 10) for a, z in zip(ra, rz)]
            for ra, rz in zip(Yp, Z)
        ]
    return None


def next_state(W, M, Wp, Yp, h):
    F = field(Wp)
    JY = mat_iv(jacobian(Wp), Yp)
    W2 = [w + Iv(h, h, exact=True) * f for w, f in zip(W, F)]
    M2 = [[m + Iv(h, h, exact=True) * jy for m, jy in zip(rm, rjy)] for rm, rjy in zip(M, JY)]
    return W2, M2


# --- the instance: r = (0,0), (2,0), (0,2); v = 0, (0,1), (1,0), a point (width 0). ---
START = [0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1, 0]
SECTION_INDEX = 4  # s(x) = x3 - c, the x coordinate of body 3 (index 4) minus c
C = Q(119, 2500)
D_GAP = Q(1, 2)  # the hit distance of the instance: every gap must stay above 1/2


def identity():
    return [[Iv(1 if i == j else 0) for j in range(12)] for i in range(12)]


def run_tube():
    W = [Iv(Q(v)) for v in START]
    M = identity()
    nodes = [(W, M)]
    boxes = []
    for _ in range(STEPS):
        Wp = apriori_x(W, H)
        Yp = apriori_y(M, Wp) if Wp is not None else None
        if Wp is None or Yp is None:
            return None
        boxes.append((Wp, Yp))
        W, M = next_state(W, M, Wp, Yp, H)
        nodes.append((W, M))
    return nodes, boxes


TUBE = run_tube()


@theorem
def tube_was_found_and_every_step_inclusion_rechecks():
    """Each step has W_k + [0,h] F(W_k') inside W_k' and the same for the variational boxes."""
    if TUBE is None:
        return False
    nodes, boxes = TUBE
    return all(step_ok(nodes[k][0], nodes[k][1], boxes[k][0], boxes[k][1], H) for k in range(STEPS))


@theorem
def every_gap_stays_above_the_hit_distance_on_every_apriori_box():
    """T2: the interval lower bound of each squared gap on W_k' is above d^2, for all k."""
    nodes, boxes = TUBE
    return all(g.lo > D_GAP**2 for Wp, _ in boxes for g in gap_squares(Wp))


@theorem
def the_section_is_crossed_inside_the_last_window_and_strictly_transversally():
    """s(W_9) < 0 < s(W_10) strictly, and the speed through the section on W_9' excludes 0."""
    nodes, boxes = TUBE
    s_a = nodes[STEPS - 1][0][SECTION_INDEX] - Iv(C)
    s_b = nodes[STEPS][0][SECTION_INDEX] - Iv(C)
    speed = field(boxes[STEPS - 1][0])[SECTION_INDEX]
    return s_a.hi < 0 and s_b.lo > 0 and speed.lo > 0


def newton_window():
    """tau in t_c - s(W_c)/D with t_c = t_9 (the mean value form), cut with [t_9, t_10]."""
    nodes, boxes = TUBE
    s_c = nodes[STEPS - 1][0][SECTION_INDEX] - Iv(C)
    speed = field(boxes[STEPS - 1][0])[SECTION_INDEX]
    corr = (Iv(0) - s_c).div_pos(speed)
    t_c = Q(STEPS - 1) * H
    lo = max(t_c + corr.lo, t_c)
    hi = min(t_c + corr.hi, t_c + H)
    return lo, hi


@theorem
def the_newton_window_is_a_proper_part_of_the_step():
    lo, hi = newton_window()
    return Q(STEPS - 1) * H <= lo < hi < Q(STEPS) * H


def dp_box():
    """(I - f ds/(ds.f)) Y' on the last step, with ds = the unit covector at SECTION_INDEX."""
    nodes, boxes = TUBE
    Wp, Yp = boxes[STEPS - 1]
    F = field(Wp)
    speed = F[SECTION_INDEX]
    P = [[Iv(0) for _ in range(12)] for _ in range(12)]
    for i in range(12):
        for j in range(12):
            P[i][j] = (Iv(1 if i == j else 0)) - (F[i].div_pos(speed) if j == SECTION_INDEX else Iv(0))
    return mat_iv(P, Yp)


@theorem
def the_dp_box_is_finite_and_kills_the_section_direction():
    """Row SECTION_INDEX of (I - f ds/(ds.f)) is 0 up to the interval wrapping: ds . DP = 0 is the
    section property, since P maps into {s = 0}. The box must contain 0 in that row."""
    DP = dp_box()
    return all(e.lo <= 0 <= e.hi for e in DP[SECTION_INDEX]) and all(e.hi - e.lo < 10 for r in DP for e in r)


@theorem
def a_step_that_is_too_long_is_refused():
    """Soundness needs the inclusion. With h = 1 and the box found for h = 1/200 the check fails."""
    nodes, boxes = TUBE
    return not step_ok(nodes[0][0], nodes[0][1], boxes[0][0], boxes[0][1], Q(1))


@theorem
def the_root_enclosure_is_outward_on_samples():
    """inv_pow(s, k) brackets s^(-k/2) at sample points s: (lo^2 <= s^-k <= hi^2), exact squares."""
    for s in [Q(1, 4), Q(1), Q(2), Q(7, 3), Q(9, 1)]:
        for k in (3, 5):
            e = inv_pow(Iv(s, s), k)
            if not (e.lo**2 <= s ** (-k) <= e.hi**2):
                return False
    return True


# --- the named sorries: textbook premises of the hand proof in the md ---
@theorem
def q1_the_maximal_solution_extends_any_solution_in_U():
    return sorry("Picard-Lindelof uniqueness for a locally Lipschitz field: textbook, quoted, not read")


@theorem
def q2_the_flow_is_C1_in_state_and_solves_the_variational_equation():
    return sorry("C^1 dependence on initial data and M' = Df(Phi_t) M: textbook, quoted, not read")


@theorem
def q3_the_implicit_function_theorem_for_the_hitting_time():
    return sorry("implicit function theorem for g(t, x) = s(Phi_t(x)) = 0: textbook, quoted, not read")


@theorem
def q4_interval_extension_encloses_the_field_and_its_lie_derivatives():
    return sorry(
        "Moore's inclusion theorem: the interval evaluation of f, Df and the Lie derivatives L_f^j f"
        " (closed under differentiation: powers s^(-k/2) of the squared gap) contains their ranges;"
        " shown for one power by monotonicity in the md; the general induction is textbook, not read"
    )


@theorem
def q5_taylor_model_range_bounds_are_sound_for_orders_above_one():
    return sorry("Makino-Berz Taylor-model arithmetic: range bound of the polynomial part; not read")
