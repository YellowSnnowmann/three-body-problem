"""Lemma h4-k4-cnew-row12-hamiltonian-derivation
(new-math). Rows 1 and 2 of (2) of note 183, derived from the Hamiltonian in the moving frame,
with the sign of the octupole term w corrected to match note 183. The second attempt combined note
183's frame with r2-g5-w-sign-derivation's kappa = -(alpha - beta); that kappa belongs to the
OPPOSITE relative coordinate q, so it must not be used here. This attempt fixes the sign (section
8), proves it exactly, and states the convention clash.

Third attempt derived the time-weight scale (section 9): the factor 4/3 of D0 and the absence of a
leftover K are exact.

Fourth attempt (this one) derives the two remaining read relations of the band (section 10), so that
they are no longer read from note 183: the scale relation H = sqrt(K)/p + O(p) (with Q = H^2/K =
1/p^2 + O(1)) and the tilt c = sigma p + p^2 v + O(p^3). Both use the definitions (L = s + rho h,
p = rho sqrt(K)/|L|, the C-definition and v = (C - sigma p)/p^2) together with the band hypotheses
(u1, u2, v bounded, I = 1+O(p^2), |b| = O(p^2)); they are not consequences of the definitions alone.
The exact cores (the quadratic in G = rho H, the root residual, the
c-identity) are machine-checked; the elementary asymptotics are S-root. The remaining unshown steps
are S-avg (a hand-proved averaging estimate), S-root (a hand-proved asymptotics), and S-freeze (the
O(p) frame and freezing terms, read from notes 183 and 101).

Claim. Let (J, E) be the inner angular momentum and the Kepler eccentricity vector at a = 1, so
that H_Kepler = -1/2. From {q, p} = 1 one gets the Lie-Poisson brackets
    {J_i, J_j} = eps_ijk J_k,  {J_i, E_j} = eps_ijk E_k,  {E_i, E_j} = eps_ijk J_k.
Let Psi be the orbit-averaged disturbing potential of the third body, a function of (J, E) at fixed
outer direction N. The chain rule then gives the secular flow
    dE/dt = E x grad_J Psi + J x grad_E Psi,    dJ/dt = J x grad_J Psi + E x grad_E Psi.
In the moving frame (f, g, i) of note 183 section 2, at c = 0 (k = m) with
    J = (1, 0, 0),  E = p^2 (0, u2, u1),  N = (x, y, 0),
the section-to-section increments of the fast pair (u1, u2), scaled by the time weight of J2,
have the leading values
    D0 u1 = 2 u2 + w Y1/4,   D0 u2 = 3 u1,    w = 5 kappa/4,  kappa = alpha - beta,
and the leading rows are the Hamilton equations of the one function
    U = -(3/2) u1^2 + u2^2 + (w Y1/4) u2
for a constant bracket on (u1, u2). The octupole contributes w Y1/4 to row 1 and nothing to row 2;
the E x grad_J and the frame-rotation terms are carried through and are not dropped.

The sign of kappa (fixed in this attempt). The octupole ratio is kappa = c_3/c_2 of the tidal
potential. Note 183 section 1 uses the units of note 95, in which q = position two minus position
one; there the multipole coefficients are
    c_n = alpha (-beta)^n + beta alpha^n.
    c_2 = nu (alpha+beta),   c_3 = nu (alpha-beta)(alpha+beta).
At alpha + beta = 1 the ratio is kappa = alpha - beta = delta, and w = 5 delta/4 when delta > 0.
This is the w = 5 delta/4 of note 183 section 1, of note 95 (w = 5 delta/4, e.g. w = 5/8 for masses
(3/4, 1/4)) and of note 101 section 1. The program proves it exactly (section 8). The second attempt
instead imported kappa = -(alpha - beta) from r2-g5-w-sign-derivation, which uses the OPPOSITE
relative coordinate q = position one minus position two; there c_3 = -nu (alpha-beta). The two
conventions differ by q -> -q, which flips the odd coefficient c_3 and flips <q^3 P3> too, so the
physical product c_3 <q^3 P3> is the same; but r2-g5's kappa may not be combined with THIS leaf's
<q^3 P3>, because this leaf's E = note 183's b = note 95's eccentricity vector. The program shows
c_3(note 95) + c_3(r2-g5) = 0 and kappa = alpha - beta (section 8).

The general-c frame (section 6). The first attempt's J = (l, 0, c) in (f, g, i) is WRONG. Note 183
gives f = (k - c m)/l, i = (m - c k)/l, and k = l f + c m with m = (c/l) f + (1/l) i, so the angular
momentum is
    J = k = (1/l, 0, c/l)   in (f, g, i),   equivalently J = (0, 0, 1) in the orthonormal (g, i, k).
In the orthonormal right-handed basis (g, i, k) one has E = p^2 (u2, u1, 0) and N = (y, -c x, l x).
The leading (E x grad_J + J x grad_E) flow there gives, exactly,
    D0 u1 = 2 u2 + w Y1/4 - c^2 (u2 + (25/16) kappa Y1),
    D0 u2 = 3 u1 + (55/16) kappa X c - 4 u1 c^2 - (75/16) kappa X c^3.
These are the SECULAR-flow (E x grad_J + J x grad_E) rows; the O(c) coefficient of row 2 is
contaminated at its own order by the O(p) frame-rotation term (part of S-freeze). The robust
statement is: the leading rows are the c = 0 rows for all c and the c-dependence is O(c).

Joins made by reading or by hand (named sorries at the end, section 7), not checked by the program:
  S-avg   the secular flow is the first-order orbit average of the exact flow (A{K, G} = {K, A G});
  S-freeze the O(p) remainder of freezing b over one circuit and of the moving frame. The frame
          rate is O(c) in secular units, and c = O(p) with nonzero leading coefficient sigma, so the
          frame contributes O(p) to D0 with leading coefficient -sigma and does not drop to O(p^3)
          at c = 0 (c is never zero on the band). Read from note 183 section 2 and note 101 (6).
  S-root  the elementary band asymptotics: the root of the C-quadratic, hence H = sqrt(K)/p + O(p),
          Q = 1/p^2 + O(1), and c = C + O(p^3).  Hand-proved in the markdown; the exact core is in
          section 10 (G-quadratic, root residual, c-identity), machine-checked.  The former reads
          S-j2 (H = sqrt(K)/p) and S-c (c = O(p)) are replaced by this derivation.
Everything else below is exact arithmetic in the symbols.

Sources, and what was read (see the markdown file for the full list): note 183 sections 1 to 4 read;
note 95 sections 1, 3 and 6 read (units, w = 5 delta/4, and the row signs via its (8)); note 101
sections 1 to 4 read (its (6) and w = 5 delta/4); r2-g5-w-sign-derivation sections 1 to 4 read (the
source of the wrong convention); r3-k4-cnew-hamilton-rows read (its section 3 is the {q, p} = 1
derivation repeated here). No outside paper. Nothing here rests on a source that was only quoted.
"""

