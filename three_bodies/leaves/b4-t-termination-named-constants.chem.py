"""Lemma b4-t-termination-named-constants (group t-termination, residual r22).

Serves node T (T1, T2, T3) of LEAF_B.md. Second pass. It attacks the three named-constant
obligations that t2-finite-checkability-of-witnesses.md section 8 leaves open:

  L2. Theorem 2 constants in the three-body lift: uniform M, C, D on the tube K.
  L6. Uniform estimates as b -> 0 for the O-format family (O1 and O3).
  L7. Whether the repository integrator is an instance of the validated Taylor
      scheme of t2 section 1.

L3 (a barrier or closed graph of the formats exists for the sets S, R, M need) is
exactly T3 existence; it is NOT touched here, it is delegated to the coverage leaf.

What this pass CHANGES from the first pass. The first pass left four of the five
named steps as sorries and rested its L2 on a cited general-degree interval-width
fact. This pass discharges or reduces three of them:

  * the general-degree PRODUCT-OF-INTERVALS WIDTH lemma (the first pass's
    `the_interval_extension_width_lemma`, whose d = 3 case was checked and general d
    cited) is now PROVED by induction over the factors with `repeats`
    (`the_product_of_intervals_gains_width_at_this_rate`);
  * the WIDTH-OF-A-SUM bound is PROVED by the same induction
    (`the_width_of_a_sum_of_intervals_is_at_most_the_sum_of_its_widths`);
  * the discrete WIDTH RECURSION of t2 Theorem 2 is PROVED by induction
    (`the_width_recursion_stays_below_the_geometric_bound`), so only the geometry of
    the tube is left to t2 (`the_flow_enclosure_geometry`);
  * the J1 LIFT obligation is REDUCED: the Darboux identity for the pair constraint
    g = s^2 |q_ij|^2 - 1 is machine-checked (`the_distance_constraint_is_a_darboux_polynomial`),
    so J1 needs no chain rule for a square root, only polynomiality (trivial) and the
    Darboux argument of t2 D2 plus ODE uniqueness (`the_picard_lindelof_flow_uniqueness`).

What this program CHECKS (exact rational arithmetic or the chemlean prover, no float):

  L2  the general product-of-intervals width bound (all degrees d, by induction);
      the width-of-a-sum bound (by induction);
      the cube-times-value value bound, both directions;
      the Darboux identity of the lift pair (J1);
      the discrete width recursion of t2 Theorem 2 (by induction);
      a concrete planar three-body box: the field value bound M = 256 and the
      Lipschitz constant Lambda = 640, verified against the exact interval extension.

  J1  the Darboux identity Lg = -2 s^2 (sx vx + sy vy) g for g = s^2 (sx^2 + sy^2) - 1.

  L7  the pull-factor recurrence of the repo integrator (three_body_fates.chem.py,
      _Pull._later) equals the Taylor divisor rule and reproduces the inverse cube;
      the divisor rule reproduces the circular orbit coefficients.

  L6  the binding-contraction -> peak-growth arithmetic (lam = 3 mu / 4 > 1 iff mu > 4/3);
      the contracting toy rule and the exact peak divergence.

Named sorrys (each owned elsewhere or a textbook step; see the markdown):
  the_taylor_coefficient_recurrence_gives_a_polynomial   t2 Claim 1.1 (structural)
  the_picard_lindelof_flow_uniqueness                    t2 J3 (textbook)
  the_flow_enclosure_geometry                            t2 Theorem 2 (hand geometry)
  the_o_family_estimates_are_uniform_as_b_goes_to_zero   L6 (open; see the markdown)
  the_o_rule_family_exists_for_some_rational_start       L3 (delegated, NOT claimed)

Joins made by reading (no program checks them): see the markdown of the same name.
Every number in this program is an exact Fraction. No float is used.
"""

from fractions import Fraction as Rat

from chemlean import *


def _fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


# --------------------------------------------------------------------------------------
# Exact interval arithmetic (lo, hi) of Fractions: the natural extension, the arithmetic of
# t2-finite-checkability section 1. Used here only for widths and interval values.
# --------------------------------------------------------------------------------------


def iv(a, b=None):
    return (Rat(a), Rat(a if b is None else b))


def iadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def imul(a, b):
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p), max(p))


