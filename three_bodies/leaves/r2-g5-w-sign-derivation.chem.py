"""Lemma r2-g5-w-sign-derivation: the first two rows of (2) of note 183, from the Hamiltonian.

Claim. At c = 0, with the frame k x i = -g, k x g = i, the averaged inner flow gives
    D0 u1 = 2 u2 + w Y1/4,   D0 u2 = 3 u1,   w = 5 kappa / 4 = -(5/4)(alpha - beta),
and the same w multiplies the linear potential w (5x^2-1) u2 y. So the rows are
D0 u1 = dU/du2, D0 u2 = -dU/du1 for one U, and the equilibrium is z = -w Y1/8.

Joins made by reading, not checked here (see the top of the markdown file):
J1 the secular flow of the inner vectors is the Lie-Poisson flow of the averaged
   Hamiltonian (a float run supports the signs; the program does not prove it),
J2 the time weight dt = Q^2 dtheta / (H W^2) and the positive scale of D0,
J3 frame and finite-circuit terms are O(p). They are the two sorries at the end.
No outside source is used. Everything else is exact arithmetic below.
"""

from chemlean import *

# ---- A tiny exact polynomial ring. A polynomial is {exponent tuple: coefficient}.

VARS = [
    "J1", "J2", "J3", "E1", "E2", "E3", "N1", "N2", "N3",
    "p", "u1", "u2", "x", "y", "X", "Y", "kap",
    "e", "s", "c", "t", "n1", "n2", "n3", "al",
]  # fmt: skip
NV = len(VARS)
IDX = {name: i for i, name in enumerate(VARS)}


def _clean(poly):
    return {m: v for m, v in poly.items() if v != 0}


def const(value):
    return _clean({(0,) * NV: value})


def var(name):
    exps = [0] * NV
    exps[IDX[name]] = 1
    return {tuple(exps): 1}


def add(*polys):
    result = {}
    for poly in polys:
        for m, v in poly.items():
            result[m] = result.get(m, 0) + v
    return _clean(result)


def scale(poly, factor):
    return _clean({m: v * factor for m, v in poly.items()})


def sub(left, right):
    return add(left, scale(right, -1))


def mul(*polys):
    result = const(1)
    for poly in polys:
        new = {}
        for m1, v1 in result.items():
            for m2, v2 in poly.items():
                m = tuple(i + j for i, j in zip(m1, m2))
                new[m] = new.get(m, 0) + v1 * v2
        result = _clean(new)
    return result


def pw(poly, n):
    return mul(*([poly] * n)) if n else const(1)


def diff(poly, name):
    i = IDX[name]
    result = {}
    for m, v in poly.items():
        if m[i]:
            n = list(m)
            n[i] -= 1
            result[tuple(n)] = result.get(tuple(n), 0) + v * m[i]
    return _clean(result)


def subs(poly, mapping):
    """Replace variables by polynomials (all at once)."""
    result = {}
    for m, v in poly.items():
        term = const(v)
        rest = list(m)
        for name, image in mapping.items():
            k = rest[IDX[name]]
            if k:
                term = mul(term, pw(image, k))
                rest[IDX[name]] = 0
        term = mul(term, {tuple(rest): 1})
        result = add(result, term)
    return result


def coeff(poly, name, power):
    i = IDX[name]
    result = {}
    for m, v in poly.items():
        if m[i] == power:
            n = list(m)
            n[i] = 0
            result[tuple(n)] = v
    return _clean(result)


def min_power(poly, name):
    return min((m[IDX[name]] for m in poly), default=0)


def dot(a, b):
    return add(*[mul(a[i], b[i]) for i in range(3)])


def cross(a, b):
    return (
        sub(mul(a[1], b[2]), mul(a[2], b[1])),
        sub(mul(a[2], b[0]), mul(a[0], b[2])),
        sub(mul(a[0], b[1]), mul(a[1], b[0])),
    )


def vadd(a, b):
    return tuple(add(a[i], b[i]) for i in range(3))


def grad(poly, names):
    return tuple(diff(poly, n) for n in names)


def _df(n):
    result = 1
    for k in range(n, 0, -2):
        result *= k
    return result


def circle_mean(poly):
    """Mean over theta of a polynomial in x = cos, y = sin. Other variables stay."""
    ix, iy = IDX["x"], IDX["y"]
    result = {}
    for m, v in poly.items():
        a, b = m[ix], m[iy]
        if a % 2 or b % 2:
            continue
        n = list(m)
        n[ix] = n[iy] = 0
        n = tuple(n)
        result[n] = result.get(n, 0) + v * _df(a - 1) / _df(a + b) * _df(b - 1)
    return _clean(result)


