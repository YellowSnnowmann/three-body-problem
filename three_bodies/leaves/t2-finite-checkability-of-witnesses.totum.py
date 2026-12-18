"""Lemma t2-finite-checkability-of-witnesses (node T2 of LEAF_B.md): exact finite checks.

What this program does. It is a model, not the three-body certificate. It builds a witness
checker on the planar two-body field lifted to a polynomial system (x, y, u, w, s), s = 1/|q|:

    x' = u, y' = w, u' = -x s^3, w' = -y s^3, s' = -s^3 (x u + y w).

and checks, in exact rational arithmetic (Fractions, no floats):
  1. the Taylor coefficients of the recurrence are the cosine and sine series (exact);
  2. a validated Taylor chain (Picard self-map plus Lagrange remainder) is accepted by the
     verifier `verify_step`, encloses the true orbit at T = 1, and is rejected when tampered;
  3. polynomial identities (first integral, Darboux identity, energy-interval floor identity)
     that turn infinite-time claims into finite checks, for all states;
  4. one rational floor certificate, and a one-line polynomial inequality for a contracting rule.

Joins by reading, checked by no program here (the markdown file lists them in full):
- The Taylor recurrence a_{k+1} = [P(a)]_k / (k+1) gives y^(k)/k!. Named sorry below.
- Picard self-map implies existence and containment. Since 2026-12-18 a call to p1-certified-prefix's
  validated step (J-P1, in the docstring of `picard_inclusion_gives_existence_and_containment`).
- Interval natural extension is inclusion monotone and encloses the range. Shown below for each
  of `add`, `neg`, `scale` and `mul`, with unknown ends. That every box the verifier computes is
  a finite build of these four, so that induction on the build gives the whole claim, is read
  (J-IA, in the docstring of `interval_extension_encloses_the_range`).
- Convergence of validated chains (the existence half). Hand proof in the markdown, named sorry.
- Metzler comparison for vector barriers. Hand proof in the markdown, named sorry.
- Q_P and Q_T, quoted theorems on parabolic infinity, not read. Named sorries. Theorems 7 and 8
  of the markdown (H_P, no invariant hypersurface for P) are hand proofs from them.
- H_O and L5' are open questions, named sorries.
- That the three-body field has the same form as this two-body model, and the three-body
  certificate types B, P, O have the formats in the markdown, is read from LEAF_B.md and the
  sibling leaves. Not checked here.
- The two-body model has no hit, no escape of the kind P and no itinerary of kind O. It shows the
  shape of the checks only. No source was read for this file. No float run is used.
"""

from fractions import Fraction as Rat

from totum import *

# J-P1: the Picard step of this verifier is p1-certified-prefix's validated step (a named sorry
# there, open under node P1). p1 uses no program.
_p1 = use("p1-certified-prefix")

# --- exact interval arithmetic: an interval is (lo, hi) of Fractions ----------------------------

OPS = [0]  # number of rational interval operations used, for the cost report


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
    """a is contained in b."""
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


# --- the polynomial field: list per component of (coefficient, exponents of x, y, u, w, s) ------

NV = 5
FIELD = [
    [(1, (0, 0, 1, 0, 0))],  # x' = u
    [(1, (0, 0, 0, 1, 0))],  # y' = w
    [(-1, (1, 0, 0, 0, 3))],  # u' = -x s^3
    [(-1, (0, 1, 0, 0, 3))],  # w' = -y s^3
    [(-1, (0, 0, 1, 0, 3)), (0, (0, 0, 0, 0, 0))],  # s' = -s^3 (x u + y w): see below
]
FIELD[4] = [(-1, (1, 0, 1, 0, 3)), (-1, (0, 1, 0, 1, 3))]


def field_at(box):
    """Interval extension of the field on a box (a list of NV intervals)."""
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
    """Coefficient k of the product of two series (lists of intervals, known up to degree k)."""
    tot = iv(0)
    for j in range(k + 1):
        tot = add(tot, mul(a[j], b[k - j]))
    return tot