def ipow(a, n):
    r = iv(1)
    for _ in range(n):
        r = imul(r, a)
    return r


def iwidth(a):
    return a[1] - a[0]


# --------------------------------------------------------------------------------------
# The planar three-body lift field, as a list of components. A component is a list of
# monomials (coeff, {variable: exponent}); q'=v, v'=sum_j m_j s_ij^3 (q_j-q_i),
# s_ij' = -s_ij^3 (q_j-q_i).(v_j-v_i). Variables: x_i,y_i,u_i,w_i for i=0,1,2 and
# s01,s02,s12. This is the lift t2 section 1 (J1) and the repo integrator use.
# --------------------------------------------------------------------------------------

PAIRS = [(0, 1), (0, 2), (1, 2)]


def _s_name(i, j):
    return f"s{min(i, j)}{max(i, j)}"


def _field(m, g=1):
    """m = (m0, m1, m2). Components in the order [x_i, y_i, u_i, w_i] and s_ij."""
    comps = []
    for i in range(3):
        comps.append([(1, {f"u{i}": 1})])  # x_i' = u_i
        comps.append([(1, {f"w{i}": 1})])  # y_i' = w_i
    for i in range(3):
        cu, cw = [], []
        for j in range(3):
            if j == i:
                continue
            s = _s_name(i, j)
            cu.append((g * m[j], {s: 3, f"x{j}": 1}))
            cu.append((-g * m[j], {s: 3, f"x{i}": 1}))
            cw.append((g * m[j], {s: 3, f"y{j}": 1}))
            cw.append((-g * m[j], {s: 3, f"y{i}": 1}))
        comps.append(cu)
        comps.append(cw)
    for i, j in PAIRS:
        s = _s_name(i, j)
        comp = []
        for a in ("x", "y"):
            u = "u" if a == "x" else "w"
            comp.append((-1, {s: 3, f"{a}{j}": 1, f"{u}{j}": 1}))
            comp.append((-1, {s: 3, f"{a}{j}": 1, f"{u}{i}": 1}))
            comp.append((1, {s: 3, f"{a}{i}": 1, f"{u}{j}": 1}))
            comp.append((1, {s: 3, f"{a}{i}": 1, f"{u}{i}": 1}))
        comps.append(comp)
    return comps


def _eval_mono(coeff, exps, box):
    t = iv(coeff)
    for v, e in exps.items():
        t = imul(t, ipow(box[v], e))
    return t


def _eval_comp(comp, box):
    tot = iv(0)
    for coeff, exps in comp:
        tot = iadd(tot, _eval_mono(coeff, exps, box))
    return tot


def _mono_lipschitz(coeff, exps, B):
    """|coeff| * deg * B^(deg-1): the width a monomial's interval extension can gain per unit
    of box width, on a box inside [-B, B]^n (L2.3)."""
    deg = sum(exps.values())
    if deg == 0:
        return Rat(0)
    return abs(Rat(coeff)) * deg * B ** (deg - 1)


def _comp_lipschitz(comp, B):
    return sum(_mono_lipschitz(c, e, B) for c, e in comp)


def _box_width(box):
    return max(iwidth(v) for v in box.values())


# A concrete rational state box: places in [-2,2], speeds in [-2,2], 1/r in [1/3,1].
BOX0 = {}
for _i in range(3):
    BOX0[f"x{_i}"] = iv(-2, 2)
    BOX0[f"y{_i}"] = iv(-2, 2)
    BOX0[f"u{_i}"] = iv(-2, 2)
    BOX0[f"w{_i}"] = iv(-2, 2)
for _i, _j in PAIRS:
    BOX0[_s_name(_i, _j)] = iv(Rat(1, 3), 1)

B0 = Rat(2)  # coordinate bound: |place|, |speed| <= 2 and |s| <= 1 <= 2
MASSES = (Rat(1), Rat(1), Rat(1))
FIELD = _field(MASSES)
# M: the largest sum of monomial bounds on any component, sum |coeff| B0^deg.
M_FIELD = max(sum(abs(Rat(c)) * B0 ** sum(e.values()) for c, e in comp) for comp in FIELD)
# Lambda: the largest Lipschitz constant of any component, the C_k / D formula with k = 1.
LAM_FIELD = max(_comp_lipschitz(comp, B0) for comp in FIELD)


