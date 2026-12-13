"""Lemma b4-o-oscillatory-arithmetic-flux: the measure bookkeeping for the O nullness.

The hand proof is b4-o-oscillatory-arithmetic-flux.md. The flow, the reduced section Sigma,
the flux measure mu and the first-return map F are NOT modelled here. What is checked in exact
arithmetic:

  1. the recurrence counting of md section 7: a start whose peak exceeds S1 and grows for K
     steps clears any bound B once K (lam - 1) S1 >= B; and n disjoint copies of equal measure
     v > 0 cannot sit inside a set of measure mu;
  2. the planar dimension counts of the phase space, the (E,L) shell and the section Sigma
     (md section 3);
  3. one exact flux fact (md section 4): on a codim-1 section {a.y = 0} of a 4-dimensional
     symplectic vector space, the flux 3-form i_X(Omega^2) is nondegenerate on the section
     exactly when X is transverse to it (a.X != 0). Made-up instances; they test the algebra
     and say nothing about the real flow.

Joins by reading (no program checks them), also listed in the md:
  J1 the regular value theorem / implicit function theorem -> Sigma is a C^1 manifold (md s.3);
  J2 Liouville's theorem and note 143 section 2 -> the reduced 2-form is nondegenerate on Sigma
     and the first-return map preserves the flux measure (md s.4);
  J3 the energy bound and the gap floor -> the bounded launch region is relatively compact, so
     the flux measure of N is finite (md s.4);
  J4 the implicit function theorem at the transversal turn -> the peak M is continuous (md s.6);
  J5 a C^1 map is locally Lipschitz -> it sends null sets to null sets (md s.8).
Sources read in this repo: leaves r2-g8-o-rational-start-in-N, r2-g8-o-finite-cycle-rule, o1, o2,
o3, r7; note 143 sections 1-2. Note 182 read, not rechecked. No float run is used.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------- 1. the recurrence counting

M_w, M_u, S1, B = (unknown(x) for x in ("M_w", "M_u", "S1", "B"))
K, lam = unknown("K", above=-1), unknown("lam", above=1)


@theorem
def a_grown_peak_clears_the_bound():
    """M_w > S1 > 0, M_u >= (1 + K (lam - 1)) M_w and K (lam - 1) S1 >= B give M_u > B."""
    with given(
        M_w > S1,
        S1 > 0,
        M_u >= (1 + K * (lam - 1)) * M_w,
        K * (lam - 1) * S1 >= B,
        K >= 0,
        lam > 1,
        example=[M_w == 3, S1 == 2, K == 1, lam == 2, M_u == 6, B == 2],
    ):
        return show(M_u > B)


mu, v, n, q = (unknown(x) for x in ("mu", "v", "n", "q"))


@theorem
def too_many_disjoint_copies_overfill_the_set():
    """mu <= q v, n >= q + 1, v > 0 give n v > mu: n disjoint copies of measure v do not fit."""
    with given(
        mu <= q * v,
        n >= q + 1,
        v > 0,
        example=[mu == 4, v == 1, q == 4, n == 6],
    ):
        return show(n * v > mu)


# ---------------------------------------------------------------- 2. dimension counts (md s.3)

POSITIONS = 3 * 2  # three bodies in the plane
VELOCITIES = 3 * 2
PHASE = POSITIONS + VELOCITIES  # 12
CENTRE_OF_MASS = 2 + 2  # position and momentum of the centre of mass
REDUCED = PHASE - CENTRE_OF_MASS  # 8
SHELL = REDUCED - 2 - 1  # fix E and L (2), remove rotation (1): 5
SECTION = SHELL - 1  # R = S1 is one equation: 4
assert (PHASE, REDUCED, SHELL, SECTION) == (12, 8, 5, 4)


@theorem
def the_section_is_one_dimension_below_the_shell():
    """A nondegenerate single equation R = S1 lowers the dimension by exactly one."""
    return SHELL - SECTION == 1


# ------------------------------------------------------- 3. exact flux linear algebra (md s.4)

# Omega on coordinates (q1, q2, p1, p2); the section is {a.y = 0}, tangent space ker a.
OM = [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]


def om(u, w):
    return sum(Q(u[i]) * Q(OM[i][j]) * Q(w[j]) for i in range(4) for j in range(4))


def dot(a, w):
    return sum(Q(a[i]) * Q(w[i]) for i in range(4))


def ker_basis(a):
    """A basis of ker(a) in R^4 (a is a nonzero covector)."""
    piv = next(i for i in range(4) if a[i] != 0)
    basis = []
    for i in range(4):
        if i == piv:
            continue
        e = [Q(1 if j == i else 0) for j in range(4)]
        c = Q(a[i]) / Q(a[piv])
        if c != 0:
            e = [e[j] - c * (Q(1) if j == piv else Q(0)) for j in range(4)]
        basis.append(e)
    return basis


def flux3(a, X):
    """i_X(Omega^2) = 2 (i_X Omega) wedge Omega, evaluated on a basis of ker(a) = T{a.y=0}."""
    b1, b2, b3 = ker_basis(a)
    return 2 * (om(X, b1) * om(b2, b3) - om(X, b2) * om(b1, b3) + om(X, b3) * om(b1, b2))


FLUX_CASES = [
    ([1, 0, 0, 0], [1, 2, 3, 5]),  # a.X = 1, transverse
    ([1, 0, 0, 0], [0, 2, 3, 5]),  # a.X = 0, tangent
    ([0, 1, 0, 0], [3, 1, -2, 4]),  # a.X = 1, transverse
    ([0, 1, 0, 0], [3, 0, -2, 4]),  # a.X = 0, tangent
    ([1, 2, 0, 1], [2, -1, 5, 1]),  # a.X = 1, transverse
    ([1, 2, 0, 1], [2, -1, 5, 0]),  # a.X = 0, tangent
    ([2, -1, 3, 1], [1, 1, 0, 1]),  # a.X = 4 - 1 + 0 + 1 = 4, transverse
    ([2, -1, 3, 1], [1, 2, 0, -4]),  # a.X = 2 - 2 + 0 - 4 = -4, transverse
]


@theorem
def flux_is_nondegenerate_exactly_when_transverse():
    """For each made-up (a, X): flux3(a, X) != 0  iff  a.X != 0."""
    return all((flux3(a, X) != 0) == (dot(a, X) != 0) for a, X in FLUX_CASES)


@theorem
def flux_vanishes_on_a_tangent_field():
    """The tangent instances all give flux 0, the transverse instances all give flux != 0."""
    tangent = [(a, X) for a, X in FLUX_CASES if dot(a, X) == 0]
    transverse = [(a, X) for a, X in FLUX_CASES if dot(a, X) != 0]
    return (
        all(flux3(a, X) == 0 for a, X in tangent)
        and all(flux3(a, X) != 0 for a, X in transverse)
        and len(transverse) >= 4
    )
