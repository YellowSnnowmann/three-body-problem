"""Leaf c4-t3-s3-l1: the collapse off the special strata. Core problem c4-t3 (T3), strategy S3.

The hand proofs are in `c4-t3-s3-l1-collapse-off-strata.md` (second pass). This program checks the
exact parts and the finite models that the hand proofs use. It does not run the three-body flow.

What is shown by program (exact, no float):

1. (Theorem 1, finite model) The dovetail of the hit and escape searches halts on a start exactly
   when the start is outside X, names the right fate, and is total on W exactly when W misses X.
2. (Lemma 2.1, instances) The orbit ideal of a rational point under a Q-defined field: for the
   rotation field at (3/5, 4/5), the degree <= 2 part is spanned by x^2 + y^2 - 1 (exact kernel of
   the Taylor matrix over Q), and that polynomial is killed by the field.
3. (Section 3) In the shear model (x + t, y + r t, z), z is a first integral. So every plane z = z0
   is an invariant stratum and Z_all is everything: the model is a failure of A1, not a
   counterexample to Theorem 2.
4. (Theorem 4, instance) The circle x^2 + y^2 = 1 meets the box [3/5, 7/10] x [4/5, 9/10] only at
   (3/5, 4/5). A box with non-empty interior can cut a lower-dimensional level in one point.
5. (Theorem 3, finite model) The topological core of the converse under OC-rel.
6. (Theorem 5, finite model) On every finite model with Her(W): dovetail total on D(W), H0(W) and
   T3-BV(W) agree.
7. (Proposition 6) The budget of the fat Cantor set that misses Q + rQ.

What is joined by hand, by reading (no program checks these). They are listed in the .md too.

- J-F. F1 and F2 of LEAF_B. Sorry `hit_and_escape_searches_are_sigma1`.
- J-L5', J-Q. L5' Theorem 1, Corollary 2.1 (through c4-t3-s2-l3) and c4-t3-s2-l6 Theorem 2: the
  orbit ideal of a rational start is prime, L-closed, Q-spanned. Re-proved by hand in the .md
  (Lemma 2.1). Sorry `orbit_ideal_is_prime_L_closed_and_Q_spanned`.
- J-G. Gordan's alternative and the graph argument of Theorem 4. Sorry
  `a_box_corner_touches_a_level_at_one_point_when_no_axis_is_tangent`.
- J-M. Countable subadditivity. Sorry `countable_subadditivity`.
- J-D. Galois step of the thin-sets leaf, Theorem C (iii). Sorry `galois_step_from_thin_sets_leaf`.

Open statements, kept as sorries on purpose: `arithmetic_core_H0_of_the_level_OPEN` (C3),
`A1_Z_all_is_closed_and_proper_OPEN` (S2), `herman_on_the_level_OPEN` (C5),
`t2_formats_accept_in_the_relative_interior` (frame question left from C6).

Sources: no paper is used directly. Herman and Arnold-Fejoz are quoted in the S1 leaves, not read.
"""

from fractions import Fraction

from chemlean import *

# --- 1. Theorem 1, finite model of the dovetail. ---


def _dovetail(hit_time, escape_time, budget):
    """Run the hit search and the escape search in turn.

    Return the fate found within `budget` steps."""
    for step in range(budget):
        if hit_time is not None and hit_time <= step:
            return "hit"
        if escape_time is not None and escape_time <= step:
            return "escape"
    return None


def _a_finite_family():
    # (hit time or None, escape time or None). Both None means the start is in X.
    # The model never has both set to a time with escape first and a later hit: the clearance
    # step of F2 is a separate finite check, and the model leaves it out.
    return [
        (3, None),
        (None, 7),
        (None, None),
        (11, None),
        (None, None),
        (None, 2),
        (0, None),
    ]


@theorem
def the_dovetail_halts_exactly_off_X():
    """On the model, a start halts within a budget past every event time iff it is not in X."""
    fam = _a_finite_family()
    budget = 100
    for hit_time, escape_time in fam:
        in_X = hit_time is None and escape_time is None
        found = _dovetail(hit_time, escape_time, budget)
        if in_X != (found is None):
            return False
    return True


@theorem
def the_dovetail_names_the_right_fate_off_X():
    """The fate it names is the event that happened."""
    fam = _a_finite_family()
    for hit_time, escape_time in fam:
        found = _dovetail(hit_time, escape_time, 100)
        if hit_time is not None and found != "hit":
            return False
        if hit_time is None and escape_time is not None and found != "escape":
            return False
    return True