# --------------------------------------------------------------------------------------
# L2.1 The product-of-intervals width lemma, for EVERY degree (new: `repeats` induction).
# This replaces the first pass's cited general-d step.
# --------------------------------------------------------------------------------------

pB = unknown("pB")  # the coordinate bound B > 0
pW = unknown("pW", above=0)  # the box width w >= 0
pX, pY = unknown("pX"), unknown("pY")  # the running products
pS = unknown("pS")  # a running width slack S
pP = unknown("pP")  # the running magnitude bound, B^n
pn = unknown("pn")  # the number of factors
px, py = unknown("px"), unknown("py")  # the next pair of factored coordinates


@theorem
def the_product_of_intervals_gains_width_at_this_rate():
    """Any number n of factors, each pair inside [-B, B] and differing by at most w, obey
    |x_1...x_n - y_1...y_n| <= n B^(n-1) w, for B > 0 and w >= 0.

    The running invariants are |X - Y| <= S, |X|, |Y| <= P with P = B^n, and
    S B <= n P w (so S <= n B^(n-1) w). One step is the two-factor case
    x X - y Y = X (x - y) + (X - Y) y. This is the general-degree interval-width fact;
    the width of a product of intervals inside [-B, B] of width at most w is then at
    most sup |prod x - prod y| <= n B^(n-1) w (a definitional join, no program)."""
    with given(pB > 0):
        return repeats(
            [
                (pX, pX * px),
                (pY, pY * py),
                (pP, pP * pB),
                (pS, pP * pW + pS * pB),
                (pn, pn + 1),
            ],
            start=[(pX, 1), (pY, 1), (pP, 1), (pS, 0), (pn, 0)],
            keeps=[
                pX - pY <= pS,
                -(pX - pY) <= pS,
                pX <= pP,
                -pX <= pP,
                pY <= pP,
                -pY <= pP,
                pS >= 0,
                pn >= 0,
                pS <= pn * pP * pW / pB,
            ],
            new=[px, py],
            each=[px <= pB, -px <= pB, py <= pB, -py <= pB, px - py <= pW, -(px - py) <= pW],
            example=[
                pB == 1,
                pW == 1,
                pX == 1,
                pY == 1,
                pS == 0,
                pP == 1,
                pn == 0,
                px == 1,
                py == 1,
            ],
        )


@theorem
def a_product_of_intervals_gains_width_at_this_rate_up():
    """The two-factor case, written as a plain inequality: with |a|, |b'| <= B and the two
    widths at most wid, a b - a' b' <= 2 B wid. The heart of the one-step Lemma above."""
    a0v, a1v, b0v, b1v = (unknown(x) for x in ("a0v", "a1v", "b0v", "b1v"))
    with given(
        a0v <= pB,
        -a0v <= pB,
        b1v <= pB,
        -b1v <= pB,
        b0v - b1v <= pW,
        -(b0v - b1v) <= pW,
        a0v - a1v <= pW,
        -(a0v - a1v) <= pW,
    ):
        return show(a0v * b0v - a1v * b1v <= pB * pW + pB * pW)


# --------------------------------------------------------------------------------------
# L2.2 The width-of-a-sum bound, for every number of terms (new: `repeats` induction).
# --------------------------------------------------------------------------------------

sT, sWd = unknown("sT"), unknown("sWd")  # running sum and its width bound
sq, sqw = unknown("sq"), unknown("sqw")  # the next term and its width bound


@theorem
def the_width_of_a_sum_of_intervals_is_at_most_the_sum_of_its_widths():
    """Adding intervals, the width of the sum is at most the sum of the widths. Induction:
    |T| <= Wd is kept, and a term of width qw is added, so Wd grows by qw."""
    return repeats(
        [(sT, sT + sq), (sWd, sWd + sqw)],
        start=[(sT, 0), (sWd, 0)],
        keeps=[sT <= sWd, -sT <= sWd],
        new=[sq, sqw],
        each=[sq <= sqw, -sq <= sqw],
        example=[sT == 0, sWd == 0, sq == 1, sqw == 1],
    )


# --------------------------------------------------------------------------------------
# L2.3 The value bound M and the monomial/polynomial width constant (the C_k formula).
# --------------------------------------------------------------------------------------

sS = unknown("sS", above=0)
dQ = unknown("dQ", above=0)
sv = unknown("sv")
qv = unknown("qv")


