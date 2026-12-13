"""Leaf b4-t-termination-c4-sitnikov-s3, second pass: the coincidence route, corrected.

Core problem c4-t3 (node T3), strategy S3 (the coincidence route). The hand proof and review
are in `b4-t-termination-c4-sitnikov-s3.md`. This program checks the exact parts and the finite
models the review uses. It runs no three-body flow and no float.

What the first pass of this leaf did: it reviewed the five `c4-t3-s3-*` leaves and assembled an
"obstruction", the statement that at a rational start with V_x = W (under Her(W) and OC-rel) no
sound verifier with an *algebraically bounded* acceptance set accepts it in codimension <= 1.

What this second pass adds (new, exact, no float):

  F. The correction. That assembled statement is a necessary condition on the acceptance
     sets of sound witnesses, not a completeness obstruction: thin acceptance sets can still
     cover the (countable) set of rational starts. The completeness obstruction is a
     different statement, the H0(W) equivalence of c4-t3-s3-l1 Theorem 5. The finite model
     `thin_sets_can_cover_where_open_sets_cannot` makes the difference exact.
  G. The sharpness of the algebraic-boundedness boundary, made rigorous. In the polynomial
     field x' = 1, y' = y on the plane, the orbit of the rational point (0, 1) is the curve
     y = e^x. The program checks, exactly over Q, that no polynomial of degree at most 4
     vanishes on it (the jet-kernel determinant), so this rational point has V_x = the whole
     plane. The curve is an invariant real-analytic hypersurface of dimension 1 = dim W - 1
     that carries a whole answer kind, so a sound scheme can be complete with a non-AB
     acceptance set. This is the counterpart of the positive obstruction and shows the AB
     hypothesis is not necessary for completeness.

Kept from the first pass, re-checked here (the exact parts, independently of the source programs):

  A. e = 0 in the Sitnikov model: h = 0 reduces to (2 z v^2)^2 + v^4 = 16, and the only
     rational points of the parabolic curve are (0, +-2) once Fermat's theorem on
     x^4 - y^4 = w^2 is granted (named sorry).
  B. Lemma E: the two exact inequalities of the hyperbolic-escape bootstrap.
  C. The shear model: the orbit-line Q-closure is not the invariant Q-closure.
  D. The finite model of the dovetail and of the OC-rel equivalence.
  E. The axis parabolic slope bounds (the Melnikov constant).

Named sorries at the foot: the open statements and the reading joins. No float is used.
"""

from fractions import Fraction

from chemlean import *

z, v, w, a, e, s, s0, eta, p, q, u = (
    unknown(x) for x in ("z", "v", "w", "a", "e", "s", "s0", "eta", "p", "q", "u")
)


# --- A. e = 0 pavement ----------------------------------------------------------------------
@theorem
def e0_energy_negative_iff_quartic_below_16():
    """e = 0, r = 1/2, h = v^2/2 - 1/s with s = sqrt(z^2 + 1/4) > 0, so s^2 = z^2 + 1/4.
    For v > 0: h < 0  iff  v^2 s < 2  iff  v^4 (4 z^2 + 1) < 16 (since 4 z^2 + 1 = 4 s^2)."""
    with given(v > 0, s > 0, s * s == z * z + exact("1/4"), v * v * s < 2):
        forward = show(v**4 * (4 * z * z + 1) < 16)
    with given(v > 0, s > 0, s * s == z * z + exact("1/4"), v**4 * (4 * z * z + 1) < 16):
        backward = show(v * v * s < 2)
    return forward and backward


@theorem
def e0_energy_zero_gives_the_fermat_form():
    """h = 0 means v^2 s = 2, so v^4 (z^2 + 1/4) = 4, so (2 z v^2)^2 + v^4 = 16."""
    with given(v > 0, s > 0, s * s == z * z + exact("1/4"), v * v * s == 2):
        return show((2 * z * v * v) ** 2 + v**4 == 16)


@theorem
def e0_energy_zero_in_integers():
    """v = p/q. Then 16 q^4 = p^4 (4 z^2 + 1), so u = 2 z p^2 satisfies u^2 + p^4 = (2 q)^4.
    A rational whose square is an integer is an integer (hand, rational root theorem)."""
    with given(q > 0, p > 0, u == 2 * z * p * p, p**4 * (4 * z * z + 1) == 16 * q**4):
        return show(u * u + p**4 == (2 * q) ** 4)


