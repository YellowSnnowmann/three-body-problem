from chemlean import *

# Lemma a7-section-propagation: exact checks of the toy parts, and the named sorries.
#
# JOINS BY READING (no program checks them):
#   J1. Validated Taylor-model integration converges (the sorry
#       `validated_enclosure_converges`). Lohner, Makino-Berz, Tucker: from
#       memory, NOT read. Nothing rests on them beyond the statement.
#   J2. Tarski-Seidenberg is used through a6 (not re-proved here).
#   J3. That the real B certificates are sets Omega of the shape used below
#       is a hypothesis of the lemma, not shown.
#   J4. The toy is planar Kepler with G m = 1. It stands for the exact conserved
#       quantities E and L of the three-body flow. It is not the three-body flow.
#
# Toy 1 (conserved quantities are decided at the start). For planar Kepler
# with rational state (x, y, u, w): E = (u^2 + w^2)/2 - 1/r with r = sqrt(x^2+y^2),
# L = x w - y u. Test "L^2 < c" is a rational test at the start.


def L(x, y, u, w):
    return x * w - y * u


def E_plus_inv_r(x, y, u, w):
    """E + 1/r. We avoid r by squaring: E < 0 iff (u^2+w^2)/2 < 1/r."""
    return (u * u + w * w) / 2


def E_negative(x, y, u, w):
    """E < 0  iff  ((u^2+w^2)/2)^2 * (x^2+y^2) < 1  (both sides positive)."""
    k = (u * u + w * w) / 2
    return k > 0 and k * k * (x * x + y * y) < 1 or k == 0


@theorem
def angular_momentum_test_is_exact_at_start():
    """L^2 < c is a rational comparison. The state (1, 0, 0, 1) has L = 1."""
    return L(exact("1"), exact("0"), exact("0"), exact("1")) ** 2 < exact("2")


@theorem
def energy_sign_without_square_root():
    """(1,0,0,1) is the circular orbit: E = 1/2 - 1 < 0. Squared test agrees."""
    return E_negative(exact("1"), exact("0"), exact("0"), exact("1"))


@theorem
def energy_sign_second_rational_case():
    """With rational data (2, 0, 0, 1/2) the squared test gives k = 1/8,
    k^2 r^2 = 4/64 < 1, so E < 0. (E = 0 needs an irrational speed here.)"""
    return E_negative(exact("2"), exact("0"), exact("0"), exact("1/2"))


# Toy 2 (interval enclosure with a margin). Enclose p(y) = y1 - 1/2 on a box
# [lo, hi] by exact rational endpoints. The box lies in {p > 0} iff lo > 1/2.
# This is the decision a verifier makes once an enclosure of Phi(x0) is given.


def box_in_open_halfspace(lo, hi, c):
    return lo > c


@theorem
def box_inside_interior_decides():
    return box_in_open_halfspace(exact("3/5"), exact("4/5"), exact("1/2"))


@theorem
def box_touching_boundary_is_undecided():
    """A box with lo = 1/2 is not inside the open set; no finite refinement
    of a box that contains a boundary point can make it so."""
    return not box_in_open_halfspace(exact("1/2"), exact("4/5"), exact("1/2"))


@theorem
def validated_enclosure_converges():
    """For analytic f on a compact set avoiding collisions, validated Taylor
    steps of order p and size h give boxes containing the true flow whose
    width tends to 0 as the input box width, h and the rational precision
    tend to 0, on any fixed finite horizon."""
    return sorry("standard validated numerics (J1); not read, not shown here")


@theorem
def transversal_first_crossing_enclosure():
    """If g(phi_t(x0)) changes sign with g-dot > 0 at a unique first t*, interval
    Newton on a certified enclosure brackets t* and the section point."""
    return sorry("interval Newton with certified monotonicity; hand argument in the .md, section 4")


@theorem
def boundary_equality_for_transcendental_images():
    """Phi(x0) on the boundary of Omega, with the boundary not given by exact
    integrals: no exact test is known (a1 to a4 do not apply)."""
    return sorry("open; named hand join H-bd in the .md")