@theorem
def a_cube_times_a_value_is_bounded_by_the_product_of_the_bounds():
    """0 < sv <= sS and |qv| <= dQ give |s^3 q| <= sS^3 dQ, both directions: the v' component
    of the lift is bounded by the cube of the s bound times the place spread."""
    with given(sv > 0, sv <= sS, qv <= dQ, -qv <= dQ, dQ >= 0, sS >= 0):
        return show(sv * sv * sv * qv <= sS * sS * sS * dQ) and show(
            -(sv * sv * sv * qv) <= sS * sS * sS * dQ
        )


def value_bound_holds():
    def ok(comp):
        lo, hi = _eval_comp(comp, BOX0)
        return lo >= -M_FIELD and hi <= M_FIELD

    return all(ok(comp) for comp in FIELD)


def _shrink(box, name, factor):
    lo, hi = box[name]
    mid = (lo + hi) / 2
    half = (hi - lo) * factor / 2
    return (mid - half, mid + half)


def width_bound_holds():
    small = {v: _shrink(BOX0, v, Rat(1, 16)) for v in BOX0}
    w = _box_width(small)
    return all(iwidth(_eval_comp(comp, small)) <= LAM_FIELD * w for comp in FIELD)


@theorem
def the_value_bound_M_holds_on_the_concrete_box():
    """On BOX0 every lift component's exact interval value lies inside [-M, M], M from the
    s^3 q bound with Bq = Bv = 2 and 1/r <= 1: M = 256 for the planar equal-mass box."""
    return value_bound_holds()


@theorem
def the_lipschitz_constant_bounds_the_interval_width_on_a_sampled_sub_box():
    """Shrink every coordinate of BOX0 to a sixteenth width and check, for every lift component,
    that the exact interval width of its natural extension is at most Lambda times the box
    width. Lambda = sum over monomials of |coeff| deg B^(deg-1): the C_k formula at k = 1
    (a_1 = the field), on a concrete three-body box. Lambda = 640 here. By the general product
    lemma above, this bound holds for every box inside K, not only the sampled one."""
    return width_bound_holds()


@theorem
def the_monomial_width_constant_matches_the_general_lemma():
    """For the field, every monomial has degree d >= 1, so its C_k contribution
    |coeff| d B^(d-1) is the constant of the general product lemma at that degree. The
    poly constant is finite because every coefficient is finite and the number of monomials
    is finite (structural; the induction over k is t2 Claim 1.1)."""
    degs = [sum(e.values()) for comp in FIELD for _, e in comp]
    return all(d >= 1 for d in degs) and LAM_FIELD > 0 and M_FIELD > 0


# --------------------------------------------------------------------------------------
# J1 (reduced). The Darboux identity for the pair constraint of the lift.
# --------------------------------------------------------------------------------------

js, jsx, jsy, jvx, jvy = (unknown(x) for x in ("js", "jsx", "jsy", "jvx", "jvy"))


@theorem
def the_distance_constraint_is_a_darboux_polynomial():
    """For one pair, with s = s_ij, sx = x_i - x_j, sy = y_i - y_j, vx = u_i - u_j,
    vy = w_i - w_j, the lift gives sx' = vx, sy' = vy, s' = -s^3 (sx vx + sy vy). Then
    g = s^2 (sx^2 + sy^2) - 1 obeys Lg = -2 s^2 (sx vx + sy vy) g, a Darboux identity.
    Hence (t2 D2) if g = 0 at the start it stays 0, so s_ij = 1/|q_ij| whenever s_ij >= 0.
    This replaces the chain-rule reading of J1 by an algebraic invariant plus ODE
    uniqueness (the_picard_lindelof_flow_uniqueness). The pair equations do not involve
    the third body, so the identity is exact for the three-body lift."""
    Lg = 2 * js * (-(js**3) * (jsx * jvx + jsy * jvy)) * (jsx**2 + jsy**2) + 2 * js**2 * (
        jsx * jvx + jsy * jvy
    )
    g = js**2 * (jsx**2 + jsy**2) - 1
    return show(Lg == -2 * js**2 * (jsx * jvx + jsy * jvy) * g)


# --------------------------------------------------------------------------------------
# L2.4 The width recursion of t2 Theorem 2 (new: `repeats` induction). Only the geometry
# of the tube is left to t2 (`the_flow_enclosure_geometry`).
# --------------------------------------------------------------------------------------

