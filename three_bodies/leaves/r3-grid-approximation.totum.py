from totum import *

# Lemma r3-grid-approximation.  See r3-grid-approximation.md.
#
# Joins by reading, not checked here:
#  J1. The formulas for V2 and V1^2 are those of note 132 section 2, read.
#  J2. Standard facts on the absolute logarithmic Weil height h (named sorries below).
#  J3. The step from a sum of per-term errors to the constant Lambda is by hand in the .md.
#  J4. Section 6 below: each `given` is either a bound on an atom (h of an entry of p/Q <= T by
#      section 2 of the .md, with h(a/b) = log max(|a|, b) for a reduced fraction; h of a
#      rational constant <= mu and h(E), h(L) <= l0 by definition; h(R) = log R = rho for a
#      positive integer R), or one of the facts of J2 used for the term that its unknown names
#      in the formulas of J1. A difference uses h(-b) = h(b) (h(ab) <= h(a) + h(b) and
#      h(-1) = 0). The bracket of four terms uses the four-term form, + log 4, with log 4 = 2 log 2
#      (`the_log_of_four_is_twice_the_log_of_two`). h(1/a) = h(a) is used only where a is not 0,
#      which is where the formulas of V2 and V1 have a value (hypothesis (D) of the .md).
#  J5. The givens of `the_V1_rows` on rows 2, 4, 5 and 7 are word for word what
#      `the_V2_rows`, `the_kinetic_and_potential_rows`, `the_first_distance_rows` and
#      `the_second_distance_rows` show. They are split so that each proof is quick.
# What this file checks: the rounding step, the exact grid example, the height of the grid
# point, the closing arithmetic (Q = ceil(R^C)), the algebra behind the Lipschitz pieces, and
# the sums of the height table of the .md section 4 (section 6 below).

# 1. Rounding.  Q x - p in [-1/2, 1/2] gives |x - p/Q| <= 1/(2Q).
Q = unknown("Q", above=0)
x = unknown("x")
p = unknown("p")
e = unknown("e")  # e = x - p/Q, so Q e = Q x - p


@theorem
def grid_error_from_rounding():
    with given(Q * e <= exact("1/2"), Q * e >= -exact("1/2")):
        up = show(2 * Q * e <= 1)
        dn = show(2 * Q * e >= -1)
        return up and dn


@theorem
def nearest_integer_exists():
    """For every real y there is an integer p with |y - p| <= 1/2 (p = floor(y + 1/2))."""
    return sorry("floor(y + 1/2) is an integer p with y - 1/2 < p <= y + 1/2")


# Exact example: four rational coordinates, grid Q = 7, p = floor(Q x + 1/2).
def floor_half(y):
    return (y + exact("1/2")).numerator // (y + exact("1/2")).denominator


@theorem
def exact_grid_example():
    xs = [exact("7/10"), exact("-3/10"), exact("1/5"), exact("9/10")]
    grid = 7
    ps = [floor_half(grid * t) for t in xs]
    errs_ok = all(abs(t - exact(pp) / grid) <= exact("1/14") for t, pp in zip(xs, ps))
    B = 1
    ht = max(max(abs(pp), grid) for pp in ps)
    return errs_ok and ht <= (2 * B + 1) * grid


# 2. Height of the grid point.  |p| <= Q B + 1/2 and the entry is p/Q, so the ordinary height
# is at most max(|p|, Q) <= (B + 1/2) Q <= (2 B + 1) Q for B >= 0.
B = unknown("B", above=0)
P = unknown("P", above=0)  # |p|


@theorem
def grid_height_bound():
    with given(P <= Q * B + exact("1/2"), Q >= 1):
        a = show(P <= (B + exact("1/2")) * Q)
        b = show((B + exact("1/2")) * Q <= (2 * B + 1) * Q)
        return a and b