def circle_derivative(poly):
    """d/dtheta with x' = -y, y' = x."""
    return add(
        mul(diff(poly, "x"), scale(var("y"), -1)),
        mul(diff(poly, "y"), var("x")),
    )


def reduce_square(poly, name, replacement):
    """Replace name^2 by a polynomial until no square is left."""
    i = IDX[name]
    while True:
        bad = [m for m in poly if m[i] >= 2]
        if not bad:
            return poly
        new = {}
        for m, v in poly.items():
            if m[i] >= 2:
                n = list(m)
                n[i] -= 2
                new = add(new, mul({tuple(n): v}, replacement))
            else:
                new = add(new, {m: v})
        poly = new


# ---- 0. Orientation of the frame at c = 0.
# ---- k = f, i = m, g = m x f. Coordinates are (f, g, i) = (X, Y, Z).


@theorem
def the_frame_has_the_signs_of_note_183_and_is_right_handed_as_f_g_i():
    f, g, i = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    k, m = f, i

    def cr(a, b):
        return (
            a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0],
        )

    neg_g = (0, -1, 0)
    return (
        show(cr(m, f) == g)  # g = m x f
        and show(cr(k, i) == neg_g)  # k x i = -g
        and show(cr(k, g) == i)  # k x g = i
        and show(cr(f, g) == i)  # (f, g, i) is right-handed
        and show(cr(i, k) == g)  # (i, k, g) is right-handed
        and show(cr(k, i) != g)  # so (k, i, g) is NOT right-handed
    )


# ---- 1. Mass factors and the sign of kappa.


@theorem
def the_multipole_mass_factors_give_kappa_equal_to_minus_alpha_minus_beta():
    """Mass alpha at +beta q, mass beta at -alpha q: c_n = alpha beta^n + beta (-alpha)^n."""
    a = unknown("alpha")
    b = 1 - a
    c2 = a * b**2 + b * a**2
    c3 = a * b**3 + b * (-a) ** 3
    return show(c2 == a * b) and show(c3 == -a * b * (a - b))


# ---- 2. The inner means as functions of the vectors J (angular momentum) and E
# ---- (eccentricity vector to pericentre), a = 1. Exact Kepler means, then
# ---- compared with the vector formulas. Orbit in the plane (x, y), J along z,
# ---- E = (e, 0, 0). q = (cos E - e, s sin E, 0), s^2 = 1 - e^2, weight r dE.

R_KEP = sub(const(1), mul(var("e"), var("c")))
QX = sub(var("c"), var("e"))
QY = mul(var("s"), var("t"))
QN = add(mul(QX, var("n1")), mul(QY, var("n2")))
Q_SQ = add(mul(QX, QX), mul(QY, QY))
MOM2 = scale(sub(scale(mul(QN, QN), 3), Q_SQ), 1 / 2)
MOM3 = scale(sub(scale(pw(QN, 3), 5), scale(mul(Q_SQ, QN), 3)), 1 / 2)


def _reduce_kepler(poly):
    poly = reduce_square(poly, "t", sub(const(1), mul(var("c"), var("c"))))
    poly = reduce_square(poly, "s", sub(const(1), mul(var("e"), var("e"))))
    n3sq = sub(sub(const(1), mul(var("n1"), var("n1"))), mul(var("n2"), var("n2")))
    return reduce_square(poly, "n3", n3sq)


def _kepler_mean(poly):
    """Mean over the mean anomaly: weight r, then mean over the eccentric anomaly."""
    poly = _reduce_kepler(mul(poly, R_KEP))
    ic, it = IDX["c"], IDX["t"]
    result = {}
    for m, v in poly.items():
        if m[it] or m[ic] % 2:
            continue
        n = list(m)
        n[ic] = 0
        n = tuple(n)
        result[n] = result.get(n, 0) + v * _df(m[ic] - 1) / _df(m[ic])
    return _clean(result)


def _truncate(poly, name, degree):
    return _clean({m: v for m, v in poly.items() if m[IDX[name]] <= degree})


# vector formulas at J = (0, 0, s), E = (e, 0, 0), N = (n1, n2, n3), |N| = 1
J_K = (const(0), const(0), var("s"))
E_K = (var("e"), const(0), const(0))
N_K = (var("n1"), var("n2"), var("n3"))


def _psi2(J, E, N):
    """<q^2 P2> = (3/4)[J^2 - (J.N)^2 + 5 (E.N)^2] - 1/2 - (3/4) E^2."""
    inner = add(sub(dot(J, J), pw(dot(J, N), 2)), scale(pw(dot(E, N), 2), 5))
    return add(scale(inner, 3 / 4), const(-1 / 2), scale(dot(E, E), -3 / 4))