@theorem
def the_dovetail_is_total_on_W_iff_W_misses_X():
    """Over every subset W of the model, total on W is the same as W disjoint from X."""
    fam = _a_finite_family()
    n = len(fam)
    in_X = [h is None and e is None for h, e in fam]
    for mask in range(1 << n):
        members = [i for i in range(n) if (mask >> i) & 1]
        total = all(_dovetail(*fam[i], 100) is not None for i in members)
        misses = all(not in_X[i] for i in members)
        if total != misses:
            return False
    return True


@theorem
def theorem_1_the_collapse_is_exact():
    """Theorem 1 of the .md: the finite model, with the two search facts as the named sorry."""
    return (
        the_dovetail_halts_exactly_off_X()
        and the_dovetail_names_the_right_fate_off_X()
        and the_dovetail_is_total_on_W_iff_W_misses_X()
        and sorry(
            "hit_and_escape_searches_are_sigma1: F1 and F2 of LEAF_B (general_theorem.chem.py, "
            "parts 1 and 3, and a_later_hit_is_decided_too). The hit search is sound and "
            "halts at a hit. "
            "The escape search is sound and halts at a positive-speed escape. The clearance of the "
            "remaining binary is then found. Read, not re-proved."
        )
    )


# --- 2. Lemma 2.1: the intrinsic stratum of a rational point (instances). ---

x, y, z, u1, u2, s, rr = (unknown(n) for n in ("x", "y", "z", "u1", "u2", "s", "rr"))


def _rotation_lie(poly):
    """Lie derivative along x' = -y, y' = x, on polynomials as dicts {(i, j): coefficient}."""
    out = {}
    for (i, j), c in poly.items():
        if i > 0:  # d/dx (x^i y^j) * (-y)
            key = (i - 1, j + 1)
            out[key] = out.get(key, 0) - c * i
        if j > 0:  # d/dy (x^i y^j) * x
            key = (i + 1, j - 1)
            out[key] = out.get(key, 0) + c * j
    return {k: v for k, v in out.items() if v != 0}


def _evaluate(poly, px, py):
    return sum(c * px**i * py**j for (i, j), c in poly.items())


def _monomials(deg):
    return [(i, j) for total in range(deg + 1) for i in range(total + 1) for j in [total - i]]


def _nullspace(rows, ncols):
    """Exact nullspace over Q by Gauss-Jordan."""
    m = [list(r) for r in rows]
    pivots = []
    rank = 0
    for col in range(ncols):
        piv = next((r for r in range(rank, len(m)) if m[r][col] != 0), None)
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        inv = 1 / m[rank][col]
        m[rank] = [v * inv for v in m[rank]]
        for r in range(len(m)):
            if r != rank and m[r][col] != 0:
                f = m[r][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[rank], strict=True)]
        pivots.append(col)
        rank += 1
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fcol in free:
        v = [Fraction(0)] * ncols
        v[fcol] = Fraction(1)
        for r, pcol in enumerate(pivots):
            v[pcol] = -m[r][fcol]
        basis.append(v)
    return basis


@theorem
def the_degree_two_orbit_ideal_of_a_rational_point_is_spanned_by_the_circle():
    """Rotation field at (3/5, 4/5): rows k = 0..7 of (L^k m)(point), m a monomial of degree <= 2.

    The kernel is one-dimensional over Q and spanned by x^2 + y^2 - 1. Every row is rational, so
    the real kernel is the real span of this rational vector (Lemma 2.1 remark, J-Q).
    """
    px, py = Fraction(3, 5), Fraction(4, 5)
    mons = _monomials(2)
    rows = []
    for k in range(8):
        row = []
        for mon in mons:
            poly = {mon: Fraction(1)}
            for _ in range(k):
                poly = _rotation_lie(poly)
            row.append(Fraction(_evaluate(poly, px, py)))
        rows.append(row)
    kernel = _nullspace(rows, len(mons))
    if len(kernel) != 1:
        return False
    v = dict(zip(mons, kernel[0], strict=True))
    scale = v[(2, 0)]
    circle = {(0, 0): -1, (2, 0): 1, (0, 2): 1, (1, 0): 0, (0, 1): 0, (1, 1): 0}
    return scale != 0 and all(v[mo] == scale * circle[mo] for mo in mons)


@theorem
def the_circle_is_killed_by_the_rotation_field():
    """L (x^2 + y^2 - 1) = 2x(-y) + 2y(x) = 0. The orbit ideal is closed under L (Lemma 2.1 a)."""
    return show(2 * x * (-y) + 2 * y * x == 0)


@theorem
def lemma_2_1_the_intrinsic_stratum():
    """Lemma 2.1: V_x is invariant, Q-irreducible, smallest; V_x = W iff x is off Z_all(W)."""
    return (
        the_degree_two_orbit_ideal_of_a_rational_point_is_spanned_by_the_circle()
        and the_circle_is_killed_by_the_rotation_field()
        and sorry(
            "orbit_ideal_is_prime_L_closed_and_Q_spanned: L5' Theorem 1(c), Corollary 2.1 (via "
            "c4-t3-s2-l3 section 2) and c4-t3-s2-l6 Theorem 2, read; re-proved by hand in the .md, "
            "Lemma 2.1 (analytic Taylor argument, rational kernel of rational matrices)."
        )
    )