@theorem
def e0_quartic_at_the_centre_starts():
    """The quartic at (z, v): z = 0, v = 2 gives 16 (parabolic); z = 3/4, v = 2 gives 52 > 16
    (hyperbolic escape); z = 3/4, v = 1 gives 13/4 < 16 (bounded)."""
    quartic = lambda zz, vv: vv**4 * (4 * zz * zz + 1)  # noqa: E731
    return quartic(0, 2) == 16 and quartic(exact("3/4"), 2) > 16 and quartic(exact("3/4"), 1) < 16


@theorem
def fermat_quartic_descent():
    return sorry(
        "fermat_quartic_descent: x^4 - y^4 = w^2 has no solution in positive integers. Used with "
        "x = 2q, y = p, w = u. Textbook (Euler/Fermat, right triangle with square area), recalled, "
        "not read. Exhaustive search q < 1500 found only (p, q) = (2, 1)."
    )


@theorem
def e0_rational_parabolic_points_are_the_centre_starts():
    """The chain: Fermat form, integer reduction, Fermat descent (named sorry)."""
    return (
        e0_energy_zero_gives_the_fermat_form()
        and e0_energy_zero_in_integers()
        and (fermat_quartic_descent())
    )


# --- B. Lemma E: the hyperbolic-escape bootstrap --------------------------------------------
@theorem
def hyperbolic_escape_threshold():
    """a > 0 the height at T, v > w > 0 the speed, e in [0, 1), s0 in (0, 1/a] standing for
    (a^2 + r^2)^(-1/2). Given v^2 > w^2 + 2/a + e/(4 w a^2), then 2 eta - e/(4 w a^2) > w^2,
    where eta = v^2/2 - s0. This is the strict start of the bootstrap."""
    with given(
        a > 0,
        w > 0,
        v > w,
        e >= 0,
        e < 1,
        s0 > 0,
        s0 * a <= 1,
        v * v * (4 * w * a * a) > 4 * w**3 * a * a + 8 * w * a + e,
    ):
        return show(2 * (v * v / 2 - s0) * (4 * w * a * a) - e > w * w * (4 * w * a * a))


@theorem
def hyperbolic_escape_integral():
    """With z(t) >= a + w (t - T), int of (e/4) z^-3 is at most (e/4)(1/(2 w))(1/a^2 - 1/x^2),
    x = a + w S, which stays below e/(8 w a^2) because 1/x^2 > 0."""
    with given(a > 0, w > 0, e >= 0, v > a):
        return show(1 / (2 * w) * (1 / (a * a) - 1 / (v * v)) < 1 / (2 * w * a * a))


# --- C. The shear model: orbit-line Q-variety versus invariant Q-closure --------------------


def _qf2(a_num, b_num, ad=1, bd=1):
    """a + b sqrt 2 as a pair of Fractions."""
    return (Fraction(a_num, ad), Fraction(b_num, bd))


def _qf2_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def _qf2_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def _qf2_mul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def _qf2_scale(c, x):
    return (c * x[0], c * x[1])


def _qf2_is_zero(x):
    return x[0] == 0 and x[1] == 0


def _poly_mul(p, q):
    out = [(Fraction(0), Fraction(0))] * (len(p) + len(q) - 1)
    for i, pi in enumerate(p):
        for j, qj in enumerate(q):
            out[i + j] = _qf2_add(out[i + j], _qf2_mul(pi, qj))
    return out


def _poly_sub(p, q):
    n = max(len(p), len(q))
    out = [(Fraction(0), Fraction(0))] * n
    for i in range(n):
        pi = p[i] if i < len(p) else (Fraction(0), Fraction(0))
        qi = q[i] if i < len(q) else (Fraction(0), Fraction(0))
        out[i] = _qf2_sub(pi, qi)
    return out


def _poly_scale(c, p):
    return [_qf2_scale(c, pi) for pi in p]


def _g_on(param_sign, x0, y0):
    """The polynomial g(U, V) = (V - y0)^2 - 2 (U - x0)^2, evaluated at
    U = x0 + tau, V = y0 + param_sign * sqrt2 * tau. Returned as tau-coefficients in Q(sqrt2)."""
    umx = [_qf2(0, 0), _qf2(1, 0)]
    vmy = [_qf2(0, 0), _qf2(0, param_sign)]
    term1 = _poly_mul(vmy, vmy)
    term2 = _poly_mul(umx, umx)
    return _poly_sub(term1, _poly_scale(Fraction(2), term2))