def _psi3(J, E, N):
    """<q^3 P3> = (15/16) (E.N) (5 (J.N)^2 - J^2), linear part in E."""
    return scale(mul(dot(E, N), sub(scale(pw(dot(J, N), 2), 5), dot(J, J))), 15 / 16)


@theorem
def the_kepler_mean_of_the_second_moment_is_the_vector_formula_exactly():
    kep = _kepler_mean(MOM2)
    vec = _reduce_kepler(_psi2(J_K, E_K, N_K))
    return show(kep == vec)


@theorem
def the_kepler_mean_of_the_third_moment_is_the_vector_formula_to_order_e_squared():
    """Equal through e^2, for every direction N. The first term after is e^3."""
    kep = _truncate(_kepler_mean(MOM3), "e", 2)
    vec = _truncate(_reduce_kepler(_psi3(J_K, E_K, N_K)), "e", 2)
    return show(kep == vec) and show(kep != {})


# ---- 3. The secular flow. With H = H_Kepler - Psi and the Lie-Poisson brackets
# ---- {J_i,J_j} = e_ijk J_k, {J_i,E_j} = e_ijk E_k, {E_i,E_j} = e_ijk J_k:
# ----   dE/dt = E x grad_J Psi + J x grad_E Psi.
# ---- (sorry J1 below.) Frame: J = (1,0,0), E = p^2 (0, u2, u1), N = (x, y, 0).

JV = (var("J1"), var("J2"), var("J3"))
EV = (var("E1"), var("E2"), var("E3"))
NV3 = (var("N1"), var("N2"), var("N3"))
PSI2 = _psi2(JV, EV, NV3)
PSI3 = _psi3(JV, EV, NV3)
JN = ("J1", "J2", "J3")
EN = ("E1", "E2", "E3")


def _flow(psi):
    return vadd(cross(EV, grad(psi, JN)), cross(JV, grad(psi, EN)))


def _flow_from_J(psi):
    return cross(EV, grad(psi, JN))


FRAME = {
    "J1": const(1), "J2": const(0), "J3": const(0),
    "E1": const(0), "E2": mul(pw(var("p"), 2), var("u2")),
    "E3": mul(pw(var("p"), 2), var("u1")),
    "N1": var("x"), "N2": var("y"), "N3": const(0),
}  # fmt: skip
W = add(const(1), mul(var("X"), var("x")), mul(var("Y"), var("y")))
P2, KAP = pw(var("p"), 2), var("kap")


def _frame(vec):
    return tuple(subs(c, FRAME) for c in vec)


F2 = _frame(_flow(PSI2))
F3 = _frame(_flow(PSI3))
F3_FROM_J = _frame(_flow_from_J(PSI3))


def _row(i):
    """(4/3) * [mean(W F2) + kappa p^2 mean(W^2 F3)] for component i, then the p^2 part."""
    total = add(
        circle_mean(mul(W, F2[i])),
        mul(KAP, P2, circle_mean(mul(W, W, F3[i]))),
    )
    return total


@theorem
def the_rows_start_at_order_p_squared_in_the_scaled_entries():
    """dE = p^2 du, so the means of the E-flow must have no p^0 or p^1 part."""
    return all(show(min_power(_row(i), "p") >= 2) for i in range(3))


ROW_U1 = scale(coeff(_row(2), "p", 2), 4 / 3)  # E3 = p^2 u1 : Z component
ROW_U2 = scale(coeff(_row(1), "p", 2), 4 / 3)  # E2 = p^2 u2 : Y component
ROW_X = scale(coeff(_row(0), "p", 2), 4 / 3)  # E1: component along k (frame term)

U1, U2, XX, YY = var("u1"), var("u2"), var("X"), var("Y")
W_NOTE = scale(KAP, 5 / 4)  # w = 5 kappa / 4


@theorem
def the_first_row_is_two_u2_plus_w_Y1_over_four_with_a_plus_sign():
    expected = add(scale(U2, 2), scale(mul(W_NOTE, YY), 1 / 4))
    return show(ROW_U1 == expected)


@theorem
def the_second_row_is_three_u1_and_has_no_w_term():
    return show(ROW_U2 == scale(U1, 3))


@theorem
def the_component_of_the_flow_along_k_has_zero_mean_at_this_order():
    """It is the frame term: E must stay perpendicular to J, and k moves by O(p)."""
    return show(ROW_X == {})


@theorem
def the_cross_term_E_cross_grad_J_of_the_octupole_is_two_orders_smaller():
    """This is d/dk acting on b.N through (5 (k.N)^2 - 1). b.N does not depend on k
    at fixed b, so the derivative falls on the factor with k.N. It enters dE at p^4."""
    return show(min_power(F3_FROM_J[1], "p") >= 2) and show(min_power(F3_FROM_J[2], "p") >= 2)


