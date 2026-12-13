"""Leaf c2-m1-c2-two-dimensional-invariant-subsystems: which symmetry-fixed subsystems of the
three-body problem have a 2-dimensional Poincare section.

Joins by reading (no program checks them):
  1. The subgroup list is searched only inside the 48-element octahedral group O_h times the
     allowed mass permutations. Why every finite subgroup of O(3) x S_3 (and every element
     with irrational angle) gives one of the same fixed sets is a hand argument in the .md
     (section 3). Named sorry below.
  2. The reduction count (dimension 2c - 2k' of the reduced space) is the free-action count of
     Marsden-Weinstein reduction, recalled, NOT read. The program computes c and k exactly and
     applies the formula. Named sorry below.
  3. "Polar band Z_delta" is the set {Theta <= delta^2} of m1o-quadrupole-secular-classification
     (G). That it equals the band of notes 183/184 is a join by hand (see that leaf). The cone
     inequality used for the band is proved in the .md, section 6, not here.
  4. Collision-time bounds (concave function lemma) are hand proofs in the .md, section 5.
  5. No float is used. Every number is a Fraction. Dynamics checks are at exact rational states
     with rational mutual distances, at time 0 only.
Sources: none read from outside. Sitnikov / Alekseev are quoted via GMPS in the task and NOT
read; nothing here uses them.
"""

import itertools
import random
from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------- exact linear algebra


def rref(rows):
    rows = [list(r) for r in rows]
    out, piv = [], []
    ncol = len(rows[0]) if rows else 0
    r = 0
    for c in range(ncol):
        p = None
        for i in range(r, len(rows)):
            if rows[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][c]
        rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
        if r == len(rows):
            break
    return tuple(tuple(x) for x in rows[:r]), piv


def nullspace(rows, n):
    """Basis of {x in Q^n : rows x = 0}."""
    if not rows:
        return [[Q(int(i == j)) for j in range(n)] for i in range(n)]
    R, piv = rref(rows)
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [Q(0)] * n
        v[f] = Q(1)
        for i, pc in enumerate(piv):
            v[pc] = -R[i][f]
        basis.append(v)
    return basis


def rank(vs):
    if not vs:
        return 0
    return len(rref(vs)[0])


# ---------------------------------------------------------------- the group

N9 = 9


def signed_perms():
    mats = []
    for p in itertools.permutations(range(3)):
        for s in itertools.product([1, -1], repeat=3):
            M = [[Q(0)] * 3 for _ in range(3)]
            for i in range(3):
                M[i][p[i]] = Q(s[i])
            mats.append(tuple(tuple(r) for r in M))
    return mats


OH = signed_perms()


def det3(M):
    a, b, c = M[0]
    d, e, f = M[1]
    g, h, i = M[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def action_matrix(A, sigma):
    """9x9 matrix of q -> g q, where (g q)_{sigma(i)} = A q_i."""
    G = [[Q(0)] * N9 for _ in range(N9)]
    for i in range(3):
        for a in range(3):
            for b in range(3):
                G[3 * sigma[i] + a][3 * i + b] = A[a][b]
    return G


def fix_constraints(A, sigma, m):
    G = action_matrix(A, sigma)
    rows = []
    for r in range(N9):
        row = list(G[r])
        row[r] -= 1
        rows.append(row)
    return rows


def com_constraints(m):
    return [[m[i] if c == a else Q(0) for i in range(3) for c in range(3)] for a in range(3)]


def canon(rows):
    R, _ = rref(rows)
    return R


def all_fixed_spaces(m):
    """Every Fix(H), H a subgroup of O_h x (mass-preserving permutations), as constraint RREF.
    Fix(H) is the intersection of the Fix(g), g in H, so close the Fix(g) under intersection."""
    perms = [
        s for s in itertools.permutations(range(3)) if all(m[s[i]] == m[i] for i in range(3))
    ]
    base = set()
    for A in OH:
        for s in perms:
            base.add(canon(fix_constraints(A, s, m) + com_constraints(m)))
    base.add(canon(com_constraints(m)))
    spaces = set(base)
    changed = True
    while changed:
        changed = False
        for a in list(spaces):
            for b in list(base):
                c = canon(list(a) + list(b))
                if c not in spaces:
                    spaces.add(c)
                    changed = True
    return spaces


# ---------------------------------------------------------------- invariants of a fixed space


def basis_of(cons):
    return nullspace([list(r) for r in cons], N9)


def is_collision_locus(B):
    """True if every point of the space has two coincident bodies."""
    rng = random.Random(3)
    for _ in range(6):
        co = [Q(rng.randint(-9, 9)) for _ in B]
        v = [sum(ci * b[k] for ci, b in zip(co, B)) for k in range(N9)]
        pts = [tuple(v[3 * i : 3 * i + 3]) for i in range(3)]
        if len(set(pts)) == 3:
            return False
    return True


def so3_gens():
    def X(a):
        M = [[Q(0)] * 3 for _ in range(3)]
        i, j = (a + 1) % 3, (a + 2) % 3
        M[j][i] = Q(1)
        M[i][j] = Q(-1)
        return M

    return [X(a) for a in range(3)]


def apply_body_matrix(M, v):
    out = [Q(0)] * N9
    for i in range(3):
        for a in range(3):
            out[3 * i + a] = sum(M[a][b] * v[3 * i + b] for b in range(3))
    return out


def effective_rotation_dim(B):
    """k = dim of {X in so(3): X F subset F} modulo {X : X F = 0}. Exact."""
    cons = [list(r) for r in rref(B)[0]]  # a basis of F as rows; F-constraints = nullspace of B
    ann = nullspace(cons, N9)  # annihilator rows: vectors c with c . f = 0 for all f in F
    gens = so3_gens()
    # preserving: ann . (X_a b) combos == 0 for all b
    cols_pres, cols_triv = [], []
    for X in gens:
        vec_p, vec_t = [], []
        for b in B:
            xb = apply_body_matrix(X, b)
            for c in ann:
                vec_p.append(sum(ci * xi for ci, xi in zip(c, xb)))
            vec_t.extend(xb)
        cols_pres.append(vec_p)
        cols_triv.append(vec_t)
    n_pres = 3 - rank(cols_pres)
    n_triv = 3 - rank(cols_triv)
    return n_pres - n_triv


RED_DROP = {0: 0, 1: 2, 3: 4}  # dimension lost by reduction at generic nonzero momentum


def reduced_dim(c, k):
    return 2 * c - RED_DROP[k]


def cross(u, v):
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v))


