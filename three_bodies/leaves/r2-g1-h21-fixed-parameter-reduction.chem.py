"""Round 2, G1-H21: freezing the Casimir p(L) at a constant p0. Exact checks on small models.

What this program checks, in exact rationals (Jacobians at rational points, entries polynomial):
  * the scaling (Y, V) -> (p0^2 Y, V / p0) turns the standard outer bracket {Y, V} = 1/rho into
    p0/rho, and leaves the inner bracket alone. So it is NOT conformally symplectic on the whole
    space (inner factor 1, outer factor 1/p0), but it is a Poisson isomorphism onto the p0-bracket,
    which is all the reduction needs;
  * a toy with the symmetry y -> y + t (L = py): the family Phi_c(x, px, y, py) = (x + c px, px, y, py)
    is canonical for each constant c, preserves py, commutes with the symmetry;
  * the glued map Phi(z) = Phi_{c(py)}(z) with c(py) = py^2 is NOT canonical: its pullback of the
    symplectic form differs from the form by 2 py px dpy ^ dpx;
  * the true time-one map of the glued generator c(py) px^2 / 2 is canonical, and it is the glued map
    followed by the shift y -> y + c'(py) px^2 / 2 (the rotation from p(L) of the sibling leaf).

What it does not check, named by sorry: that the real E is the stated function of the scaled
variables, the shape of the real generators, and the Cauchy estimates (all of the sibling leaf).
No outside source is used.
"""

from fractions import Fraction as Rat

from chemlean import *


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(r) for r in zip(*a)]


def pullback_defect(jac, omega):
    """J^T Omega J - Omega."""
    m = matmul(transpose(jac), matmul(omega, jac))
    return [[m[i][j] - omega[i][j] for j in range(len(m))] for i in range(len(m))]


def zero(m):
    return all(x == 0 for r in m for x in r)


# Toy coordinates (x, px, y, py); omega = dx^dpx + dy^dpy.
OMEGA = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]


def jac_glued(x, px, y, py):
    # Phi = (x + py^2 px, px, y, py)
    return [
        [Rat(1), py * py, Rat(0), 2 * py * px],
        [Rat(0), Rat(1), Rat(0), Rat(0)],
        [Rat(0), Rat(0), Rat(1), Rat(0)],
        [Rat(0), Rat(0), Rat(0), Rat(1)],
    ]


def jac_true(x, px, y, py):
    # time one of G = py^2 px^2 / 2: (x + py^2 px, px, y + py px^2, py)
    return [
        [Rat(1), py * py, Rat(0), 2 * py * px],
        [Rat(0), Rat(1), Rat(0), Rat(0)],
        [Rat(0), 2 * py * px, Rat(1), px * px],
        [Rat(0), Rat(0), Rat(0), Rat(1)],
    ]


POINTS = [(Rat(1), Rat(2), Rat(3), Rat(5)), (Rat(-3, 2), Rat(7, 3), Rat(0), Rat(1, 4)), (Rat(2), Rat(-1), Rat(5), Rat(-2))]


@theorem
def each_frozen_member_of_the_family_is_canonical():
    """For constant c the shear (x + c px, px, y, py) has Jacobian with zero pullback defect."""
    for c in (Rat(0), Rat(1), Rat(-3, 7)):
        j = [[Rat(1), c, 0, 0], [0, Rat(1), 0, 0], [0, 0, Rat(1), 0], [0, 0, 0, Rat(1)]]
        if not zero(pullback_defect(j, OMEGA)):
            return False
    return True


@theorem
def the_glued_map_is_not_canonical():
    """With c = py^2 the defect is 2 py px dpy^dpx: nonzero wherever py px != 0."""
    for (x, px, y, py) in POINTS:
        d = pullback_defect(jac_glued(x, px, y, py), OMEGA)
        want = 2 * py * px
        # dpy ^ dpx has entries (3,1) = +1, (1,3) = -1 in the (x,px,y,py) order.
        if d[3][1] != want or d[1][3] != -want:
            return False
        if want != 0 and zero(d):
            return False
    return True


@theorem
def the_true_flow_is_the_glued_map_plus_a_shift_and_is_canonical():
    """The y shift py px^2 repairs the defect exactly, and it does not change any function of (x, px, py)."""
    return all(zero(pullback_defect(jac_true(*p), OMEGA)) for p in POINTS)


@theorem
def the_true_flow_is_the_time_one_map_of_the_glued_generator():
    """G = py^2 px^2 / 2 does not contain x, y, so px, py are constant and the flow is a translation
    by (dG/dpx, dG/dpy) = (py^2 px, py px^2). Check that against the map whose Jacobian is jac_true,
    by comparing its derivative with the gradient of G at the sample points."""
    for (x, px, y, py) in POINTS:
        gx, gy = py * py * px, py * px * px
        j = jac_true(x, px, y, py)
        # d(x')/d(px) = dgx/dpx, d(y')/d(py) from the map y + gy: row y, column py is px^2 = d gy/d py
        if j[0][1] != py * py or j[0][3] != 2 * py * px:
            return False
        if j[2][1] != 2 * py * px or j[2][3] != px * px:
            return False
        if gx != py * py * px or gy != py * px * px:
            return False
    return True


def jac_scale(p0):
    # (Y, V) -> (p0^2 Y, V / p0), inner block identity (one inner and one outer degree for the check)
    return [[Rat(1), Rat(0), Rat(0), Rat(0)], [Rat(0), Rat(1), Rat(0), Rat(0)], [Rat(0), Rat(0), p0 * p0, Rat(0)], [Rat(0), Rat(0), Rat(0), 1 / p0]]


@theorem
def the_scaling_multiplies_only_the_outer_bracket_by_p0():
    """Inner (q,u) block of the pushed bracket is 1, outer (Y,V) block is p0: a Poisson isomorphism, not conformal."""
    pi = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
    for p0 in (Rat(1, 2), Rat(1, 7), Rat(3)):
        j = jac_scale(p0)
        pushed = matmul(j, matmul(pi, transpose(j)))
        if pushed[0][1] != 1 or pushed[2][3] != p0:
            return False
    return True


@theorem
def h21_fixed_parameter_reduction():
    """The reduction holds orbit by orbit; the glued global map is not canonical and needs the extra shift."""
    return (
        each_frozen_member_of_the_family_is_canonical()
        and the_glued_map_is_not_canonical()
        and the_true_flow_is_the_glued_map_plus_a_shift_and_is_canonical()
        and the_true_flow_is_the_time_one_map_of_the_glued_generator()
        and the_scaling_multiplies_only_the_outer_bracket_by_p0()
        and sorry(
            "the real E in scaled variables is -1/(2I^2) + rho p0^2 J' - p0^6 psi(q, Y'; p0^2) with psi "
            "analytic in p0^2 (multipole series, J2 and J6 of the sibling leaf), and the scheme of the "
            "sibling leaf runs verbatim with p0 a parameter, giving generators G_s(q,u,Y'; p0) that are "
            "rotation invariant (J3)"
        )
    )
