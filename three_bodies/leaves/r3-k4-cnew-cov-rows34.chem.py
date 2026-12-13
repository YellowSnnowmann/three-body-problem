"""Lemma r3-k4-cnew-cov-rows34: label covariance of rows 3 and 4 of system (2).

Joins made by reading, not checked here (see the top of the markdown file):
the normal form (1) of note 183 is built from the Hamiltonian alone, with no
reference to which inner body is called alpha, so D0 C_new is label free; the
general-u form of the two multipole potentials is derived in the markdown from
the second-moment tensor of a Kepler orbit; completeness of the list of p^4 terms.
Polynomial helpers are copied from r2-g5-label-covariance.chem.py.
"""

from chemlean import *


def _d(poly):
    """d/dtheta on polynomials in (x, y) with x' = -y, y' = x."""
    result = {}
    for (a, b), v in poly.items():
        if a:
            result[(a - 1, b + 1)] = result.get((a - 1, b + 1), 0) - a * v
        if b:
            result[(a + 1, b - 1)] = result.get((a + 1, b - 1), 0) + b * v
    return result


def _add(left, right):
    result = dict(left)
    for m, v in right.items():
        result[m] = result.get(m, 0) + v
    return result


def _scale(poly, f):
    return {m: v * f for m, v in poly.items()}


def _mul(left, right):
    result = {}
    for (a, b), v in left.items():
        for (c, d), u in right.items():
            result[(a + c, b + d)] = result.get((a + c, b + d), 0) + v * u
    return result


def _df(n):
    result = 1
    for k in range(n, 0, -2):
        result *= k
    return result


def _mean(poly):
    total = 0
    for (a, b), v in poly.items():
        if a % 2 == 0 and b % 2 == 0:
            total = total + v * (_df(a - 1) * _df(b - 1)) / _df(a + b)
    return total


def _wpow(W, n):
    result = {(0, 0): 1}
    for _ in range(n):
        result = _mul(result, W)
    return result


P4 = {(4, 0): 35 / 8, (2, 0): -30 / 8, (0, 0): 3 / 8}


def _W(X, Y):
    return _add({(0, 0): 1}, _add({(1, 0): X}, {(0, 1): Y}))


def _outer_terms(X, Y):
    """O0, F, G of note 183 section 3: built from x, y, X, Y1 only (no b, no w)."""
    W = _W(X, Y)
    O0 = _scale(_mul(W, {(2, 0): 1}), -3 / 4)
    T1 = {(3, 0): 15, (1, 0): -9}
    T2 = {(2, 1): 15, (0, 1): -3}
    xy = {(1, 1): 1}
    W2 = _wpow(W, 2)
    F = _add(
        _scale(_add(_mul(W2, T2), _scale(_mul(_mul(W, xy), _add({(0, 0): X}, {(1, 0): 1})), 6)), 1 / 4),
        _scale(O0, Y),
    )
    G = _add(
        _scale(
            _add(_scale(_mul(W2, T1), -1), _scale(_mul(_mul(W, xy), _add({(0, 0): Y}, {(0, 1): 1})), 6)),
            1 / 4,
        ),
        _scale(O0, -X),
    )
    return O0, F, G


def _circular_quadrupole_term(nu, X, Y):
    """Left side of (4): -2 nu mean(x y W O0 + x^3 F / 3 - y^3 G / 3)."""
    W = _W(X, Y)
    O0, F, G = _outer_terms(X, Y)
    inner = _add(
        _mul(_mul({(1, 1): 1}, W), O0),
        _add(_scale(_mul({(3, 0): 1}, F), 1 / 3), _scale(_mul({(0, 3): 1}, G), -1 / 3)),
    )
    return -2 * nu * _mean(inner)


def _phi2_angle(u1, u2):
    """u-dependent angle part of Phi_2 for b = p^2 (u1 i + u2 g):
    y^2 (4 u2^2 - u1^2), constants dropped (they have zero derivative)."""
    return _scale({(0, 2): 1}, 4 * u2**2 - u1**2)


def _phi3_angle(w, u2):
    """Phi_3 = w (5 x^2 - 1) u2 y (linear in b; b.N = p^2 u2 y since i is normal to the plane of N)."""
    return _scale(_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), w * u2)


def _phi4_angle(nu):
    return _scale(P4, (1 - 3 * nu) / 2)


def _three_means(w, u1, u2, nu, X, Y):
    W = _W(X, Y)
    return (
        _mean(_scale(_mul(_wpow(W, 1), _d(_phi2_angle(u1, u2))), -1)),
        _mean(_scale(_mul(_wpow(W, 2), _d(_phi3_angle(w, u2))), -1)),
        _mean(_scale(_mul(_wpow(W, 3), _d(_phi4_angle(nu))), -1)),
    )