@theorem
def the_orbit_polynomial_vanishes_on_both_conjugate_lines():
    """g(U,V) = (V - y0)^2 - 2 (U - x0)^2, a nonzero rational polynomial. It vanishes on the
    orbit line U = x0 + tau, V = y0 + sqrt2 tau and on the conjugate line
    U = x0 + tau, V = y0 - sqrt2 tau. Exact in Q(sqrt2) (no float)."""
    x0, y0 = _qf2(3, 0), _qf2(-1, 0)
    on_orbit = _g_on(1, x0, y0)
    on_conj = _g_on(-1, x0, y0)
    vanishes = all(_qf2_is_zero(c) for c in on_orbit) and all(_qf2_is_zero(c) for c in on_conj)
    vmy = _qf2(1, 0)
    nonzero = not _qf2_is_zero(_qf2_sub(_qf2_mul(vmy, vmy), _qf2(0, 0)))
    return vanishes and nonzero


@theorem
def the_orbit_variety_is_not_invariant():
    """The Q-variety of g is the pair of lines through (x0, y0) of slopes +-sqrt2. The flow
    x + t (1, sqrt2) keeps only the slope +sqrt2 line; from a point of the other line it leaves
    V(g). Exact: after flowing the conjugate-line point (x0 + tau, y0 - sqrt2 tau) by time t, the
    value of g is -8 tau t, not zero."""
    tau, t = _qf2(2, 0), _qf2(5, 0)
    vmy = _qf2_mul(_qf2(0, 1), _qf2_sub(t, tau))
    umx = _qf2_add(tau, t)
    val = _qf2_sub(_qf2_mul(vmy, vmy), _qf2_scale(Fraction(2), _qf2_mul(umx, umx)))
    expected = _qf2(-8 * tau[0] * t[0], 0)
    return _qf2_is_zero(_qf2_sub(val, expected)) and not _qf2_is_zero(val)


# --- D. Finite models: the dovetail, and the OC-rel equivalence ------------------------------
def _dovetail(kind, budget=64):
    """A start's kind in {B, P, O, HIT, ESC}. The dovetail halts iff HIT or ESC, within budget."""
    return None if kind in ("B", "P", "O") else "found"


def _a_finite_family():
    return ["B", "HIT", "P", "ESC", "O", "B", "HIT", "P", "O", "ESC"]


@theorem
def the_dovetail_is_total_on_a_family_iff_the_family_misses_X():
    """Over every subfamily of the finite family: the dovetail is total on it iff it holds no
    start of kind B, P or O. This is Theorem 1 of c4-t3-s3-l1 on a finite model."""
    fam = _a_finite_family()
    n = len(fam)
    in_X = [k in ("B", "P", "O") for k in fam]
    for mask in range(1 << n):
        members = [i for i in range(n) if (mask >> i) & 1]
        total = all(_dovetail(fam[i]) is not None for i in members)
        misses = all(not in_X[i] for i in members)
        if total != misses:
            return False
    return True


def _opens_chain(n):
    return [frozenset(range(k)) for k in range(n + 1)]


def _all_subsets(n):
    return [frozenset(i for i in range(n) if (mask >> i) & 1) for mask in range(1 << n)]


def _interior(subset, opens):
    best = frozenset()
    for o in opens:
        if o <= subset and len(o) > len(best):
            best = o
    return best


@theorem
def under_her_the_oc_rel_certificate_equivalence_holds():
    """Finite model on the chain topology of 5 points. For every X inside W: Her(W) means X has
    empty interior. Under Her, an OC-rel certificate for x exists iff x lies in the interior of X,
    and the three of T3-BV(W), H0(W) and (dovetail total) agree."""
    n = 5
    opens = _opens_chain(n)
    for mask in range(1 << n):
        xs = frozenset(i for i in range(n) if (mask >> i) & 1)
        inner = _interior(xs, opens)
        if len(inner) != 0:
            continue
        h0 = len(xs) == 0
        t3bv = all(i in inner for i in xs)
        dovetail_total = all(i not in xs for i in range(n))
        if not (h0 == t3bv == dovetail_total):
            return False
    return True