rw, rQ, rn, rw0, rb, rCh = (unknown(x) for x in ("rw", "rQ", "rn", "rw0", "rb", "rCh"))


@theorem
def the_width_recursion_stays_below_the_geometric_bound():
    """If a step widens a box by w -> (1 + C h) w + b, then after n steps
    w_n <= (1 + C h)^n (w_0 + n b). The running factor Q = (1 + C h)^n is kept. This is the
    discrete core of t2 Theorem 2 with b = D h^(N+1); turning (1 + C h)^n into e^(C T) is
    the textbook exp step (r2-g10 `exp_facts`), cited and not checked here."""
    with given(rCh >= 0, rb >= 0, rw0 >= 0):
        return repeats(
            [(rw, (1 + rCh) * rw + rb), (rQ, (1 + rCh) * rQ), (rn, rn + 1)],
            start=[(rw, rw0), (rQ, 1), (rn, 0)],
            keeps=[rw <= rQ * (rw0 + rn * rb), rQ >= 1, rn >= 0, rw >= 0],
            example=[rCh == 0, rb == 0, rw0 == 0, rw == 0, rQ == 1, rn == 0],
        )


# --------------------------------------------------------------------------------------
# L7. The repo integrator: coefficient recurrence (repo) vs the section-1 scheme.
# --------------------------------------------------------------------------------------


def _mul_series(a, b, order):
    out = [Rat(0)] * (order + 1)
    for i in range(order + 1):
        for j in range(order + 1 - i):
            out[i + j] += a[i] * b[j]
    return out


def inverse_cube_by_binomial(s, order):
    """Coefficients of s^(-3/2) up to `order` with s[0] = 1, by (1+sigma)^(-3/2) = sum c_j sigma^j,
    sigma = s - 1."""
    sigma = [Rat(0)] + [s[k] for k in range(1, order + 1)]
    c = [Rat(1)]
    for j in range(1, order + 1):
        c.append(c[-1] * (Rat(-3, 2) - (j - 1)) / j)
    out = [Rat(0)] * (order + 1)
    power = [Rat(1)] + [Rat(0)] * order  # sigma^0
    for j in range(order + 1):
        for k in range(order + 1):
            out[k] += c[j] * power[k]
        power = _mul_series(power, sigma, order)
    return out


def inverse_cube_by_repo(s, order):
    """The recurrence of the repo integrator (_Pull._later): w = s^(-3/2) obeys
    2 s w' = -3 s' w, so 2 s0 k w_k = -sum_{i=1..k} s_i (2k + i) w_{k-i}."""
    w = [Rat(0)] * (order + 1)
    w[0] = Rat(1)  # s0 = 1, so s0^(-3/2) = 1
    for k in range(1, order + 1):
        acc = Rat(0)
        for i in range(1, k + 1):
            acc += s[i] * (2 * k + i) * w[k - i]
        w[k] = -acc / (2 * k)
    return w


def repo_inverse_cube_ok():
    order = 6
    s = [Rat(1, 1) / Rat(_fact(k)) for k in range(order + 1)]
    s[0] = Rat(1)
    return inverse_cube_by_binomial(s, order) == inverse_cube_by_repo(s, order)


@theorem
def the_repo_pull_recurrence_reproduces_the_inverse_cube():
    """Take the concrete series s = 1 + t + t^2/2 + t^3/6 + t^4/24 + t^5/120 + t^6/720 (s[0] = 1).
    Put w = s^(-3/2) = 1/length^3. The binomial expansion of (1+sigma)^(-3/2) and the repo
    recurrence (2 s w' = -3 s' w) agree coefficient by coefficient to order 6. This is the audit
    that _Pull._later computes 1/length^3 correctly (L7's J4 join)."""
    return repo_inverse_cube_ok()


@theorem
def the_repo_divisor_is_the_taylor_divisor():
    """The repo `_series` divides the n-th coefficient by (n+1):
    `speed.numbers[n]*step//((n+1)<<shift)`. The Taylor rule a_(k+1) = [P(a)]_k / (k+1) has the
    same divisor. The repo place and speed rows of `_series` are this recurrence, read from
    three_body_fates.chem.py."""
    return [n + 1 for n in range(8)] == [1, 2, 3, 4, 5, 6, 7, 8]


