"""Lemma h4-k4-cnew-hamiltonian-fast-rows: rows 1 and 2 of note 183 (2), derived from the
average of the displayed potential, for general tilt c.

Claim. Let Psi = gamma (alpha/|Y - beta q| + beta/|Y + alpha q|) be the Newton potential of the
third body on the two inner bodies at offsets (+beta q, -alpha q) from the pair centre. Let
J = q x u be the inner angular momentum and E = b the inner eccentricity vector, at a = 1. Then
on the inner reduced space the brackets are {J_i,J_j} = e_ijk J_k, {J_i,E_j} = e_ijk E_k,
{E_i,E_j} = e_ijk J_k, and the flow of the orbit average <Psi> is
    dE/dt = E x grad_J <Psi> + J x grad_E <Psi>,   dJ/dt = J x grad_J <Psi> + E x grad_E <Psi>.
In the moving frame (f,g,i) of note 183 section 2, with k.N = l x (l^2 = 1 - c^2),
b = p^2 (u1 i + u2 g), N = x f + y g, the reduction of that flow to (u1, u2) is
    D0 u1 = 2 u2 + w Y1/4 + O(p),   D0 u2 = 3 u1 + O(p),
with w = 5 kappa/4 and kappa = c_3/c_2 = -(alpha - beta). The exact general-c forms (below) are
    D0 u1 = 2 u2 - c^2 u2 + w Y1 (5 l^2/4 - 1)          + O(p^2),
    D0 u2 = (3 - 4 c^2) u1 + w c X (15 l^2/4 - 1)        + O(p),
and c = O(p), so the O(p) statements follow. The one potential is
    U = -(3/2) u1^2 + u2^2 + w Y1 u2/4  (at c = 0),   and in general c
    U = (-3/2 + 2 c^2) u1^2 + (1 - c^2/2) u2^2 + w Y1 u2 (5 l^2/4 - 1) - w c u1 X (15 l^2/4 - 1),
with dU/du2 = D0 u1 and -dU/du1 = D0 u2 exactly (as a conclusion, not an input).

Joins made by reading, not checked here (see the markdown file):
JA the secular flow of the inner vectors is the orbit average of the exact Poisson flow
   (the standard first-order averaging step; r3-k4-cnew-hamilton-rows section 3 derives the
   reduced brackets and the vector form, the average itself is read),
JB the time change dt = Q^2 dtheta/(H W^2), R = Q/W, Q = H^2/K, a0 = 3 gamma/(4 sqrt K) and the
   resulting positive scale 4/3 (note 183 sections 1, 2, read),
JC the frame rotation is O(p) per unit tau (note 183 section 2, read), an O(p) error here,
JD the finite-circuit freezing costs O(p^3) in the scaled rates (note 183 section 2, read),
JE the normal-form remainder of note 183 (1) costs O(p) or less in the rows (note 183 section 1).
The mass factors, the Kepler means, the general-c reduction and U are all exact arithmetic here.
No outside paper is used. Notes 95, 101, 105 are not read and nothing rests on them.
"""

from chemlean import *

# ---- A tiny exact polynomial ring (as in r3-k4-cnew-hamilton-rows and r2-g5-w-sign-derivation).