# 3. Closing arithmetic.  Rc = R^C >= 2, Q >= Rc.  Then 1/(2Q) < 1/Rc, i.e. 2 Q > Rc,
# so the grid point is closer than R^-C.  And for Rh = R^H with Rh >= 2 (B+1) Rc the
# height (B + 1/2)(Q) with Q <= Rc + 1 stays below Rh.
Rc = unknown("Rc", above=0)
Rh = unknown("Rh", above=0)
Qc = unknown("Qc", above=0)


@theorem
def closer_than_r_to_minus_c():
    with given(Rc >= 2, Qc >= Rc):
        return show(2 * Qc > Rc)


@theorem
def ceiling_height_below_r_to_h():
    with given(Rc >= 1, Qc <= Rc + 1, Rh >= 2 * (B + 1) * Rc):
        step = show(Qc <= 2 * Rc)
        return show((B + exact("1/2")) * Qc <= Rh, using=[step])


# 4. Algebra behind the Lipschitz constants (each coordinate error at most d).
a1 = unknown("a1")
a2 = unknown("a2")
d = unknown("d", above=0)
q1 = unknown("q1")
u2 = unknown("u2")
q1p = unknown("q1p")
u2p = unknown("u2p")


@theorem
def square_difference():
    """|a^2 - a'^2| <= d (2B + d) when |a|,|a'| ... : here a' = a + t, |t| <= d, |a| <= B."""
    t = unknown("t")
    with given(t <= d, t >= -d, a1 <= B, a1 >= -B):
        # (a+t)^2 - a^2 = t (2a + t); bound each side.
        hi = show(
            t * (2 * a1 + t) <= d * (2 * B + d), using=[(d - t) * (2 * B + d + 2 * a1 + t) >= 0]
        )
        return hi


@theorem
def product_difference():
    """q1 u2 - q1' u2' = q1 (u2 - u2') + u2' (q1 - q1'): terms at most B d and (B + d) d."""
    with given(
        q1 <= B,
        q1 >= -B,
        u2p <= B + d,
        u2p >= -(B + d),
        u2 - u2p <= d,
        u2 - u2p >= -d,
        q1 - q1p <= d,
        q1 - q1p >= -d,
    ):
        term1 = show(q1 * (u2 - u2p) <= B * d)
        term2 = show(u2p * (q1 - q1p) <= (B + d) * d)
        hi = show(q1 * u2 - q1p * u2p <= d * (2 * B + d))
        lo = show(q1 * u2 - q1p * u2p >= -d * (2 * B + d))
        return term1 and term2 and hi and lo


# 5. Weil height facts.  Each is a named sorry (standard, recalled, not read here).
@theorem
def weil_sum_product_inverse_root():
    return sorry(
        "h(a+b) <= h(a)+h(b)+log 2; h(ab) <= h(a)+h(b); h(1/a) = h(a); h(a^(1/2)) = h(a)/2; "
        "h(a) = (1/deg a) log M(a)"
    )


@theorem
def naive_height_from_weil():
    return sorry(
        "H(a) <= 2^deg(a) M(a) = (2 e^h)^deg for deg(a) <= d*, since |coeff_k| <= C(d,k) M"
    )


# 6. The height table of the .md section 4, term by term.  Each unknown "h of X" is the
# absolute logarithmic Weil height of the number X of the formulas of note 132 section 2:
#   V2 = (L - n w) / (f R),  w = q1 u2 - q2 u1,
#   Xi = (2/f) [E - (n/2)(u1^2 + u2^2) + n m / |q| + c (m1/a1 + m2/a2)] - V2^2,
#   V1 = Xi^(1/2),  a_i = s_i^(1/2),  s_i = (R + b_i q1)^2 + b_i^2 q2^2,  |q| = (q1^2 + q2^2)^(1/2).
_T = unknown("T")  # log((B + 1) Q)
_rho = unknown("rho")  # log R
# mu is the largest height of the rational constants m1, m2, m3, m, n, f, c, b1, b2, 2, 1/2.
_mu = unknown("mu")
_l0 = unknown("l0")  # max(h(E), h(L))
_lg2 = exact_log(2)