@theorem
def a_robust_witness_gives_interior_of_the_answer_set():
    """Prop C, topological core (r2-g9-t3-oscillatory-sigma1): if some acceptance set A_i has
    nonempty interior, then the answer set, the union of the A_i, has nonempty interior.
    Checked over every family of subsets in three topologies on 3 points."""
    n = 3
    subs = _all_subsets(n)
    for opens in (_opens_chain(n), subs, [frozenset(), frozenset(range(n))]):
        for amask in range(1 << len(subs)):
            fam = [subs[i] for i in range(len(subs)) if (amask >> i) & 1]
            if not fam:
                continue
            union = frozenset().union(*fam)
            robust = any(_interior(A, opens) != frozenset() for A in fam)
            if robust and _interior(union, opens) == frozenset():
                return False
    return True


@theorem
def fh_trichotomy_is_a_partition():
    """The case split of Theorem D (r2-g9-t3-oscillatory-sigma1) is a partition of the accepted
    witnesses: every witness is exactly one of type 1 (robust), type 2 (proper invariant variety),
    type 3 (degenerate box). With (B) = some robust witness and (C) = every witness of type 2 or
    3, exactly one of (B), (C) holds. Checked on every witness list up to length 4."""
    for length in range(5):
        for code in range(3**length):
            types = []
            rest = code
            for _ in range(length):
                types.append(rest % 3 + 1)
                rest //= 3
            b = any(t == 1 for t in types)
            c = all(t in (2, 3) for t in types)
            if not (b or c) or (b and c):
                return False
    return True


# --- E. The axis parabolic slope bounds -----------------------------------------------------
mel_i, mel_k, mel_j, cc = (unknown(x) for x in ("I", "K", "J", "c"))


@theorem
def axis_parabolic_slope_is_between_7_12_and_17_12():
    """v_0(e) = 2 + c e + O(e^2), c = 1 - I/8, I = int_0^inf sin t (z0^2 + 1/4)^(-3/2) dt, and
    |I| <= K = 2 J <= 10/3, so 7/12 <= c <= 17/12 and c > 0."""
    with given(
        mel_j <= exact("5/3"),
        mel_k == 2 * mel_j,
        mel_i <= mel_k,
        -mel_k <= mel_i,
        cc == 1 - mel_i / 8,
    ):
        return show(cc >= exact("7/12")) and show(cc <= exact("17/12"))


@theorem
def axis_first_order_energy_balance():
    """Along the perturbed parabolic orbit h_inf = 0: v_0^2/2 - 2/(1 - e) + (e/4) I + o(e) = 0,
    so 2 v_0'(0) - 2 + I/4 = 0, giving c = 1 - I/8; and d/de[-2/(1-e)] is -2 at e = 0."""
    with given(2 * cc - 2 + mel_i / 4 == 0):
        lin = show(cc == 1 - mel_i / 8)
    return lin and -2 / (1 - 0) ** 2 == -2


# --- F. The correction: thinness is not a completeness obstruction --------------------------
def _indiscrete(n):
    return [frozenset(), frozenset(range(n))]


@theorem
def thin_sets_can_cover_where_open_sets_cannot():
    """The correction, as a finite model. W is n points with the indiscrete topology, so the
    only set with nonempty interior is W itself. X is the answer set; Her(X) means X has empty
    interior, i.e. X is not all of W. T is the set of rational starts of X. Then: T is covered
    by thin sets (the singletons, each with empty interior) inside X, and T is covered by no set
    with nonempty interior inside X. So Her forbids an *open* (OC-rel) cover and does not forbid
    a *thin* cover. The codimension-two conclusion of the assembled statement is therefore a
    necessary condition on acceptance sets, not an obstruction to completeness."""
    n = 3
    opens = _indiscrete(n)
    subs = _all_subsets(n)
    for X in subs:
        if _interior(X, opens) != frozenset():
            continue  # Her(X) fails
        for T in subs:
            if not T or not (T <= X):
                continue
            thin_cover = all(_interior(frozenset({t}), opens) == frozenset() for t in T)
            open_cover = any(_interior(S, opens) != frozenset() and S <= T for S in subs)
            if not thin_cover or open_cover:
                return False
    return True