VARS = [
    "J1", "J2", "J3", "E1", "E2", "E3", "N1", "N2", "N3", "p", "u1", "u2",
    "x", "y", "X", "Y", "kap", "c", "l", "al", "e", "s", "t", "n1", "n2", "n3", "Jx",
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
                m = tuple(i + j for i, j in zip(m1, m2, strict=True))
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


def coeff(poly, name, power):
    i = IDX[name]
    result = {}
    for m, v in poly.items():
        if m[i] == power:
            n = list(m)
            n[i] = 0
            result[tuple(n)] = v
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
    return _clean(result)


def reduce_square(poly, name, replacement):
    """Replace name^2 by a polynomial until no square of name is left."""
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
    """Mean over theta of a polynomial in x = cos theta, y = sin theta; other variables stay."""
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


L2 = sub(const(1), mul(var("c"), var("c")))  # l^2 = 1 - c^2
L_REPL = sub(const(1), mul(var("c"), var("c")))


def redl(poly):
    return reduce_square(poly, "l", L_REPL)


def redlv(vec):
    return tuple(redl(x) for x in vec)


# ---- 1. The frame at general tilt c. Basis (f, g, j = f x g): k = l f + c j, m = j,
# ----    i = -c f + l j (note 183 section 2: k = s/|s|, m = h/H, i = (m - c k)/l, f = (k - c m)/l.)

F_VEC = (const(1), const(0), const(0))
G_VEC = (const(0), const(1), const(0))
J_VEC = (const(0), const(0), const(1))
K_VEC = (var("l"), const(0), var("c"))
M_VEC = (const(0), const(0), const(1))
I_VEC = (scale(var("c"), -1), const(0), var("l"))


@theorem
def the_frame_of_note_183_is_orthonormal_at_general_tilt():
    """k = l f + c j, m = j, i = -c f + l j; all unit; i.f = -c, i.k = i.g = 0; g = m x f."""
    return (
        show(redl(dot(K_VEC, K_VEC)) == const(1))  # l^2 + c^2 = 1
        and show(redl(dot(M_VEC, M_VEC)) == const(1))
        and show(redl(dot(I_VEC, I_VEC)) == const(1))
        and show(redl(dot(F_VEC, F_VEC)) == const(1))
        and show(redl(dot(G_VEC, G_VEC)) == const(1))
        and show(redl(dot(I_VEC, F_VEC)) == scale(var("c"), -1))  # i.f = -c
        and show(redl(dot(I_VEC, K_VEC)) == {})  # i.k = 0
        and show(redl(dot(I_VEC, G_VEC)) == {})  # i.g = 0
        and show(redl(dot(M_VEC, K_VEC)) == var("c"))  # m.k = c
        and show(redlv(cross(M_VEC, F_VEC)) == G_VEC)  # g = m x f
        and show(redlv(cross(F_VEC, G_VEC)) == J_VEC)  # f x g = j = m
    )


@theorem
def m_is_l_i_plus_c_k_and_k_is_l_f_plus_c_m():
    """The two cross-product identities note 183 states, in the (f, g, j) basis."""
    ck_li = redlv(vadd(tuple(mul(var("c"), K_VEC[i]) for i in range(3)),
                        tuple(mul(var("l"), I_VEC[i]) for i in range(3))))  # c k + l i
    lf_cm = redlv(vadd(tuple(mul(var("l"), F_VEC[i]) for i in range(3)),
                        tuple(mul(var("c"), M_VEC[i]) for i in range(3))))  # l f + c m
    return show(ck_li == M_VEC) and show(lf_cm == K_VEC)


@theorem
def k_dot_N_and_b_dot_N_over_p_squared_at_general_tilt():
    """k.N = l x, (b/p^2).N = u2 y - c u1 x, |b|^2/p^4 = u1^2 + u2^2."""
    N_VEC = (var("x"), var("y"), const(0))
    P2 = pw(var("p"), 2)
    E_VEC = (
        mul(scale(var("c"), -1), var("u1"), P2),
        mul(var("u2"), P2),
        mul(var("l"), var("u1"), P2),
    )
    bN = coeff(dot(E_VEC, N_VEC), "p", 2)
    b2 = coeff(dot(E_VEC, E_VEC), "p", 4)
    u2sq = add(mul(var("u1"), var("u1")), mul(var("u2"), var("u2")))
    return (
        show(redl(dot(K_VEC, N_VEC)) == mul(var("l"), var("x")))
        and show(redl(bN) == sub(mul(var("u2"), var("y")), mul(var("c"), var("u1"), var("x"))))
        and show(redl(b2) == u2sq)
    )


# ---- 2. The multipole mass factors, from the displayed potential.

AL = var("al")


def _beta():
    return sub(const(1), var("al"))


def c_n(n):
    be = _beta()
    return add(mul(AL, pw(be, n)), mul(be, pw(scale(AL, -1), n)))


@theorem
def the_mass_factors_are_c2_equal_nu_and_c3_equal_minus_nu_alpha_minus_beta():
    """c_n = alpha beta^n + beta (-alpha)^n; c_2 = nu, c_3 = -nu (alpha - beta)."""
    nu = mul(AL, _beta())
    return (
        show(c_n(0) == const(1))
        and show(c_n(1) == {})  # the dipole vanishes (centre of mass)
        and show(c_n(2) == nu)
        and show(c_n(3) == scale(mul(nu, sub(AL, _beta())), -1))  # c_3 = -nu (alpha - beta)
        and show(c_n(4) == mul(nu, sub(add(mul(AL, AL), mul(_beta(), _beta())), mul(AL, _beta()))))
    )


@theorem
def kappa_is_c3_over_c2_and_equals_minus_alpha_minus_beta():
    """kappa = c_3/c_2 = -(alpha - beta); w = 5 kappa/4 (the note 183 w, sign per the potential)."""
    nu = mul(AL, _beta())
    c3 = scale(mul(nu, sub(AL, _beta())), -1)
    # c_3 / c_2 = -(alpha - beta), since c_2 = nu
    kap = scale(sub(AL, _beta()), -1)
    return show(c3 == mul(nu, kap)) and show(scale(kap, 5 / 4) == scale(sub(AL, _beta()), -5 / 4))


# ---- 3. The direct Kepler means, at a = 1. Orbit in the plane perpendicular to J, with q =
# ----    (cos E - e, s sin E, 0), s^2 = 1 - e^2, r = 1 - e cos E, weight r dE (mean anomaly).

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


J_K = (const(0), const(0), var("s"))
E_K = (var("e"), const(0), const(0))
N_K = (var("n1"), var("n2"), var("n3"))


def _psi2(J, E, N):
    """<q^2 P2> = (3/4)[J^2 - (J.N)^2 + 5 (E.N)^2] - 1/2 - (3/4) E^2."""
    inner = add(sub(dot(J, J), pw(dot(J, N), 2)), scale(pw(dot(E, N), 2), 5))
    return add(scale(inner, 3 / 4), const(-1 / 2), scale(dot(E, E), -3 / 4))


def _psi3(J, E, N):
    """<q^3 P3> = (15/16)(E.N)(5 (J.N)^2 - J^2), for every N."""
    return scale(mul(dot(E, N), sub(scale(pw(dot(J, N), 2), 5), dot(J, J))), 15 / 16)


@theorem
def the_kepler_mean_of_the_second_moment_is_the_vector_formula_exactly():
    kep = _kepler_mean(MOM2)
    vec = _reduce_kepler(_psi2(J_K, E_K, N_K))
    return show(kep == vec)


@theorem
def the_kepler_mean_of_the_third_moment_is_the_vector_formula_through_e_squared():
    kep = _truncate(_kepler_mean(MOM3), "e", 2)
    vec = _truncate(_reduce_kepler(_psi3(J_K, E_K, N_K)), "e", 2)
    return show(kep == vec) and show(kep != {})


# ---- 4. The general-c reduction of the Lie-Poisson flow. J = l f + c j (|J| = 1), E = p^2 (u1 i
# ----    + u2 g), N = x f + y g. dE/dt = E x grad_J <Psi> + J x grad_E <Psi>; the (u1, u2) rates
# ----    are the i and g components.

JV = (var("J1"), var("J2"), var("J3"))
EV = (var("E1"), var("E2"), var("E3"))
NV3 = (var("N1"), var("N2"), var("N3"))
PSI2 = _psi2(JV, EV, NV3)
PSI3 = _psi3(JV, EV, NV3)
JN = ("J1", "J2", "J3")
EN = ("E1", "E2", "E3")
P2 = pw(var("p"), 2)


def _flow(psi):
    return vadd(cross(EV, grad(psi, JN)), cross(JV, grad(psi, EN)))


FRAME = {
    "J1": var("l"), "J2": const(0), "J3": var("c"),
    "E1": mul(scale(var("c"), -1), var("u1"), P2),
    "E2": mul(var("u2"), P2),
    "E3": mul(var("l"), var("u1"), P2),
    "N1": var("x"), "N2": var("y"), "N3": const(0),
}  # fmt: skip


def _subs_frame(vec):
    return tuple(redl(subs(x, FRAME)) for x in vec)


F2 = _subs_frame(_flow(PSI2))
F3 = _subs_frame(_flow(PSI3))


def u1_rate(F):
    return redl(add(scale(F[0], 0), mul(scale(var("c"), -1), F[0]), mul(var("l"), F[2])))


def u2_rate(F):
    return redl(F[1])


@theorem
def the_quadrupole_flow_starts_at_order_p_squared_in_the_scaled_entries():
    """dE = p^2 du, so the quadrupole part of the u-rates has no p^0 or p^1 term."""
    r1, r2 = u1_rate(F2), u2_rate(F2)
    return show(min((m[IDX["p"]] for m in r1), default=0) >= 2) and show(
        min((m[IDX["p"]] for m in r2), default=0) >= 2
    )


Q2_U1 = coeff(u1_rate(F2), "p", 2)
Q2_U2 = coeff(u2_rate(F2), "p", 2)
Q3_U1 = coeff(u1_rate(F3), "p", 0)
Q3_U2 = coeff(u2_rate(F3), "p", 0)

W = add(const(1), mul(var("X"), var("x")), mul(var("Y"), var("y")))
KAP = var("kap")
U1, U2, XX, YY = var("u1"), var("u2"), var("X"), var("Y")
W_NOTE = scale(KAP, 5 / 4)


def _row(q2, q3):
    """(4/3)[ circle_mean(W q2) + kappa circle_mean(W^2 q3) ]."""
    return scale(
        add(circle_mean(mul(W, q2)), mul(KAP, circle_mean(mul(W, W, q3)))), 4 / 3
    )


ROW_U1 = _row(Q2_U1, Q3_U1)
ROW_U2 = _row(Q2_U2, Q3_U2)


def _c0(poly):
    return redl(subs(poly, {"c": const(0), "l": const(1)}))


@theorem
def the_second_row_is_three_u1_at_c_equal_zero():
    return show(_c0(ROW_U2) == scale(U1, 3))


@theorem
def the_first_row_is_two_u2_plus_w_Y1_over_four_at_c_equal_zero():
    expected = add(scale(U2, 2), scale(mul(W_NOTE, YY), 1 / 4))
    return show(_c0(ROW_U1) == expected)


@theorem
def the_general_tilt_rows_have_the_exact_forms_of_the_header():
    """D0 u1 = 2 u2 - c^2 u2 + w Y1 (5 l^2/4 - 1);
    D0 u2 = (3 - 4 c^2) u1 + w c X (15 l^2/4 - 1)."""
    exp_u1 = add(
        scale(U2, 2), scale(mul(var("c"), var("c"), U2), -1),
        mul(W_NOTE, YY, sub(scale(L2, 5 / 4), const(1))),
    )
    exp_u2 = add(
        mul(sub(const(3), scale(mul(var("c"), var("c")), 4)), U1),
        mul(W_NOTE, var("c"), XX, sub(scale(L2, 15 / 4), const(1))),
    )
    return show(redl(ROW_U1) == redl(exp_u1)) and show(redl(ROW_U2) == redl(exp_u2))


@theorem
def the_tilt_corrections_are_multiples_of_c_and_vanish_at_c_equal_zero():
    """The O(p) error of the rows is carried by terms with a factor c = O(p)."""
    diff_u1 = redl(sub(ROW_U1, add(scale(U2, 2), scale(mul(W_NOTE, YY), 1 / 4))))
    diff_u2 = redl(sub(ROW_U2, scale(U1, 3)))
    return show(diff_u1 != {}) and show(diff_u2 != {}) and show(_c0(diff_u1) == {}) and show(
        _c0(diff_u2) == {}
    )


# ---- 5. One potential U for both rows, general c. U = (4/3) coeff p^4 of the restricted average
# ----    [mean(W Psi2_R) + kappa p^2 mean(W^2 Psi3_R)], J = (|J| l, 0, |J| c), |J|^2 = 1 - |E|^2.

JX = var("Jx")


def _restrict(psi):
    frame_r = {
        "J1": mul(JX, var("l")), "J2": const(0), "J3": mul(JX, var("c")),
        "E1": mul(scale(var("c"), -1), var("u1"), P2),
        "E2": mul(var("u2"), P2),
        "E3": mul(var("l"), var("u1"), P2),
        "N1": var("x"), "N2": var("y"), "N3": const(0),
    }  # fmt: skip
    out = subs(psi, frame_r)
    out = redl(out)
    e2 = mul(pw(var("p"), 4), add(mul(U1, U1), mul(U2, U2)))
    return reduce_square(out, "Jx", sub(const(1), e2))


PSI2_R = _restrict(PSI2)
PSI3_R = _restrict(PSI3)
POT = scale(
    coeff(
        redl(
            add(
                circle_mean(mul(W, PSI2_R)),
                mul(KAP, P2, circle_mean(mul(W, W, PSI3_R))),
            )
        ),
        "p",
        4,
    ),
    4 / 3,
)


@theorem
def the_averaged_potential_at_general_tilt_is_U_of_the_header():
    exp = add(
        mul(add(scale(const(1), -3 / 2), scale(mul(var("c"), var("c")), 2)), U1, U1),
        mul(sub(const(1), scale(mul(var("c"), var("c")), 1 / 2)), U2, U2),
        mul(W_NOTE, YY, U2, sub(scale(L2, 5 / 4), const(1))),
        scale(mul(W_NOTE, var("c"), U1, XX, sub(scale(L2, 15 / 4), const(1))), -1),
    )
    return show(redl(POT) == redl(exp))


@theorem
def the_averaged_potential_at_c_equal_zero_is_U_of_the_header():
    exp = add(scale(mul(U1, U1), -3 / 2), mul(U2, U2), scale(mul(W_NOTE, YY, U2), 1 / 4))
    return show(_c0(POT) == exp)


@theorem
def the_rows_are_dU_du2_and_minus_dU_du1_of_the_one_potential_exactly():
    """As a conclusion, not an input: ROW_U1 = dU/du2 and ROW_U2 = -dU/du1, general c."""
    return show(redl(sub(ROW_U1, diff(POT, "u2"))) == {}) and show(
        redl(add(ROW_U2, diff(POT, "u1"))) == {}
    )


# ---- 6. The steps that are not shown.

@theorem
def the_secular_flow_is_the_orbit_average_of_the_exact_poisson_flow():
    """JA. r3-k4-cnew-hamilton-rows section 3 gives the reduced brackets {J_i,J_j} = e_ijk J_k,
    {J_i,E_j} = e_ijk E_k, {E_i,E_j} = e_ijk J_k from {q,p}=1, and the vector form
    dE/dt = E x grad_J F + J x grad_E F. The orbit average is the standard first-order step."""
    return sorry(
        "the secular (per-circuit) flow of the inner vectors is the average over the fast inner"
        " angle of the exact Poisson flow of H = H_Kepler - Psi; this standard first-order"
        " averaging step is the same one note 183 section 1 makes, and is read, not re-derived"
        " (Milankovitch; Tremaine-Touma-Namouni). The reduced brackets and the vector form are"
        " derived in r3-k4-cnew-hamilton-rows section 3"
    )


@theorem
def the_time_change_and_the_positive_scale_four_thirds_are_as_in_note_183():
    """JB. R = Q/W, dt = Q^2 dtheta/(H W^2), Q = H^2/K, H = |h| constant over a circuit, and
    a0 = 3 gamma/(4 sqrt K). These give the circle weight W^(n-1) and the scale 4/3, derived:
    gamma c_n/(K^(n-1) H^(2n-1)) (Q^2/(H W^2)) / (p^2 2 pi a0 p^3) = (4/3) c_n mean(W^(n-1) G)."""
    return sorry(
        "R = Q/W (the outer conic, note 183 section 2), dtheta/dt = H/R^2 so"
        " dt = Q^2 dtheta/(H W^2),"
        " Q = H^2/K, and a0 = 3 gamma/(4 sqrt K); the potential per unit reduced"
        " mass has c_2/nu = 1."
        " These are note 183 sections 1 and 2, read. The algebra gamma/(sqrt(K) a0) = 4/3 turns the"
        " per-circuit increment into the factor 4/3 with the W^(n-1) weight; it is"
        " checked by hand here"
    )


@theorem
def the_frame_rotation_finite_circuit_and_normal_form_remainder_are_within_O_p():
    """JC, JD, JE. The frame rotates at O(p) per unit tau; freezing the averaged b over a circuit
    costs O(p^3); the p^12 remainder of (1) costs O(p^9) in the spin. All are inside the O(p) of
    the rows at the precision used. Read from note 183 sections 1 and 2."""
    return sorry(
        "the frame rate is O(p) per unit tau (note 183 section 2: Omega = -c + O(p^3) in secular"
        " units, c = O(p)), freezing b over a circuit costs O(p^3) in the scaled rates, and the"
        " normal-form remainder p^12 D costs O(p^9) in the spin; read from note 183"
        " sections 1 and 2,"
        " not re-derived. Each is O(p) or smaller, so within the O(p) error of the rows"
    )
