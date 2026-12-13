"""Leaf c4-t3-s3-l4: a perturbation-stable proof, and what Herman's question says about it.

What the program shows (exact arithmetic, no float):
  1. On the lifted Kepler field the energy E and the angular momentum Lz are first integrals, for all
     values of the variables (the prover, one identity each).
  2. Two states on one energy level with different Lz, both on the distance constraint. So Lz is not
     constant on the level: the smallest invariant variety through a start lies inside {E = e, Lz = l},
     never equal to the whole energy level M. This is the reason the statement "V_x = M" is vacuous
     and has to be read with the joint level W (hand text, section 1).
  3. "g >= 0" with g = -h^2 is the equality h = 0 (exact check on a grid; the one line of proof is in
     the text). So a non-strict barrier can accept a set with empty interior.
  4. Interval inclusion is monotone (exhaustive on integer intervals): shrinking the start box of a
     valid chain keeps it valid. Used to say which start boxes a witness accepts.
  5. Toy for the flow-box step: for the rotation field the map (n, t) -> Phi_t(n, 0) has Jacobian
     determinant n, nonzero at the transversal point (1, 0). And the tangent circle f = x^2 + y^2 - 1
     has X f = 0: the ideal of a tangent hypersurface is closed under X.
Everything that is the real argument is a named `sorry`, listed at the foot. The hand proofs are in
the .md next to this file.

Joins by reading (no program checks them):
  J-fmt. The acceptance set of a t2 witness (formats F_B, F_P, F_O, checks D1 to D4') is a
         semialgebraic set of starts. Read from t2-finite-checkability-of-witnesses.md sections 1, 3, 4.
  J-SA.  Stratification and local dimension of semialgebraic sets; dim of Zariski closure equals dim.
         Textbook (Bochnak-Coste-Roy), recalled, NOT read.
  J-flow. Flow-box theorem, inverse function theorem, analytic continuation of f(Phi_t y). Textbook, NOT read.
  J-W.   On the joint level W = {H = e, L = l} (regular part) the flow keeps a measure positive on opens
         (disintegration of Liouville), so c4-t3-s1-l1 runs on W. Hand, NOT shown.
  J-H.   Herman, ICM 1998, section 7: quoted by c2/c4 leaves from web snippets. NOT read.
Sources: t2-finite-checkability-of-witnesses.md (read: sections 0 to 5), c4-t3-s1-l1 (read, sections 0 to 9),
c4-t3-s1-l2 (read, section 4), c3-p2-s2-l5 (read, lines 60 to 175).
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *

x, y, u, w, s = [unknown(n) for n in ("x", "y", "u", "w", "s")]
rates = {"x": u, "y": w, "u": -x * s**3, "w": -y * s**3, "s": -(s**3) * (x * u + y * w)}


def lie(parts):
    return sum(p * r for p, r in parts)


# --- 1. Two first integrals of the lifted Kepler field. ---


@theorem
def the_energy_is_a_first_integral():
    """E = (u^2 + w^2)/2 - s has E' = 0 identically."""
    return show(lie([(u, rates["u"]), (w, rates["w"]), (-1, rates["s"])]) == 0)


@theorem
def the_angular_momentum_is_a_first_integral():
    """Lz = x w - y u has Lz' = 0 identically."""
    return show(lie([(w, rates["x"]), (x, rates["w"]), (-u, rates["y"]), (-y, rates["u"])]) == 0)


# --- 2. Lz is not constant on an energy level. ---


def energy(p):
    px, py, pu, pw, ps = p
    return (pu * pu + pw * pw) / 2 - ps


def lz(p):
    px, py, pu, pw, ps = p
    return px * pw - py * pu


def on_constraint(p):
    px, py, pu, pw, ps = p
    return ps * ps * (px * px + py * py) == 1


@theorem
def angular_momentum_is_not_constant_on_one_energy_level():
    """A = (1, 0, 0, 1, 1) (circular) and B = (2, 0, 0, 0, 1/2) (radial). Both lie on the constraint
    s^2 (x^2 + y^2) = 1, both have E = -1/2, and Lz is 1 and 0. So the level M = {E = -1/2} is not
    inside any one level of Lz, and the orbit of A (inside {Lz = 1}) is not Zariski dense in M."""
    A = (Q(1), Q(0), Q(0), Q(1), Q(1))
    B = (Q(2), Q(0), Q(0), Q(0), Q(1, 2))
    return (
        on_constraint(A)
        and on_constraint(B)
        and energy(A) == Q(-1, 2)
        and energy(B) == Q(-1, 2)
        and lz(A) == 1
        and lz(B) == 0
    )