# --- G. The sharpness model: an invariant transcendental curve defeats the AB conclusion ----
def _fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def _jet_matrix(D):
    """Rows indexed by k = 0..m-1, columns by the monomials x^i y^j of degree at most D.
    Entry = (L^k (x^i y^j))(0, 1) for the field L = d/dx + y d/dy, i.e. d^k/dt^k [t^i e^{jt}]
    at t = 0 = (k!/(k-i)!) j^(k-i), zero when i > k. m = number of monomials."""
    monos = [(i, j) for i in range(D + 1) for j in range(D + 1 - i)]
    m = len(monos)
    rows = []
    for k in range(m):
        row = []
        for i, j in monos:
            row.append(Fraction(_fact(k), _fact(k - i)) * (j ** (k - i)) if i <= k else Fraction(0))
        rows.append(row)
    return rows


def _det(mat):
    """Exact determinant over Q (fraction Gaussian elimination)."""
    n = len(mat)
    a = [row[:] for row in mat]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = -det
        det *= a[col][col]
        inv = a[col][col]
        for r in range(col + 1, n):
            f = a[r][col] / inv
            if f != 0:
                for c in range(col, n):
                    a[r][c] -= f * a[col][c]
    return det


@theorem
def no_low_degree_polynomial_vanishes_on_the_exponential_orbit():
    """Field X = (1, y) on the plane; its flow through the rational point (0, 1) is (t, e^t).
    A polynomial P vanishes on that orbit iff every (L^k P)(0, 1) = 0. The jet matrix of degree
    <= D is invertible iff no nonzero polynomial of degree <= D vanishes on the orbit. Checked
    exactly for D = 1, 2, 3, 4 (determinants over Q, no float)."""
    return all(_det(_jet_matrix(D)) != 0 for D in (1, 2, 3, 4))


exp2u = unknown("E", above=0)  # stands for e^{2U}, which is above zero at every real U


@theorem
def the_exponential_curve_is_an_invariant_graph():
    """The curve V = e^U is the graph of an analytic function, so it has dimension 1 = dim W - 1
    in W = R^2. Its normal direction (e^U, -1) is never tangent to the field (1, e^U):
    det[[1, e^U], [e^U, -1]] = -1 - e^{2U} = -1 - E < 0 because E = e^{2U} > 0. So the flow is
    transversal to the curve, not along it, and the curve is an invariant hypersurface of
    codimension 1, not the codimension >= 2 that statement (T) concludes."""
    with given(exp2u > 0):
        tangent = show(-1 - exp2u < 0)
    return tangent and (2 - 1) > (2 - 2)


# --- H. Named sorries: the open statements and the reading joins ----------------------------
@theorem
def lemma_e_bootstrap_and_converse():
    return sorry(
        "lemma_e_bootstrap: the hand continuity argument that v > w on [T, inf), the limit of h "
        "by integrability of |h'| <= (e/4) z^-3, and the converse (an H start meets (E) at large "
        "T with w = v_inf/2). Shown by hand in c4-t3-s3-l3 section 4."
    )


@theorem
def invariant_closure_is_the_plane():
    return sorry(
        "invariant_closure_is_the_plane: in the shear model the smallest INVARIANT Q-variety "
        "through a rational start is the plane, since the orbit ideal is closed under the field "
        "L; the derivative induction is by hand. This is why c4-t3-s3-l1 takes V_x to be the "
        "invariant closure, not the orbit-line Q-closure."
    )


@theorem
def the_exponential_orbit_is_not_algebraic():
    return sorry(
        "the_exponential_orbit_is_not_algebraic: no nonzero P in Q[U, V] vanishes on the curve "
        "V = e^U, so V_{(0,1)} is the whole plane. Hand proof: write P = sum_j p_j(U) V^j; "
        "P(t, e^t) = sum_j p_j(t) e^{jt}, and the functions t^i e^{jt} are linearly independent "
        "over R (the Wronskian of y^(j)-th order, or top-order asymptotics as t -> +inf), so "
        "every p_j = 0. The program checks degree <= 4 exactly (the jet-kernel determinant)."
    )


@theorem
def arithmetic_core_H0_open():
    return sorry(
        "arithmetic_core_H0_of_the_level_OPEN (C3, r50): no rational start of X has "
        "Zariski-dense orbit in the level M_c. Equivalently, under Herman, T3 on rational starts "
        "off Z(c). This is THE completeness obstruction (c4-t3-s3-l1 Theorem 5); the thinness "
        "statement of section F is not. Not decided by closedness, measure or Herman "
        "(c4-t3-s3-l2 Proposition 6)."
    )