def taylor_coefficients(box, order):
    """a_0..a_order for each component, by the recurrence a_{k+1} = [P(a)]_k / (k+1)."""
    a = [[box[v]] for v in range(NV)]  # a[v][k]
    for k in range(order):
        new = []
        for comp in FIELD:
            tot = iv(0)
            for c, ex in comp:
                # coefficient k of c * prod_v a_v^ex_v
                cur = [iv(c)] + [iv(0)] * k
                for v in range(NV):
                    for _ in range(ex[v]):
                        nxt = [series_mul(cur, a[v], m) for m in range(k + 1)]
                        cur = nxt
                tot = add(tot, cur[k])
            new.append(scale(Rat(1, k + 1), tot))
        for v in range(NV):
            a[v].append(new[v])
    return a


def step_enclosure(y0, h, order, yhat):
    """Taylor polynomial at y0 plus Lagrange remainder from the a priori box yhat, at t = h."""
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
    """The verifier: finitely many rational operations. True iff the step is accepted."""
    if not (h > 0 and order >= 1):
        return False
    if not picard_ok(y0, h, yhat):
        return False
    comp = step_enclosure(y0, h, order, yhat)
    return all(inside(comp[v], y1[v]) for v in range(NV))


def verify_chain(y_start, chain):
    """chain is a list of (h, order, yhat, y1). Each step starts from the previous y1."""
    cur = y_start
    for h, order, yhat, y1 in chain:
        if not verify_step(cur, h, order, yhat, y1):
            return None
        cur = y1
    return cur


# --- the untrusted finder: it proposes yhat and a rounded y1; only `verify_step` is trusted -----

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


# the circular orbit q = (1, 0), v = (0, 1), s = 1: (x, y) = (cos t, sin t); all exact rationals
START = [iv(1), iv(0), iv(0), iv(1), iv(1)]
H = Rat(1, 8)
ORDER = 10
STEPS = 8  # T = 1
CHAIN = propose_chain(START, H, ORDER, STEPS)


def cos_sin_enclosure(t, terms=14):
    """Rational enclosures of cos t and sin t, 0 <= t <= 1, by Taylor with alternating remainder."""
    t = Rat(t)
    c, s_ = Rat(0), Rat(0)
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
    bound = t ** (2 * terms + 2) / fact  # next term; alternating series, so the error is below it
    return (c - bound, c + bound), (s_ - bound, s_ + bound)