# --- 3. A non-strict barrier can be an equality in disguise. ---


@theorem
def minus_a_square_is_nonnegative_exactly_when_it_is_zero():
    """For every rational h on a grid, -h^2 >= 0 iff h = 0. (Proof for all h: h^2 >= 0, so -h^2 >= 0
    forces h^2 = 0.) So the barrier set {g >= 0} with g = -h^2 is the variety {h = 0}, of empty
    interior if h is not identically 0."""
    grid = [Q(n, d) for n in range(-12, 13) for d in (1, 2, 3, 5, 7)]
    return all((-(h * h) >= 0) == (h == 0) for h in grid)


# --- 4. Interval inclusion is monotone. ---


def mul(a, b):
    ps = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return (min(ps), max(ps))


def inside(a, b):
    return b[0] <= a[0] and a[1] <= b[1]


@theorem
def a_smaller_start_box_gives_a_smaller_product_box():
    """Exhaustive on integer intervals in [-3, 3]: if A in A' and B in B' then A B in A' B'. The same
    holds for sums, so a polynomial interval extension is isotone, and a chain valid for a box stays
    valid for every smaller box (so the accepted start set is a box, or a box cut by a variety)."""
    ivs = [(a, b) for a in range(-3, 4) for b in range(a, 4)]
    for A, B in product(ivs, ivs):
        for A2 in ivs:
            if not inside(A2, A):
                continue
            for B2 in ivs:
                if inside(B2, B) and not inside(mul(A2, B2), mul(A, B)):
                    return False
    return True


# --- 5. Toy for the flow-box step and the tangent ideal. ---

n_, t_ = unknown("n"), unknown("t")
X_, Y_ = unknown("X"), unknown("Y")


@theorem
def a_transversal_slice_sweeps_an_open_set_in_the_rotation_toy():
    """Rotation field (x', y') = (-y, x), slice N = {y = 0}. F(n, t) = (n cos t, n sin t). Its Jacobian is
    [[cos t, -n sin t], [sin t, n cos t]], of determinant n (cos^2 + sin^2) = n. With c = cos t, s_ = sin t,
    the difference det - n equals n (c^2 + s_^2 - 1) as polynomials, which is 0 on the circle; det = n is not zero at n = 1."""
    c, sn = unknown("c"), unknown("sn")
    return show(c * (n_ * c) - (-n_ * sn) * sn - n_ == n_ * (c**2 + sn**2 - 1))


@theorem
def a_tangent_hypersurface_has_an_ideal_closed_under_the_field():
    """Rotation field, f = X^2 + Y^2 - 1. X f = 2 X (-Y) + 2 Y (X) = 0 identically. So the circle is
    invariant (the ideal (f) is closed under the field)."""
    return show(2 * X_ * (-Y_) + 2 * Y_ * X_ == 0)


# --- 6. The real steps, not shown. ---


@theorem
def acceptance_sets_of_the_t2_formats_are_semialgebraic():
    return sorry(
        "J-fmt: for a t2 witness the set of starts it accepts is Y0 meet V0 cut by finitely many polynomial "
        "(in)equalities at the start; the interval checks do not depend on which y in Y0 is used"
    )


@theorem
def semialgebraic_local_dimension_and_zariski_closure():
    return sorry(
        "J-SA: a semialgebraic set S with x in S of local dimension k at x has a smooth analytic stratum N of "
        "dimension k with x in its closure, and the Zariski closure of N has dimension k"
    )


@theorem
def herman_on_the_joint_level_gives_empty_interior_of_the_answer_sets():
    return sorry(
        "J-W, J-H: the c4-t3-s1-l1 and l2 lemmas run on W = {H = e, L = l} (regular part), with a measure "
        "positive on opens, so Herman on W gives int_W B empty; O needs (Zmeas); P needs Q_P (t2, not read)"
    )


@theorem
def stable_proof_gives_an_open_piece_of_the_orbit_closure():
    return sorry(
        "Theorem 2 of the .md, hand proof: S = V meet O open in V, V invariant contains the orbit so contains V_x, "
        "S meet V_x = O meet V_x is open in V_x; uses only point-set facts and the definition of V_x"
    )


@theorem
def codimension_two_theorem_for_semialgebraic_acceptance_sets():
    return sorry(
        "Theorem 4 of the .md, hand proof: dim S at x equal to dim W gives interior; equal to dim W - 1 gives a "
        "stratum N transversal (flow box gives interior in W) or tangent (ideal closed under X, Zariski closure "
        "invariant of dimension dim W - 1, contains V_x = W, contradiction). Needs J-SA, J-flow"
    )
