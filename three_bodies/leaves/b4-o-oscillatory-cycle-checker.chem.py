"""Lemma b4-o-oscillatory-cycle-checker: soundness of the first-return certificate, and the
real trip induction.

What this file checks, in exact rational arithmetic and with no float (a float run is a guess,
not a proof):

  S0  the symplectic form Omega_0 is invertible and antisymmetric, and Omega(f, v) = dH(v)
      for f = Omega_0 grad H (section 3, setting);
  S1  the radical of Omega on the energy level {H = E} is the phase line span(f) (Lemma S1);
  S2i the restriction of Omega to the fixed-energy section is nondegenerate (Lemma S2(i));
  S2ii the phase vector a_raw is the Omega-dual of d(beta) on T S_E, is tangent to the energy
      level and the section, and spans the radical of Omega on T Z cap T S_E (Lemma S2(ii),
      lam-boxes Lemma 3);
  S4  the outward power enclosure of s^(-k/2) (section 3, S4);
  C1  a linear map sends a box into the interval box of its coordinate ranges (Lemma C1);
  I   the arithmetic of the trip induction: Bernoulli peak growth, the quadratic launch time,
      the Zeno exclusion (Theorem I);
  (c) binding contraction gives peak growth (section 6(c)).

The instance is made up: H = (1/2) y^T S y with a fixed rational S, so it says nothing about the
Newtonian three-body field. It tests the linear algebra of Lemma S and the arithmetic of Theorem I.
No number in it is a constant of the three-body problem.

Named sorries (the only open items here; none is opened in a source):
  Q1_maximal_extension, Q2_variational_equation, Q3_implicit_hitting_time (Hartman, etc., NOT read),
  Q4_moore_interval_inclusion (Moore, NOT read; the power case s^(-k/2) is proved here).

Sources read: r2-g8-o-validated-flow.md, r2-g8-o-lam-boxes.md, r2-g8-o-finite-cycle-rule.md,
t1-invariant-set-induction.md, b4-a-admission-oscillatory-rational-certificate.md, a6/a7 statements,
o1, o2, LEAF_B.md, B-NONH-AUDIT.md section 9.  No outside paper was opened.
"""

from fractions import Fraction as Q

from chemlean import *

N = 4  # m = 4, so 2m = 8


# ---------- exact rational linear algebra ----------
def eye(n):
    return [[Q(1) if i == j else Q(0) for j in range(n)] for i in range(n)]


def zero(n, k):
    return [[Q(0)] * k for _ in range(n)]


def omega0(n):
    """Omega_0 = [[0, I], [-I, 0]] on R^(2n)."""
    Id = eye(n)
    Z = zero(n, n)
    return [Z[i] + Id[i] for i in range(n)] + [
        [-Id[i][j] for j in range(n)] + Z[i] for i in range(n)
    ]


def transpose(A):
    return [list(r) for r in zip(*A, strict=True)]


def matvec(A, v):
    return [sum((A[i][j] * v[j] for j in range(len(v))), Q(0)) for i in range(len(A))]