def _h(name):
    return unknown(f"h of {name}")


# The atoms: the entries of the grid point, E, L, R and the rational constants.
_q1, _q2, _u1, _u2 = _h("q1"), _h("q2"), _h("u1"), _h("u2")
_hE, _hL, _hR = _h("E"), _h("L"), _h("R")
_n, _f, _c, _m, _two, _half = _h("n"), _h("f"), _h("c"), _h("m"), _h("2"), _h("1 over 2")
_b1, _b2, _m1, _m2 = _h("b1"), _h("b2"), _h("m1"), _h("m2")
# The pieces of V2.
_q1u2, _q2u1, _w = _h("q1 u2"), _h("q2 u1"), _h("w equals q1 u2 minus q2 u1")
_nw, _top, _fR, _inv_fR = _h("n w"), _h("L minus n w"), _h("f R"), _h("1 over f R")
_hv2, _hv2sq = _h("V2"), _h("V2 squared")
# The pieces of Xi and V1.
_u1sq, _u2sq, _usum = _h("u1 squared"), _h("u2 squared"), _h("u1 squared plus u2 squared")
_nhalf, _kin = _h("n over 2"), _h("n over 2 times u1 squared plus u2 squared")
_q1sq, _q2sq, _qsum = _h("q1 squared"), _h("q2 squared"), _h("q1 squared plus q2 squared")
_qabs, _inv_q = _h("the size of q"), _h("1 over the size of q")
_nm, _pot = _h("n m"), _h("n m over the size of q")
_b1q1, _sum1, _sq1 = _h("b1 q1"), _h("R plus b1 q1"), _h("R plus b1 q1 squared")
_b1sq, _b1q2sq, _s1 = _h("b1 squared"), _h("b1 squared q2 squared"), _h("s1")
_a1, _inv_a1, _t1 = _h("a1"), _h("1 over a1"), _h("m1 over a1")
_b2q1, _sum2, _sq2 = _h("b2 q1"), _h("R plus b2 q1"), _h("R plus b2 q1 squared")
_b2sq, _b2q2sq, _s2 = _h("b2 squared"), _h("b2 squared q2 squared"), _h("s2")
_a2, _inv_a2, _t2 = _h("a2"), _h("1 over a2"), _h("m2 over a2")
_tsum, _far = _h("m1 over a1 plus m2 over a2"), _h("c times m1 over a1 plus m2 over a2")
_bracket, _inv_f, _two_f = _h("the bracket"), _h("1 over f"), _h("2 over f")
_scaled, _Xi, _hv1 = _h("2 over f times the bracket"), _h("Xi"), _h("V1")
_all = (
    *(_T, _rho, _mu, _l0, _q1, _q2, _u1, _u2, _hE, _hL, _hR, _n, _f, _c, _m, _two, _half),
    *(_b1, _b2, _m1, _m2, _q1u2, _q2u1, _w, _nw, _top, _fR, _inv_fR, _hv2, _hv2sq),
    *(_u1sq, _u2sq, _usum, _nhalf, _kin, _q1sq, _q2sq, _qsum, _qabs, _inv_q, _nm, _pot),
    *(_b1q1, _sum1, _sq1, _b1sq, _b1q2sq, _s1, _a1, _inv_a1, _t1),
    *(_b2q1, _sum2, _sq2, _b2sq, _b2q2sq, _s2, _a2, _inv_a2, _t2),
    *(_tsum, _far, _bracket, _inv_f, _two_f, _scaled, _Xi, _hv1),
)
# Rows 2, 4, 5 and 7 of the table, which `the_V1_rows` takes (J5).
_row_V2 = _l0 + 2 * _mu + 4 * _T + _rho + 2 * _lg2
_row_kin = 4 * _T + 2 * _mu + _lg2
_row_pot = 2 * _T + 2 * _mu + _lg2 / 2
_row_t = _rho + 3 * _mu + 2 * _T + 3 * _lg2 / 2