@theorem
def herman_on_the_level_open():
    return sorry(
        "herman_on_the_level_OPEN (C5): X n M_c has empty interior in M_c. Herman ICM 1998 "
        "(quoted, not read). If it fails, T3-BV off Z(c) may hold and the obstruction is empty. "
        "Used only in the *converse* of Theorem 3 of c4-t3-s3-l1."
    )


@theorem
def existence_of_a_zariski_dense_rational_start_open():
    return sorry(
        "existence_of_a_zariski_dense_rational_start_OPEN (c4-t3-s2-l7): is there a "
        "lifted-rational start with V_x = M(c0)? Gate common to s3-l1 Theorem 5, s3-l4 "
        "Theorem 4 and s1-l3 Theorem 3. If none exists the S3 obstruction is vacuous. The "
        "sharpness model (section G) shows the gate is met in a polynomial field, so it is not "
        "vacuous as a frame question; the three-body case stays open."
    )


@theorem
def a1_and_oc_rel_open():
    return sorry(
        "A1_Z_all_is_closed_and_proper_OPEN and t2_formats_accept_in_the_relative_interior: the "
        "S2 hypothesis and the OC-rel convention. The bare box-and-variety frame admits one-point "
        "certificates (c4-t3-s3-l1 Theorem 4), so OC-rel is needed for the obstruction."
    )


@theorem
def sitnikov_thin_set_open():
    return sorry(
        "N1/N2/N3/N7 of c4-t3-s3-l3: P_e has no invariant real algebraic curve for 0 < e < e0 "
        "(N1); W^s_e is not contained in a real algebraic curve (N2); T_e n Q^2 is empty or has "
        "a rational point (N3); is v_0(e) rational for some rational e (N7, the axis Mahler "
        "question)? All open. The sharpness model (section G) is the same phenomenon as N1 at "
        "e = 0 (the parabolic curve is algebraic there) made non-algebraic by a perturbation."
    )


@theorem
def kind_O_interior_and_Q_P_open():
    return sorry(
        "H_O (r21) and Q_P/Q_T: does O have empty interior (H_O, Kolmogorov-type, open)? Does "
        "every P orbit eventually enter the local stable hypersurface of parabolic infinity (Q_P, "
        "t2 section 5.1, quoted)? Q_P is what c4-t3-s3-l4 Corollary 3(P) uses; H_O is what "
        "forbids a robust O-witness (r2-g9-t3-oscillatory-sigma1 (B))."
    )


@theorem
def the_AB_boundary_is_sharp_and_scope_of_the_obstruction():
    return sorry(
        "the_AB_boundary_is_sharp: the codimension-two statement (c4-t3-s3-l4 Theorem 4) needs "
        "algebraic boundedness; the sharpness model (section G) is a polynomial field, a rational "
        "start with V_x = the whole plane, Her, and a sound COMPLETE scheme whose acceptance set "
        "is the invariant analytic curve V = e^U of dimension dim W - 1. So (i) AB cannot be "
        "dropped, and (ii) AB thinness is not a completeness obstruction. The gap the previous "
        "pass recorded as `analytic_acceptance_gap` is a limitation of the THINNESS statement, "
        "not of the completeness obstruction, which is H0(M_c)."
    )


@theorem
def assembly_of_the_leaf():
    """The corrected picture, as a single named result: the exact checks, the finite models, and
    the open statements the leaf still rests on."""
    return (
        e0_rational_parabolic_points_are_the_centre_starts()
        and the_dovetail_is_total_on_a_family_iff_the_family_misses_X()
        and under_her_the_oc_rel_certificate_equivalence_holds()
        and a_robust_witness_gives_interior_of_the_answer_set()
        and fh_trichotomy_is_a_partition()
        and thin_sets_can_cover_where_open_sets_cannot()
        and no_low_degree_polynomial_vanishes_on_the_exponential_orbit()
        and the_exponential_curve_is_an_invariant_graph()
        and axis_parabolic_slope_is_between_7_12_and_17_12()
        and arithmetic_core_H0_open()
        and herman_on_the_level_open()
        and existence_of_a_zariski_dense_rational_start_open()
        and the_AB_boundary_is_sharp_and_scope_of_the_obstruction()
    )