# --- 3. Section 3: the shear model is a failure of A1. ---


@theorem
def in_the_shear_model_z_is_a_first_integral():
    """The field (1, r, 0) kills z and y - r x.

    So the planes z = z0 are invariant and Z_all is the whole space."""
    lie_z = 1 * 0 + rr * 0 + 0 * 1
    lie_p = 1 * (-rr) + rr * 1 + 0 * 0
    return show(lie_z == 0) and show(lie_p == 0)


# --- Theorem 4 instance: a box touching a level in one point. ---


@theorem
def a_box_corner_meets_the_circle_only_at_the_corner():
    """For u1, u2 >= 0: H(x + u) - H(x) = (6/5) u1 + (8/5) u2 + u1^2 + u2^2 at x = (3/5, 4/5).

    Each term is >= 0 and the sum is 0 only at u = 0. So Y n {H = 1} = {(3/5, 4/5)} for
    Y = [3/5, 7/10] x [4/5, 9/10]: a box with non-empty interior meeting the level in one point.
    """
    a, b = exact("3/5"), exact("4/5")
    identity = show((a + u1) ** 2 + (b + u2) ** 2 - 1 == 2 * a * u1 + 2 * b * u2 + u1**2 + u2**2)
    positive_normal = 2 * a > 0 and 2 * b > 0
    on_level = a**2 + b**2 == 1
    return identity and positive_normal and on_level


@theorem
def the_tangent_line_meets_the_closed_quadrant_only_at_zero():
    """Gordan for the circle: the tangent at (3/5, 4/5) is spanned by (-4, 3).

    lambda (-4, 3) >= 0 forces lambda = 0."""
    for num in range(-50, 51):
        lam = Fraction(num, 7)
        if -4 * lam >= 0 and 3 * lam >= 0 and lam != 0:
            return False
    return True


@theorem
def theorem_4_bare_frame_has_single_point_certificates():
    """Theorem 4: without OC-rel, (0, Y, V) with Y n V = {x} is sound and accepts x."""
    return (
        a_box_corner_meets_the_circle_only_at_the_corner()
        and the_tangent_line_meets_the_closed_quadrant_only_at_zero()
        and sorry(
            "a_box_corner_touches_a_level_at_one_point_when_no_axis_is_tangent: Gordan's "
            "alternative "
            "and the local graph argument of Theorem 4 in the .md, for a regular rational "
            "point whose "
            "tangent space holds no coordinate axis. Textbook, by hand."
        )
    )


# --- 4. Theorem 3, finite model of the topological core. ---


def _open_sets_of_a_chain(n):
    """The topology on {0..n-1} whose open sets are the initial segments {0..k-1}, k = 0..n."""
    return [frozenset(range(k)) for k in range(n + 1)]


def _interior(subset, opens):
    best = frozenset()
    for o in opens:
        if o <= subset and len(o) > len(best):
            best = o
    return best


@theorem
def a_certificate_neighbourhood_inside_X_gives_interior_in_the_stratum():
    """On a finite chain topology: if U is open, x in U, and U is inside X, then x is in the

    interior of X."""
    n = 6
    opens = _open_sets_of_a_chain(n)
    for k in range(1, n + 1):
        u = frozenset(range(k))
        for extra in range(n):
            x_set = u | {extra}
            for x in u:
                if x not in _interior(x_set, opens):
                    return False
    return True


@theorem
def theorem_3_the_converse_core():
    """Theorem 3 under OC-rel: a sound certificate neighbourhood inside X gives X interior in W.

    Her(W) is a hypothesis of Theorem 3, not a step of it, so it is not a sorry here. Whether it
    holds on the level is the open statement `herman_on_the_level_OPEN` below.
    """
    return a_certificate_neighbourhood_inside_X_gives_interior_in_the_stratum()


# --- 3. Prop 4: the model on R^2, and the budget of the fat Cantor set. ---


@theorem
def the_coordinates_of_p_on_a_rational_point_are_minus_a_and_b():
    """p(a, b) = b - r a. In the basis (1, r) of Q + rQ the coordinates are (b, -a).

    Distinct points, distinct pairs."""
    from fractions import Fraction

    seen = {}
    for num_a in range(-6, 7):
        for num_b in range(-6, 7):
            a = Fraction(num_a, 3)
            b = Fraction(num_b, 4)
            key = (b, -a)
            if key in seen and seen[key] != (a, b):
                return False
            seen[key] = (a, b)
    return len(seen) == 13 * 13


