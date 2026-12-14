"""Leaf B for the planar starts: all three bodies and their velocities lie in one plane.

`the_end_state` leaves one leaf open for every start with E < 0 and no symmetry: B, a set J of
states that the motion carries from turn to turn of the far body, for ever. This file takes the
**planar** case, 30 of the 195 starts (`data/kam_for_the_195.csv`, column `plane`), and breaks B
into smaller claims that are proved, refuted, assumed, or open. It proves no start to stay, and it
does not close B. Floats appear only in the output, and in `b_planar_map.py`, which guesses.

**What planarity gives, exactly.** (Tags: proved here by the prover or by whole-number counting;
assumed = a textbook fact that is named and not shown here.)

1. *The reduced section has 4 dimensions, and so the energy level has 5.* 12 numbers for places and
   velocities; the centre takes 4 (8 left); the turn takes 1 and the spin L, kept and not 0,
   takes 1 (6 left, 3 degrees of freedom); the energy takes 1 (5); the turn of the far body,
   R R' = 0, takes 1 (4). In space the same count gives 8, 7, 6: 4 degrees of freedom. A mirror
   start loses one more degree. Proved: `the_reduced_section_has_four_dimensions`.
2. *The pair's spin is one signed number.* In the plane both spins point along one axis, so
   L = s + S with s the spin of the pair and S that of the far body about the pair's middle, and a
   trip can only move spin from one to the other: s' = Phi_theta, S' = -Phi_theta. The angle
   between the two spin vectors has two values, 0 and pi, and so there is no mutual inclination and
   none of the exchange of inclination and eccentricity that Kozai and Lidov found. Proved:
   `the_pair_and_the_far_body_swap_one_spin` and `two_spins_in_the_plane_meet_at_two_angles`.
3. *At a turn the margin is a function of four numbers.* With R . P = 0 in the plane,
   |R x P| = R P, so the far body's motion is S^2 / (2 N R^2), and
   E_pair - E = U - S^2 / (2 N R^2), where U is the pull on the far body. Proved:
   `at_a_turn_the_margin_is_the_pull_less_the_swing`. And the section is crossed by the motion,
   as f'(R) = -N R'' > 0 at a turn: `a_turn_is_crossed_the_same_way_by_every_motion`.
4. *A pair that is nearly in a line is near a hit, and in the plane that is one condition.* An
   osculating pair with spin s has its pericentre between s^2 / (2 n k) and s^2 / (n k)
   (`a_pair_with_spin_comes_no_nearer_than`). In the plane, s = 0 is one equation, a wall of the
   section that divides it, and s changes sign only through it. In space, s = 0 is three
   equations, so its neighbourhood is thin. **This is where planar is worse, and not better**
   (`a_thin_pair_spin_is_a_fatter_slab_in_the_plane`).

**What it does not give.** Four numbers are free on the section. A kept curve there has 1
dimension, a kept torus 2: no wall either way (`a_torus_fences_only_in_two_degrees`). So the
route of the mirror start B2 (a closed curve of the return map is a wall) cannot be aimed at a
planar start. The tree below lists what is left.

```text
B for a planar start (30 of the 195: 13 settled by long runs, 17 open, none with a symmetry)
|- P1  the turn map F on the reduced section
|  |- P1.1  4 dimensions, from 12 numbers                              proved
|  |- P1.2  F is crossed the same way, so the section is a chart       proved
|  |- P1.3  the margin is the pull less the swing                      proved
|  `- P1.4  F is smooth, symplectic, keeps volume on the section       assumed (textbook)
|- P2  what an invariant set has to be
|  |- P2.1  made of whole motions: no funnel, no box                   proved elsewhere
|  |- P2.2  a set that divides the section has 3 dimensions;           proved (count)
|  |        a KAM torus has 2; a set of dimension <= 2 divides nothing assumed (textbook)
|  |- P2.3  a conserved number besides E and L: none algebraic         assumed (Bruns)
|  `- P2.4  an invariant set that holds the start and is bounded       open
|- P3  the planar increments of one trip
|  |- P3.1  s + S = L: one scalar torque, no inclination               proved
|  |- P3.2  one trip changes E_pair by an integral of the coupling     assumed (Hamilton)
|  |- P3.3  the margin u never falls from trip to trip, on J           open   <- the core
|  |- P3.4  no hit between turns: pericentre >= s^2 / (2 n k)          proved
|  |- P3.5  |s| keeps above a floor on every trip, so s keeps its sign open
|  `- P3.6  the number of starts that planar makes worse (s = 0 wall)  proved (count)
|- P4  closure
|  |- P4.1  P3.3 and P3.5 on every trip give the margin and no hit,    proved (`repeats`)
|  |        at every turn
|  `- P4.2  P2.4 and P3.3 and P3.5, jointly, for a start               open
|- P5  KAM with Taylor models on a planar start
|  |- P5.1  what the pipeline of B2 needs for 3 degrees of freedom     listed (note 14, section 5)
|  `- P5.2  a torus of it fences the start                             refuted (P2.2)
`- P6  the 17 open starts, followed with exact bounds                    measured (data/b_planar)
```

The run of each open start is in `data/b_planar/` (made by `b_planar_map.py`). The exact bounds of
u, v, R, r hold as `what_could_be_kept_map.py` says. The angles, eccentricity and ratio of spins
are floats, a guess. They are read by `quiet_and_wild` below, which uses only fractions and prints
floats.
"""

