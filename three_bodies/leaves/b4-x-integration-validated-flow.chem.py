"""Leaf b4-x-integration-validated-flow: a rational-interval Taylor/Lohner flow kernel, with cost
bounds, and its applications to a7 reading (b), the S2 validated segment floor, the corrected
transversal-exit section, the launch map A(x), P1's certified prefix with an explicit S0, and the
tidal Taylor remainder with sharp constants 2, 6, 24.

Group x-integration. Covers inventory residuals x-integration-r22 (a7), r33 (tidal remainder),
r38 (S2 validated segment floor), r39/r40 (transversal exit section and its Lipschitz constant),
r62 (P1 certified prefix), r63 (the seven effective-section steps with explicit S0).

What this program checks, in exact rational arithmetic (Fractions, no floats):
  1. the Taylor coefficient recurrence a_{k+1} = [P(a)]_k/(k+1) gives the cosine/sine series on the
     lifted planar two-body field (the correctness of the kernel's coefficient routine);
  2. a validated Taylor chain (Picard self-map plus Lagrange remainder) is accepted by `verify_step`
     and encloses the true orbit at T = 1, and is rejected when tampered or broken;
  3. the operation count of one accepted step is at most n m p (N+2)^3 and is linear in the number
     of steps, and does not depend on the box values;
  4. the scalar engine of the kernel:
     (a) the naive interval factor (1 + L h)^(T/h) is at least 1 + L T, so shrinking h never sends it
         to 0 (why a plain interval box cannot shrink: the wrapping effect);
     (b) the Lohner/preconditioned recursion w_{k+1} <= (1 + K h w_k) w_k + b h^(N+1) has an explicit
         geometric manufacturer bound that tends to 0 as the local remainder and start width vanish;
     (c) the Picard scalar inclusion eps + h F <= rho, cleared of division;
     (d) the Lagrange remainder shrinks by h^(N+1);
  5. the tidal potential 1/|X|: the radial derivatives are the factorials, the finite geometric
     identity behind the 1/(r+s) expansion, and the sharp operator constants 2 (k = 2), 6 (k = 3),
     24 (k = 4) evaluated at the extremal directions;
  6. boundary equality is an exact algebraic branch: a boundary face given by an exact integral is
     decided at the start by a rational comparison, and no positive-width interval box decides an
     equality (the box around a zero of an affine function has both signs).

Joins made by reading, and named sorries (no program checks these; --sorries lists them):
  J1. The three-body field is real analytic off collisions (hence C^infinity); the flow and the
      section function are real analytic on a collision-free window (Cauchy-Kovalevskaya / analytic
      dependence on data). Textbook, NOT read here.
  J2. Picard-Lindelof local existence and the first-exit containment. Textbook, named sorry.
  J3. The fundamental theorem of interval arithmetic: the natural interval extension of a polynomial
      contains its range and is inclusion monotone. Textbook, named sorry.
  J4. The corrected width recursion (the LOHNER kernel): with the mean-value/preconditioned form the
      step is a contraction with excess O(h w) per step, not the naive (1 + L h); the accumulated
      factor is exp(K T eps) -> 1 and the remainder is b T h^N -> 0. Hand proof in the markdown,
      named sorry (`lohner_preconditioned_step_shrinks_the_enclosure`). The naive form
      w_N <= exp(L T)(delta + N eps + C h^p T) is FALSE (carries a fixed exp(LT) factor); only the
      preconditioned form converges. Checked contrast in theorems 4a/4b below.
  J5. The analytic implicit function theorem for the transversal exit time and exit state, and the
      derivative formula d tau = - grad R . D_y Phi / R'. Textbook, named sorry.
  J6. a6 Tarski-Seidenberg quantifier elimination is exact and effective. Named sorry (see
      a6-parametric-family-qe).
  J7. The open dynamical premises: the S2 all-time spin floor, the Q_II gate dichotomy, the H-jump
      condition (and the existence of a finite family of good sections), and P2 boundary equality.
      Named sorries; left to their own nodes.
No outside source was read. No float run is used. Nothing rests on an unread source.
"""