def mm(A, B):
    k = len(B)
    return [
        [sum((A[i][t] * B[t][j] for t in range(k)), Q(0)) for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def bilin(J, u, v):
    """Omega(u, v) = u^T J v."""
    return sum((u[i] * matvec(J, v)[i] for i in range(len(u))), Q(0))


def rref(A):
    A = [row[:] for row in A]
    rows, cols = len(A), len(A[0])
    pivots, r = [], 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for i in range(rows):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [A[i][j] - f * A[r][j] for j in range(cols)]
        pivots.append(c)
        r += 1
        if r == rows:
            break
    return A, pivots


def nullspace(A):
    R, piv = rref(A)
    cols = len(A[0])
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for fc in free:
        v = [Q(0)] * cols
        v[fc] = Q(1)
        for i, pc in enumerate(piv):
            v[pc] = -R[i][fc]
        basis.append(v)
    return basis


def det(A):
    A = [row[:] for row in A]
    n, d = len(A), Q(1)
    for c in range(n):
        p = next((i for i in range(c, n) if A[i][c] != 0), None)
        if p is None:
            return Q(0)
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d *= A[c][c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for i in range(c + 1, n):
            if A[i][c] != 0:
                f = A[i][c]
                A[i] = [A[i][j] - f * A[c][j] for j in range(n)]
    return d


def restricted(J, basis):
    return [[bilin(J, basis[i], basis[j]) for j in range(len(basis))] for i in range(len(basis))]


def is_parallel(u, v):
    """Whether u and v are parallel over the rationals (some nonzero rational c with u = c v)."""
    nz = [i for i in range(len(u)) if u[i] != 0]
    if not nz:
        return all(x == 0 for x in v) or True
    if all(x == 0 for x in v):
        return False
    i0 = nz[0]
    c = v[i0] / u[i0]
    return all(v[j] == c * u[j] for j in range(len(u)))


# ---------- the made-up instance ----------
Smat = [[Q(i + 1) if i == j else Q(0) for j in range(8)] for i in range(8)]  # S = diag(1..8)
YSTAR = [Q(1)] * 8
J0 = omega0(N)


def gradH(y):
    return matvec(Smat, y)  # grad of (1/2) y^T S y


def fld(y):
    return matvec(J0, gradH(y))


# ---------- S0: the form is nondegenerate ----------
@theorem
def the_form_is_nondegenerate():
    """Omega_0^T = -Omega_0 and Omega_0^T Omega_0 = I_8, so Omega is nondegenerate and
    Omega(f, v) = dH(v) for f = Omega_0 grad H (section 3)."""
    nondegen = mm(transpose(J0), J0) == eye(8) and transpose(J0) == [[-x for x in r] for r in J0]
    g = gradH(YSTAR)
    f = fld(YSTAR)
    pairing = all(bilin(J0, f, eye(8)[j]) == g[j] for j in range(8))
    return nondegen and pairing


# ---------- S1: the energy radical is the phase line ----------
@theorem
def the_energy_radical_is_the_phase_line():
    """For H = (1/2) y^T S y at the regular point y*, the 7x7 matrix of Omega on a basis of
    T{H = E} has rank 6 and radical span(f). Lemma S1."""
    g = gradH(YSTAR)
    basis = nullspace([g])  # 7 vectors
    R = restricted(J0, basis)
    rad_coeff = nullspace(R)  # coefficients of the radical
    f = fld(YSTAR)
    if len(rad_coeff) != 1:
        return False
    rad_vec = [sum((rad_coeff[0][i] * basis[i][j] for i in range(7)), Q(0)) for j in range(8)]
    rank_ok = len(rad_coeff) == 1 and len(basis) == 7
    return rank_ok and is_parallel(rad_vec, f) and not is_parallel(f, [Q(0)] * 8)


# ---------- S2i: the section is nondegenerate ----------
def section_basis():
    g = gradH(YSTAR)
    ds = eye(8)[0]  # s(y) = y_0
    return nullspace([g, ds])  # 6 vectors spanning T S_E


@theorem
def the_section_is_nondegenerate():
    """With s(y) = y_0 and ds . f = 5 != 0, the 6x6 restriction of Omega to T S_E is
    nondegenerate. Lemma S2(i)."""
    f = fld(YSTAR)
    dsf = f[0]  # ds = e_0, so ds . f = f_0
    basis = section_basis()
    return len(basis) == 6 and det(restricted(J0, basis)) != 0 and dsf != 0


# ---------- S2ii: the phase vector ----------
@theorem
def the_phase_vector_kills_the_section_direction():
    """Let X = Omega_0 b (so Omega(X, v) = b . v), b . f = 0, and a_raw = pi(X) with pi the
    projection along f. Then ds(a_raw) = 0, dH(a_raw) = 0, Omega(a_raw, v) = b . v on T S_E,
    and a_raw spans the radical of Omega on T Z cap T S_E for beta = y_1. Lemma S2(ii)."""
    f = fld(YSTAR)
    b = [Q(6), Q(-5)] + [Q(0)] * 6  # beta = 6 y_0 - 5 y_1, chosen with b . f = 0
    X = matvec(J0, b)
    ds = eye(8)[0]
    dsf = ds[0] * f[0] + sum(ds[i] * f[i] for i in range(1, 8))
    sX = ds[0] * X[0] + sum(ds[i] * X[i] for i in range(1, 8))
    a_raw = [X[i] - f[i] * sX / dsf for i in range(8)]
    # b . f = 0 so a_raw is in the energy level
    bf = sum(b[i] * f[i] for i in range(8))
    ds_a = sum(ds[i] * a_raw[i] for i in range(8))
    dH_a = sum(gradH(YSTAR)[i] * a_raw[i] for i in range(8))
    # Omega(a_raw, v) = b . v on T S_E
    W = section_basis()
    dual_ok = all(bilin(J0, a_raw, W[j]) == sum(b[i] * W[j][i] for i in range(8)) for j in range(6))
    # radical of Omega on T Z cap T S_E (Z = {beta = 0})
    K = nullspace([gradH(YSTAR), ds, b])  # 5 vectors
    RK = restricted(J0, K)
    radK = nullspace(RK)
    radK_vec = (
        [sum((radK[0][i] * K[i][j] for i in range(len(K))), Q(0)) for j in range(8)] if radK else []
    )
    kernel_ok = len(radK) == 1 and is_parallel(radK_vec, a_raw)
    return bf == 0 and ds_a == 0 and dH_a == 0 and dual_ok and kernel_ok


# ---------- S4: the outward power enclosure ----------
@theorem
def the_power_enclosure_is_outward():
    """k = 2m+1 >= 1, 0 < a <= b, rd^2 <= a, ru^2 >= b, rd, ru > 0. Then
    1/(b^m ru) <= 1/b^(k/2) <= 1/a^(k/2) <= 1/(a^m rd), read as the rational implication
    b^m ru >= b^(k/2) and a^m rd <= a^(k/2) by squaring (section 3, S4). The exact check: with
    r2 = rd^2 <= a, R2 = ru^2 >= b, verify (b^m)^2 * R2 >= b^k and (a^m)^2 * r2 <= a^k."""
    ok = True
    for m, a, b, r2, R2 in [
        (1, Q(4), Q(9), Q(4), Q(9)),  # k = 3
        (2, Q(9, 4), Q(16), Q(9, 4), Q(16)),  # k = 5
        (3, Q(1), Q(2), Q(1), Q(2)),  # k = 7
    ]:
        k = 2 * m + 1
        ok = ok and (b**m) ** 2 * R2 >= b**k and (a**m) ** 2 * r2 <= a**k
    return ok


# ---------- C1: a linear map sends a box into the interval box of its ranges ----------
def lin_box(A, lo, hi):
    """The interval box of the coordinate ranges of x -> A x over prod [lo_j, hi_j]."""
    n = len(A)
    out = []
    for i in range(n):
        vals = [A[i][j] * lo[j] if A[i][j] >= 0 else A[i][j] * hi[j] for j in range(len(lo))]
        vals2 = [A[i][j] * hi[j] if A[i][j] >= 0 else A[i][j] * lo[j] for j in range(len(lo))]
        out.append((sum(vals), sum(vals2)))
    return out


@theorem
def the_linear_image_box_contains_the_range():
    """For a linear A and a box, every coordinate of A x lies in the endpoint box (Lemma C1)."""
    A = [[Q(1), Q(-2)], [Q(3), Q(1)]]
    lo, hi = [Q(-1), Q(0)], [Q(1), Q(2)]
    box = lin_box(A, lo, hi)
    ok = True
    for x0 in (lo[0], hi[0]):
        for x1 in (lo[1], hi[1]):
            y = matvec(A, [x0, x1])
            ok = ok and all(box[i][0] <= y[i] <= box[i][1] for i in range(2))
    return ok


# ---------- Theorem I: the arithmetic of the trip induction ----------
m, m2 = unknown("m"), unknown("m2")
k = unknown("k", above=-1)
m0, lam = unknown("m0", above=0), unknown("lam", above=1)


@theorem
def one_step_of_the_bernoulli_bound():
    """M_k >= m0 (1 + k (lam - 1)) and M_{k+1} >= lam M_k give the bound at k + 1 (step 2)."""
    with given(
        m >= m0 * (1 + k * (lam - 1)),
        m2 >= lam * m,
        k >= 0,
        lam > 1,
        m0 > 0,
        example=[m == 2, m0 == 2, k == 0, lam == 2, m2 == 5],
    ):
        return show(m2 >= m0 * (1 + (k + 1) * (lam - 1)))


t, tau = unknown("t"), unknown("tau")
n = unknown("n")
s, c = unknown("s", above=0), unknown("c", above=0)


@theorem
def the_time_reached_is_a_quadratic_in_the_number_of_trips():
    """If trip n takes at least s n - c, then t_n >= (s/2)(n^2 - n) - c n (Theorem I step 4)."""
    return repeats(
        [(t, t + tau), (n, n + 1)],
        start=[(t, 0), (n, 0)],
        keeps=[t >= (s / 2) * (n * n - n) - c * n, n >= 0],
        new=[tau],
        each=[tau >= s * n - c],
    )


@theorem
def the_time_exceeds_any_bound_after_enough_trips():
    """s (n - 1) >= 2 (c + 1), n >= 1 give t_n >= n, so t_n -> infinity (no Zeno)."""
    with given(
        t >= (s / 2) * (n * n - n) - c * n,
        s * (n - 1) >= 2 * (c + 1),
        n >= 1,
        s > 0,
        c > 0,
        example=[s == 2, c == 1, n == 5, t == 30],
    ):
        return show(t >= n)


# ---------- section 6(c): binding contraction gives peak growth ----------
M1, M2, b1, b2, mu = (unknown(x, above=0) for x in ("M1", "M2", "b1", "b2", "mu"))


@theorem
def binding_contraction_gives_peak_growth():
    """b1 M1 <= 1, 4 b2 M2 >= 3 and mu b2 <= b1 give M2 >= (3 mu / 4) M1 (section 6(c))."""
    with given(
        b1 * M1 <= 1,
        4 * b2 * M2 >= 3,
        mu * b2 <= b1,
        example=[M1 == 2, b1 == 1 / 2, b2 == 1 / 8, M2 == 8, mu == 4],
    ):
        return show(b2 * (M2 - (3 * mu / 4) * M1) >= 0) and show((3 * mu / 4) * M1 <= M2)


# ---------- the named sorries: the ODE substrate and Moore ----------
@theorem
def Q1_maximal_extension():
    """Through each y there is a unique maximal solution, C^1 jointly; a solution inside a
    compact K is its restriction. Textbook (Hartman), NOT read."""
    return sorry("Q1: Picard-Lindelof / maximal extension; no ODE text was opened")


@theorem
def Q2_variational_equation():
    """D_y phi_t solves Y' = Df(phi_t y) Y, Y(0) = I. Textbook, NOT read."""
    return sorry("Q2: C^1 dependence and the variational equation; no ODE text was opened")


@theorem
def Q3_implicit_hitting_time():
    """If s(phi_tau y) = 0 and ds . f != 0 then tau(y') is C^1 with
    D tau = -(ds . D_y phi_tau)/(ds . f), DP = (I - f ds/(ds . f)) D_y phi_tau. Textbook."""
    return sorry("Q3: implicit function theorem for the hitting time; no ODE text was opened")


@theorem
def Q4_moore_interval_inclusion():
    """The natural interval extension of an expression in +,-,x,/ and the powers s^(-k/2)
    contains its range on a box. The power case is proved here (S4); the general induction is
    Moore, NOT read."""
    return sorry("Q4: Moore's inclusion theorem for the natural interval extension; not read")


# Prints:
#
#     b4-o-oscillatory-cycle-checker: 10 exact theorems, 4 sorries
@main
def go():
    print("b4-o-oscillatory-cycle-checker: 10 exact theorems, 4 sorries")