import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent
_DATA = _HERE / "data"
_rests = use("what_staying_rests_on")

# --- 1. The count of dimensions. ---


@dataclass(frozen=True)
class Count:
    """How many numbers a state of three bodies has, and how many are left after each step."""

    directions: int
    phase: int  # places and velocities of three bodies
    after_centre: int  # centre of mass: place and speed
    after_spin: int  # spin kept, and the turn about it divided out
    after_energy: int
    section: int  # R R' = 0, the turn of the far body
    freedom: int  # degrees of freedom of the reduced system


def count(directions, mirror=False):
    """The count above for three bodies in `directions` (2 or 3) directions.

    The turn group has d (d - 1) / 2 dimensions, and for a spin that is not 0 its stabiliser has
    1 (in the plane, it is the group itself; in space, the turns about the spin). Marsden and
    Weinstein: the reduced space has the phase dimension less the group less the stabiliser. A
    mirror start gives up one more degree of freedom, as `the_end_state` says.
    """
    phase = 3 * directions * 2
    centre = phase - 2 * directions
    turns = directions * (directions - 1) // 2
    spin = centre - turns - 1
    if mirror:
        spin -= 2
    return Count(directions, phase, centre, spin, spin - 1, spin - 2, spin // 2)


@theorem
def the_reduced_section_has_four_dimensions():
    """In the plane the energy level has 5 numbers and the section of the turns has 4; 3 freedoms.

    Space has 8, 7, 6, and so 4 freedoms. A mirror start of the plane has 2. The numbers are
    whole-number counts, and Marsden and Weinstein's reduction is assumed (textbook, not read
    here): the reduced space of a system with a turn group G at a spin value m has dimension
    dim M - dim G - dim G_m.
    """
    plane, space, mirror = count(2), count(3), count(2, mirror=True)
    return (
        (plane.phase, plane.after_centre, plane.after_spin) == (12, 8, 6)
        and (plane.after_energy, plane.section, plane.freedom) == (5, 4, 3)
        and (space.phase, space.after_centre, space.after_spin) == (18, 12, 8)
        and (space.after_energy, space.section, space.freedom) == (7, 6, 4)
        and (mirror.section, mirror.freedom) == (2, 2)
    )


@theorem
def a_torus_fences_only_in_two_degrees():
    """A kept torus has the dimension of the section less 1 only for 2 degrees of freedom.

    With k degrees of freedom the section has 2 k - 2 dimensions and a torus has k - 1: a curve
    in a plane for k = 2, a surface in 4 dimensions for k = 3. A closed set of dimension at most
    n - 2 divides no connected n-dimensional manifold (Hurewicz and Wallman, *Dimension Theory*,
    Chapter IV, theorem IV 4 from memory: not read here). So for k = 3 a torus is no wall, and
    the start has to be *on* it. Proved: the count. Assumed: that theorem.
    """
    rows = [(k, 2 * k - 2, k - 1, (2 * k - 2) - (k - 1)) for k in (1, 2, 3, 4)]
    divides = [k for k, _, _, hole in rows if hole == 1]
    return divides == [2] and count(2).freedom == 3 and count(2, mirror=True).freedom == 2


# --- 2. What the prover carries: the algebra of the plane. ---

_speed2 = unknown("P^2")
_n, _big_n, _r = (unknown(x, above=0) for x in ("n", "N", "R"))
_spin_out, _pull, _e_pair, _e_all = (
    unknown("S out"),
    unknown("U"),
    unknown("E_pair"),
    unknown("E"),
)


@theorem
def at_a_turn_the_margin_is_the_pull_less_the_swing():
    """If R . P = 0 in the plane, E_pair - E = U - S^2 / (2 N R^2), for S the spin of the far body.

    Lagrange's identity in two directions, (R x P)^2 = R^2 P^2 - (R . P)^2, gives S^2 = R^2 P^2
    for S = R x P, P the momentum of the far body about the pair's middle. The energy of the three
    is E = E_pair + P^2 / (2 N) - U, where U is the pull of the far body on the two (the Jacobi
    form of the sum). So at a turn u W = U - S^2 / (2 N R^2): the margin is a function of the
    pair's size and angle (through U), of R, and of S, and S = L - s is a function of the pair's
    spin.
    """
    rx, ry, px, py = (unknown(x) for x in ("Rx", "Ry", "Px", "Py"))
    cross, dot = rx * py - ry * px, rx * px + ry * py
    lagrange = show(cross**2 == (rx**2 + ry**2) * (px**2 + py**2) - dot**2)
    with given(
        _e_all == _e_pair + _speed2 / (2 * _big_n) - _pull,
        _spin_out**2 == _r**2 * _speed2,  # S = R x P, and R . P = 0
    ):
        margin = show(
            _e_pair - _e_all == _pull - _spin_out**2 / (2 * _big_n * _r**2),
            using=[_spin_out**2 == _r**2 * _speed2],
        )
    return lagrange and margin


_rdd, _vr, _eps = unknown("R''"), unknown("V_R"), unknown("S^2 over N R^3", above=0)


@theorem
def a_turn_is_crossed_the_same_way_by_every_motion():
    """With f(R) = S^2 / (2 N R^2) + V(R) and N R'' = S^2 / (N R^3) - V_R, f'(R) = -N R''.

    So where R is largest (R'' < 0) f' > 0: the equation f(R) = E - E_pair has one solution R near
    the turn, and (E_pair, s, the pair's phase, theta) are four numbers that fix the state on the
    section. This is the implicit function theorem, with the rate of R R' as its determinant.
    Here S^2 / (N R^3) is written as one number, as the pair of S and R at the turn.
    """
    f_prime = -_eps + _vr
    with given(_big_n * _rdd == _eps - _vr):
        same = show(f_prime == -_big_n * _rdd)
    with given(_big_n * _rdd == _eps - _vr, _rdd <= 0 * _rdd):
        rises = show(f_prime >= 0 * _rdd, using=[_big_n * _rdd <= 0 * _rdd])
    return same and rises


_s, _s_out, _l, _c = (unknown(x) for x in ("s", "S", "L", "cos(i)"))


@theorem
def the_pair_and_the_far_body_swap_one_spin():
    """If s' = Phi_theta and S' = -Phi_theta, then (s + S)' = 0: L is kept, and S = L - s.

    The pair's spin is the one number that the far body can change. In space there are three, and
    a mutual inclination as a fourth. Here the torque of the far body on the pair is minus the
    derivative of the coupling by the angle theta between the pair and the far body, and Phi
    depends on the angles only through theta, as the turn of both together changes nothing.
    """
    ds, dS, torque = unknown("s'"), unknown("S'"), unknown("Phi_theta")
    with given(ds == torque, dS == -torque):
        return show(ds + dS == 0 * ds)


@theorem
def two_spins_in_the_plane_meet_at_two_angles():
    """|L|^2 = s^2 + S^2 + 2 s S cos(i). If cos^2(i) = 1, |L| = |s + S| or |L| = |s - S|.

    A plane has no mutual inclination: i is 0 or pi. So there is no angle for the pair's spin
    and the far spin to exchange eccentricity with. (That is Kozai and Lidov's mechanism; its
    meaning is textbook, not shown here.)
    """
    with given(_l**2 == _s**2 + _s_out**2 + 2 * _s * _s_out * _c, _c**2 == 1 + 0 * _c):
        return show(
            (_l**2 - (_s + _s_out) ** 2) * (_l**2 - (_s - _s_out) ** 2) == 0 * _l,
            using=[
                (_l**2 - _s**2 - _s_out**2) ** 2 == 4 * _s**2 * _s_out**2 * _c**2,
            ],
        )


_k, _rp, _ecc, _s2 = (unknown(x, above=0) for x in ("k = G m1 m2", "r_p", "ecc", "s^2"))


@theorem
def a_pair_with_spin_comes_no_nearer_than():
    """A pair of spin s, reduced mass n and Kepler energy < 0 has r_p (1 + e) n k = s^2, 0 <= e < 1.

    So s^2 / (2 n k) <= r_p <= s^2 / (n k). The pair keeps a distance d if s^2 >= 2 n k d, and it
    reaches it if s^2 <= n k d. (Kepler: the pair alone. The third body moves it, and what that
    does to s is the open leaf P3.5.)
    """
    with given(_rp * (1 + _ecc) * _n * _k == _s2, _ecc <= 1 + 0 * _ecc):
        return show(_rp >= _s2 / (2 * _n * _k)) and show(_rp <= _s2 / (_n * _k))


_d = unknown("d", above=0)


@theorem
def a_spin_above_a_floor_keeps_the_pair_apart():
    """If s^2 >= 2 n k d at a time, the osculating pair is not nearer than d then (Kepler)."""
    with given(_rp * (1 + _ecc) * _n * _k == _s2, _ecc <= 1 + 0 * _ecc, _s2 >= 2 * _n * _k * _d):
        return show(_rp >= _d, using=[_rp >= _s2 / (2 * _n * _k)])


@theorem
def a_thin_pair_spin_is_a_fatter_slab_in_the_plane():
    """The states with |s| < h on the section: in the plane, a slab of width h round a wall.

    s = 0 is 1 equation in the plane and 3 in space (the spin is a vector there), so the slab
    has the volume of h to the power 1, against h to the power 3. For h small, planar states near
    a hit are many more. Whole-number count, and a power of a small number.
    """
    plane, space = 1, 3
    h = Fraction(1, 100)
    return plane < space and h**plane > h**space and (h**plane) / (h**space) == 10**4


@theorem
def an_invariant_set_with_an_inside_is_made_of_whole_motions():
    """P2.1, called from `what_staying_rests_on`: volume is kept, so no funnel and no box."""
    return _rests.no_wall_is_crossed_one_way_only()


# --- 3. The closure, with two numbers kept. ---

_u, _u0, _e, _lift = (unknown(x) for x in ("u", "u at the start", "e", "u gained"))
_g, _g0, _gain = unknown("sigma"), unknown("sigma at the start"), unknown("sigma gained")


@theorem
def a_margin_and_a_spin_that_no_trip_lowers_hold_at_every_turn():
    """P4.1. With u >= e and sigma >= 0 at the start, and no trip lowering either, both hold always.

    u = (E_pair - E) / W, the margin of `the_end_state`. sigma = s^2 - 2 n k d, so sigma >= 0 is
    the floor of `a_spin_above_a_floor_keeps_the_pair_apart`: no hit at any turn. The `each` lines
    are the open leaves P3.3 and P3.5, assumed here and not shown for any start.
    """
    with given(_u0 >= _e, _g0 >= 0 * _g0):
        return repeats(
            [(_u, _u + _lift), (_g, _g + _gain)],
            start=[(_u, _u0), (_g, _g0)],
            keeps=[_u >= _e, _g >= 0 * _g],
            new=[_lift, _gain],
            each=[_lift >= 0 * _lift, _gain >= 0 * _gain],
        )


@theorem
def leaf_p3_the_margin_and_the_spin_floor_hold_on_every_trip():
    """P3.3 and P3.5 with an invariant set that holds the start (P2.4): the core of planar B.

    What is missing is the one thing missing for every start without a symmetry (`the_end_state`,
    leaf B). The planar case gives it 3 degrees of freedom, a spin that is one signed number, and
    a wall at s = 0, and none of that gives J.
    """
    return sorry(
        "open: for a planar start with E < 0, an exact invariant set J of the reduced section,"
        " with the start in J, on which a trip never lowers u and never lowers s^2 - 2 n k d;"
        " it must be made of whole motions, and it cannot be a torus"
    )


# --- 4. The planar starts, from the tables of `data/`. ---


@dataclass(frozen=True)
class Start:
    """One planar start of the 195: its masses, class, what it needs, and what long runs found."""

    number: int
    masses: str
    shape: str
    needs: str
    window: str
    answer: str


def planar_starts():
    """The starts whose `plane` is `yes` in `data/kam_for_the_195.csv`, joined with two tables."""

    def table(name):
        with (_DATA / name).open(newline="") as file:
            return {int(row["number"]): row for row in csv.DictReader(file)}

    kam, needs, longer = (
        table("kam_for_the_195.csv"),
        table("what_staying_needs.csv"),
        table("any_start_longer.csv"),
    )
    return [
        Start(
            n,
            row["masses"],
            row["class"],
            needs[n]["what is left"],
            needs[n]["leaf"],
            longer[n]["answer"],
        )
        for n, row in sorted(kam.items())
        if row["plane"] == "yes"
    ]


@theorem
def thirty_starts_are_planar_and_none_has_a_symmetry():
    """30 of the 195 are planar, none has a symmetry, and long runs refuted 13 of them."""
    every = planar_starts()
    with (_DATA / "what_staying_needs.csv").open(newline="") as file:
        symmetry = {int(row["number"]): row["symmetry"] for row in csv.DictReader(file)}
    answers = Counter(one.answer for one in every)
    return (
        len(every) == 30
        and all(symmetry[one.number] == "none" for one in every)
        and answers["leaves"] + answers["hit"] == 13
        and answers["late"] + answers["waiting"] == 17
    )


# --- 5. What the runs show. ---


def _fraction(text):
    return Fraction(text)


def runs():
    """For each start of `data/b_planar/`: its turns, with exact bounds and float guesses."""
    out = {}
    for path in sorted((_DATA / "b_planar").glob("[0-9]*.csv")):
        with path.open(newline="") as file:
            out[int(path.stem)] = list(csv.DictReader(file))
    return out


def _mid(row, name):
    return (_fraction(row[f"{name} least"]) + _fraction(row[f"{name} most"])) / 2


def _rough(x):
    """The median of |x(n+1) - 2 x(n) + x(n-1)| over the range of x: 0 on a line, near 1/2 if
    the numbers are shuffled. `None` for fewer than 5 numbers."""
    if len(x) < 5:
        return None
    spread = max(x) - min(x)
    if spread == 0:
        return Fraction(0)
    second = sorted(abs(x[i + 1] - 2 * x[i] + x[i - 1]) for i in range(1, len(x) - 1))
    return second[len(second) // 2] / spread


def quiet_and_wild(rows):
    """What the turns of one start look like, as fractions. It is a guess about the section.

    The turns of the commonest kind (the pair, and so the far body) are taken alone, as a turn of
    another kind is another map. For them: how many, the least and most middle of u and of v, the
    widest bound on u (what the stepper could tell), `rough` of v (see `_rough`), and the least
    R / r. u is kept to its bound by most starts, so only v is read for smoothness.
    """
    kinds = Counter((r["pair"], r["far"]) for r in rows)
    kind, many = kinds.most_common(1)[0]
    same = [r for r in rows if (r["pair"], r["far"]) == kind]
    u, v = [_mid(r, "u") for r in same], [_mid(r, "v") for r in same]
    return {
        "turns": len(rows),
        "kind": kind,
        "share": Fraction(many, len(rows)),
        "u": (min(u), max(u)),
        "u width": max(_fraction(r["u most"]) - _fraction(r["u least"]) for r in same),
        "v": (min(v), max(v)),
        "rough v": _rough(v),
        "R over r": min(_fraction(r["R least"]) / _fraction(r["r most"]) for r in same),
    }


def classify(seen):
    """`too short` (under 10 turns of one kind), `smooth v` (below 1/16), `rough v` (above 1/4),
    or `between`: a label for what `quiet_and_wild` saw, and no more than that."""
    if seen is None or seen["turns"] * seen["share"] < 10 or seen["rough v"] is None:
        return "too short"
    return (
        "smooth v"
        if seen["rough v"] < Fraction(1, 16)
        else "rough v"
        if seen["rough v"] > Fraction(1, 4)
        else "between"
    )


# --- 6. The leaves, as data. ---


@dataclass(frozen=True)
class Leaf:
    """One leaf of the tree: its claim, how it ends, and where it is shown."""

    id: str
    claim: str
    status: str
    where: str


LEAVES = (
    Leaf(
        "P0.1",
        "STAY and NOHIT for the 13 planar starts that long runs settled",
        "refuted",
        "thirty_starts_are_planar_and_none_has_a_symmetry",
    ),
    Leaf(
        "P1.1",
        "4 dimensions on the section, 3 degrees of freedom",
        "proved",
        "the_reduced_section_has_four_dimensions",
    ),
    Leaf(
        "P1.2",
        "the section is crossed the same way: a chart",
        "proved",
        "a_turn_is_crossed_the_same_way_by_every_motion",
    ),
    Leaf(
        "P1.3",
        "at a turn the margin is the pull less the swing",
        "proved",
        "at_a_turn_the_margin_is_the_pull_less_the_swing",
    ),
    Leaf(
        "P1.4",
        "F is smooth, symplectic, keeps volume",
        "assumed",
        "Poincare, Cartan; Marsden and Weinstein",
    ),
    Leaf(
        "P2.1",
        "J is made of whole motions",
        "proved",
        "an_invariant_set_with_an_inside_is_made_of_whole_motions",
    ),
    Leaf(
        "P2.2",
        "a torus is no wall in 3 degrees of freedom",
        "proved",
        "a_torus_fences_only_in_two_degrees",
    ),
    Leaf("P2.3", "no other algebraic kept number", "assumed", "Bruns 1887, from memory"),
    Leaf(
        "P2.4",
        "a bounded invariant set that holds the start",
        "open",
        "leaf_p3_the_margin_and_the_spin_floor_hold_on_every_trip",
    ),
    Leaf(
        "P3.1",
        "one scalar torque; no inclination",
        "proved",
        "the_pair_and_the_far_body_swap_one_spin",
    ),
    Leaf(
        "P3.2",
        "a trip changes E_pair by an integral of the coupling",
        "assumed",
        "Hamilton's equations, Jacobi coordinates",
    ),
    Leaf(
        "P3.3",
        "the margin never falls from trip to trip on J",
        "open",
        "leaf_p3_the_margin_and_the_spin_floor_hold_on_every_trip",
    ),
    Leaf(
        "P3.4",
        "a spin floor keeps an osculating pair apart",
        "proved",
        "a_spin_above_a_floor_keeps_the_pair_apart",
    ),
    Leaf(
        "P3.5",
        "the spin floor holds on every trip",
        "open",
        "leaf_p3_the_margin_and_the_spin_floor_hold_on_every_trip",
    ),
    Leaf(
        "P3.6",
        "near hits are a slab round s = 0, fatter than in space",
        "proved",
        "a_thin_pair_spin_is_a_fatter_slab_in_the_plane",
    ),
    Leaf(
        "P4.1",
        "the two floors on every trip give margin and no hit",
        "proved",
        "a_margin_and_a_spin_that_no_trip_lowers_hold_at_every_turn",
    ),
    Leaf(
        "P4.2",
        "an invariant set J that holds the start, with the two floors on it",
        "open",
        "leaf_p3_the_margin_and_the_spin_floor_hold_on_every_trip",
    ),
    Leaf(
        "P5.1",
        "a Taylor-model KAM proof of a torus, in 3 degrees of freedom (note 14, section 5)",
        "open",
        "leaf_p3_the_margin_and_the_spin_floor_hold_on_every_trip",
    ),
    Leaf(
        "P5.2", "a KAM torus fences a planar start", "refuted", "a_torus_fences_only_in_two_degrees"
    ),
    Leaf("P6", "the 17 open starts, followed with exact bounds", "measured", "runs"),
)


@theorem
def every_leaf_names_what_it_rests_on_here():
    """Each leaf that is not `assumed` names a theorem or a function of this file, and each leaf
    that is `proved` names a theorem that is not open."""
    names = {f for f in globals() if not f.startswith("_")}
    proved = [one for one in LEAVES if one.status == "proved"]
    return all(one.where in names for one in LEAVES if one.status != "assumed") and all(
        one.where != "leaf_p3_the_margin_and_the_spin_floor_hold_on_every_trip" for one in proved
    )


def table_line(number, rows):
    """One line of the table of the runs, for the start `number`, from its rows."""
    if not rows:
        return f"{number:5d}      0  no turn was placed"
    seen = quiet_and_wild(rows)
    pair, far = seen["kind"]
    low, high = (float(x) for x in seen["u"])
    v_low, v_high = (float(x) for x in seen["v"])
    rough = "    -" if seen["rough v"] is None else f"{float(seen['rough v']):5.3f}"
    return (
        f"{number:5d} {seen['turns']:5d} {pair}/{far} {float(seen['share']):6.0%}"
        f"  {low:8.4f} {high:8.4f} {float(seen['u width']):7.1e}"
        f"  {v_low:7.3f} {v_high:7.3f} {rough} {float(seen['R over r']):5.1f}  {classify(seen)}"
    )


# Prints:
#
#     plane: 12 numbers, 8 after the centre, 6 after the spin,
#       5 on the energy level, 4 on the section, 3 degrees of freedom
#     space: 18, 12, 8, 7, 6, 4
#
#     30 planar starts
#       by what they need: {'one energy, of any pair': 26, 'one energy': 3, 'three spins': 1}
#       by shape:          {'nested': 18, 'split, ellipses cross': 12}
#       by long run:       {'late': 13, 'leaves': 7, 'hit': 6, 'waiting': 4}
#
#     P0.1  STAY and NOHIT for the 13 planar starts that long runs settled: refuted
#     P1.1  4 dimensions on the section, 3 degrees of freedom: proved
#     P1.2  the section is crossed the same way: a chart: proved
#     P1.3  at a turn the margin is the pull less the swing: proved
#     P1.4  F is smooth, symplectic, keeps volume: assumed
#     P2.1  J is made of whole motions: proved
#     P2.2  a torus is no wall in 3 degrees of freedom: proved
#     P2.3  no other algebraic kept number: assumed
#     P2.4  a bounded invariant set that holds the start: open
#     P3.1  one scalar torque; no inclination: proved
#     P3.2  a trip changes E_pair by an integral of the coupling: assumed
#     P3.3  the margin never falls from trip to trip on J: open
#     P3.4  a spin floor keeps an osculating pair apart: proved
#     P3.5  the spin floor holds on every trip: open
#     P3.6  near hits are a slab round s = 0, fatter than in space: proved
#     P4.1  the two floors on every trip give margin and no hit: proved
#     P4.2  an invariant set J that holds the start, with the two floors on it: open
#     P5.1  a Taylor-model KAM proof of a torus, in 3 degrees of freedom (note 14, section 5): open
#     P5.2  a KAM torus fences a planar start: refuted
#     P6  the 17 open starts, followed with exact bounds: measured
#     9 proved, 2 refuted, 3 assumed, 5 open, 1 measured
#
#     start turns kind  share      u least   most  width     v least   most  rough  R/r
#      1098    17 02/1   100%    0.4856   0.4856 1.1e-03   -0.579  -0.470 0.001  35.5  smooth v
#      1101     4 02/1   100%    0.0047   0.0047 9.3e-06   -0.855  -0.855     -  63.0  too short
#      1185    92 02/1    53%    0.0451   0.0704 6.1e-04   -0.870  -0.818 0.044   3.1  smooth v
#      1484    86 01/2    50%    0.0374   0.2249 5.2e-04   -0.968  -0.861 0.011   1.0  smooth v
#      1505    19 01/2   100%    0.4102   0.4226 7.7e-04    0.611   0.675 0.140  10.0  between
#      1743    14 01/2   100%    0.1963   0.1964 1.4e-04   -0.851  -0.792 0.002  24.0  smooth v
#      1772    71 01/2   100%    0.6138   0.6162 7.4e-04    0.454   1.196 0.004  13.2  smooth v
#      1916    10 12/0   100%    0.0040   0.0040 6.9e-05   -0.744  -0.744 0.020   8.4  smooth v
#       192    28 12/0    96%    0.4430   0.4460 5.6e-04    0.270   0.630 0.006   7.3  smooth v
#      1987    13 01/2   100%    0.0303   0.0309 1.5e-04   -0.791  -0.791 0.433  30.4  rough v
#       262   598 01/2    68%    0.0634   0.0643 1.2e-03   -0.706  -0.686 0.005   1.7  smooth v
#       317    40 02/1    65%    0.1762   0.2704 1.7e-03   -0.770  -0.660 0.141   2.1  between
#       341     3 02/1   100%    0.0723   0.1117 1.5e-03   -0.241  -0.121     -  10.1  too short
#       376    16 01/2   100%    0.0653   0.0654 1.4e-03   -0.510  -0.505 0.029  12.6  smooth v
#       726     2 01/2   100%    0.0094   0.0094 5.3e-07   -0.956  -0.956     -  35.3  too short
#        89    26 02/1    77%    0.0334   0.0941 2.4e-05   -0.790  -0.711 0.335  10.9  rough v
#        98      0  no turn was placed
@main
def show_the_planar_case():
    """The count, the 30 starts, the leaves, and what the runs of `b_planar_map.py` show."""
    c = count(2)
    print(
        f"plane: {c.phase} numbers, {c.after_centre} after the centre,"
        f" {c.after_spin} after the spin,"
    )
    print(
        f"  {c.after_energy} on the energy level, {c.section} on the section,"
        f" {c.freedom} degrees of freedom"
    )
    s = count(3)
    print(
        f"space: {s.phase}, {s.after_centre}, {s.after_spin}, {s.after_energy},"
        f" {s.section}, {s.freedom}"
    )
    every = planar_starts()
    print()
    print(f"{len(every)} planar starts")
    print("  by what they need:", dict(Counter(one.needs for one in every)))
    print("  by shape:         ", dict(Counter(one.shape for one in every)))
    print("  by long run:      ", dict(Counter(one.answer for one in every)))
    print()
    for one in LEAVES:
        print(f"{one.id}  {one.claim}: {one.status}")
    tally = Counter(one.status for one in LEAVES)
    print(
        ", ".join(f"{tally[k]} {k}" for k in ("proved", "refuted", "assumed", "open", "measured"))
    )
    found = runs()
    if found:
        print()
        print("start turns kind  share      u least   most  width     v least   most  rough  R/r")
        for number, rows in found.items():
            print(table_line(number, rows))