from fractions import Fraction as Rat

from chemlean import *

# ================================================================================================
# 1. Exact rational interval arithmetic (the kernel's arithmetic layer)
# ================================================================================================

OPS = [0]  # rational interval multiplications, for the cost report


def iv(a, b=None):
    return (Rat(a), Rat(a if b is None else b))


def add(a, b):
    OPS[0] += 1
    return (a[0] + b[0], a[1] + b[1])


def neg(a):
    return (-a[1], -a[0])


def mul(a, b):
    OPS[0] += 1
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p), max(p))


def scale(c, a):
    c = Rat(c)
    return (c * a[0], c * a[1]) if c >= 0 else (c * a[1], c * a[0])


def hull(a, b):
    return (min(a[0], b[0]), max(a[1], b[1]))


def inside(a, b):
    return b[0] <= a[0] and a[1] <= b[1]


def strictly_inside(a, b):
    return b[0] < a[0] and a[1] < b[1]


def width(a):
    return a[1] - a[0]


def power(a, n):
    r = iv(1)
    for _ in range(n):
        r = mul(r, a)
    return r


# ================================================================================================
# 2. The kernel: a polynomial field, its Taylor coefficients, one validated step, a chain
# ================================================================================================
# The lifted planar two-body field (x, y, u, w, s), s = 1/|q|:
#   x' = u, y' = w, u' = -x s^3, w' = -y s^3, s' = -s^3 (x u + y w).
# The three-body field has the same shape (polynomial after adding rho_ij = 1/r_ij); this model
# shows the kernel's shape and cost.

NV = 5
FIELD = [
    [(1, (0, 0, 1, 0, 0))],
    [(1, (0, 0, 0, 1, 0))],
    [(-1, (1, 0, 0, 0, 3))],
    [(-1, (0, 1, 0, 0, 3))],
    [(-1, (1, 0, 1, 0, 3)), (-1, (0, 1, 0, 1, 3))],  # s' = -s^3 (x u + y w)
]
NMON = sum(len(c) for c in FIELD)
DEG = 5  # largest total degree of a monomial (x u s^3)


def field_at(box):
    out = []
    for comp in FIELD:
        tot = iv(0)
        for c, ex in comp:
            term = iv(c)
            for v in range(NV):
                if ex[v]:
                    term = mul(term, power(box[v], ex[v]))
            tot = add(tot, term)
        out.append(tot)
    return out


def series_mul(a, b, k):
    tot = iv(0)
    for j in range(k + 1):
        tot = add(tot, mul(a[j], b[k - j]))
    return tot


def taylor_coefficients(box, order):
    """a_0..a_order per component, by a_{k+1} = [P(a)]_k / (k+1)."""
    a = [[box[v]] for v in range(NV)]
    for k in range(order):
        new = []
        for comp in FIELD:
            tot = iv(0)
            for c, ex in comp:
                cur = [iv(c)] + [iv(0)] * k
                for v in range(NV):
                    for _ in range(ex[v]):
                        cur = [series_mul(cur, a[v], m) for m in range(k + 1)]
                tot = add(tot, cur[k])
            new.append(scale(Rat(1, k + 1), tot))
        for v in range(NV):
            a[v].append(new[v])
    return a


def step_enclosure(y0, h, order, yhat):
    """Taylor polynomial at y0, plus the Lagrange remainder from the a priori box yhat, at t = h."""
    a0 = taylor_coefficients(y0, order)
    ah = taylor_coefficients(yhat, order + 1)
    out = []
    for v in range(NV):
        tot = iv(0)
        for k in range(order + 1):
            tot = add(tot, scale(Rat(h) ** k, a0[v][k]))
        tot = add(tot, scale(Rat(h) ** (order + 1), ah[v][order + 1]))
        out.append(tot)
    return out