from chemlean import *

# ---- A tiny exact polynomial ring. A polynomial is {exponent tuple: coefficient}.

VARS = [
    "q1", "q2", "q3", "p1", "p2", "p3", "ri", "r",
    "J1", "J2", "J3", "E1", "E2", "E3",
    "GJ1", "GJ2", "GJ3", "GE1", "GE2", "GE3",
    "N1", "N2", "N3", "u1", "u2", "p", "w", "Y", "X", "x", "y", "kap", "l",
    "e", "s", "c", "t", "n1", "n2", "n3", "al", "be",
    "H", "Q", "sk", "gam", "a0",
    "rho", "Km", "Cap", "Gv", "sig", "vv", "ssl", "s2", "bb", "pinv", "L2", "h1",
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
                m = tuple(i + j for i, j in zip(m1, m2, strict=False))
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


def grad(poly, names):
    return tuple(diff(poly, n) for n in names)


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
    i = IDX[name]
    return min((m[i] for m in poly), default=0)


def mono(**powers):
    """The exponent tuple with the given variables to the given powers."""
    exps = [0] * NV
    for name, power in powers.items():
        exps[IDX[name]] = power
    return tuple(exps)


def _mono_div(m, key):
    """m / key as an exponent tuple, or None if key does not divide m."""
    out = list(m)
    for i, e in enumerate(key):
        if e > m[i]:
            return None
        out[i] = m[i] - e
    return tuple(out)


def rewrite(poly, rules, guard=20000):
    """Reduce a polynomial by monomial rules (keymono -> rhs_poly). Every rule here lowers
    total degree, so the loop terminates; the guard is a belt-and-braces stop."""
    result = _clean(dict(poly))
    done = 0
    while done < guard:
        done += 1
        hit = None
        for m in list(result):
            v = result[m]
            for key, rhs in rules:
                q = _mono_div(m, key)
                if q is None:
                    continue
                # require total degree to strictly fall, so this cannot loop
                if sum(m) <= max((sum(mm) for mm in mul({q: v}, rhs)), default=0):
                    continue
                hit = (m, q, rhs)
                break
            if hit:
                break
        if not hit:
            return _clean(result)
        m, q, rhs = hit
        v = result.pop(m)
        result = _clean(add(result, mul({q: v}, rhs)))
    return _clean(result)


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


def reduce_square(poly, name, replacement):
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


# =====================================================================================
# 1. The brackets of (J, E) from {q, p} = 1.  (This is r3-k4-cnew-hamilton-rows section 3,
#    repeated so this leaf stands alone.)
# =====================================================================================

Q = tuple(var(f"q{i}") for i in (1, 2, 3))
P = tuple(var(f"p{i}") for i in (1, 2, 3))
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
EV = vadd(cross(P, JV), tuple(scale(mul(RI, Q[i]), -1) for i in range(3)))  # E = p x J - q/|q|
H0 = sub(scale(dot(P, P), 1 / 2), RI)
EPS = {(0, 1, 2): 1, (1, 2, 0): 1, (2, 0, 1): 1, (0, 2, 1): -1, (2, 1, 0): -1, (1, 0, 2): -1}


def _eps_comp(vector, i, j):
    return add(*[scale(vector[k], s) for (a, b, k), s in EPS.items() if (a, b) == (i, j)])


def _all_pairs():
    return [(i, j) for i in range(3) for j in range(3)]


@theorem
def the_J_brackets_are_the_so3_brackets():
    """{J_i, J_j} = eps_ijk J_k, from {q, p} = 1."""
    return all(show(pb(JV[i], JV[j]) == reduce_rel(_eps_comp(JV, i, j))) for i, j in _all_pairs())


@theorem
def the_J_E_brackets_are_the_so3_brackets():
    """{J_i, E_j} = eps_ijk E_k, from {q, p} = 1."""
    return all(show(pb(JV[i], EV[j]) == reduce_rel(_eps_comp(EV, i, j))) for i, j in _all_pairs())


@theorem
def the_E_brackets_are_minus_two_H_times_J():
    """{E_i, E_j} = -2 H0 eps_ijk J_k. At H0 = -1/2 (a = 1) this is eps_ijk J_k."""
    m2h = scale(H0, -2)
    return all(
        show(pb(EV[i], EV[j]) == reduce_rel(mul(m2h, _eps_comp(JV, i, j)))) for i, j in _all_pairs()
    )


# ---- The reduced table, at a = 1.  sigma(J, E) = (J, -E) later.

JL = tuple(var(f"J{i}") for i in (1, 2, 3))
EL = tuple(var(f"E{i}") for i in (1, 2, 3))
COORD = [f"J{i}" for i in (1, 2, 3)] + [f"E{i}" for i in (1, 2, 3)]


def lp_table(a, b):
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


@theorem
def the_reduced_table_is_the_kepler_table_at_a_equal_one():
    """The four blocks, matching section 1 at H0 = -1/2."""
    ok = True
    for i in range(3):
        for j in range(3):
            ok = ok and show(lp(JL[i], JL[j]) == _eps_comp(JL, i, j))
            ok = ok and show(lp(JL[i], EL[j]) == _eps_comp(EL, i, j))
            ok = ok and show(lp(EL[i], JL[j]) == _eps_comp(EL, i, j))
            ok = ok and show(lp(EL[i], EL[j]) == _eps_comp(JL, i, j))
    return ok


# =====================================================================================
# 2. The secular flow from the chain rule.  F = A Psi has gradients G_J, G_E.
#    dX/dt = -{X, F}.  This is the identity r3-k4 section 3 shows as J1.
# =====================================================================================

GJ = tuple(var(f"GJ{i}") for i in (1, 2, 3))
GE = tuple(var(f"GE{i}") for i in (1, 2, 3))


def lp_flow(x):
    """-{x, F} for the generic F with gradient symbols GJ, GE."""
    terms = []
    for c in COORD:
        g = GJ[int(c[1]) - 1] if c[0] == "J" else GE[int(c[1]) - 1]
        terms.append(mul(lp(var(x), var(c)), g))
    return scale(add(*terms), -1)


DE = vadd(cross(EL, GJ), cross(JL, GE))
DJ = vadd(cross(JL, GJ), cross(EL, GE))


@theorem
def the_secular_flow_is_the_vector_formula_of_the_earlier_leaf():
    """dE/dt = E x grad_J F + J x grad_E F, dJ/dt = J x grad_J F + E x grad_E F.  This is J1,
    now an identity of the chain rule and the table of section 1."""
    return all(show(lp_flow(f"E{i + 1}") == DE[i]) for i in range(3)) and all(
        show(lp_flow(f"J{i + 1}") == DJ[i]) for i in range(3)
    )


# =====================================================================================
# 3. The averaged potential as a function of (J, E), and its two contributions.
#    Psi_2 = <q^2 P2> quadrupole, Psi_3 = <q^3 P3> octupole, at |J| = 1 - E^2/2 to the orders used.
# =====================================================================================


def psi2(J, E, N):
    """<q^2 P2> = (3/4)[J^2 - (J.N)^2 + 5 (E.N)^2] - 1/2 - (3/4) E^2.  Exact in e."""
    inner = add(sub(dot(J, J), pw(dot(J, N), 2)), scale(pw(dot(E, N), 2), 5))
    return add(scale(inner, 3 / 4), const(-1 / 2), scale(dot(E, E), -3 / 4))


def psi3(J, E, N):
    """<q^3 P3> = (15/16) (E.N) (5 (J.N)^2 - J^2).  Linear part in E."""
    return scale(mul(dot(E, N), sub(scale(pw(dot(J, N), 2), 5), dot(J, J))), 15 / 16)


NV3 = (var("N1"), var("N2"), var("N3"))
PSI2 = psi2(JL, EL, NV3)
PSI3 = psi3(JL, EL, NV3)

# Frame of note 183 section 2 at c = 0: J = (1, 0, 0), E = p^2 (0, u2, u1), N = (x, y, 0).
FRAME = {
    "J1": const(1), "J2": const(0), "J3": const(0),
    "E1": const(0), "E2": mul(pw(var("p"), 2), var("u2")), "E3": mul(pw(var("p"), 2), var("u1")),
    "N1": var("x"), "N2": var("y"), "N3": const(0),
}  # fmt: skip
W = add(const(1), mul(var("X"), var("x")), mul(var("Y"), var("y")))
P2, KAP = pw(var("p"), 2), var("kap")


def _frame(vec):
    return tuple(subs(c, FRAME) for c in vec)


def _frame_in(vec, fr):
    return tuple(subs(c, fr) for c in vec)


def _flow(psi):
    """The full flow dE/dt = E x grad_J psi + J x grad_E psi, in symbols."""
    gj = grad(psi, [f"J{i}" for i in (1, 2, 3)])
    ge = grad(psi, [f"E{i}" for i in (1, 2, 3)])
    return vadd(cross(EL, gj), cross(JL, ge))


def _flow_J(psi):
    """Only the J x grad_E part."""
    return cross(JL, grad(psi, [f"E{i}" for i in (1, 2, 3)]))


def _flow_E(psi):
    """Only the E x grad_J part."""
    return cross(EL, grad(psi, [f"J{i}" for i in (1, 2, 3)]))


F2 = _frame(_flow(PSI2))
F3 = _frame(_flow(PSI3))
F2_J = _frame(_flow_J(PSI2))
F2_E = _frame(_flow_E(PSI2))
F3_J = _frame(_flow_J(PSI3))
F3_E = _frame(_flow_E(PSI3))

W_NOTE = scale(KAP, 5 / 4)  # w = 5 kappa / 4, kappa = alpha - beta (section 8), w = 5 delta / 4
U1, U2, XX, YY = var("u1"), var("u2"), var("X"), var("Y")


def _row(flow3, flow2, i):
    """(4/3) [ mean(W F2_i) + kappa p^2 mean(W^2 F3_i) ] for component i."""
    return add(
        circle_mean(mul(W, flow2[i])),
        mul(KAP, P2, circle_mean(mul(W, W, flow3[i]))),
    )


ROW_U1 = scale(coeff(_row(F3, F2, 2), "p", 2), 4 / 3)  # E3 = p^2 u1 : the i component
ROW_U2 = scale(coeff(_row(F3, F2, 1), "p", 2), 4 / 3)  # E2 = p^2 u2 : the g component
ROW_X = scale(coeff(_row(F3, F2, 0), "p", 2), 4 / 3)  # E1 : the k component (frame term)


@theorem
def the_first_row_is_two_u2_plus_w_Y1_over_four():
    expected = add(scale(U2, 2), scale(mul(W_NOTE, YY), 1 / 4))
    return show(expected == ROW_U1)


@theorem
def the_second_row_is_three_u1():
    return show(scale(U1, 3) == ROW_U2)


@theorem
def the_component_along_k_has_zero_mean_at_this_order():
    """The frame term: E stays perpendicular to J, and k moves at order p. Its leading mean is 0."""
    return show(ROW_X == {})


# =====================================================================================
# 4. The E x grad_J and frame terms, carried through (not dropped).
# =====================================================================================

ROW_U1_J = scale(coeff(_row(F3_J, F2_J, 2), "p", 2), 4 / 3)  # row 1, J x grad_E part only
ROW_U1_E = scale(coeff(_row(F3_E, F2_E, 2), "p", 2), 4 / 3)  # row 1, E x grad_J part only
ROW_U2_J = scale(coeff(_row(F3_J, F2_J, 1), "p", 2), 4 / 3)
ROW_U2_E = scale(coeff(_row(F3_E, F2_E, 1), "p", 2), 4 / 3)


@theorem
def the_two_parts_of_the_flow_sum_to_the_rows():
    """Row 1 and row 2 are the sums of their J x grad_E and E x grad_J parts, exactly."""
    return show(add(ROW_U1_J, ROW_U1_E) == ROW_U1) and show(add(ROW_U2_J, ROW_U2_E) == ROW_U2)


@theorem
def the_J_cross_grad_E_part_of_row_1_is_three_u2_plus_w_Y1_over_four():
    """J x grad_E alone would give 3 u2, not 2 u2."""
    expected = add(scale(U2, 3), scale(mul(W_NOTE, YY), 1 / 4))
    return show(expected == ROW_U1_J)


@theorem
def the_E_cross_grad_J_part_of_row_1_is_minus_u2():
    """The quadrupole E x grad_J term is minus u2, at the same order as the J x grad_E part;
    the octupole E x grad_J part is two orders smaller and is inside the O(p) remainder."""
    return show(scale(U2, -1) == ROW_U1_E)


@theorem
def the_J_cross_grad_E_part_of_row_2_is_two_u1_and_the_E_cross_grad_J_part_is_u1():
    """Row 2 is 2 u1 + 1 u1 = 3 u1."""
    return show(scale(U1, 2) == ROW_U2_J) and show(ROW_U2_E == U1)


@theorem
def the_octupole_E_cross_grad_J_part_is_two_orders_smaller():
    """d/dk acts on Psi_3 only through the factor (5 (k.N)^2 - 1); the derivative falls on that
    factor, so the octupole E x grad_J part enters dE at p^4. It is inside the O(p) remainder.
    All three components are checked (the u1 row uses component 2, the u2 row component 1 at
    c = 0, and component 0 in the general-c frame of section 6)."""
    return all(show(min_power(F3_E[i], "p") >= 2) for i in range(3))


@theorem
def the_E_cross_grad_J_part_is_not_negligible_in_the_leading_rows():
    """It carries the same order p^0 as the J x grad_E part. Row 1 without it would be 3 u2,
    not 2 u2 (the quadrupole part). It does not put a u1 into row 1 or a u2 into row 2."""
    return (
        show(ROW_U1_E != {})
        and show(ROW_U2_E != {})
        and show(add(ROW_U1_J, ROW_U1_E) != ROW_U1_J)
        and show(add(ROW_U2_J, ROW_U2_E) != ROW_U2_J)
    )


@theorem
def the_leading_rows_are_bilinear_in_the_right_variables():
    """The E x grad_J and frame terms do not introduce a u1 into row 1 or a u2 into row 2:
    row 1 is free of u1, row 2 is free of u2, to this order."""
    return show(diff(ROW_U1, "u1") == {}) and show(diff(ROW_U2, "u2") == {})


# =====================================================================================
# 5. One potential U for both rows, and the equilibrium graph.
# =====================================================================================


def _restrict(psi):
    """J = (1, 0, 0), then J1^2 = 1 - E^2 (a = 1)."""
    out = subs(psi, {k: v for k, v in FRAME.items() if k != "J1"})
    e2 = mul(pw(var("p"), 4), add(mul(U1, U1), mul(U2, U2)))
    return reduce_square(out, "J1", sub(const(1), e2))


PSI2_R, PSI3_R = _restrict(PSI2), _restrict(PSI3)
POT = scale(
    coeff(
        add(circle_mean(mul(W, PSI2_R)), mul(KAP, P2, circle_mean(mul(W, W, PSI3_R)))),
        "p",
        4,
    ),
    4 / 3,
)


@theorem
def the_averaged_potential_is_minus_three_halves_u1_squared_plus_u2_squared_plus_w_Y1_u2():
    expected = add(scale(mul(U1, U1), -3 / 2), mul(U2, U2), scale(mul(W_NOTE, YY, U2), 1 / 4))
    return show(expected == POT)


@theorem
def the_rows_are_the_hamilton_equations_of_the_one_potential_U():
    return show(diff(POT, "u2") == ROW_U1) and show(scale(diff(POT, "u1"), -1) == ROW_U2)


@theorem
def the_equilibrium_of_the_rows_is_u1_equal_zero_and_u2_equal_minus_w_Y1_over_eight():
    z = scale(mul(W_NOTE, YY), -1 / 8)
    return show(subs(ROW_U1, {"u2": z}) == {}) and show(subs(ROW_U2, {"u1": const(0)}) == {})


# =====================================================================================
# 6. General c: the corrected frame, and the exact leading rows.
# =====================================================================================
# Note 183 section 2: f = (k - c m)/l, i = (m - c k)/l, l = sqrt(1 - c^2), g = m x f.
# In the basis (f, g, i) the angular momentum is J = k = (1/l, 0, c/l), NOT (l, 0, c):
# k = l f + c m and m = (c/l) f + (1/l) i, so k = (1/l) f + (c/l) i.  The triple (f, g, i)
# is not orthonormal (f.i = -c); the orthonormal right-handed triple is (g, i, k), in which
# J = (0, 0, 1), E = p^2 (u2, u1, 0) and N = x f + y g = (y, -c x, l x).


def dot_fig(a, b):
    """Dot product of two (f, g, i)-component triples: f.f = g.g = i.i = 1, f.i = -c,
    f.g = g.i = 0."""
    cross_term = mul(add(mul(a[0], b[2]), mul(a[2], b[0])), var("c"))
    return add(mul(a[0], b[0]), mul(a[1], b[1]), mul(a[2], b[2]), scale(cross_term, -1))


K_PREV = (var("l"), const(0), var("c"))  # the earlier attempt's claim: J = (l, 0, c) in (f, g, i)
LK = (const(1), const(0), var("c"))  # l * k, with k = (1/l, 0, c/l) in (f, g, i)


@theorem
def the_previously_stated_frame_l_zero_c_is_not_a_unit_vector():
    """J = (l, 0, c) in (f, g, i) is not the angular momentum: |J|^2 = 1 - 2 l c^2, not 1.
    The correct frame is J = k = (1/l, 0, c/l)."""
    sq = reduce_square(dot_fig(K_PREV, K_PREV), "l", sub(const(1), pw(var("c"), 2)))
    return show(sq != const(1)) and show(
        sub(sq, const(1)) == scale(mul(var("l"), pw(var("c"), 2)), -2)
    )


@theorem
def the_correct_general_c_frame_is_a_unit_vector():
    """k = (1/l, 0, c/l) in (f, g, i).  Scaled by l, l k = (1, 0, c) has |l k|^2 = l^2,
    so |k| = 1."""
    sq = reduce_square(dot_fig(LK, LK), "l", sub(const(1), pw(var("c"), 2)))
    return show(sq == sub(const(1), pw(var("c"), 2)))


def frame_gen():
    """The orthonormal right-handed basis (g, i, k): J = (0, 0, 1), E = p^2 (u2, u1, 0),
    N = (y, -c x, l x)."""
    return {
        "J1": const(0), "J2": const(0), "J3": const(1),
        "E1": mul(P2, U2), "E2": mul(P2, U1), "E3": const(0),
        "N1": var("y"), "N2": scale(mul(var("c"), var("x")), -1), "N3": mul(var("l"), var("x")),
    }  # fmt: skip


@theorem
def the_outer_normal_in_the_general_c_frame_is_unit():
    """N = x f + y g = (y, -c x, l x) in (g, i, k); |N|^2 = y^2 + (c^2 + l^2) x^2 = y^2 + x^2."""
    nvec = (var("y"), scale(mul(var("c"), var("x")), -1), mul(var("l"), var("x")))
    sq = reduce_square(dot(nvec, nvec), "l", sub(const(1), pw(var("c"), 2)))
    return show(sq == add(pw(var("y"), 2), pw(var("x"), 2)))


@theorem
def the_general_c_frame_has_J_perpendicular_to_E():
    """J = (0, 0, 1), E = p^2 (u2, u1, 0): J.E = 0 and |J| = 1, in the orthonormal basis."""
    fr = frame_gen()
    jv = tuple(subs(var(f"J{i}"), fr) for i in (1, 2, 3))
    ev = tuple(subs(var(f"E{i}"), fr) for i in (1, 2, 3))
    return show(dot(jv, ev) == {}) and show(dot(jv, jv) == const(1))


FRAME_GEN = frame_gen()
FG2 = _frame_in(_flow(PSI2), FRAME_GEN)
FG3 = _frame_in(_flow(PSI3), FRAME_GEN)
GEN_ROW1 = reduce_square(
    scale(coeff(_row(FG3, FG2, 1), "p", 2), 4 / 3), "l", sub(const(1), pw(var("c"), 2))
)  # u1 = E2/p^2, the i component
GEN_ROW2 = reduce_square(
    scale(coeff(_row(FG3, FG2, 0), "p", 2), 4 / 3), "l", sub(const(1), pw(var("c"), 2))
)  # u2 = E1/p^2, the g component


@theorem
def the_general_c_row1_is_the_c_zero_row_plus_order_c_squared():
    """D0 u1 at general c = (2 u2 + w Y1/4) - c^2 (u2 + (25/16) kappa Y1): the correction is
    O(c^2)."""
    correction = add(mul(pw(var("c"), 2), U2), scale(mul(pw(var("c"), 2), KAP, YY), 25 / 16))
    return show(sub(ROW_U1, correction) == GEN_ROW1)


@theorem
def the_general_c_row2_is_the_c_zero_row_plus_a_linear_c_term():
    """D0 u2 at general c = 3 u1 + (55/16) kappa X c - 4 u1 c^2 - (75/16) kappa X c^3: the
    correction is O(c)."""
    correction = add(
        scale(mul(KAP, XX, var("c")), 55 / 16),
        scale(mul(U1, pw(var("c"), 2)), -4),
        scale(mul(KAP, XX, pw(var("c"), 3)), -75 / 16),
    )
    return show(add(ROW_U2, correction) == GEN_ROW2)


@theorem
def the_general_c_correction_to_row1_starts_at_order_c_squared():
    diff = sub(GEN_ROW1, ROW_U1)
    return show(diff != {}) and show(min_power(diff, "c") == 2)


@theorem
def the_general_c_correction_to_row2_starts_at_order_c():
    diff = sub(GEN_ROW2, ROW_U2)
    return show(diff != {}) and show(min_power(diff, "c") == 1)


@theorem
def at_c_zero_the_general_c_rows_reduce_to_the_c_zero_rows():
    return show(subs(GEN_ROW1, {"c": const(0)}) == ROW_U1) and show(
        subs(GEN_ROW2, {"c": const(0)}) == ROW_U2
    )


# =====================================================================================
# 7. The steps that are not shown.
# =====================================================================================


@theorem
def the_secular_flow_is_the_first_order_orbit_average_of_the_exact_flow():
    """S-avg. A{K, G} = {K, A G} for a first integral K and the orbit average A along the inner
    Kepler flow: K generates a symmetry commuting with phi_t.  A complete hand proof of the
    first-order averaging estimate is in the markdown (section 'S-avg'); the program cannot
    check it, so it stays a named sorry here."""
    return sorry(
        "S-avg: the secular equation is the first-order orbit average of the exact equation; the"
        " identity A{K, G} = {K, A G} holds for a first integral K, by averaging {K, G o phi_t} ="
        " {K, G} o phi_t over one period.  Hand-proved in the markdown; not machine-checked here"
    )


@theorem
def the_O_p_remainder_of_freezing_b_and_of_the_moving_frame_is_as_stated():
    """S-freeze.  Two analytic remainders of rows 1 and 2.  (i) Freezing b: over one circuit the
    averaged b varies by O(p^5) (note 101 section 3); with the coefficient O(p^-2) of b in the row
    this costs O(p^3) in the scaled rates (note 183 section 2), or O(p^5)/Delta = O(p^2) (note 101
    section 3).  (ii) The moving frame: the frame rotates at rate Omega = -2 a0 p^3 c W x^2 + O(p^6)
    per unit chi, i.e. at secular-unit rate -2 c W x^2 + O(p^3) = -c + O(p^3) (mean of W x^2 = 1/2).
    Since c = sigma p + O(p^3) with sigma > 0, this is -sigma p + O(p^3): O(p) with NONZERO leading
    coefficient -sigma, so E.(di/dtau)/p^2 = O(p).  It does NOT drop to O(p^3) at c = 0, since c is
    never zero on the band.  Both remainders are inside the O(p) of rows 1 and 2, and the frame term
    is the leading O(p).  Read from notes 183 and 101 (both read this session); the estimate is not
    exact algebra (the markdown gives the obstruction: the frame rate is set by the outer motion,
    not by the leading averaged potential U)."""
    return sorry(
        "S-freeze: freezing b over one circuit costs O(p^5) x O(p^-2) = O(p^3) in D0 (note 101"
        " section 3, note 183 section 2), and the moving frame contributes E.(di/dtau)/p^2 = O(p)"
        " (secular-unit frame rate -c + O(p^3) = -sigma p + O(p^3), O(p) with nonzero leading"
        " coefficient -sigma since c = sigma p + O(p^3) and sigma > 0; note 183 section 2, note 101"
        " section 4).  Both are the O(p) of rows 1 and 2, the frame term being the leading piece;"
        " the estimate is analytic, not exact algebra"
    )


@theorem
def the_band_asymptotics_give_the_scale_and_the_tilt():
    """S-root.  The elementary asymptotics of the band.  From the definitions alone (section 10):
    G = rho H solves the quadratic G^2 + 2 C G + 1 = rho^2 K/p^2 of the C-definition, with
    C = sigma p + p^2 v and v bounded; the positive root is G = rho sqrt(K)/p - (sigma +
    1/(2 rho sqrt(K))) p + O(p^2), so H = sqrt(K)/p + O(p) and Q = H^2/K = 1/p^2 + O(1).  With
    |s| = I sqrt(1-|b|^2) = 1 + O(p^2) this gives c - C = (1-|s|^2)/(2|s|G) + C(1-|s|)/|s| =
    O(p^2)/O(1/p) + O(p)O(p^2) = O(p^3), so c = C + O(p^3) = sigma p + p^2 v + O(p^3).  These are
    elementary expansions, not exact algebra, so chemlean cannot check them; the exact algebraic
    core is checked in section 10 (the root residual and the c-identity).  The band bounds
    (|b| = O(p^2), |v| bounded, I = 1 + O(p^2)) are the hypotheses of the row statement."""
    return sorry(
        "S-root: the elementary band asymptotics.  The root of the quadratic of the C-definition"
        " is G = rho sqrt(K)/p - (sigma + 1/(2 rho sqrt(K))) p + O(p^2) (root residual O(p),"
        " derivative 2G+2C = O(1/p)); hence H = sqrt(K)/p + O(p), Q = 1/p^2 + O(1), and (with"
        " |s| = 1+O(p^2)) c = C + O(p^3) = sigma p + p^2 v + O(p^3).  Hand-proved in the markdown"
        " (section 'S-root'); the exact core is machine-checked in section 10"
    )


# =====================================================================================
# 8. The mass factors: kappa = +(alpha - beta), not -(alpha - beta).
#    Note 183 section 1 uses the units of note 95, in which q = position two minus position one.
#    With mass fraction alpha at -beta q and mass fraction beta at +alpha q, the third body's
#    disturbing function is  Psi = lambda [ alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R ], and
#    the expansion 1/|Y + v| = (1/R) sum_n (-1)^n (|v|/R)^n P_n(v.N/|v|) gives the coefficients
#        c_n = alpha (-beta)^n + beta alpha^n.
#    In this convention c_2 = nu (alpha+beta) and c_3 = nu (alpha-beta)(alpha+beta); at
#    alpha+beta = 1, c_2 = nu and c_3 = nu (alpha-beta), so kappa = c_3/c_2 = alpha - beta.
#    r2-g5-w-sign-derivation uses the OPPOSITE q (q = position one minus position two), with
#    c_n = alpha beta^n + beta (-alpha)^n and c_3 = -nu (alpha-beta). The two odd coefficients are
#    exact negatives, so kappa flips sign. THIS leaf's E = note 183's b = note 95's eccentricity
#    vector, so this leaf must use kappa = alpha - beta; importing r2-g5's kappa is the sign error
#    corrected in this attempt.
# =====================================================================================

AL, BE = var("al"), var("be")
NU_MASS = mul(AL, BE)
DELTA_MASS = sub(AL, BE)
AB_SUM = add(AL, BE)

C2_95 = add(mul(AL, pw(BE, 2)), mul(BE, pw(AL, 2)))  # alpha beta^2 + beta alpha^2
C3_95 = add(scale(mul(AL, pw(BE, 3)), -1), mul(BE, pw(AL, 3)))  # -alpha beta^3 + beta alpha^3
C3_R2 = add(mul(AL, pw(BE, 3)), scale(mul(BE, pw(AL, 3)), -1))  # alpha beta^3 - beta alpha^3


@theorem
def the_octupole_ratio_in_the_note_95_convention_is_plus_alpha_minus_beta():
    """c_2 = nu (alpha+beta) and c_3 = nu (alpha-beta)(alpha+beta); at alpha+beta = 1 the ratio is
    kappa = c_3/c_2 = alpha - beta. This is the convention of notes 95, 101 and 183, in which
    q = position two minus position one."""
    return show(mul(NU_MASS, AB_SUM) == C2_95) and show(mul(NU_MASS, DELTA_MASS, AB_SUM) == C3_95)


@theorem
def the_r2_g5_convention_gives_the_opposite_octupole_sign():
    """r2-g5 uses q = position one minus position two, giving c_3 = -nu (alpha-beta)(alpha+beta).
    The two odd coefficients are exact negatives, c_3(note 95) + c_3(r2-g5) = 0, so r2-g5's
    kappa = -(alpha - beta) may not be combined with this leaf's <q^3 P3>."""
    return show(scale(mul(NU_MASS, DELTA_MASS, AB_SUM), -1) == C3_R2) and show(
        add(C3_95, C3_R2) == {}
    )


@theorem
def the_physical_value_of_w_is_five_alpha_minus_beta_over_four():
    """w = 5 kappa / 4 with kappa = alpha - beta, so w = 5 (alpha - beta) / 4 = 5 delta/4. At
    alpha = 3/4, beta = 1/4 this is w = 5/8, as in note 95 section 6."""
    return show(subs(W_NOTE, {"kap": DELTA_MASS}) == scale(DELTA_MASS, 5 / 4))


# =====================================================================================
# 9. S-timeweight resolved (third attempt): the time weight gives exactly the factor 4/3, with no
#    leftover K.
#    (Naming repair: this exact time-weight step was formerly labelled "S-j2" in this section, while
#    the markdown used "S-j2" for the scale relation H = sqrt(K)/p of section 10. They are different
#    steps; the time weight is called S-timeweight here.)
#    note 183 section 1: H = sqrt(K)/p (leading) and Q = H^2/K (so Q = 1/p^2);
#    note 101 section 2: a0 = 3 gamma/(4 sqrt K). A section increment divides a rate by
#    the tau-length Delta = 2 pi a0 p^3, and dt/dtau = (dtheta/dtau)(R^2/H) with
#    dtheta/dtau = 1/(a0 p^3) and 1/R^3 = W^3/Q^3. So the quadrupole flow F2 (the flow of
#    <q^2 P2>, a polynomial) enters D0 as
#        (1/(a0 p^3)) (1/p^2) (Q^2/(W^2 H)) gamma W^3/Q^3 F2 = gamma W F2 /(a0 p^5 H Q),
#    whose scalar prefactor is gamma/(a0 p^5 H Q) = gamma/(a0 p^2 (p^3 H Q)). Now p^3 H Q =
#    (H p)(p^2 Q) = sqrt(K) * 1, and a0 sqrt(K) = 3 gamma/4, so the prefactor is (4/3)/p^2
#    exactly. The p^-2 cancels the p^2 in the leading flow coefficient, leaving rows 1 and 2
#    with the factor 4/3 used in sections 3 to 5. No K survives: it cancels between
#    a0 = 3 gamma/(4 sqrt K) (a 1/sqrt(K) in a0) and 1/(H Q) (with Q = H^2/K).
# =====================================================================================


@theorem
def the_time_weight_gives_exactly_the_factor_four_thirds_with_no_leftover_K():
    """(4/3) a0 p^3 H Q = gamma, given H p = sqrt(K) (H = sqrt(K)/p), Q p^2 = 1
    (Q = H^2/K), and a0 sqrt(K) = 3 gamma/4 (a0 = 3 gamma/(4 sqrt K)). Hence the scalar
    prefactor gamma/(a0 p^5 H Q) of D0 equals (4/3)/p^2 exactly, so the rows carry the factor
    4/3 and no power of K."""
    H, Q, sk, gam, a0, pp = (var(n) for n in ["H", "Q", "sk", "gam", "a0", "p"])
    rules = [
        (mono(H=1, p=1), sk),  # H = sqrt(K)/p
        (mono(Q=1, p=2), const(1)),  # Q = 1/p^2
        (mono(a0=1, sk=1), scale(gam, 3 / 4)),  # a0 sqrt(K) = 3 gamma/4
    ]
    lhs = mul(const(4 / 3), a0, pw(pp, 3), H, Q)
    return show(rewrite(lhs, rules) == gam)


# =====================================================================================
# 10. S-j2 and S-c derived (this attempt): the scale relation H = sqrt(K)/p and the band
#     parameter c, from the definitions and the band only.  Nothing here is read from a note.
#
#     Definitions of note 183 sections 1 and 2, taken as the model:
#       L = s + rho h       (total spin = inner angular momentum + rho * outer),
#       G = rho H = rho |h|,   L2 = |L|^2 = rho^2 K/p^2   (this is p = rho sqrt(K)/|L|),
#       C = (L2 - 1 - G^2)/(2G)          (the section function C),
#       v = (C - sigma p)/p^2            (so C = sigma p + p^2 v exactly),
#       rho = gamma/(K nu), sigma = nu sqrt(K)/(2 gamma), K = 1 + gamma,
#       |s| = ssl, ssl^2 = s2 = I^2 (1 - |b|^2), with I = 1 + O(p^2) and |b| = p^2 (u1 i + u2 g).
#     Band hypotheses: u1, u2, v bounded (so |b| = O(p^2)); the root bound is S-root (above).
# =====================================================================================

RHO, KM = var("rho"), var("Km")
CAP, GV = var("Cap"), var("Gv")
SIG, VV = var("sig"), var("vv")
SSL, S2, BB = var("ssl"), var("s2"), var("bb")
PP, PINV = var("p"), var("pinv")
L2V, H1 = var("L2"), var("h1")

# |L|^2 = rho^2 K / p^2  (the definition of p).  pinv is 1/p, with the rule p * pinv = 1.
L2_EXPR = mul(pw(RHO, 2), KM, pw(PINV, 2))
QUAD = add(pw(GV, 2), mul(const(2), CAP, GV), const(1))  # the quadratic, equal to L2

DECOMP = [
    (mono(p=1, pinv=1), const(1)),  # p * (1/p) = 1
    (mono(sk=2), KM),  # sk = sqrt(K), so sk^2 = K
    (mono(rho=1, sk=1, bb=1), const(1 / 2)),  # bb = 1/(2 rho sk)
]


@theorem
def the_C_definition_is_the_quadratic_for_G():
    """With C = (|L|^2 - 1 - G^2)/(2G) and |L|^2 = rho^2 K/p^2, the C-definition is the
    quadratic G^2 + 2 C G + 1 = rho^2 K/p^2.  Here 2 G C = |L|^2 - 1 - G^2 is its cleared form."""
    two_gc = sub(sub(L2_EXPR, const(1)), pw(GV, 2))  # = 2 G C
    return show(add(pw(GV, 2), two_gc, const(1)) == L2_EXPR)


@theorem
def the_leading_root_solves_the_quadratic_to_order_p():
    """Let G* = rho sk/p - (sigma + bb) p with bb = 1/(2 rho sk), and C = sigma p + v p^2.  The
    residual G*^2 + 2 C G* + 1 - rho^2 K/p^2 equals, exactly,
        2 rho sk v p + (bb^2 - sigma^2) p^2 - 2 v (sigma + bb) p^3,
    which is O(p) with leading coefficient 2 rho sk v.  So the displayed root solves the
    quadratic to order p, and the O(p) forcing shifts the true root by O(p^2) because the
    derivative 2G + 2C is O(1/p) on the band.  Hence G = G* + O(p^2)."""
    gstar = sub(mul(RHO, var("sk"), PINV), mul(add(SIG, BB), PP))
    cap = add(mul(SIG, PP), mul(VV, pw(PP, 2)))
    residual = add(pw(gstar, 2), mul(const(2), cap, gstar), const(1), scale(L2_EXPR, -1))
    expected = add(
        mul(const(2), RHO, var("sk"), VV, PP),
        mul(sub(pw(BB, 2), pw(SIG, 2)), pw(PP, 2)),
        scale(mul(const(2), VV, add(SIG, BB), pw(PP, 3)), -1),
    )
    return show(rewrite(residual, DECOMP) == rewrite(expected, DECOMP))


@theorem
def the_scale_relation_gives_Q_equal_one_over_p_squared_to_order_one():
    """If H = sqrt(K)/p - h1 p + O(p^2), then H^2 - K/p^2 = -2 sqrt(K) h1 + h1^2 p^2, which is
    O(1); since K is bounded, Q = H^2/K = 1/p^2 + O(1)."""
    HH = sub(mul(var("sk"), PINV), mul(H1, PP))
    lhs = sub(pw(HH, 2), mul(pw(var("sk"), 2), pw(PINV, 2)))
    expected = add(scale(mul(var("sk"), H1), -2), mul(pw(H1, 2), pw(PP, 2)))
    return show(rewrite(lhs, DECOMP) == rewrite(expected, DECOMP))


@theorem
def the_band_parameter_c_equals_C_plus_two_small_terms():
    """c = s.h/(|s| H).  With L = s + rho h, 2 rho s.h = L2 - |s|^2 - G^2, so
    c = (L2 - s2 - G^2)/(2 ssl G).  Using the quadratic L2 = G^2 + 2 C G + 1 this is, exactly,
        c - C = (1 - s2)/(2 ssl G) + C (1 - ssl)/ssl.
    The cleared identity checked here is
        2 ssl G (c - C) = (1 - s2) + 2 G C (1 - ssl)  (the left side from c, the right from C),
    whose difference is L2 - G^2 - 1 - 2 G C, vanishing once L2 is put equal to the quadratic.
    With s2 = 1 + O(p^2), ssl = 1 + O(p^2), G = O(1/p) (S-root) and C = O(p), both terms are
    O(p^3), so c = C + O(p^3) = sigma p + p^2 v + O(p^3)."""
    lhs = sub(sub(sub(L2V, S2), pw(GV, 2)), mul(const(2), SSL, GV, CAP))
    rhs = add(sub(const(1), S2), mul(const(2), GV, CAP, sub(const(1), SSL)))
    core = sub(lhs, rhs)
    return show(subs(core, {"L2": QUAD}) == {})


@theorem
def the_new_identities_are_not_vacuous():
    """Controls.  (i) The root theorem: with bb = 0 (the naive root rho sk/p - sigma p) the residual
    is 1 + 2 rho sk v p - sigma^2 p^2 - 2 v sigma p^3, whose p^0 part is 1, not 0.  So the
    1/(2 rho sk) correction is needed; the root theorem is not vacuous.  (ii) The c-identity: the
    cleared core L2 - G^2 - 1 - 2 C G is NOT the zero polynomial before L2 is put equal to the
    quadratic, so the identity genuinely uses the quadratic."""
    gstar0 = sub(mul(RHO, var("sk"), PINV), mul(SIG, PP))
    cap = add(mul(SIG, PP), mul(VV, pw(PP, 2)))
    residual0 = add(pw(gstar0, 2), mul(const(2), cap, gstar0), const(1), scale(L2_EXPR, -1))
    expected0 = add(
        const(1),
        mul(const(2), RHO, var("sk"), VV, PP),
        scale(mul(pw(SIG, 2), pw(PP, 2)), -1),
        scale(mul(const(2), VV, SIG, pw(PP, 3)), -1),
    )
    core_raw = sub(sub(sub(L2V, pw(GV, 2)), const(1)), mul(const(2), CAP, GV))
    return show(rewrite(residual0, DECOMP) == rewrite(expected0, DECOMP)) and show(core_raw != {})
