"""Leaf b6-focus-f-f2-a2: the finite HIT / positive-speed-escape witness, attacked adversarially.

Child f2 of parent F: "Return a finite HIT or positive-speed-escape witness."  The residual names
twelve code/read joins.  This program checks every part of that child that is algebra, exact
arithmetic or finite-model logic, and machine-checks the two counterexamples the leaf uses:

A. the vector Lagrange identity behind the far-body radial equation, symbolically and at exact
   states (the only one of the twelve joins that is a mathematical identity);
B. the exact counterexample to the exact-HIT reading: a symmetric line start of masses 1, 1, 1 at
   -1, 0, 1 with velocities -1, 0, 1 and G = 1/1000, and size d = 100/101.  The code's first hit
   test fires at time 0 (a gap of 1 is within d * 101/100 = 1) while every gap at time 0 is
   strictly above d; and the all-part certificate says every distance grows, so there is no exact
   HIT at all;
C. the finite witness schema, the code-length count of the dovetail, and a finite model of the
   `first` search: with `first` every hit / bound-leave / loose-leave event yields a finite
   witness; without `first` a loose-pair positive-speed escape is not returned;
D. the six answer labels and the F2 subset.

No float is used.  Read joins (the model-to-code statements) are listed in the `.md`, not claimed
here.
"""

from fractions import Fraction as Q

from chemlean import *

# =====================================================================================
# A. The vector Lagrange identity (join V1).
# =====================================================================================


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


@theorem
def the_lagrange_identity_holds_in_three_components():
    """|a|^2 |b|^2 - (a.b)^2 = |a x b|^2, as a polynomial identity in six real components.

    This is the full three-dimensional identity, not a scalar restatement: the right side is the
    sum of the three squared components of the cross product.
    """
    a1, a2, a3, b1, b2, b3 = (unknown(n) for n in ("a1", "a2", "a3", "b1", "b2", "b3"))
    return show(
        (a1**2 + a2**2 + a3**2) * (b1**2 + b2**2 + b3**2) - (a1 * b1 + a2 * b2 + a3 * b3) ** 2
        == (a2 * b3 - a3 * b2) ** 2 + (a3 * b1 - a1 * b3) ** 2 + (a1 * b2 - a2 * b1) ** 2,
    )


@theorem
def the_far_body_distance_has_no_across_part_in_its_rate():
    """R'' = (|Y'|^2 - R'^2)/R + Y''.N, when R = |Y|, N = Y/R, R' = Y.Y'/R.

    With B = |Y'|^2, u = Y.Y', e = Y''.N, the rate of R' = u/R is
    (B + Y.Y'')/R - u^2/R^3 = (B + e R)/R - u^2/R^3, which is (B - (u/R)^2)/R + e.
    """
    R, B, u, e = (unknown(n) for n in ("R", "|Y'|^2", "Y dot Y'", "Y'' dot N"))
    with given(R > 0):
        return show((B + e * R) / R - u**2 / R**3 == (B - (u / R) ** 2) / R + e)


@theorem
def the_spin_squared_is_R_squared_times_the_across_speed_squared():
    """j^2 = |Y x Y'|^2 = R^2 |Y'|^2 - (Y.Y')^2 = R^2 (|Y'|^2 - R'^2), by the Lagrange identity.

    Thus j^2/R^3 is the across-speed squared over R, and R'' = j^2/R^3 + Y''.N.
    """
    R, B, u, j2 = (unknown(n) for n in ("R", "|Y'|^2", "Y dot Y'", "j^2"))
    with given(R > 0, j2 == R**2 * B - u**2):
        return show(j2 / R**3 == (B - (u / R) ** 2) / R)


_POS = [(Q(3), Q(4), Q(12)), (Q(2), Q(3), Q(6)), (Q(1), Q(4), Q(8)), (Q(6), Q(2), Q(3))]
_RAD = [Q(13), Q(7), Q(9), Q(7)]
_VEL = [
    (Q(1, 2), Q(-1), Q(2)),
    (Q(3), Q(1, 3), Q(-1, 5)),
    (Q(-2), Q(5), Q(1, 7)),
    (Q(1), Q(1), Q(1)),
]
_ACC = [
    (Q(1, 5), Q(-2), Q(3, 7)),
    (Q(0), Q(1), Q(-1)),
    (Q(2), Q(1, 2), Q(1, 3)),
    (Q(-1), Q(0), Q(4)),
]