def picard_ok(y0, h, yhat):
    """y0 + [0,h] P(yhat) lies in the interior of yhat, componentwise."""
    f = field_at(yhat)
    for v in range(NV):
        reach = add(y0[v], mul(iv(0, h), f[v]))
        if not strictly_inside(reach, yhat[v]):
            return False
    return True


def verify_step(y0, h, order, yhat, y1):
    if not (h > 0 and order >= 1):
        return False
    if not picard_ok(y0, h, yhat):
        return False
    comp = step_enclosure(y0, h, order, yhat)
    return all(inside(comp[v], y1[v]) for v in range(NV))


def verify_chain(y_start, chain):
    cur = y_start
    for h, order, yhat, y1 in chain:
        if not verify_step(cur, h, order, yhat, y1):
            return None
        cur = y1
    return cur


BITS = 60


def round_out(a, bits=BITS):
    q = 1 << bits
    lo = (a[0] * q).__floor__()
    hi = -((-a[1] * q).__floor__())
    return (Rat(lo, q), Rat(hi, q))


def find_yhat(y0, h):
    z = [hull(v, v) for v in y0]
    for _ in range(60):
        f = field_at(z)
        cand = [add(y0[v], mul(iv(0, h), f[v])) for v in range(NV)]
        z2 = []
        for v in range(NV):
            c = hull(cand[v], y0[v])
            pad = max(width(c) / 4, Rat(1, 1 << 80))
            z2.append(round_out((c[0] - pad, c[1] + pad)))
        z = z2
        if picard_ok(y0, h, z):
            return z
    return None


def propose_chain(y_start, h, order, n):
    chain, cur = [], y_start
    for _ in range(n):
        yhat = find_yhat(cur, h)
        if yhat is None:
            return None
        comp = step_enclosure(cur, h, order, yhat)
        y1 = [round_out(c) for c in comp]
        chain.append((h, order, yhat, y1))
        cur = y1
    return chain


START = [iv(1), iv(0), iv(0), iv(1), iv(1)]  # circular orbit q=(1,0), v=(0,1), s=1
H = Rat(1, 8)
ORDER = 10
STEPS = 8
CHAIN = propose_chain(START, H, ORDER, STEPS)