@theorem
def the_log_of_four_is_twice_the_log_of_two():
    """log 4 = 2 log 2, for the bracket of four terms (J4)."""
    return show(exact_log(4) == 2 * _lg2)


@theorem
def the_V2_rows():
    """Rows 1 and 2: h(q1 u2 - q2 u1) <= 4T + log 2 and h(V2) <= l0 + 2 mu + 4T + rho + 2 log 2."""
    with given(
        _q1 <= _T,
        _q2 <= _T,
        _u1 <= _T,
        _u2 <= _T,
        _hL <= _l0,
        _n <= _mu,
        _f <= _mu,
        _hR <= _rho,
        _q1u2 <= _q1 + _u2,
        _q2u1 <= _q2 + _u1,
        _w <= _q1u2 + _q2u1 + _lg2,
        _nw <= _n + _w,
        _top <= _hL + _nw + _lg2,
        _fR <= _f + _hR,
        _inv_fR == _fR,
        _hv2 <= _top + _inv_fR,
        example=[x == 0 for x in _all],
    ):
        w = show(_w <= 4 * _T + _lg2)
        return w and show(_hv2 <= _row_V2, using=[w])


@theorem
def the_kinetic_and_potential_rows():
    """Rows 4 and 5: h((n/2)(u1^2 + u2^2)) <= 4T + 2 mu + log 2 and
    h(n m / |q|) <= 2T + 2 mu + log 2 / 2."""
    with given(
        _q1 <= _T,
        _q2 <= _T,
        _u1 <= _T,
        _u2 <= _T,
        _n <= _mu,
        _m <= _mu,
        _half <= _mu,
        _u1sq <= 2 * _u1,
        _u2sq <= 2 * _u2,
        _usum <= _u1sq + _u2sq + _lg2,
        _nhalf <= _n + _half,
        _kin <= _nhalf + _usum,
        _q1sq <= 2 * _q1,
        _q2sq <= 2 * _q2,
        _qsum <= _q1sq + _q2sq + _lg2,
        _qsum == 2 * _qabs,
        _inv_q == _qabs,
        _nm <= _n + _m,
        _pot <= _nm + _inv_q,
        example=[x == 0 for x in _all],
    ):
        return show(_kin <= _row_kin) and show(_pot <= _row_pot)


@theorem
def the_first_distance_rows():
    """Rows 6 and 7 for i = 1: h(s1) <= 2 rho + 4 mu + 4T + 3 log 2 and
    h(m1 / a1) <= rho + 3 mu + 2T + 3 log 2 / 2."""
    with given(
        _q1 <= _T,
        _q2 <= _T,
        _hR <= _rho,
        _b1 <= _mu,
        _m1 <= _mu,
        _q2sq <= 2 * _q2,
        _b1q1 <= _b1 + _q1,
        _sum1 <= _hR + _b1q1 + _lg2,
        _sq1 <= 2 * _sum1,
        _b1sq <= 2 * _b1,
        _b1q2sq <= _b1sq + _q2sq,
        _s1 <= _sq1 + _b1q2sq + _lg2,
        _s1 == 2 * _a1,
        _inv_a1 == _a1,
        _t1 <= _m1 + _inv_a1,
        example=[x == 0 for x in _all],
    ):
        s1 = show(_s1 <= 2 * _rho + 4 * _mu + 4 * _T + 3 * _lg2)
        return s1 and show(_t1 <= _row_t, using=[s1])