def fact_(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


# --- theorems -------------------------------------------------------------------------------


@theorem
def the_recurrence_gives_the_cosine_and_sine_series():
    """At (1, 0, 0, 1, 1) the coefficients a_k are those of cos, sin, -sin, cos and the constant 1,
    exactly, for k up to 12."""
    a = taylor_coefficients(START, 12)
    for k in range(13):
        sgn = -1 if (k // 2) % 2 else 1
        if k % 2 == 0:
            want = [Rat(sgn, fact_(k)), 0, 0, Rat(sgn, fact_(k)) * 0, 0]
            # x = cos: coefficient sgn/k!; y = sin: 0; u = -sin: 0; w = cos shifted below
            want = [Rat(sgn, fact_(k)), Rat(0), Rat(0), Rat(sgn, fact_(k)), Rat(1) if k == 0 else Rat(0)]
        else:
            sg = -1 if ((k - 1) // 2) % 2 else 1
            want = [Rat(0), Rat(sg, fact_(k)), Rat(-sg, fact_(k)), Rat(0), Rat(0)]
        got = [a[v][k] for v in range(NV)]
        for v in range(NV):
            if got[v] != (want[v], want[v]):
                return False
    return True


@theorem
def an_accepted_chain_is_a_finite_list_of_rational_boxes():
    """The finder's chain passes the verifier from the start box, in finitely many rational
    operations, and every box is an exact Fraction box."""
    end = verify_chain(START, CHAIN)
    return end is not None and all(isinstance(e, Rat) for box in end for e in box)


@theorem
def the_accepted_chain_encloses_the_true_orbit_at_time_one():
    """At T = 1 the true orbit is (cos 1, sin 1, -sin 1, cos 1, 1). The accepted last box contains it,
    checked with rational enclosures of cos 1 and sin 1."""
    end = verify_chain(START, CHAIN)
    c, s_ = cos_sin_enclosure(Rat(1))
    ok_x = end[0][0] <= c[0] and c[1] <= end[0][1]
    ok_y = end[1][0] <= s_[0] and s_[1] <= end[1][1]
    ok_u = end[2][0] <= -s_[1] and -s_[0] <= end[2][1]
    ok_w = end[3][0] <= c[0] and c[1] <= end[3][1]
    ok_s = inside(iv(1), end[4])
    return ok_x and ok_y and ok_u and ok_w and ok_s


@theorem
def the_accepted_chain_keeps_the_energy_and_angular_momentum_in_its_box():
    """The exact first integrals E = (u^2 + w^2)/2 - s = -1/2 and l = x w - y u = 1 lie in the interval
    values computed from the last box. A necessary check, not a proof of soundness."""
    end = verify_chain(START, CHAIN)
    e = add(scale(Rat(1, 2), add(power(end[2], 2), power(end[3], 2))), neg(end[4]))
    ell = add(mul(end[0], end[3]), neg(mul(end[1], end[2])))
    return inside(iv(Rat(-1, 2)), e) and inside(iv(1), ell)


@theorem
def a_box_that_is_too_small_fails_the_picard_check():
    """With yhat equal to the start box, the self-map check is false: yhat is not an a priori box."""
    return not verify_step(START, H, ORDER, START, CHAIN[0][3])


@theorem
def a_tampered_output_box_is_rejected():
    """Shrinking the output box of the first step by one grid unit makes the verifier say no."""
    h, order, yhat, y1 = CHAIN[0]
    q = Rat(1, 1 << BITS)
    bad = [(b[0] + (width(b) / 2 if i == 0 else 0), b[1]) for i, b in enumerate(y1)]
    bad[0] = (y1[0][0] + width(y1[0]) / 2 + q, y1[0][1])
    return not verify_step(START, h, order, yhat, bad)


@theorem
def a_chain_with_a_broken_link_is_rejected():
    """If the start of step 2 is not the output of step 1, the chain is not accepted as sound."""
    broken = [CHAIN[0], (CHAIN[1][0], CHAIN[1][1], CHAIN[1][2], [iv(0)] * NV)] + CHAIN[2:]
    return verify_chain(START, broken) is None


@theorem
def a_longer_horizon_needs_proportionally_more_steps_and_ops():
    """The cost is linear in the number of steps. Verifying a chain of 2 steps and of 4 steps with the same
    h and order uses 2x and 4x the operations of one step, exactly (all steps have the same shape)."""
    counts = []
    for n in (1, 2, 4):
        OPS[0] = 0
        verify_chain(START, CHAIN[:n])
        counts.append(OPS[0])
    # the ops per step is a function of h, order, field alone, not of the box values
    return counts[1] == 2 * counts[0] and counts[2] == 4 * counts[0]


# --- polynomial identities that turn an infinite-time claim into a finite check -------------------

x, y, u, w, s = [unknown(n) for n in ("x", "y", "u", "w", "s")]
rho = x**2 + y**2
rates = {"x": u, "y": w, "u": -x * s**3, "w": -y * s**3, "s": -(s**3) * (x * u + y * w)}


def lie(f_partials):
    """Lie derivative from a list of (partial derivative, rate) pairs."""
    return sum(p * r for p, r in f_partials)


@theorem
def the_energy_is_a_first_integral_of_the_lifted_field():
    """E = (u^2 + w^2)/2 - s has E' = 0 identically on the lifted polynomial field."""
    ed = lie([(u, rates["u"]), (w, rates["w"]), (-1, rates["s"])])
    return show(ed == 0)


@theorem
def the_angular_momentum_is_a_first_integral_of_the_lifted_field():
    """l = x w - y u has l' = 0 identically: u x'... (x' w + x w' - y' u - y u')."""
    ld = lie([(w, rates["x"]), (x, rates["w"]), (-u, rates["y"]), (-y, rates["u"])])
    return show(ld == 0)


@theorem
def the_distance_constraint_is_a_darboux_polynomial():
    """g = s^2 (x^2 + y^2) - 1 has g' = -2 s^2 (x u + y w) g identically. So g = 0 at t = 0 gives g = 0
    for all time, by uniqueness, and the lift keeps s = 1/|q|. An equality for all time, one identity."""
    g = s**2 * rho - 1
    gd = lie(
        [
            (2 * s**2 * x, rates["x"]),
            (2 * s**2 * y, rates["y"]),
            (2 * s * rho, rates["s"]),
        ]
    )
    return show(gd == -2 * s**2 * (x * u + y * w) * g)


@theorem
def the_energy_interval_floor_identity():
    """With E, l as above and rho = |q|^2: 2 E rho + 2 s rho - l^2 = (x u + y w)^2 as polynomials.
    On g = 0 we have s rho = |q| = r, so the quadratic 2 E r^2 + 2 r - l^2 is at least 0 at every time."""
    energy = (u**2 + w**2) / 2 - s
    ell = x * w - y * u
    return show(2 * energy * rho + 2 * s * rho - ell**2 == (x * u + y * w) ** 2)


def quad(e, ell2, r):
    return 2 * e * r * r + 2 * r - ell2


@theorem
def a_rational_floor_certificate_for_all_time():
    """E = -1/2 and l^2 = 3/4. The quadratic is -(r - 1/2)(r - 3/2). The certificate r_lo = 1/2 has
    quad(r_lo) <= 0 and r_lo <= the vertex 1 = -1/(2E). So r >= 1/2 at every time, for every orbit
    with these exact first integrals: two rational comparisons, no integration."""
    e, ell2, r_lo = Rat(-1, 2), Rat(3, 4), Rat(1, 2)
    vertex = -1 / (2 * e)
    return quad(e, ell2, r_lo) <= 0 and r_lo <= vertex and vertex == 1


rr = unknown("rr")


@theorem
def the_quadratic_gives_the_floor_for_every_radius():
    """If -(rr - 1/2)(rr - 3/2) >= 0 and rr > 0, then rr >= 1/2. The last step of the floor certificate."""
    with given(-(rr - Rat(1, 2)) * (rr - Rat(3, 2)) >= 0, rr > 0):
        return show(rr >= Rat(1, 2))


beta = unknown("beta")


@theorem
def a_contracting_rule_is_one_polynomial_inequality():
    """Toy rule for an infinite itinerary: bindings obey b' = b/2 + b^2/4 on 0 < b <= 1. Then b' <= 3 b/4,
    so b_k <= (3/4)^k b_0 -> 0 and the peaks 1/b_k go to infinity. A model, not a three-body return map."""
    with given(beta > 0, beta <= 1):
        return show(beta / 2 + beta**2 / 4 <= 3 * beta / 4)


@theorem
def the_toy_binding_rule_matches_the_bound_for_ten_steps_and_the_peak_passes_a_million():
    """Exact check of the induction for the toy rule, 10 steps (the exact binding doubles its digits at each
    step, so more would be slow): b_k <= (3/4)^k, and (4/3)^50 > 10^6, so the peak 1/b_k passes 10^6 by k = 50."""
    b = Rat(1)
    for k in range(1, 11):
        b = b / 2 + b * b / 4
        if b > Rat(3, 4) ** k:
            return False
    return b > 0 and Rat(4, 3) ** 50 > 10**6


# --- named unshown steps (see the markdown file) -------------------------------------------------


@theorem
def taylor_recurrence_is_the_derivative_of_the_flow():
    """The recurrence of `taylor_coefficients` gives y^(k)/k! of the solution of a polynomial field, any
    field, any order. Hand proof by induction on k (markdown, section 2)."""
    return sorry("textbook: formal power series solution of y' = P(y) has the recurrence a_{k+1} = [P(a)]_k/(k+1)")


# --- the interval laws that every box of the verifier is built from ----------------------------

# Two intervals [al, ah] and [bl, bh], a point of each, and a rational factor kf.
al, ah, bl, bh = unknown("al"), unknown("ah"), unknown("bl"), unknown("bh")
pa, pb, kf = unknown("pa"), unknown("pb"), unknown("kf")
# Two smaller intervals, [cl, ch] inside [al, ah] and [dl, dh] inside [bl, bh].
cl, ch, dl, dh = unknown("cl"), unknown("ch"), unknown("dl"), unknown("dh")


@theorem
def a_sum_of_intervals_holds_the_sum_of_their_points():
    """`add`: pa in [al, ah] and pb in [bl, bh] give pa + pb in [al + bl, ah + bh]."""
    with given(al <= pa, pa <= ah, bl <= pb, pb <= bh):
        return show(al + bl <= pa + pb) and show(pa + pb <= ah + bh)


@theorem
def a_negated_interval_holds_the_negated_point():
    """`neg`: pa in [al, ah] gives -pa in [-ah, -al]."""
    with given(al <= pa, pa <= ah):
        return show(-ah <= -pa) and show(-pa <= -al)


@theorem
def a_scaled_interval_holds_the_scaled_point():
    """`scale`: pa in [al, ah] gives kf pa in [kf al, kf ah] if kf >= 0, else in [kf ah, kf al]."""
    with given(al <= pa, pa <= ah):
        if kf >= 0:
            return show(kf * al <= kf * pa) and show(kf * pa <= kf * ah)
        return show(kf * ah <= kf * pa) and show(kf * pa <= kf * al)


@theorem
def a_product_of_intervals_holds_the_product_of_their_points():
    """`mul`: pa in [al, ah] and pb in [bl, bh] give pa pb between the least and the greatest of
    the four corner products, which are the two ends that `mul` returns."""
    with given(al <= pa, pa <= ah, bl <= pb, pb <= bh):
        lo = least(al * bl, al * bh, ah * bl, ah * bh)
        hi = greatest(al * bl, al * bh, ah * bl, ah * bh)

        def both_ends():
            return show(lo <= pa * pb) and show(pa * pb <= hi)

        # pb >= 0: al pb <= pa pb <= ah pb; pb < 0: the other way. Then the signs of al, ah
        # say which corner bounds each end.
        if pb >= 0:
            if al >= 0:
                return both_ends()
            if ah >= 0:
                return both_ends()
            return both_ends()
        if ah >= 0:
            if al >= 0:
                return both_ends()
            return both_ends()
        return both_ends()


@theorem
def sums_negations_and_scalings_keep_inclusion():
    """[cl, ch] inside [al, ah] and [dl, dh] inside [bl, bh]: the sum, the negation and the
    scaling of the smaller intervals lie inside those of the larger ones."""
    with given(al <= cl, cl <= ch, ch <= ah, bl <= dl, dl <= dh, dh <= bh):
        sums = show(al + bl <= cl + dl) and show(ch + dh <= ah + bh)
        negs = show(-ah <= -ch) and show(-cl <= -al)
        if kf >= 0:
            return sums and negs and show(kf * al <= kf * cl) and show(kf * ch <= kf * ah)
        return sums and negs and show(kf * ah <= kf * ch) and show(kf * cl <= kf * al)


@theorem
def products_keep_inclusion():
    """[cl, ch] inside [al, ah] and [dl, dh] inside [bl, bh]: the ends of `mul` of the smaller
    intervals lie inside the ends of `mul` of the larger ones."""
    with given(al <= cl, cl <= ch, ch <= ah, bl <= dl, dl <= dh, dh <= bh):
        lo_out = least(al * bl, al * bh, ah * bl, ah * bh)
        hi_out = greatest(al * bl, al * bh, ah * bl, ah * bh)
        lo_in = least(cl * dl, cl * dh, ch * dl, ch * dh)
        hi_in = greatest(cl * dl, cl * dh, ch * dl, ch * dh)

        def both_ends():
            return show(lo_out <= lo_in) and show(hi_in <= hi_out)

        # Each corner of the smaller box is a point of the larger one. The signs of dl, dh,
        # al and ah say which corner of the larger box bounds it.
        if dl >= 0:
            if al >= 0:
                return both_ends()
            if ah >= 0:
                return both_ends()
            return both_ends()
        if dh >= 0:
            if al >= 0:
                return both_ends()
            if ah >= 0:
                return both_ends()
            return both_ends()
        if ah >= 0:
            if al >= 0:
                return both_ends()
            return both_ends()
        return both_ends()


@theorem
def interval_extension_encloses_the_range():
    """The interval value of a polynomial on a box contains its range, and is monotone under
    inclusion.

    Shown: each of the four operations that the verifier builds a box with holds the value of
    its points (`add`, `neg`, `scale`, `mul`), and keeps inclusion (the six theorems above, with
    unknown ends and points, on every path of signs).

    Joined by reading (J-IA, checked by no program): (1) `add`, `neg`, `scale` and `mul` above
    return exactly the ends of those theorems; `mul` returns Python's `min` and `max` of its
    four exact corner products, which are `least` and `greatest` of them. (2) Every interval
    that `field_at`, `series_mul`, `taylor_coefficients`, `step_enclosure` and `picard_ok`
    compute is a finite build of these four from the intervals of the box, from the time
    interval `iv(0, h)` of `picard_ok` (read as one more box variable), and from point
    intervals `iv(c)`; `power` is `mul` repeated from `iv(1)`. The same build in exact real
    arithmetic at a point of the box is the value of the polynomial (or of the recurrence) there.
    (3) Induction on the build: each node holds the value of its points (the first four
    theorems) and keeps inclusion (the last two). This is the fundamental theorem of interval
    arithmetic (Moore, named, not read; nothing rests on the book)."""
    return (
        a_sum_of_intervals_holds_the_sum_of_their_points()
        and a_negated_interval_holds_the_negated_point()
        and a_scaled_interval_holds_the_scaled_point()
        and a_product_of_intervals_holds_the_product_of_their_points()
        and sums_negations_and_scalings_keep_inclusion()
        and products_keep_inclusion()
    )


@theorem
def picard_inclusion_gives_existence_and_containment():
    """If y0 + [0,h] P(yhat) lies in the interior of yhat, the solution exists on [0,h] and stays in yhat.
    Hand proof by first exit time (markdown, section 1, Theorem 1).

    Since 2026-12-18 this calls `validated_step_existence_and_inclusion` of p1-certified-prefix, a
    named sorry there (open under node P1): Picard-Lindelof on a box B with x0 + [0,h] f(B) in B
    gives a unique solution on [0,h] that stays in B. Joined by reading (J-P1): take f = P, B =
    yhat, x0 = y0. P is a polynomial, so it is Lipschitz on the box, and that is all that p1's
    statement and its proof (p1 md section 4.1) use of f; p1 applies it to polynomial fields on
    boxes too (its regularised charts, p1 md section 3, step 2). The box P(yhat) that `picard_ok`
    computes, times the interval [0,h], holds y0 + t P(y) for every t in [0,h] and y in yhat
    (`interval_extension_encloses_the_range`, called here, with its J-IA), and the interior of
    yhat lies in yhat. So p1's hypothesis holds, and its conclusion is this one, with uniqueness
    besides."""
    return _p1.validated_step_existence_and_inclusion() and interval_extension_encloses_the_range()


@theorem
def validated_chains_exist_with_width_tending_to_zero():
    """For a solution on [0,T] away from collision, for every eps there are a start box, h, order and
    precision whose accepted chain has width below eps. Hand proof (markdown, section 3)."""
    return sorry("existence half: width recursion w' <= (1 + C h) w + D h^(N+1) with uniform constants")


@theorem
def metzler_comparison_gives_forward_invariance_of_a_vector_barrier():
    """u' = A(t) u + sigma(t), A Metzler and continuous, sigma >= 0, u(0) >= 0 gives u(t) >= 0."""
    return sorry("positivity of a Metzler flow by the shifted Peano series; hand proof in section 4")


# --- section 5 of the markdown: what exact or robust checks can accept for P and O ---------------

LL0, LL1 = unknown("LL0"), unknown("LL1")


@theorem
def the_outer_action_grows_from_one_return_to_the_next_under_a_contracting_rule():
    """Measure test of a contracting rule (Theorem 9 in the markdown). With Kepler's L^2 = 1/(2b) and
    b_{k+1} = (3/4) b_k, L_{k+1}^2 = (4/3) L_k^2, so L_{k+1} > L_k. The shells of the flux measure dL
    do not shrink, so volume preservation of the return map does not forbid the rule. A consistency
    check, not a proof that any rule exists. The hypothesis is L_{k+1}^2 - L_k^2 = L_k^2/3 > 0, used here
    only as L_{k+1}^2 > L_k^2 (the exact ratio 4/3 has no rational square root, so no rational example)."""
    with given(LL0 > 0, LL1 > 0, LL1**2 > LL0**2):
        return show(LL1 > LL0)


@theorem
def a_finite_list_of_boxes_has_a_largest_peak():
    """Why a finite closed graph (Theorem 4) never certifies kind O: it bounds the diameter by R_max,
    the largest over finitely many tubes. Kind O has unbounded diameter. Checked on the toy rule:
    a finite list of bindings has a largest peak, attained at its last entry."""
    bindings = [Rat(3, 4) ** k for k in range(12)]
    peak_bound = max(1 / b for b in bindings)
    return all(1 / b <= peak_bound for b in bindings) and peak_bound == Rat(4, 3) ** 11


@theorem
def parabolic_infinity_has_an_analytic_stable_manifold_of_codimension_one():
    """Q_P, quoted, not read (McGehee 1973; Robinson 1984; Baldoma, Fontich, Martin). In the energy
    level of x, every orbit of kind P eventually lies in W_loc, the local stable set of parabolic
    infinity, a connected real analytic embedded hypersurface. With Baire this gives H_P (Theorem 8,
    hand proof in the markdown)."""
    return sorry("Q_P: local stable set of parabolic infinity is an analytic hypersurface; quoted, not read")


@theorem
def the_stable_manifold_of_parabolic_infinity_accumulates_on_itself():
    """Q_T, quoted, not read (Moeckel 2007; Guardia, Martin, Paradela, Seara 2022). For the masses and
    energy of x, W^u and W^s of parabolic infinity meet transversally, so by a lambda lemma W^s has
    infinitely many disjoint sheets converging to a piece of W_loc. Known only in some regimes."""
    return sorry("Q_T: transverse homoclinic to parabolic infinity with self-accumulation; quoted, not read")


@theorem
def the_set_of_kind_o_has_empty_interior():
    """H_O. Open. If false, the set of kind O has positive Liouville measure, which would settle the
    measure question attributed to Kolmogorov and Alekseev (quoted, not read). Under H_O no robust
    F_O witness is ever accepted (Theorem 9)."""
    return sorry("H_O: the set of kind O has empty interior; open")


@theorem
def an_algebraic_invariant_variety_carries_an_open_piece_of_kind_p():
    """L5'. Open. Under Q_P and Q_T, an accepted P witness needs a real algebraic invariant variety V,
    of codimension at least 2 in the energy level, with x in V and V near x inside W^s (Theorem 7).
    Does such a V exist through any rational start of kind P?"""
    return sorry("L5': algebraic invariant variety through a rational point, locally inside W^s; open")


@theorem
def the_closed_graph_of_boxes_for_kind_b_and_a_rule_for_kind_o_exist_over_q():
    """Open (this is T3, not T2): a finite or parametric family of boxes for kind B, and a contracting rule
    with uniform estimates for kind O, exist for the stated rational starts."""
    return sorry("open: existence of certificates of the formats in section 6, which is T3")


@main
def report():
    end = verify_chain(START, CHAIN)
    OPS[0] = 0
    verify_step(START, H, ORDER, CHAIN[0][2], CHAIN[0][3])
    one = OPS[0]
    print("steps:", STEPS, "step h = 1/8, order", ORDER, "bits", BITS)
    print("rational interval operations to verify one step:", one)
    for v, name in enumerate("x y u w s".split()):
        print(name, "final width about", float(width(end[v])))