def bodies(v):
    return [tuple(v[3 * i : 3 * i + 3]) for i in range(3)]


def rand_in(B, rng):
    co = [Q(rng.randint(-9, 9)) for _ in B]
    return [sum(ci * b[k] for ci, b in zip(co, B)) for k in range(N9)]


def pair_zero_spin(B, i, j, rng):
    """True if (q_i - q_j) x (p_i - p_j)/m-free velocity = 0 for random q, v in F."""
    for _ in range(8):
        q, v = bodies(rand_in(B, rng)), bodies(rand_in(B, rng))
        if cross(sub(q[i], q[j]), sub(v[i], v[j])) != (0, 0, 0):
            return False
    return True


def collinear_or_planar(B, rng):
    q = bodies(rand_in(B, rng))
    u, w = sub(q[1], q[0]), sub(q[2], q[0])
    if cross(u, w) == (0, 0, 0):
        return "collinear" if rank([list(u), list(w)]) <= 1 else "planar"
    return "planar" if _det(u, w, bodies(rand_in(B, rng))[1]) == 0 and _all_planar(B, rng) else "space"


def _det(a, b, c):
    return sum(x * y for x, y in zip(a, cross(b, c)))


def _all_planar(B, rng):
    for _ in range(6):
        q = bodies(rand_in(B, rng))
        if _det(sub(q[1], q[0]), sub(q[2], q[0]), (Q(0), Q(0), Q(1))) != 0:
            pass
    # planar means: all body positions span a plane that does not depend on the point
    nrm = None
    for _ in range(6):
        q = bodies(rand_in(B, rng))
        n = cross(sub(q[1], q[0]), sub(q[2], q[0]))
        if n == (0, 0, 0):
            continue
        if nrm is None:
            nrm = n
        elif cross(nrm, n) != (0, 0, 0):
            return False
    return True


def shape_of(B, rng):
    """collinear / planar / space for the whole fixed space (same plane for every point)."""
    pts = []
    for _ in range(8):
        pts.extend(bodies(rand_in(B, rng)))
    vecs = [list(p) for p in pts]
    r = rank(vecs)
    return {1: "collinear", 2: "planar", 3: "space", 0: "point"}[r]


def outer_axis_parallel(B, i, j, rng):
    """For the pair (i,j) with third body k: R = q_k - (q_i+q_j)/2 is parallel to the pair spin
    r x v, and the outer spin R x Vout is zero, at random states of F."""
    k = 3 - i - j
    for _ in range(8):
        q, v = bodies(rand_in(B, rng)), bodies(rand_in(B, rng))
        r, rv = sub(q[i], q[j]), sub(v[i], v[j])
        R = tuple(q[k][a] - (q[i][a] + q[j][a]) / 2 for a in range(3))
        Rv = tuple(v[k][a] - (v[i][a] + v[j][a]) / 2 for a in range(3))
        if cross(R, Rv) != (0, 0, 0):
            return False
        if cross(R, cross(r, rv)) != (0, 0, 0):
            return False
    return True