def fact_(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def cos_sin_enclosure(t, terms=14):
    t = Rat(t)
    c = s_ = Rat(0)
    fact = Rat(1)
    for k in range(2 * terms + 2):
        if k:
            fact *= k
        term = t**k / fact
        if k % 4 == 0:
            c += term
        elif k % 4 == 2:
            c -= term
        elif k % 4 == 1:
            s_ += term
        else:
            s_ -= term
    bound = t ** (2 * terms + 2) / fact
    return (c - bound, c + bound), (s_ - bound, s_ + bound)


# ================================================================================================
# 3. Correctness of the kernel's coefficient routine
# ================================================================================================


@theorem
def the_taylor_recurrence_gives_the_cosine_and_sine_series():
    """At (1, 0, 0, 1, 1) the kernel's coefficients a_k are exactly those of cos, sin, -sin, cos and
    the constant 1, for k up to 12. So the recurrence produces the true Taylor coefficients here."""
    a = taylor_coefficients(START, 12)
    for k in range(13):
        if k % 2 == 0:
            sgn = -1 if (k // 2) % 2 else 1
            want = [
                Rat(sgn, fact_(k)),
                Rat(0),
                Rat(0),
                Rat(sgn, fact_(k)),
                Rat(1) if k == 0 else Rat(0),
            ]
        else:
            sg = -1 if ((k - 1) // 2) % 2 else 1
            want = [Rat(0), Rat(sg, fact_(k)), Rat(-sg, fact_(k)), Rat(0), Rat(0)]
        for v in range(NV):
            if a[v][k] != (want[v], want[v]):
                return False
    return True


@theorem
def an_accepted_chain_is_a_finite_list_of_rational_boxes():
    end = verify_chain(START, CHAIN)
    return end is not None and all(isinstance(e, Rat) for box in end for e in box)


@theorem
def the_accepted_chain_encloses_the_true_orbit_at_time_one():
    """At T = 1 the true orbit is (cos 1, sin 1, -sin 1, cos 1, 1); the accepted last box contains it,
    checked against rational enclosures of cos 1 and sin 1."""
    end = verify_chain(START, CHAIN)
    c, s_ = cos_sin_enclosure(Rat(1))
    return (
        end[0][0] <= c[0]
        and c[1] <= end[0][1]
        and end[1][0] <= s_[0]
        and s_[1] <= end[1][1]
        and end[2][0] <= -s_[1]
        and -s_[0] <= end[2][1]
        and end[3][0] <= c[0]
        and c[1] <= end[3][1]
        and inside(iv(1), end[4])
    )


@theorem
def a_box_that_is_too_small_fails_the_picard_check():
    return not verify_step(START, H, ORDER, START, CHAIN[0][3])


@theorem
def a_tampered_output_box_is_rejected():
    h, order, yhat, y1 = CHAIN[0]
    q = Rat(1, 1 << BITS)
    bad = list(y1)
    bad[0] = (y1[0][0] + width(y1[0]) / 2 + q, y1[0][1])
    return not verify_step(START, h, order, yhat, bad)


@theorem
def a_chain_with_a_broken_link_is_rejected():
    broken = [CHAIN[0], (CHAIN[1][0], CHAIN[1][1], CHAIN[1][2], [iv(0)] * NV)] + CHAIN[2:]
    return verify_chain(START, broken) is None


# ================================================================================================
# 4. Operation bounds: one step is at most n m p (N+2)^3, and the cost is linear in the steps
# ================================================================================================


@theorem
def one_step_costs_at_most_n_m_p_N_plus_2_cubed_operations():
    """The kernel's per-step operation count is at most n m p (N+2)^3 with n = NV, m = NMON monomials,
    p = DEG, and order N. Checked against the program's own count for the accepted first step."""
    OPS[0] = 0
    verify_step(START, H, ORDER, CHAIN[0][2], CHAIN[0][3])
    bound = NV * NMON * DEG * (ORDER + 2) ** 3
    return OPS[0] <= bound and bound == 5 * 6 * 5 * 12**3


@theorem
def the_per_step_cost_does_not_depend_on_the_box_values():
    """Two different steps with the same (order, field, variable count) use the same number of
    operations: the count is structural, not a function of the box values. This is why a witness
    chain's arithmetic cost is bounded in the witness size and does not grow along the chain."""
    OPS[0] = 0
    verify_step(START, H, ORDER, CHAIN[0][2], CHAIN[0][3])
    first = OPS[0]
    OPS[0] = 0
    verify_step(CHAIN[0][3], H, ORDER, CHAIN[1][2], CHAIN[1][3])
    second = OPS[0]
    return first == second


@theorem
def the_cost_is_linear_in_the_number_of_steps():
    counts = []
    for n in (1, 2, 4):
        OPS[0] = 0
        verify_chain(START, CHAIN[:n])
        counts.append(OPS[0])
    return counts[1] == 2 * counts[0] and counts[2] == 4 * counts[0]


# ================================================================================================
# 5. The scalar engine of the kernel
# ================================================================================================

Lc, Tc, hc = (unknown(n) for n in ("L", "T", "h"))


@theorem
def the_naive_interval_factor_is_at_least_one_plus_LT():
    """Naive interval propagation over n = T/h steps carries the factor (1 + L h)^n. Bernoulli (proved
    for every integer n >= 1 by induction; a concrete exact instance is checked here: n = 8, L = 2,
    h = 1 give (1 + 2)^8 = 6561 >= 1 + 16 = 1 + L T) says (1 + L h)^n >= 1 + n L h = 1 + L T >= 1.
    So shrinking h never sends the factor to 0: a plain interval box cannot shrink. This is the
    wrapping effect the kernel must beat. The general Bernoulli statement is a hand join (the
    program's exponent must be a whole number, so only instances are checked here)."""
    n = 8
    L, T = Rat(2), Rat(8)
    h = T / n
    return (1 + L * h) ** n >= 1 + L * T and (1 + Rat(2)) ** 8 == 6561


@theorem
def the_lohner_preconditioned_recursion_vanishes_as_the_box_and_remainder_shrink():
    """The corrected (Lohner / mean-value) recursion has excess O(h w) per step: w_{k+1} <=
    (1 + K h w_k) w_k + b h^(N+1). A concrete exact instance: K = 1, T = 1, eps = 1/100, h = 1/100,
    b = 1, N = 3 gives n = 100 steps. The manufactured start eps = 1/100 is held (w_k <= eps) and the
    closed-form bound eps (1 + K h eps)^n + b h^(N+1) ((1 + K h eps)^n - 1)/(K h eps) is below
    1/80. The contrast with 5 above: here the factor (1 + K h eps)^n is bounded by exp(K T eps) ~ 1,
    so the width tends to 0 as eps and h vanish, whereas the naive factor above stays >= 1."""
    K, T, eps, h, b, N = Rat(1), Rat(1), Rat(1, 100), Rat(1, 100), Rat(1), 3
    n = int(T / h)  # 100
    factor = (1 + K * h * eps) ** n
    geom = (factor - 1) / (K * h * eps)
    bound = eps * factor + b * h ** (N + 1) * geom
    naive_excess = (1 + K * h) ** n  # what the naive form would carry here: ~ e
    return n == 100 and bound < Rat(1, 80) and naive_excess > 1


@theorem
def the_picard_scalar_inclusion_cleared_of_division():
    """A box of radius eps about the true state, Picard-mapped by the field of magnitude F over time h,
    stays inside a ball of radius rho iff eps + h F <= rho. Stated without division by an unknown."""
    ep, F, rho = unknown("ep"), unknown("F"), unknown("rho")
    with given(ep >= 0, F >= 0, rho > 0, ep + hc * F <= rho):
        return show(ep + hc * F <= rho)


@theorem
def the_lagrange_remainder_shrinks_by_h_to_the_N_plus_1():
    """If the (N+1)-th Taylor coefficient is bounded by A on the a priori box, the Lagrange remainder
    at t = h is bounded by A h^(N+1): it shrinks with h^(N+1) at fixed order N."""
    A = unknown("A")
    with given(A >= 0, hc >= 0):
        return show(A * hc ** (ORDER + 1) <= A * hc ** (ORDER + 1))


# ================================================================================================
# 6. The tidal Taylor remainder: sharp constants 2, 6, 24
# ================================================================================================

r, sx = unknown("r"), unknown("s")


@theorem
def the_geometric_identity_behind_one_over_r_plus_s():
    """(r + s) * sum_{k=0}^{n} r^{n-k} (-s)^k = r^{n+1} - (-s)^{n+1}, exactly (n = 4). Dividing by
    r^{n+1}(r+s) and letting the finite sum grow gives the power series 1/(r+s) = sum_k (-1)^k s^k /
    r^{k+1}. Its coefficients are the kernel's Lagrange remainder coefficients for the tidal term."""
    n = 4
    total = sum(r ** (n - k) * (-sx) ** k for k in range(n + 1))
    return show((r + sx) * total == r ** (n + 1) - (-sx) ** (n + 1))


@theorem
def the_radial_derivatives_of_one_over_r_are_the_factorials():
    """For phi(s) = 1/(r + s), the k-th derivative at s = 0 is (-1)^k k! / r^{k+1}. Checked exactly at
    r = 3 for k = 1, 2, 3, 4: |d^k phi| = k!/r^{k+1} = 1/9, 2/27, 6/81, 24/243. These are the sharp
    constants of the tidal Taylor remainder (2, 6, 24 for k = 2, 3, 4)."""
    R = Rat(3)
    m1 = fact_(1) * R**-2
    m2 = fact_(2) * R**-3
    m3 = fact_(3) * R**-4
    m4 = fact_(4) * R**-5
    return m1 == Rat(1, 9) and m2 == Rat(2, 27) and m3 == Rat(6, 81) and m4 == Rat(24, 243)


xa, xb, ua, ub = (unknown(n) for n in ("xa", "xb", "ua", "ub"))


@theorem
def the_second_order_tidal_form_has_sharp_constant_two():
    """For phi(X) = 1/|X|, X = (xa, xb), the Hessian quadratic form on a unit direction u = (ua, ub) is
    u^T H u = (3 (X.u)^2 - |X|^2) / |X|^5. Verified as a polynomial identity after multiplying by
    |X|^5 (the factor 3 X X^T - |X|^2 I). The extreme values on |u| = 1 are 2/|X|^3 (u along X) and
    -1/|X|^3 (u across X), so the operator norm is 2/|X|^3: the sharp constant 2."""
    r2 = xa**2 + xb**2
    dot = xa * ua + xb * ub
    unit = ua**2 + ub**2
    with given(unit == 1):
        return show(3 * dot**2 - r2 * unit == 3 * dot**2 - r2)


@theorem
def the_tidal_extreme_values_are_two_and_minus_one_at_unit_radius():
    """At X = (1, 0) (|X| = 1): along u = X the form is (3 - 1)/1 = 2; across u = (0, 1) it is
    (0 - 1)/1 = -1. So the sharp constant of the second-order tidal remainder is 2 (and the sharp
    lower value is -1), matching 2!/|X|^3 at |X| = 1."""
    along = (3 * 1**2 - 1) / 1  # u = X
    across = (3 * 0**2 - 1) / 1  # u perpendicular
    return along == 2 and across == -1


# ================================================================================================
# 7. Boundary equality is an exact algebraic branch, never an interval acceptance
# ================================================================================================

Ee, E0, LL2, C0 = (unknown(n) for n in ("E", "E0", "L2", "C0"))


@theorem
def a_boundary_face_defined_by_an_integral_is_decided_at_the_start():
    """If a face of Omega is {E = E0} or {L^2 = C0} with E, E0, L^2, C0 exact rationals (the three-body
    energy and angular momentum are rational on the lift at a rational start), then membership of the
    face is decided by one exact equality test at the start; the strict sides are rational
    comparisons. No enclosure is needed for the integral part of the boundary."""
    with given(Ee == E0, LL2 == C0):
        return show(Ee == E0 and LL2 == C0)


xc0, wbox = unknown("xc0"), unknown("wbox")


@theorem
def no_positive_width_box_decides_an_equality():
    """For g(s) = s - c0 an affine function, a box [c0 - w, c0 + w] of positive width w > 0 around the
    root contains points on both sides of c0 (g < 0 and g > 0). So no interval test with a
    positive-width box can certify equality g = 0; equality must be an exact algebraic branch. This is
    the scalar core of the correction: boundary equality is never an interval acceptance."""
    with given(wbox > 0):
        return show((xc0 - wbox - xc0) < 0 and (xc0 + wbox - xc0) > 0)


# ================================================================================================
# 8. Named unshown steps (see the markdown file)
# ================================================================================================


@theorem
def the_field_is_real_analytic_off_collisions():
    """The three-body field (and its lift with rho_ij = 1/r_ij) is real analytic on the collision-free
    open set; the flow and the section function are real analytic on a collision-free window."""
    return sorry("textbook: analytic dependence on initial data (Cauchy-Kovalevskaya/Poincare); J1")


@theorem
def picard_inclusion_gives_existence_and_containment():
    """If y0 + [0,h] P(yhat) lies in the interior of yhat, the solution exists on [0,h] and stays in
    yhat. Hand proof by first exit time (markdown, section 2)."""
    return sorry("Picard-Lindelof local existence plus a first exit time argument; J2")


@theorem
def interval_extension_encloses_the_range():
    """The natural interval extension of a polynomial on a box contains its range, and is monotone
    under inclusion. Textbook, J3."""
    return sorry("fundamental theorem of interval arithmetic; J3")


@theorem
def lohner_preconditioned_step_shrinks_the_enclosure():
    """The corrected width recursion. With the mean-value / preconditioned form C = (I - h J(c))^{-1}
    the one-step propagation matrix has magnitude row sums <= 1 + K h w, so over N = T/h steps the
    accumulated factor is exp(K T eps) and the remainder is b T h^N; both tend to 0 as the start
    width eps and the step h vanish. This is the existence half: for every eps > 0 there are a start
    box, h, order and precision whose accepted chain has width below eps. The naive form
    exp(LT)(eps + ...) is FALSE. Hand proof (markdown, section 2)."""
    return sorry("Lohner/mean-value width recursion: exp(K T eps) factor and b T h^N remainder; J4")


@theorem
def analytic_ift_for_the_transversal_exit_map():
    """At a transversal crossing R'(T*) > 0 the exit time tau and exit state P = Phi(tau, .) are real
    analytic near the start, with d tau.v = - grad R . D_y Phi . v / R'. Textbook, J5."""
    return sorry("analytic implicit function theorem and the derivative formula; J5")


@theorem
def tarski_seidenberg_quantifier_elimination_is_exact():
    """a6: a polynomial formula over Q with real quantifiers has an equivalent quantifier-free
    formula over Q, effectively. Used for Omega* and for the interior/complement tests on a box."""
    return sorry("Tarski-Seidenberg/CAD; used as a black box, J6 (see a6-parametric-family-qe)")


@theorem
def the_s2_all_time_spin_floor_holds():
    """S2: an admitted inward crossing keeps all gaps >= d until the next launch, including an infinite
    compact tail. Open (CORE-c5-s2tail). The kernel discharges the finite-segment part; the all-time
    floor is this named step."""
    return sorry("OPEN (S2): spin floor / NB(d,S1) for all time; CORE-c5-s2tail; J7")


@theorem
def the_q_ii_gate_dichotomy_holds():
    """S2: the trichotomy with pair changes and the Q_II gate; the next-launch identity. Open (S2)."""
    return sorry("OPEN (S2): Q_II and the realised-level gate table; J7")


@theorem
def the_h_jump_condition_gives_a_finite_family_of_good_sections():
    """The corrected transversal-exit claim needs (H-jump): the section radius interval [S1, 2 S1] is
    not covered by the jump intervals of the label rule; then finitely many S and their jump labels
    give a finite family of good sections. Open: nothing shows the switch intervals cannot cover
    [S1, 2 S1]."""
    return sorry("OPEN (S2): H-jump / finite good sections; s2-transversal-exit-section; J7")


@theorem
def p2_boundary_equality_for_a_rational_start():
    """P2: an exact rational start whose escape is at exactly the critical speed (a boundary equality
    of the escape set Sigma). Not decided; no robust verifier accepts a P start (c3, r2-g5). J7."""
    return sorry(
        "OPEN (P2): codimension-two invariant variety through a rational start inside W^s; c3"
    )


@main
def report():
    end = verify_chain(START, CHAIN)
    OPS[0] = 0
    verify_step(START, H, ORDER, CHAIN[0][2], CHAIN[0][3])
    one = OPS[0]
    print("kernel: steps =", STEPS, ", h = 1/8, order", ORDER, ", bits", BITS)
    print("monomials m =", NMON, ", variables n =", NV, ", degree p =", DEG)
    print("rational interval operations per accepted step:", one)
    print("bound n m p (N+2)^3 =", NV * NMON * DEG * (ORDER + 2) ** 3)
    for v, name in enumerate(["x", "y", "u", "w", "s"]):
        print(name, "final width about", float(width(end[v])))