@theorem
def the_vector_identity_holds_at_exact_rational_states():
    """At four rational 3-D states: R = |Y|, R' = Y.Y'/R, j^2 = |Y x Y'|^2, R'' = j^2/R^3 + Y''.N.

    R'' is the rate of R' and N = Y/R.  Exact fractions.
    """
    for Y, R, V, A in zip(_POS, _RAD, _VEL, _ACC, strict=True):
        dot_yv = _dot(Y, V)
        rate = dot_yv / R
        j2 = _dot(_cross(Y, V), _cross(Y, V))
        second = (_dot(V, V) + _dot(Y, A)) / R - dot_yv**2 / R**3
        radial = _dot(A, Y) / R
        if j2 != R**2 * _dot(V, V) - dot_yv**2:
            return False
        if second != j2 / R**3 + radial:
            return False
        if rate != dot_yv / R:
            return False
    return True


# =====================================================================================
# B. The exact counterexample to the exact-HIT reading.
# =====================================================================================

_G = Q(1, 1000)  # A positive, exact strength of gravity.
_SIZE = Q(100, 101)  # The hit distance d.
_MASSES = (Q(1), Q(1), Q(1))
_PLACES = (Q(-1), Q(0), Q(1))
_VELOCITIES = (Q(-1), Q(0), Q(1))
_PAIRS = ((0, 1), (0, 2), (1, 2))


def _gap_squared(i, j):
    return (_PLACES[i] - _PLACES[j]) ** 2


def _energy():
    """T - U for the symmetric line start, with G exact.  All numbers are exact fractions."""
    kinetic = sum(Q(1, 2) * m * v**2 for m, v in zip(_MASSES, _VELOCITIES, strict=True))
    potential = sum(_G * _MASSES[i] * _MASSES[j] / abs(_PLACES[i] - _PLACES[j]) for i, j in _PAIRS)
    return kinetic - potential


def _all_part_arithmetic():
    """The six conditions of `for_ever_parting.all_part` at the start, as exact fractions.

    `growing` is the rate of each gap; `slow` is half of it; `share` is 1 / (w r).  The test
    returns the slows only if every `growing` is positive and every `slow - lost` is positive,
    where `lost = G ((m_i + m_j) share_k + m_third * sum of the other shares)`.
    """
    sizes, growing, slows, shares = [], [], [], []
    for i, j in _PAIRS:
        gap = _PLACES[i] - _PLACES[j]
        pace = _VELOCITIES[i] - _VELOCITIES[j]
        size = abs(gap)
        grow = gap * pace / size  # The signed rate of the one-dimensional gap.
        if grow <= 0:
            return None
        sizes.append(size)
        growing.append(grow)
        slows.append(grow / 2)
    for w, r in zip(slows, sizes, strict=True):
        shares.append(1 / (w * r))
    lost = []
    for k, (i, j) in enumerate(_PAIRS):
        third = 3 - i - j
        others = sum(x for n, x in enumerate(shares) if n != k)
        lost.append(_G * ((_MASSES[i] + _MASSES[j]) * shares[k] + _MASSES[third] * others))
    return sizes, growing, slows, shares, lost


@theorem
def the_counterexample_has_positive_energy():
    """T = 1, U = 1/400, so E = 399/400 > 0.  The code skips `_least_for_ever` and reads the
    first-step hit test."""
    return _energy() == Q(399, 400) and _energy() > 0


@theorem
def every_gap_of_the_counterexample_at_time_zero_is_strictly_above_the_size():
    """The three gaps are 1, 2, 1; the least is 1 > d = 100/101.  So there is no exact HIT(d) at
    time 0, and the least gap over the pairs exceeds d."""
    gaps = [abs(_PLACES[i] - _PLACES[j]) for i, j in _PAIRS]
    return gaps == [Q(1), Q(2), Q(1)] and min(gaps) == 1 and all(g > _SIZE for g in gaps)