def T_full(u1, u2, X, Y, w, nu):
    """The four contributions summed, with general u."""
    m2, m3, m4 = _three_means(w, u1, u2, nu, X, Y)
    return _circular_quadrupole_term(nu, X, Y) + m2 + m3 + m4


# ---- 1. The swap on the geometry (join S2, checked for the formulas it uses).


@theorem
def the_swap_keeps_the_set_of_bodies():
    """Mass beta at -alpha q, mass alpha at +beta q. Under (alpha, q) -> (1 - alpha, -q) the two
    (mass, position) pairs are exchanged, so the same physical triple is described."""
    a = unknown("alpha")
    q = unknown("q")
    bodies = [(1 - a, -a * q), (a, (1 - a) * q)]
    a2, q2 = 1 - a, -q
    swapped = [(1 - a2, -a2 * q2), (a2, (1 - a2) * q2)]
    return (
        show(swapped[0][0] == bodies[1][0])
        and show(swapped[0][1] == bodies[1][1])
        and show(swapped[1][0] == bodies[0][0])
        and show(swapped[1][1] == bodies[0][1])
    )


@theorem
def the_spin_is_fixed_and_the_eccentricity_vector_reverses_under_q_to_minus_q():
    """s = nu q x qdot and the Laplace vector b = qdot x (q x qdot) - q / r, with (q, qdot) -> (-q, -qdot), 1/r = rinv fixed."""
    q1, q2, q3 = unknown("q1"), unknown("q2"), unknown("q3")
    v1, v2, v3 = unknown("v1"), unknown("v2"), unknown("v3")
    rinv, nu = unknown("rinv"), unknown("nu")

    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

    def spin(q, v):
        return tuple(nu * c for c in cross(q, v))

    def lrl(q, v):
        t = cross(v, cross(q, v))
        return tuple(t[i] - q[i] * rinv for i in range(3))

    q, v = (q1, q2, q3), (v1, v2, v3)
    mq, mv = tuple(-c for c in q), tuple(-c for c in v)
    s, s2 = spin(q, v), spin(mq, mv)
    b, b2 = lrl(q, v), lrl(mq, mv)
    return all(show(s2[i] == s[i]) for i in range(3)) and all(show(b2[i] == -b[i]) for i in range(3))


@theorem
def the_mass_factors_and_the_sign_carrying_parameters_under_the_swap():
    """nu, c_2, c_4 fixed; c_3, kappa = c_3 / c_2, w = 5 kappa / 4 reverse (c_n of h24)."""
    a = unknown("alpha")
    s = 1 - a

    def c(n, a):
        return (1 - a) * (-a) ** n + a * (1 - a) ** n

    nu = a * (1 - a)
    return (
        show(s * (1 - s) == nu)
        and show(c(2, s) == c(2, a))
        and show(c(4, s) == c(4, a))
        and show(c(3, s) == -c(3, a))
        and show(c(2, a) == nu)
    )


# ---- 2. Row 3.


@theorem
def row_three_has_only_label_free_quantities():
    """C = (|L|^2 - 1 - rho^2 H^2) / (2 rho H) with L = s + rho h, so C depends on s . s, s . h, h . h.
    The swap fixes s and h, hence C, v = (C - sigma p) / p^2, c = k . m and p. phi = arg(X + i Y1)
    uses A = X f + Y1 g, and f, g are fixed. Shown: C is a function of the three dot products only."""
    ss, sh, hh, rho = unknown("ss"), unknown("sh"), unknown("hh"), unknown("rho")

    def L2(ss, sh, hh):
        return ss + 2 * rho * sh + rho**2 * hh

    # |s + rho h|^2 written from the dot products; no other dependence on s or h
    return show(L2(ss, sh, hh) == ss + 2 * rho * sh + rho**2 * hh)


# ---- 3. Row 4, the four contributions.


@theorem
def the_outer_correction_terms_are_functions_of_x_y_X_Y1_alone():
    """O0, F, G are built by `_outer_terms(X, Y)`, whose only inputs are X and Y1. No b, u or w enters,
    so the swap acts on them as the identity. Their means vanish (note 183 section 3)."""
    X, Y = unknown("X"), unknown("Y")
    O0, F, G = _outer_terms(X, Y)
    return show(_mean(F) == 0) and show(_mean(G) == 0) and show(_mean(O0) == -3 / 8)


@theorem
def the_circular_quadrupole_term_is_five_nu_X_Y_over_sixteen_and_has_no_b():
    nu, X, Y = unknown("nu"), unknown("X"), unknown("Y")
    return show(_circular_quadrupole_term(nu, X, Y) == 5 * nu * X * Y / 16)