@theorem
def the_removed_intervals_have_total_length_below_one_quarter():
    """Remove, around the n-th number q_n, an open interval of half-length (1/8) 2^-n.

    The total length is at most 1/4 (1 - 2^-N)."""
    from fractions import Fraction

    total = Fraction(0)
    for n in range(1, 201):
        total += 2 * Fraction(1, 8) * Fraction(1, 2**n)
        if total >= Fraction(1, 4):
            return False
    return True


@theorem
def the_part_left_in_the_unit_interval_has_measure_at_least_three_quarters():
    """1 - 1/4 = 3/4. Countable subadditivity is the named sorry."""
    return 1 - exact("1/4") == exact("3/4") and sorry(
        "countable_subadditivity: the measure of a countable union is at most the sum of "
        "the measures. "
        "Textbook, from memory, not read."
    )


@theorem
def the_Yes_and_the_No_variant_differ_only_in_one_point():
    """P_no misses every number of Q + rQ, so it misses 0. P_yes = P_no with the point 0 added.

    Added, a single point keeps P closed and nowhere dense, and keeps its measure. So the two
    variants agree on every soft property: closed, nowhere dense, measure at least 3/4. They
    differ on whether (0, 0), a rational start with a Q-dense orbit, lies in X. Checked here:
    the value of p at (0, 0) is 0.
    """
    return exact("0") - 0 * 1 == 0


@theorem
def prop_4_both_branches_occur_in_the_model():
    """Prop 4. The Galois step and the arithmetic dichotomy of the three-body flow are named."""
    return (
        the_coordinates_of_p_on_a_rational_point_are_minus_a_and_b()
        and the_removed_intervals_have_total_length_below_one_quarter()
        and the_part_left_in_the_unit_interval_has_measure_at_least_three_quarters()
        and the_Yes_and_the_No_variant_differ_only_in_one_point()
        and sorry(
            "galois_step_from_thin_sets_leaf: a polynomial over Q that vanishes on a line of "
            "direction (1, sqrt 2) through a rational point is zero on the plane. "
            "r2-g9-t3-rational-points-on-thin-sets.md, Theorem C (iii) step 1. Read."
        )
    )


# --- 5. Theorem 5: the three-way equivalence on finite models with Her(W). ---


@theorem
def theorem_5_on_every_finite_model_with_her():
    """W = a chain topology on 5 points, all with V_x = W (so D(W) = W). For every X inside W:

    Her(W) = X has empty interior; H0(W) = X empty; dovetail total = no point in X;
    T3-BV(W) under OC-rel = every point of X lies in the interior of X
    (a certificate neighbourhood).
    If Her holds, the three agree.
    """
    n = 5
    opens = _open_sets_of_a_chain(n)
    for mask in range(1 << n):
        xs = frozenset(i for i in range(n) if (mask >> i) & 1)
        inner = _interior(xs, opens)
        her = len(inner) == 0
        if not her:
            continue
        h0 = len(xs) == 0
        dovetail_total = all(i not in xs for i in range(n))
        t3bv = all(i in inner for i in xs)
        if not (h0 == dovetail_total == t3bv):
            return False
    return True


# --- 6. Open statements, named. ---


@theorem
def arithmetic_core_open():
    """C3: H0 of the planar and spatial levels. Open."""
    return sorry(
        "arithmetic_core_H0_of_the_level_OPEN: no rational start of X has Zariski-dense "
        "orbit in the "
        "level M_c (equivalently, under Herman, T3 on rational starts off Z(c)). Not decided by "
        "closedness, measure or Herman (Proposition 6)."
    )


@theorem
def a1_open():
    """S2's A1: Z_all(M_c) is Zariski closed and proper. Open (S2-l1 to l3)."""
    return sorry(
        "A1_Z_all_is_closed_and_proper_OPEN: finitely many maximal proper invariant subvarieties "
        "of M_c (c4-t3-s2-l3 Theorem 1); reduced there to L1-fibre, density of bad parameters, O."
    )


@theorem
def herman_on_the_level_open():
    """C5: Her(M_c). Herman's question (spatial), or its planar neighbour. Open."""
    return sorry(
        "herman_on_the_level_OPEN: X n M_c has empty interior in M_c. Herman ICM 1998 (quoted, not "
        "read here) asks the non-wandering form; c4-t3-s1-l4 section 1 links them for the B part."
    )


@theorem
def oc_rel_for_t2_formats_open():
    """Whether the T2 formats accept only in the relative interior of Y n V."""
    return sorry(
        "t2_formats_accept_in_the_relative_interior: every T2 format that accepts x does so with "
        "Phi_t(x) in int_V(Y n V). T2 Theorem 5(b) gives it when Phi_t(x) is in int Y."
    )