@theorem
def the_initial_hit_test_fires_at_time_zero_on_the_counterexample():
    """The code's first test is `apart <= (near * 101 / 100)^2`, with `apart` the squared gap.

    With near = 100/101 the margin is exactly 1, so the squared gap 1 of the pair (0, 1) passes.
    It is the first pair, so the reported witness is pair (0, 1), time 0, distance 1.
    """
    margin = _SIZE * Q(101, 100)
    return (
        margin == 1
        and _gap_squared(0, 1) == 1
        and _gap_squared(0, 1) <= margin**2
        and _PAIRS[0] == (0, 1)
        and abs(_PLACES[0] - _PLACES[1]) == 1
    )


@theorem
def the_all_part_test_says_yes_on_the_counterexample():
    """All three gaps grow (rates 1, 2, 1), and every `slow - lost` is positive.

    The shares are 2, 1/2, 2; the losts are 13/2000, 1/200, 13/2000; the slows are 1/2, 1, 1/2.
    So the code's `all_part` returns (1/2, 1, 1/2), and
    `for_ever_parting.distances_that_outrun_gravity_grow_for_ever` makes every distance grow from
    the start: no exact HIT(d) ever, not only at time 0.
    """
    found = _all_part_arithmetic()
    return (
        found is not None
        and found[0] == [Q(1), Q(2), Q(1)]
        and found[1] == [Q(1), Q(2), Q(1)]
        and found[2] == [Q(1, 2), Q(1), Q(1, 2)]
        and found[3] == [Q(2), Q(1, 2), Q(2)]
        and found[4] == [Q(13, 2000), Q(1, 200), Q(13, 2000)]
        and all(w - lost > 0 for w, lost in zip(found[2], found[4], strict=True))
    )


# =====================================================================================
# C. The witness schema, the code-length count, and the `first` search model.
# =====================================================================================

# The finite fields of the two F2 answers, read from `any_start._fate` (`_fate` and its callers).
WITNESS_FIELDS = {
    "hit": ("pair", "distance", "time"),
    "leaves": ("leaver", "speed", "within", "time"),
}


@theorem
def each_f2_witness_has_at_most_four_finite_fields():
    """A hit witness is (pair, distance, time); a leaver witness is (leaver, speed, within, time).

    Pair/leaver are indices. A distance, speed, or time field can be an inexact `Quantity` ball
    represented by three integers; it need not be an exact rational. Every field is nevertheless
    finite, so the encoding is a finite word and no limit object enters.
    """
    return (
        set(WITNESS_FIELDS) == {"hit", "leaves"}
        and all(len(fields) <= 4 for fields in WITNESS_FIELDS.values())
        and len(WITNESS_FIELDS["leaves"]) == 4
        and len(set(WITNESS_FIELDS["hit"]) | set(WITNESS_FIELDS["leaves"])) == 6
    )


def _words_of_length_at_most(alphabet, length):
    """The number of nonempty words over `alphabet` letters with length from 1 to `length`."""
    return sum(alphabet**k for k in range(1, length + 1))


@theorem
def the_words_of_bounded_code_length_are_finitely_many():
    """The T2 dovetail enumeration needs a finite list at each length.

    Over two letters, 1..5 has 2 + 4 + 8 + 16 + 32 = 62 words; over three letters, 1..3 has
    3 + 9 + 27 = 39.  Both are the exact sums, so the list at length s is finite and computed from
    s alone.  This is the arithmetic of "enumerate the witnesses by code length".
    """
    return (
        _words_of_length_at_most(2, 5) == 62
        and _words_of_length_at_most(2, 5) == 2**6 - 2
        and _words_of_length_at_most(3, 3) == 39
        and _words_of_length_at_most(1, 7) == 7
    )