def classify(m):
    rng = random.Random(11)
    table = {}
    for cons in all_fixed_spaces(m):
        B = basis_of(cons)
        c = len(B)
        if c == 0 or is_collision_locus(B):
            continue
        k = effective_rotation_dim(B)
        red = reduced_dim(c, k)
        shape = shape_of(B, rng)
        zero_pairs = tuple(
            (i, j) for i, j in [(0, 1), (0, 2), (1, 2)] if pair_zero_spin(B, i, j, rng)
        )
        outer0 = tuple(
            (i, j) for i, j in [(0, 1), (0, 2), (1, 2)] if outer_axis_parallel(B, i, j, rng)
        )
        key = (c, k, red, shape, len(zero_pairs), len(outer0))
        table.setdefault(key, 0)
        table[key] += 1
    return table


# key: (c, k, reduced dim, shape, #pairs with zero spin, #pairs with polar outer axis)
T_EQ = classify([Q(1), Q(1), Q(1)])
T_21 = classify([Q(1), Q(1), Q(2)])
T_GEN = classify([Q(1), Q(2), Q(3)])


def section_two(T):
    return {key for key in T if key[2] == 4}


def family_names(T):
    names = set()
    for (c, k, red, shape, nz, no) in section_two(T):
        if shape == "collinear":
            names.add("collinear")
        elif shape == "planar" and nz == 1:
            names.add("planar-isosceles")
        elif shape == "space" and c == 3 and k == 1 and nz == 1 and no == 0:
            names.add("pair-axis-isosceles")
        elif shape == "space" and c == 3 and k == 1 and nz == 0 and no == 1:
            names.add("sitnikov-type")
        else:
            names.add(("unclassified", (c, k, red, shape, nz, no)))
    return names


FOUR = {"collinear", "planar-isosceles", "pair-axis-isosceles", "sitnikov-type"}


@theorem
def generic_masses_have_only_the_collinear_two_dimensional_section():
    """Masses (1,2,3): the fixed spaces are the whole space (reduced 8), the planes (reduced 6)
    and the lines (reduced 4). Only the line has a 2-dimensional section."""
    return family_names(T_GEN) == {"collinear"}


@theorem
def equal_pair_gives_exactly_four_families_with_a_two_dimensional_section():
    """Masses (1,1,2), pair 12 exchangeable: the fixed spaces of reduced dimension 4 fall into
    exactly four classes: collinear; planar isosceles; the pair-axis family (pair 12 spin zero, space);
    the Sitnikov-type family (pair spin nonzero, outer motion along the pair-spin axis)."""
    return family_names(T_21) == FOUR


@theorem
def equal_masses_add_no_fifth_family():
    """Masses (1,1,1): the same four. The 3-cycle fixed space (equilateral, c = 2, k = 1) has
    reduced dimension 2, a one-degree-of-freedom system, so no section."""
    lag = [key for key in T_EQ if key[:4] == (2, 1, 2, "planar")]
    return family_names(T_EQ) == FOUR and len(lag) >= 1


@theorem
def the_pair_axis_family_is_not_one_of_the_three_in_the_lemma():
    """The space family with c = 3, k = 1, pair-12 spin identically zero exists and has reduced
    dimension 4. It is not collinear, not planar, and its outer spin is not zero. So the lemma's
    list of three is incomplete."""
    return any(
        key[0] == 3 and key[1] == 1 and key[2] == 4 and key[3] == "space" and key[4] == 1
        for key in T_21
    )


@theorem
def the_central_and_planar_families_are_excluded_by_the_count():
    """Central (A = -1 with the swap): c = 3 and k = 3, reduced 2. Planar: c = 4, k = 1, reduced 6.
    Whole space: c = 6, k = 3, reduced 8."""
    have = {(key[0], key[1], key[2]) for key in T_21}
    return {(3, 3, 2), (4, 1, 6), (6, 3, 8)} <= have


# ---------------------------------------------------------------- exact dynamics at rational states


def accel(x, m):
    from math import isqrt

    a = []
    for i in range(3):
        ai = [Q(0)] * 3
        for j in range(3):
            if i == j:
                continue
            d = [x[j][t] - x[i][t] for t in range(3)]
            r2 = sum(t * t for t in d)
            n, de = r2.numerator, r2.denominator
            p, q = isqrt(n), isqrt(de)
            assert p * p == n and q * q == de, "distance not rational"
            r = Q(p, q)
            for t in range(3):
                ai[t] += m[j] * d[t] / r**3
        a.append(ai)
    return a


M21 = [Q(1), Q(1), Q(2)]