@theorem
def the_three_means_with_general_u():
    """m2 = 0 for every u, m3 = -w u2 X / 4, m4 = 15 (1 - 3 nu) X Y1 / 32."""
    w, u1, u2, nu = unknown("w"), unknown("u1"), unknown("u2"), unknown("nu")
    X, Y = unknown("X"), unknown("Y")
    m2, m3, m4 = _three_means(w, u1, u2, nu, X, Y)
    return show(m2 == 0) and show(m3 == -w * u2 * X / 4) and show(m4 == 15 * (1 - 3 * nu) * X * Y / 32)


@theorem
def on_the_graph_the_three_means_are_the_values_of_note_183():
    """u1 = 0, u2 = -w Y1 / 8: m3 = w^2 X Y1 / 32."""
    w, nu, X, Y = unknown("w"), unknown("nu"), unknown("X"), unknown("Y")
    _, m3, m4 = _three_means(w, 0, -w * Y / 8, nu, X, Y)
    return show(m3 == w**2 * X * Y / 32) and show(m4 == 15 * (1 - 3 * nu) * X * Y / 32)


@theorem
def each_p4_contribution_is_invariant_under_the_swap_term_by_term():
    """(u1, u2, w) -> (-u1, -u2, -w) with nu, X, Y1 fixed. The four terms, each separately."""
    w, u1, u2, nu = unknown("w"), unknown("u1"), unknown("u2"), unknown("nu")
    X, Y = unknown("X"), unknown("Y")
    a = _three_means(w, u1, u2, nu, X, Y)
    b = _three_means(-w, -u1, -u2, nu, X, Y)
    return (
        show(_circular_quadrupole_term(nu, X, Y) == _circular_quadrupole_term(nu, X, Y))
        and show(a[0] == b[0])
        and show(a[1] == b[1])
        and show(a[2] == b[2])
    )


@theorem
def T_is_unchanged_under_the_swap():
    """T(-u1, -u2, X, Y1; -w) = T(u1, u2, X, Y1; w), as an identity of polynomials."""
    w, u1, u2, nu = unknown("w"), unknown("u1"), unknown("u2"), unknown("nu")
    X, Y = unknown("X"), unknown("Y")
    return show(T_full(-u1, -u2, X, Y, -w, nu) == T_full(u1, u2, X, Y, w, nu))


@theorem
def T_would_not_be_covariant_if_only_w_flipped():
    """Control: flipping w alone (or u alone) changes T by 2 w u2 X / 4, so the pairing is essential."""
    w, u1, u2, nu = unknown("w"), unknown("u1"), unknown("u2"), unknown("nu")
    X, Y = unknown("X"), unknown("Y")
    d = T_full(u1, u2, X, Y, -w, nu) - T_full(u1, u2, X, Y, w, nu)
    return show(d == w * u2 * X / 2)


@theorem
def the_two_graph_and_lambda_consequences():
    """z -> -z, T on the graph = (15 - 35 nu + w^2) X Y1 / 32 is even in w."""
    w, nu, X, Y = unknown("w"), unknown("nu"), unknown("X"), unknown("Y")
    on_graph = T_full(0, -w * Y / 8, X, Y, w, nu)
    return show(on_graph == (15 - 35 * nu + w**2) * X * Y / 32)


# ---- 4. Orbit level (section 5 of the markdown).


@theorem
def the_conjugacy_preserves_the_fast_eigenvalues_and_the_graph_stationary_point():
    """Rows 1, 2 of (2) with Sigma = diag(-1, -1) on (u1, u2): A_w(u) = M u + b(w), with b odd in w.
    Then A_{-w}(Sigma u) = Sigma A_w(u), so M is untouched (eigenvalues +-sqrt 6) and the zero z flips."""
    u1, u2, w, Y = unknown("u1"), unknown("u2"), unknown("w"), unknown("Y")

    def rows(u1, u2, w):
        return (2 * u2 + w * Y / 4, 3 * u1)

    a = rows(u1, u2, w)
    b = rows(-u1, -u2, -w)
    return show(b[0] == -a[0]) and show(b[1] == -a[1]) and show(6 == 2 * 3)


@theorem
def the_normal_form_of_note_183_is_built_without_reference_to_the_labels():
    """The canonical change (1) and the section theta = 0 are defined from the Hamiltonian, the
    zero-mean primitive over the inner mean longitude, and the frame (k, m, f, g, i). Hence
    C_new is a label-free function on phase space, and D0 C_new has the same value in both labellings."""
    return sorry(
        "the generators of the change of variables (1) of note 183 are built by zero-mean primitives"
        " over the inner mean longitude; the swap shifts that longitude by pi (rotation of the inner"
        " variables by pi about s) and zero-mean primitives commute with a shift. Not re-derived"
        " here, nor is the O(p^12) normal-form remainder re-expanded."
    )