@theorem
def the_octupole_flow_from_the_derivative_in_E_is_of_order_one_and_has_the_plus_sign():
    """J x grad_E Psi3 at the frame: Z component = (15/16)(5x^2-1) y, no p."""
    f3z = coeff(F3[2], "p", 0)
    expected = scale(mul(add(scale(pw(var("x"), 2), 5), const(-1)), var("y")), 15 / 16)
    return show(f3z == expected)


# ---- 4. One potential for both rows. The restricted potential has |J|^2 = 1 - |E|^2.


def _restrict(psi):
    """Put J = (J1, 0, 0), then J1^2 = 1 - E^2 (a = 1)."""
    out = subs(psi, {k: v for k, v in FRAME.items() if k != "J1"})
    e2 = mul(pw(var("p"), 4), add(mul(U1, U1), mul(U2, U2)))
    return reduce_square(out, "J1", sub(const(1), e2))


PSI2_R, PSI3_R = _restrict(PSI2), _restrict(PSI3)
POT = scale(
    coeff(
        add(
            circle_mean(mul(W, PSI2_R)),
            mul(KAP, P2, circle_mean(mul(W, W, PSI3_R))),
        ),
        "p",
        4,
    ),
    4 / 3,
)


@theorem
def the_averaged_potential_in_the_entries_is_the_one_of_h24_with_plus_w():
    expected = add(
        scale(mul(U1, U1), -3 / 2),
        mul(U2, U2),
        scale(mul(W_NOTE, YY, U2), 1 / 4),
    )
    return show(POT == expected)


@theorem
def the_rows_are_dU_du2_and_minus_dU_du1_with_the_same_w_in_row_and_potential():
    return show(ROW_U1 == diff(POT, "u2")) and show(ROW_U2 == scale(diff(POT, "u1"), -1))


@theorem
def the_equilibrium_of_the_rows_is_z_equal_minus_w_Y1_over_eight():
    z = scale(mul(W_NOTE, YY), -1 / 8)
    return show(subs(ROW_U1, {"u2": z}) == {}) and show(subs(ROW_U2, {"u1": const(0)}) == {})


# ---- 5. Why the sign matters: the mean m3 of h24 with the right and the wrong sign of z.


def _m3(z):
    """mean[-w W^2 d_theta((5x^2-1) z y)] on the graph u1 = 0, u2 = z."""
    phi3 = mul(add(scale(pw(var("x"), 2), 5), const(-1)), var("y"))
    inner = scale(mul(W_NOTE, W, W, circle_derivative(phi3), z), -1)
    return circle_mean(inner)


@theorem
def with_equal_signs_m3_is_plus_w_squared_X_Y1_over_32():
    z = scale(mul(W_NOTE, YY), -1 / 8)
    expected = scale(mul(W_NOTE, W_NOTE, XX, YY), 1 / 32)
    return show(_m3(z) == expected)


@theorem
def with_a_sign_mismatch_m3_would_be_minus_w_squared_X_Y1_over_32():
    z = scale(mul(W_NOTE, YY), 1 / 8)
    expected = scale(mul(W_NOTE, W_NOTE, XX, YY), -1 / 32)
    return show(_m3(z) == expected)


# ---- 6. The steps that are not shown.


@theorem
def the_secular_flow_of_the_inner_vectors_is_the_lie_poisson_flow_of_the_average():
    """J1. Standard, not re-derived. A float run (not kept) agrees to 2 percent."""
    return sorry(
        "dE/dt = E x grad_J Psi + J x grad_E Psi, dJ/dt = J x grad_J Psi + E x grad_E Psi"
        " for H = H_Kepler - Psi, with the orbit-average of the Poisson algebra of (J, E)"
        " (Milankovitch, Tremaine-Touma-Namouni); sign checked only by a float integration"
    )


@theorem
def the_time_weight_and_the_positive_scale_of_D0_are_as_used():
    """J2. dt = Q^2 dtheta/(H W^2), Psi per reduced mass is gamma c_n/nu, D0 = Delta u/(2 pi a0 p^3)."""
    return sorry(
        "R = Q/W, p^2 Q = 1 + O(p^2), dtheta/dt = H/R^2 > 0 in the frame, the potential per"
        " unit reduced mass has c_2/nu = 1, and a0 = 3 gamma/(4 sqrt K) > 0, so that the"
        " factor (4/3) used above is the whole positive scale; frame and finite-circuit"
        " terms are O(p)"
    )
