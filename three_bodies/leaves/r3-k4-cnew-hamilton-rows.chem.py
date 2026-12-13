"""Lemma r3-k4-cnew-hamilton-rows: the label swap is a symplectic involution that commutes
with the flow, so rows 1 to 4 of (2) of note 183 are covariant, frame term included.

Claim. Let S(q, u, Y, V) = (-q, -u, Y, V) on the full phase space. Then S is symplectic,
S fixes J = q x u, h = Y x V and so the frame (k, m, c, f, g, i, x, y, X, Y1), and sends
the Kepler eccentricity vector b to -b. With the masses swapped (alpha <-> beta) the
Hamiltonian is H o S. On the inner reduced space (J, E) the induced map Sigma(J, E) = (J, -E)
is a Poisson involution that fixes both Casimirs on the leaf J.E = 0. The averaged
Hamiltonian is invariant under (Sigma, kappa -> -kappa). The frame generator omega.J is
invariant. So the flow, and with it rows 1 to 4, is covariant.

Joins made by reading, not checked here (see the markdown file):
N1 the generators of the canonical change of note 183 section 1 are the zero-mean primitives
   along the inner Kepler flow (so the change is natural for S),
N2 the form E = -1/(2 I^2) + rho B - Psi, with Psi the Newton potential of the third body
   on the two inner bodies at offsets (+beta q, -alpha q),
N3 the weights and time scale of the rows (J2, J3 of r2-g5-w-sign-derivation), inherited.
Everything else is exact arithmetic below.
"""

from chemlean import *

# ---- A tiny exact polynomial ring. A polynomial is {exponent tuple: coefficient}.