def _first_search(event, first):
    """A finite model of `any_start._search` at a sample where one event is present.

    `event` is "none", "hit", "bound" or "loose": no event; two hit; a leaver of a bound pair;
    a leaver of a loose pair.  Returns the answer at that sample or None (keep walking).

    Read from `_search.ask` and `_one_that_leaves`: a hit is returned by `_walk` before `ask`;
    `all_part` (an F2-independent answer) is not in this model; a leaver is returned at once
    when `first`; otherwise it is returned only after `never_this_near` (a bound pair) says the
    two never come within d.  A loose pair can never pass `never_this_near`.
    """
    if event == "hit":
        return "hit"
    if event in ("bound", "loose") and first:
        return "leaves"
    if event == "bound" and not first:
        return "still_walking"  # `never_this_near` may yet say yes (or a hit may come).
    return None  # no event, or a loose pair with `first` off: the walk does not return here.


@theorem
def the_first_mode_returns_every_hit_or_leaving_witness():
    """With `first` on, every hit, bound leaver and loose leaver is answered at the sample.

    Without `first`, a loose-pair positive-speed escape is not answered (`_search.ask` returns
    None: `never_this_near` needs a bound pair), so the walk can go on for ever. A bound-pair
    leaver is not answered at the sample either; it waits for `never_this_near`, which is F2's
    default route. So `first` is what the unqualified reading needs; F2's bound-pair reading
    does not need it.
    """
    return (
        all(_first_search(e, True) in ("hit", "leaves") for e in ("hit", "bound", "loose"))
        and _first_search("none", True) is None
        and _first_search("loose", False) is None
        and _first_search("hit", False) == "hit"
        and _first_search("bound", False) == "still_walking"
    )


# =====================================================================================
# D. The six answers, and the F2 subset.
# =====================================================================================

ANSWERS = ("stay", "part", "leaves_final", "leaves_open", "hit", "together")


def search_labels():
    """The terminal labels of `what_happens_to -> _search`, from the code's control-flow graph.

    Read from `any_start.chem.py` and `settled_by._walk`; the same graph as
    `b4-f-foundations-parent-d-assembly.search_labels`.
    """
    graph = {
        "enter": [("least found and above near", "stay"), ("otherwise", "first_hit")],
        "first_hit": [("a pair within 1.01 near", "hit"), ("otherwise", "walk")],
        "walk": [
            ("_advance reports a hit", "hit"),
            ("sample returns an answer", "ask"),
            ("horizon, leaver, no pair floor", "leaves_open"),
            ("horizon, otherwise", "together"),
        ],
        "ask": [
            ("all_part says yes", "part"),
            ("first and a leaver", "leaves_open"),
            ("never_this_near says yes", "leaves_final"),
            ("otherwise", "walk"),
        ],
    }
    labels, seen = set(), set()

    def walk(node):
        if node in seen:
            return
        seen.add(node)
        for _, nxt in graph[node]:
            if nxt in graph:
                walk(nxt)
            else:
                labels.add(nxt)

    walk("enter")
    return labels


@theorem
def the_search_answers_are_exactly_the_six_labels():
    """The terminals are exactly the six answers; nothing else is produced, and each occurs."""
    return search_labels() == set(ANSWERS) and len(set(ANSWERS)) == 6


@theorem
def the_f2_answers_are_the_hit_and_the_two_leaves():
    """F2's witnesses are carried by `hit`, `leaves_final` and `leaves_open`.

    `leaves_open` carries the leaver and its speed but not the pair floor; `leaves_final` carries
    both; `hit` carries the pair and distance.  `stay`, `part` and `together` carry no F2 witness.
    """
    f2 = search_labels() & {"hit", "leaves_final", "leaves_open"}
    return f2 == {"hit", "leaves_final", "leaves_open"} and search_labels() - f2 == {
        "stay",
        "part",
        "together",
    }


# Prints:
#
#     F2 witness leaf: exact-HIT reading refuted; the bound-pair search returns the witness;
#     twelve code/read joins named in the .md
#
@main
def report():
    print("F2 witness leaf: exact-HIT reading refuted; the bound-pair search returns the witness;")
    print("twelve code/read joins named in the .md")