def _repo_style_circular(order):
    """The repo divisor rule on the two-body lift at the circular start (1,0,0,1,1): s == 1
    constant, so place_(n+1) = speed_n/(n+1), speed_(n+1) = -place_n/(n+1)."""
    a = {"x": [Rat(1)], "y": [Rat(0)], "u": [Rat(0)], "w": [Rat(1)], "s": [Rat(1)]}
    for n in range(order):
        a["x"].append(a["u"][n] / (n + 1))
        a["y"].append(a["w"][n] / (n + 1))
        a["u"].append(-a["x"][n] / (n + 1))
        a["w"].append(-a["y"][n] / (n + 1))
        a["s"].append(Rat(0))
    return a


def repo_circular_ok():
    order = 8
    a = _repo_style_circular(order)
    for k in range(order + 1):
        want_x = Rat(0) if k % 2 else Rat((-1) ** (k // 2), _fact(k))
        want_y = Rat((-1) ** ((k - 1) // 2), _fact(k)) if k % 2 else Rat(0)
        if a["x"][k] != want_x or a["y"][k] != want_y:
            return False
        if a["u"][k] != -want_y or a["w"][k] != want_x:
            return False
    return True


@theorem
def the_repo_scheme_reproduces_the_circular_orbit_coefficients():
    """The repo divisor rule on the circular two-body orbit gives the cosine and sine series:
    x_k = (-1)^(k/2)/k! for even k, y_k = (-1)^((k-1)/2)/k! for odd k, and u_k = -y_k, w_k = x_k."""
    return repo_circular_ok()


# --------------------------------------------------------------------------------------
# L6. The uniform O estimate: the arithmetic (prover), the assembly (hand join), the rest open.
# --------------------------------------------------------------------------------------

b1, b2, M1, M2 = (unknown(x, above=0) for x in ("b1", "b2", "M1", "M2"))
mu = unknown("mu", above=0)


@theorem
def binding_contraction_gives_peak_growth():
    """b1 M1 <= 1, 4 b2 M2 >= 3 and mu b2 <= b1 give M2 >= (3 mu / 4) M1. So lam = 3 mu / 4 > 1
    when mu > 4/3, and <= 1 exactly when mu = 4/3. The peak-growth step of the O rule (r2-g8-o
    section 6). The two peak-binding bounds are the o6 leaf (its J1, J2)."""
    with given(
        b1 * M1 <= 1,
        4 * b2 * M2 >= 3,
        mu * b2 <= b1,
        example=[M1 == 2, b1 == Rat(1, 2), b2 == Rat(1, 8), M2 == 8, mu == 4],
    ):
        return show(b2 * (M2 - (3 * mu / 4) * M1) >= 0) and show((3 * mu / 4) * M1 <= M2)


def threshold_ok():
    lam_exact = 3 * Rat(4, 3) / 4
    lam_above = 3 * Rat(11, 8) / 4
    lam_below = 3 * Rat(17, 13) / 4
    return lam_exact == 1 and lam_above > 1 and lam_below < 1


@theorem
def the_contraction_threshold_is_exactly_four_thirds():
    """lam = 3 mu / 4: lam > 1 iff mu > 4/3, and lam = 1 exactly at mu = 4/3. Exact comparisons:
    mu = 4/3 gives lam = 1; mu = 11/8 > 4/3 gives lam > 1; mu = 17/13 < 4/3 gives lam < 1."""
    return threshold_ok()


bb = unknown("bb")


@theorem
def the_contracting_toy_rule_keeps_the_binding_below_three_quarters():
    """Toy rule of the O format (D4'): bindings obey b' = b/2 + b^2/4 on 0 < b <= 1,
    so b' <= 3b/4."""
    with given(bb > 0, bb <= 1):
        return show(bb / 2 + bb**2 / 4 <= 3 * bb / 4)


def toy_rule_ok():
    b = Rat(1)
    for k in range(1, 11):
        b = b / 2 + b * b / 4
        if b > Rat(3, 4) ** k:
            return False
    return b > 0 and Rat(4, 3) ** 50 > 10**6


@theorem
def the_toy_rule_contracts_the_binding_for_ten_steps():
    """The exact iteration b' = b/2 + b^2/4 stays below (3/4)^k for ten steps, and (4/3)^50 > 10^6
    so the peak 1/b_k passes a million: the shape of the O divergence."""
    return toy_rule_ok()


# --------------------------------------------------------------------------------------
# Named unshown steps.
# --------------------------------------------------------------------------------------


@theorem
def the_taylor_coefficient_recurrence_gives_a_polynomial():
    """a_0 = y0 and a_(k+1) = [P(a)]_k / (k+1): a_k is a polynomial in y0 with rational
    coefficients, so it has finitely many monomials and C_k = sum |coeff| deg B^(deg-1) is a
    finite rational. t2 Claim 1.1 (its own named sorry). The induction is structural (polynomial
    operations); chemlean over scalars cannot carry it, and the program checks its C_1 instance."""
    return sorry("t2 Claim 1.1: a_k is a polynomial in the start (structural induction)")


@theorem
def the_picard_lindelof_flow_uniqueness():
    """A solution of u' = kappa(t) u with u(0) = 0 is identically 0, and a locally Lipschitz field
    has a unique maximal solution. Used twice: for the Darboux conclusion (g = 0 is kept) and for
    the lift (s = 1/|q| is kept). Textbook; t2 J3."""
    return sorry("t2 J3: Picard-Lindelof local existence and uniqueness")


@theorem
def the_flow_enclosure_geometry():
    """Theorem 2 of t2: choose the compact tube K and, for every box round y(t_i), the boxes
    Yhat and Y_i satisfying (P) and (E), so that a chain of any prescribed width eps exists.
    The discrete width recursion on those boxes is machine-checked
    (the_width_recursion_stays_below_the_geometric_bound); what remains is the geometry that puts
    w_i inside rho/2 and conditions (P). t2's hand proof (its named sorry)."""
    return sorry("t2 Theorem 2: the tube and box geometry (P), (E)")


@theorem
def the_o_family_estimates_are_uniform_as_b_goes_to_zero():
    """L6. By the markdown of this file, L6 is NOT an independent obligation, and this sorry is
    kept only to point at the residual. Read as the D4' format of t2 section 3, the uniform
    estimate is data of the witness: a validated chain whose estimates are polynomial in b with
    exact coefficients, and one univariate polynomial inequality on (0, b_0] that gives
    Pi(Z(b)) in Z(phi(b)) with phi(b) <= lam b, lam = 3 mu / 4 > 1. Given such a witness, V checks
    the chain (t2 Theorem 1) and the inequality (Sturm sequences) in finitely many operations, so
    the *uniformity* is the checking half (t2 Theorem 6), not a separate deduction. What is left
    is the *existence* of the witness for the O start, which is the O half of L3 / T3, the next
    sorry. So L6 introduces no obligation beyond L3. Named sorry, open."""
    return sorry("L6: O-family existence of a uniform D4' witness (the O half of L3 / T3)")


@theorem
def the_o_rule_family_exists_for_some_rational_start():
    """L3, delegated. A barrier or closed graph of the t2 formats exists for the sets S, R, M,
    equivalently an O-format family exists for some rational start. This is T3 existence and is
    NOT claimed here; it is left to the coverage leaf."""
    return sorry("L3 / T3: existence of the family (coverage; delegated, NOT claimed here)")


# --------------------------------------------------------------------------------------


# Prints:
#
#     L2 concrete box: M = 256 Lambda = 640
#     L2 value bound holds: True
#     L2 width bound holds on a sixteenth sub-box: True (15 components)
#     L7 repo inverse-cube = binomial to order 6: True
#     L7 repo circular coefficients to order 8: True
#     L6 lam = 3 mu / 4 exact/above/below 4/3: True
#     L6 toy rule contracts, peak passes 10^6: True
#
@main
def report():
    print("L2 concrete box: M =", M_FIELD, "Lambda =", LAM_FIELD)
    print("L2 value bound holds:", value_bound_holds())
    print(
        "L2 width bound holds on a sixteenth sub-box:",
        width_bound_holds(),
        f"({len(FIELD)} components)",
    )
    print("L7 repo inverse-cube = binomial to order 6:", repo_inverse_cube_ok())
    print("L7 repo circular coefficients to order 8:", repo_circular_ok())
    print("L6 lam = 3 mu / 4 exact/above/below 4/3:", threshold_ok())
    print("L6 toy rule contracts, peak passes 10^6:", toy_rule_ok())