VARS = [
    "q1", "q2", "q3", "p1", "p2", "p3", "ri", "r",
    "J1", "J2", "J3", "E1", "E2", "E3",
    "GJ1", "GJ2", "GJ3", "GE1", "GE2", "GE3",
    "om1", "om2", "om3", "N1", "N2", "N3",
    "u1", "u2", "w", "Y", "d", "s", "al", "kap",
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


def vscale(a, k):
    return tuple(scale(c, k) for c in a)


def vec(prefix):
    return tuple(var(f"{prefix}{i}") for i in (1, 2, 3))


# ---- 1. The Kepler problem in (q, p), with ri = 1/|q| and the relations
# ----    r ri = 1,  q3^2 = r^2 - q1^2 - q2^2   (a Groebner basis: leading terms are coprime).

Q, P = vec("q"), vec("p")
RI = var("ri")


def reduce_rel(poly):
    """Normal form modulo r*ri = 1 and q3^2 = r^2 - q1^2 - q2^2."""
    i3, ir, iri = IDX["q3"], IDX["r"], IDX["ri"]
    work, out = dict(poly), {}
    while work:
        m, v = work.popitem()
        if m[i3] >= 2:
            n = list(m)
            n[i3] -= 2
            repl = sub(pw(var("r"), 2), add(pw(var("q1"), 2), pw(var("q2"), 2)))
            work = add(work, mul({tuple(n): v}, repl))
        elif m[ir] and m[iri]:
            k = min(m[ir], m[iri])
            n = list(m)
            n[ir] -= k
            n[iri] -= k
            work = add(work, {tuple(n): v})
        else:
            out[m] = out.get(m, 0) + v
    return _clean(out)


def dq(f, a):
    """d/dq_a with the chain rule through ri = 1/|q|."""
    return add(diff(f, f"q{a}"), mul(diff(f, "ri"), scale(mul(var(f"q{a}"), pw(RI, 3)), -1)))


def pb(f, g):
    """Canonical Poisson bracket, {q_a, p_b} = delta_ab."""
    terms = []
    for a in (1, 2, 3):
        terms.append(sub(mul(dq(f, a), diff(g, f"p{a}")), mul(diff(f, f"p{a}"), dq(g, a))))
    return reduce_rel(add(*terms))


JV = cross(Q, P)  # angular momentum
EV = vadd(cross(P, JV), vscale(tuple(mul(RI, c) for c in Q), -1))  # E = p x J - q/|q|
H0 = sub(scale(dot(P, P), 1 / 2), RI)
EPS = {(0, 1, 2): 1, (1, 2, 0): 1, (2, 0, 1): 1, (0, 2, 1): -1, (2, 1, 0): -1, (1, 0, 2): -1}


def _eps_comp(vector, i, j):
    """sum_k eps_ijk vector_k"""
    return add(*[scale(vector[k], s) for (a, b, k), s in EPS.items() if (a, b) == (i, j)])


def _all_pairs():
    return [(i, j) for i in range(3) for j in range(3)]


@theorem
def the_angular_momentum_brackets_are_the_so3_brackets():
    return all(show(pb(JV[i], JV[j]) == reduce_rel(_eps_comp(JV, i, j))) for i, j in _all_pairs())


@theorem
def the_angular_momentum_rotates_the_eccentricity_vector():
    """{J_i, E_j} = eps_ijk E_k."""
    return all(show(pb(JV[i], EV[j]) == reduce_rel(_eps_comp(EV, i, j))) for i, j in _all_pairs())


@theorem
def the_eccentricity_brackets_are_minus_two_H_times_J():
    """{E_i, E_j} = -2 H0 eps_ijk J_k. At H0 = -1/2 (a = 1) this is eps_ijk J_k."""
    m2h = scale(H0, -2)
    return all(
        show(pb(EV[i], EV[j]) == reduce_rel(mul(m2h, _eps_comp(JV, i, j)))) for i, j in _all_pairs()
    )


@theorem
def J_and_E_are_first_integrals_of_the_kepler_flow():
    return all(show(pb(c, H0) == {}) for c in JV + EV)


# ---- 2. The swap on the inner phase space: (q, p) -> (-q, -p).

SWAP_QP = {f"q{i}": scale(var(f"q{i}"), -1) for i in (1, 2, 3)} | {
    f"p{i}": scale(var(f"p{i}"), -1) for i in (1, 2, 3)
}  # ri and r are functions of q^2, so they are fixed.


@theorem
def the_swap_is_a_symplectic_involution():
    """Its coordinate functions have the canonical brackets, and S o S = id."""
    qs = [scale(var(f"q{i}"), -1) for i in (1, 2, 3)]
    ps = [scale(var(f"p{i}"), -1) for i in (1, 2, 3)]
    ok = True
    for a in range(3):
        for b in range(3):
            ok = ok and show(pb(qs[a], ps[b]) == (const(1) if a == b else {}))
            ok = ok and show(pb(qs[a], qs[b]) == {}) and show(pb(ps[a], ps[b]) == {})
    twice = {k: subs(v, SWAP_QP) for k, v in SWAP_QP.items()}
    return ok and show(all(twice[k] == var(k) for k in twice))


@theorem
def the_swap_fixes_J_negates_E_and_fixes_the_kepler_hamiltonian():
    """J o S = J, E o S = -E, H0 o S = H0, so S maps Kepler orbits to Kepler orbits."""
    return (
        all(show(reduce_rel(subs(JV[i], SWAP_QP)) == reduce_rel(JV[i])) for i in range(3))
        and all(show(reduce_rel(subs(EV[i], SWAP_QP)) == reduce_rel(scale(EV[i], -1))) for i in range(3))
        and show(reduce_rel(subs(H0, SWAP_QP)) == reduce_rel(H0))
    )


# ---- 3. The reduced space. Lie-Poisson brackets of (J, E) at a = 1, and the map
# ----    Sigma(J, E) = (J, -E).

JL, EL = vec("J"), vec("E")
COORD = [f"J{i}" for i in (1, 2, 3)] + [f"E{i}" for i in (1, 2, 3)]


def lp_table(a, b):
    """{a, b} for coordinate names, a = 1."""
    ka, ia = a[0], int(a[1]) - 1
    kb, ib = b[0], int(b[1]) - 1
    if ka == "J" and kb == "J":
        return _eps_comp(JL, ia, ib)
    if ka == "J" and kb == "E":
        return _eps_comp(EL, ia, ib)
    if ka == "E" and kb == "J":
        return _eps_comp(EL, ia, ib)
    return _eps_comp(JL, ia, ib)


def lp(f, g):
    terms = []
    for a in COORD:
        for b in COORD:
            terms.append(mul(diff(f, a), diff(g, b), lp_table(a, b)))
    return add(*terms)


SIGMA = {f"E{i}": scale(var(f"E{i}"), -1) for i in (1, 2, 3)}


@theorem
def the_lie_poisson_table_is_the_table_of_the_kepler_brackets_at_a_equal_one():
    """{J,J}, {J,E}, {E,J}, {E,E} as found in section 1 (the E,J entry is the antisymmetric partner)."""
    ok = True
    for i in range(3):
        for j in range(3):
            ok = ok and show(lp(JL[i], JL[j]) == _eps_comp(JL, i, j))
            ok = ok and show(lp(JL[i], EL[j]) == _eps_comp(EL, i, j))
            ok = ok and show(lp(EL[i], JL[j]) == _eps_comp(EL, i, j))
            ok = ok and show(lp(EL[i], EL[j]) == _eps_comp(JL, i, j))
    return ok


@theorem
def sigma_is_a_poisson_involution_of_the_lie_poisson_space():
    """{f o Sigma, g o Sigma} = {f, g} o Sigma on all coordinate pairs, hence on all functions."""
    ok = True
    for a in COORD:
        for b in COORD:
            fa, fb = subs(var(a), SIGMA), subs(var(b), SIGMA)
            ok = ok and show(lp(fa, fb) == subs(lp(var(a), var(b)), SIGMA))
    twice = [subs(subs(var(a), SIGMA), SIGMA) for a in COORD]
    return ok and show(all(twice[k] == var(COORD[k]) for k in range(6)))


C1 = dot(JL, EL)
C2 = add(dot(JL, JL), dot(EL, EL))


@theorem
def the_casimirs_are_J_dot_E_and_J2_plus_E2_and_sigma_keeps_the_leaf():
    """Both have zero brackets with every coordinate. Sigma fixes C2 and flips C1,
    so it maps the leaf C1 = 0, C2 = 1 (the Kepler orbits at a = 1) to itself."""
    return (
        all(show(lp(c, var(a)) == {}) for c in (C1, C2) for a in COORD)
        and show(subs(C2, SIGMA) == C2)
        and show(subs(C1, SIGMA) == scale(C1, -1))
    )


# ---- 4. The flow of an averaged Hamiltonian: row formulas from the brackets (this is J1).
# ----    G = grad of F in (J, E). dX/dt = {X, H0 - F} = -{X, F} for X in (J, E).

GJ, GE = vec("GJ"), vec("GE")


def lp_flow(x):
    """-{x, F} for a generic F with gradient symbols GJ, GE."""
    terms = []
    for c in COORD:
        g = GJ[int(c[1]) - 1] if c[0] == "J" else GE[int(c[1]) - 1]
        terms.append(mul(lp(var(x), var(c)), g))
    return scale(add(*terms), -1)


@theorem
def the_secular_flow_is_the_vector_formula_of_the_earlier_leaf():
    """dE/dt = E x grad_J F + J x grad_E F,  dJ/dt = J x grad_J F + E x grad_E F."""
    dE = vadd(cross(EL, GJ), cross(JL, GE))
    dJ = vadd(cross(JL, GJ), cross(EL, GE))
    return all(show(lp_flow(f"E{i + 1}") == dE[i]) for i in range(3)) and all(
        show(lp_flow(f"J{i + 1}") == dJ[i]) for i in range(3)
    )


# ---- 5. Covariance of the flow. If F o Sigma = F then G_J o Sigma = G_J, G_E o Sigma = -G_E,
# ----    and the vector field is Sigma-related to itself.

NEG_GE = {f"GE{i}": scale(var(f"GE{i}"), -1) for i in (1, 2, 3)}
DE = vadd(cross(EL, GJ), cross(JL, GE))
DJ = vadd(cross(JL, GJ), cross(EL, GE))


@theorem
def the_flow_of_a_sigma_invariant_hamiltonian_is_sigma_related_to_itself():
    """Field at Sigma(z) with the transformed gradient equals Sigma_* of the field at z."""
    at_sigma = {**SIGMA, **NEG_GE}
    return all(show(subs(DE[i], at_sigma) == scale(DE[i], -1)) for i in range(3)) and all(
        show(subs(DJ[i], at_sigma) == DJ[i]) for i in range(3)
    )


OM = vec("om")
FRAME_E = cross(OM, EL)  # the frame term: the flow of omega . J rotates J and E alike
FRAME_J = cross(OM, JL)


@theorem
def the_frame_rotation_is_the_flow_of_minus_omega_dot_J_and_is_sigma_invariant():
    """The flow of F = -omega.J (the frame term enters H with this sign) is (omega x J, omega x E);
    omega depends on (s, h) only."""
    f = scale(dot(OM, JL), -1)
    gj = {f"GJ{i + 1}": scale(OM[i], -1) for i in range(3)} | {f"GE{i + 1}": const(0) for i in range(3)}
    eq = all(show(subs(DE[i], gj) == FRAME_E[i]) for i in range(3)) and all(
        show(subs(DJ[i], gj) == FRAME_J[i]) for i in range(3)
    )
    return eq and show(subs(f, SIGMA) == f) and all(
        show(subs(FRAME_E[i], SIGMA) == scale(FRAME_E[i], -1)) for i in range(3)
    )


# ---- 6. The mass factors and the multipole parity (exact, n <= 12).


def c_n(n, alpha):
    beta = sub(const(1), alpha)
    return add(mul(alpha, pw(beta, n)), mul(beta, pw(scale(alpha, -1), n)))


@theorem
def the_mass_factors_change_by_minus_one_to_the_n_when_alpha_and_beta_are_swapped():
    al = var("al")
    swapped = sub(const(1), al)
    return all(
        show(c_n(n, swapped) == scale(c_n(n, al), (-1) ** n)) for n in range(0, 13)
    )


def h_n(n):
    """|q|^n P_n(d/|q|) as a polynomial in d = q.N and s = |q|^2."""
    h = [const(1), var("d")]
    for k in range(2, n + 1):
        h.append(
            scale(sub(scale(mul(var("d"), h[k - 1]), 2 * k - 1), scale(mul(var("s"), h[k - 2]), k - 1)), 1 / k)
        )
    return h[n]


@theorem
def the_multipole_polynomials_have_the_parity_of_n_under_q_to_minus_q():
    """q -> -q sends d to -d and fixes s = |q|^2."""
    neg = {"d": scale(var("d"), -1)}
    return all(show(subs(h_n(n), neg) == scale(h_n(n), (-1) ** n)) for n in range(0, 13))


@theorem
def the_swapped_potential_term_equals_the_old_one_at_minus_q():
    """c_n(beta, alpha) h_n(-d, s) = c_n(alpha, beta) h_n(d, s): the n-th term of Psi."""
    al = var("al")
    neg = {"d": scale(var("d"), -1)}
    return all(
        show(mul(c_n(n, sub(const(1), al)), subs(h_n(n), neg)) == mul(c_n(n, al), h_n(n)))
        for n in range(0, 13)
    )


# ---- 7. The averaged Hamiltonian through the quartic: invariance of c2 A2 + c3 A3 + c4 A4.
# ----    A2, A3 are the exact and the O(E) formulas of r2-g5-w-sign-derivation. By the parity
# ----    argument of the markdown file the exact A_n has the parity of n in E.

NV3 = vec("N")


def a2(J, E, N):
    inner = add(sub(dot(J, J), pw(dot(J, N), 2)), scale(pw(dot(E, N), 2), 5))
    return add(scale(inner, 3 / 4), const(-1 / 2), scale(dot(E, E), -3 / 4))


def a3(J, E, N):
    return scale(mul(dot(E, N), sub(scale(pw(dot(J, N), 2), 5), dot(J, J))), 15 / 16)


@theorem
def the_second_and_third_averages_are_even_and_odd_in_E_so_the_potential_is_invariant():
    """c2 A2 + c3 A3 is unchanged by (E, c3) -> (-E, -c3), with c3 = kappa c2."""
    c2, c3 = var("al"), mul(var("kap"), var("al"))
    pot = add(mul(c2, a2(JL, EL, NV3)), mul(c3, a3(JL, EL, NV3)))
    swapped = subs(pot, {**SIGMA, "kap": scale(var("kap"), -1)})
    return show(swapped == pot)


# ---- 8. The rows of (2) in the frame (k, i, g): U and the rows (inherited from the earlier leaf,
# ----    where they are derived from the brackets above). Here only their covariance.

U1, U2, W_, Y1 = var("u1"), var("u2"), var("w"), var("Y")
U_POT = add(scale(mul(U1, U1), -3 / 2), mul(U2, U2), scale(mul(W_, Y1, U2), 1 / 4))
ROW1 = add(scale(U2, 2), scale(mul(W_, Y1), 1 / 4))
ROW2 = scale(U1, 3)
FLIP = {"u1": scale(U1, -1), "u2": scale(U2, -1), "w": scale(W_, -1)}


@theorem
def U_is_invariant_and_rows_one_and_two_are_odd_under_the_swap_of_b_and_w():
    return (
        show(subs(U_POT, FLIP) == U_POT)
        and show(subs(ROW1, FLIP) == scale(ROW1, -1))
        and show(subs(ROW2, FLIP) == scale(ROW2, -1))
    )


@theorem
def the_rows_are_the_hamilton_equations_of_U_for_the_constant_bracket_of_the_frame():
    """With b = p^2 (u1 i + u2 g), J = k, the bracket {E_i, E_g} = -J_k gives {u1, u2} = const,
    D0 u1 = dU/du2, D0 u2 = -dU/du1. ROW1, ROW2 and U_POT are typed in (inherited), not derived here; this only checks that they
    are Hamilton equations of U_POT and that {E3, E2} = -J1."""
    return show(ROW1 == diff(U_POT, "u2")) and show(ROW2 == scale(diff(U_POT, "u1"), -1)) and show(
        lp(var("E3"), var("E2")) == scale(var("J1"), -1)
    )


@theorem
def the_equilibrium_graph_z_is_minus_w_Y1_over_eight_and_flips_with_w():
    z = scale(mul(W_, Y1), -1 / 8)
    return show(subs(ROW1, {"u2": z}) == {}) and show(
        subs(z, {"w": scale(W_, -1)}) == scale(z, -1)
    )


# ---- 9. What is not shown.


@theorem
def the_canonical_change_of_note_183_is_natural_for_the_swap():
    """N1. S commutes with the inner Kepler flow and with the outer variables, and
    H(beta, alpha) o S = H(alpha, beta). If each generator is the zero-mean primitive along the inner
    Kepler flow of the oscillating part, uniqueness gives chi(beta,alpha) o S = chi(alpha,beta) at every stage."""
    return sorry(
        "the generators of note 183 section 1 are the zero-mean primitives (note 52) of the oscillating"
        " part along the inner Kepler flow, stage by stage; read from one sentence of the note, not"
        " checked; needed only for the p^12 and O(p^6) terms, not for the leading rows"
    )


@theorem
def the_hamiltonian_of_note_183_has_Psi_as_the_newton_potential_at_the_stated_offsets():
    """N2. E = -1/(2 I^2) + rho B - Psi, Psi = gamma (alpha/|Y - beta q| + beta/|Y + alpha q|), per the
    units of note 95 (not read here); the swap invariance of the rest of E is by inspection."""
    return sorry(
        "the form of E in note 183 (1) and the units of note 95 with Psi at the offsets (+beta q,"
        " -alpha q); read through note 183 and r2-g5-w-sign-derivation, note 95 not read"
    )


@theorem
def the_weights_and_time_scale_of_the_rows_are_as_in_the_earlier_leaf():
    """N3. The circle weights W^(n-1), dt = Q^2 dtheta/(H W^2) and the scale 4/3 depend on the
    outer variables only, which S fixes. They are inherited from r2-g5-w-sign-derivation (J2, J3)."""
    return sorry(
        "J2 and J3 of r2-g5-w-sign-derivation: time weight, positive scale, and circle weights;"
        " label-free since S fixes the outer variables, but their derivation is not redone here"
    )