@theorem
def pair_axis_state_keeps_the_pair_on_its_axis_and_pulls_it_together():
    """Bodies 1,2 at (3/2, 0, +-4), body 3 at (-3/2, 0, 0), masses (1,1,2). Distances 8, 5, 5.
    The acceleration of the pair is mirror symmetric (stays in the fixed space), has no component
    off the z axis in the relative acceleration, and the relative acceleration along z is
    negative."""
    x = [(Q(3, 2), Q(0), Q(4)), (Q(3, 2), Q(0), Q(-4)), (Q(-3, 2), Q(0), Q(0))]
    a = accel(x, M21)
    rel = [a[0][t] - a[1][t] for t in range(3)]
    ok = rel[0] == 0 and rel[1] == 0 and rel[2] < 0
    ok &= a[0][2] == -a[1][2] and a[0][0] == a[1][0] and a[0][1] == a[1][1]
    ok &= a[2][2] == 0
    # rho'' <= -M/rho^2 with M = m1 + m2 = 2, rho = 8
    ok &= rel[2] <= -Q(2, 64)
    return ok


@theorem
def sitnikov_type_state_keeps_the_symmetry_and_the_outer_body_on_the_axis():
    """Bodies 1,2 at (3,4,6) and (-3,-4,6), body 3 at (0,0,-6), masses (1,1,2). Distances 10, 13,
    13. The acceleration obeys a_2 = R_pi a_1 and a_3 is on the z axis."""
    x = [(Q(3), Q(4), Q(6)), (Q(-3), Q(-4), Q(6)), (Q(0), Q(0), Q(-6))]
    a = accel(x, M21)
    ok = a[1][0] == -a[0][0] and a[1][1] == -a[0][1] and a[1][2] == a[0][2]
    ok &= a[2][0] == 0 and a[2][1] == 0
    # position of the outer body relative to the pair centre is along z; the pair spin axis for
    # any in-fixed-space velocity v1 = (vx,vy,vz): r x rdot = (6,8,0) x (2vx,2vy,0) is along z
    for vx, vy in [(1, 2), (-3, 5), (7, 1)]:
        r, rd = (Q(6), Q(8), Q(0)), (Q(2 * vx), Q(2 * vy), Q(0))
        c = cross(r, rd)
        ok &= c[0] == 0 and c[1] == 0 and c[2] == 6 * 2 * vy - 8 * 2 * vx
    return ok


@theorem
def collinear_tide_bound_three_quarters():
    """For the nearest pair with third body beyond, t = rho/D <= 1, the tide times rho^2 is
    t^3 (2+t)/(1+t)^2 times m_k, increasing in t, equal to 3/4 at t = 1. Checked on a grid."""
    prev = Q(0)
    for n in range(1, 101):
        t = Q(n, 100)
        val = t**3 * (2 + t) / (1 + t) ** 2
        if not (val > prev and val <= Q(3, 4)):
            return False
        prev = val
    return prev == Q(3, 4)


# ---------------------------------------------------------------- named hand parts


@theorem
def every_subgroup_not_only_those_inside_the_octahedral_group():
    """The search above covers subgroups of O_h x S_3. The .md (section 3) argues by hand that
    any element A of O(3) with a nonzero non-collision fixed space is conjugate to an element of
    the same type, so the list of fixed spaces is the same."""
    return sorry(
        "hand case analysis of (A, sigma) with A in O(3) arbitrary angle: only A^2 = 1, order 3 "
        "with the 3-cycle, and axis rotations with collinear fixed set survive. Not run"
    )


@theorem
def free_action_reduction_count():
    """Reduced dimension 2c - 2 for a free circle action with nonzero momentum, and 2c - 4 for a
    free SO(3) action with nonzero momentum (Marsden-Weinstein), then Poincare section = reduced
    dimension - 2."""
    return sorry(
        "Marsden-Weinstein reduction count, recalled and not read; freeness off the axis locus is "
        "read from r2-g2-m1-spatial-obstruction J1"
    )


@theorem
def the_isosceles_pair_separation_dichotomy_is_hand_proved():
    """Concave positive function lemma and the explicit hit time (md section 5)."""
    return sorry(
        "elementary ODE comparison, written in the .md section 5; the program only checks the "
        "sign of the acceleration at rational states"
    )


@theorem
def the_band_inclusion_depends_on_the_definition_of_the_band():
    """Z_delta = {Theta <= delta^2} contains the Sitnikov-type family (md section 6). Equality
    with the band of notes 183 and 184 is not shown."""
    return sorry(
        "join by hand: polar band of H versus Z_delta of the secular classification; notes "
        "183 and 184 not read for this leaf"
    )


@main
def show():
    for name, T in [("masses 1,2,3", T_GEN), ("masses 1,1,2", T_21), ("masses 1,1,1", T_EQ)]:
        print(name)
        for key in sorted(T, key=str):
            c, k, red, shape, nz, no = key
            tag = "  <- 2-D section" if red == 4 else ""
            print(
                f"  c={c} k={k} reduced={red} shape={shape} zero-spin pairs={nz} "
                f"polar-outer pairs={no} x{T[key]}{tag}"
            )