@theorem
def the_second_distance_rows():
    """Rows 6 and 7 for i = 2: h(s2) <= 2 rho + 4 mu + 4T + 3 log 2 and
    h(m2 / a2) <= rho + 3 mu + 2T + 3 log 2 / 2."""
    with given(
        _q1 <= _T,
        _q2 <= _T,
        _hR <= _rho,
        _b2 <= _mu,
        _m2 <= _mu,
        _q2sq <= 2 * _q2,
        _b2q1 <= _b2 + _q1,
        _sum2 <= _hR + _b2q1 + _lg2,
        _sq2 <= 2 * _sum2,
        _b2sq <= 2 * _b2,
        _b2q2sq <= _b2sq + _q2sq,
        _s2 <= _sq2 + _b2q2sq + _lg2,
        _s2 == 2 * _a2,
        _inv_a2 == _a2,
        _t2 <= _m2 + _inv_a2,
        example=[x == 0 for x in _all],
    ):
        s2 = show(_s2 <= 2 * _rho + 4 * _mu + 4 * _T + 3 * _lg2)
        return s2 and show(_t2 <= _row_t, using=[s2])


@theorem
def the_V1_rows():
    """Rows 3 and 8 to 12, from rows 2, 4, 5 and 7 (J5): h(V2^2) <= 2 h(V2),
    h(c (m1/a1 + m2/a2)) <= 2 rho + 7 mu + 4T + 4 log 2,
    h(bracket) <= l0 + 10T + 2 rho + 11 mu + 7.5 log 2, 2/f adds 2 mu,
    h(Xi) <= 3 l0 + 18T + 4 rho + 17 mu + 12.5 log 2 and
    h(V1) <= 1.5 l0 + 9T + 2 rho + 8.5 mu + 6.25 log 2."""
    four = the_log_of_four_is_twice_the_log_of_two()
    with given(
        _hE <= _l0,
        _c <= _mu,
        _two <= _mu,
        _f <= _mu,
        _hv2 <= _row_V2,
        _kin <= _row_kin,
        _pot <= _row_pot,
        _t1 <= _row_t,
        _t2 <= _row_t,
        _hv2sq <= 2 * _hv2,
        _tsum <= _t1 + _t2 + _lg2,
        _far <= _c + _tsum,
        _bracket <= _hE + _kin + _pot + _far + 2 * _lg2,
        _inv_f == _f,
        _two_f <= _two + _inv_f,
        _scaled <= _two_f + _bracket,
        _Xi <= _scaled + _hv2sq + _lg2,
        _Xi == 2 * _hv1,
        example=[x == 0 for x in _all],
    ):
        square = show(_hv2sq <= 2 * _row_V2)
        far = show(_far <= 2 * _rho + 7 * _mu + 4 * _T + 4 * _lg2)
        bracket = show(_bracket <= _l0 + 10 * _T + 2 * _rho + 11 * _mu + 15 * _lg2 / 2, using=[far])
        scaled = show(
            _scaled <= _l0 + 10 * _T + 2 * _rho + 13 * _mu + 15 * _lg2 / 2, using=[bracket]
        )
        xi = show(
            _Xi <= 3 * _l0 + 18 * _T + 4 * _rho + 17 * _mu + 25 * _lg2 / 2,
            using=[scaled, square],
        )
        v1 = show(
            _hv1 <= 3 * _l0 / 2 + 9 * _T + 2 * _rho + 17 * _mu / 2 + 25 * _lg2 / 4, using=[xi]
        )
        return four and square and far and bracket and scaled and xi and v1


@theorem
def r3_reconstruction_height():
    """Heights of V2 and V1 of the grid point: V2 <= (2 e^hV2)^1.., V1 <= c (Q^9 R^2)^(16 d_F).

    h(V2) <= l0 + 2 mu + 4T + rho + 2 log 2 and h(V1) <= 1.5 l0 + 9T + 2 rho + 8.5 mu + 6.25 log 2
    are the sums of section 6, from the Weil facts used term by term (J4, J5).
    """
    return (
        weil_sum_product_inverse_root()
        and naive_height_from_weil()
        and the_V2_rows()
        and the_kinetic_and_potential_rows()
        and the_first_distance_rows()
        and the_second_distance_rows()
        and the_V1_rows()
    )
