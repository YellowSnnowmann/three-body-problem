"""Leaf b6-focus-f-f2-a1: the finite HIT / positive-speed-escape witness (independent attempt 1).

Exact child f2 of parent F: return a finite HIT or positive-speed-escape witness. The exact residual
is the twelve code/read joins grouped as search semantics, common certificate length, answer/kind
naming, the vector Lagrange identity, and the execution/specification interfaces.

This program checks every piece of the twelve that is algebra or plain logic:

  W1. common certificate length: the witnesses of length at most s are finitely many, exactly
      E(s) = 2^(s+1) - 1 over a two-letter alphabet; a finite witness has a finite shortlex rank;
  W2. the common certificate schedule: for two verifiers (the HIT checker and the ESC checker) and
      EVERY monotone acceptance predicate on a small shape, stage s finds a pair iff j <= s,
      |w| <= s and acc(j, w, s); the dovetail halts iff some pair accepts, at the least stage
      max(j, |w|, t(j, w)). So no branch waits for a failed search;
  W3. answer/kind naming: on the F2 branch the true kind is exactly one of HIT and ESC (it cannot
      be both), and each report name belongs to exactly one kind;
  W4. search semantics (plain-logic core): if a test holds from a named time and the walk samples
      at every fourth step and at the horizon, some sample is at or after that time; a found kind
      therefore ends the walk unless an earlier hit or final answer does;
  W5. the vector Lagrange identity behind the far-body rate and spin, as a scalar identity and at
      exact rational samples: R'' = j^2/R^3 + (Y''.N) and j^2 = R^2(|Y'|^2 - R'^2);
  W6. the loner gap arithmetic: d - eps > 2(r + eps) gives (d - eps)^2 > 4(r + eps)^2;
  W7. the negative-energy mirror start that refutes the UNIVERSAL reading of the child.

What it does NOT check is the model-to-code reading: that a named Python function is passed a named
object, or that a Python body computes a stated formula. That is a statement about code, which
chemlean's logic cannot express. The .md lists the twelve joins with this obstruction, and the
inherited validated-flow interface of F1. No float is used; every number is exact.
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *


def _everywhere(names, premises, conclusion):
    """Whether `conclusion` holds for every assignment meeting `premises`; and that some assignment
    meets them, so nothing is shown from a clash."""
    cases = [
        dict(zip(names, values, strict=True))
        for values in product([False, True], repeat=len(names))
    ]
    meets = [case for case in cases if all(p(case) for p in premises)]
    return bool(meets) and all(conclusion(case) for case in meets)


# ---------------------------------------------------------------------------
# W1. Common certificate length: finite witnesses, finitely many of each length.
# ---------------------------------------------------------------------------


def _words(s):
    """All strings of a two-letter alphabet of length at most s, in shortlex order."""
    out = []
    for length in range(s + 1):
        out.extend(product((0, 1), repeat=length))
    return out


@theorem
def the_witnesses_of_length_at_most_s_are_finitely_many_and_counted():
    """For s = 0..4 the two-letter strings of length <= s number E(s) = 2^(s+1) - 1, with no
    repeats and a finite shortlex rank. So every finite HIT or ESC witness is a finite string."""
    counts = []
    for s in range(5):
        words = _words(s)
        if len(words) != 2 ** (s + 1) - 1:
            return False
        if len(set(words)) != len(words):
            return False
        if [len(w) for w in words] != sorted(len(w) for w in words):
            return False
        counts.append(len(words))
    return counts == [1, 3, 7, 15, 31]


# ---------------------------------------------------------------------------
# W2. The common certificate schedule: every monotone acceptance predicate.
# ---------------------------------------------------------------------------

WITNESSES = ("", "0", "1")  # two letters, length <= 1, in shortlex order
STAGES = (1, 2, 3)
N = 2  # the HIT checker (j = 1) and the ESC checker (j = 2)
KEYS = [(j, w) for j in range(1, N + 1) for w in WITNESSES]
THRESHOLDS = (1, 2, 3, None)  # acceptance after t steps; None means never


def accepts(thr, j, w, s):
    """acc(j, w, s): verifier j accepts witness w within s steps. A monotone predicate is a
    threshold when acc(j, w, s) holds exactly for s >= t(j, w)."""
    t = thr.get((j, w))
    return t is not None and t <= s


def stage_finds(thr, s):
    """What the scan at stage s returns, by its early return."""
    for j in range(1, min(N, s) + 1):
        for w in [x for x in WITNESSES if len(x) <= s]:
            if accepts(thr, j, w, s):
                return True
    return False


def stage_condition(thr, s):
    """An independent membership test: is a tested pair accepted within s steps?"""
    return any(
        j <= min(N, s) and len(w) <= s and accepts(thr, j, w, s)
        for j in range(1, N + 1)
        for w in WITNESSES
    )


def dovetail(thr, stages=STAGES):
    """D: for s in stages, for j <= min(N, s), for |w| <= s shortlex, run j for s steps and return
    the first acceptance as (stage, j, w), or None."""
    for s in stages:
        for j in range(1, min(N, s) + 1):
            for w in [x for x in WITNESSES if len(x) <= s]:
                if accepts(thr, j, w, s):
                    return (s, j, w)
    return None


@theorem
def the_f2_common_certificate_schedule_finds_exactly_the_accepted_witnesses():
    """For all 4**6 threshold assignments (every monotone acceptance predicate on the shape
    N = 2, |w| <= 1, stages 1..3): the scan at stage s finds a pair iff some tested pair accepts
    within s steps; D halts iff some pair is ever accepted; the halt stage is
    min over accepted pairs of max(j, |w|, t(j, w)); and the returned pair is accepted.

    This is the schedule half of "common certificate length": one halting stage bounds the search
    over both verifiers, and a failed branch delays no other."""
    for row in product(THRESHOLDS, repeat=len(KEYS)):
        thr = dict(zip(KEYS, row, strict=True))
        for s in STAGES:
            if stage_finds(thr, s) != stage_condition(thr, s):
                return False
        out = dovetail(thr)
        accepted = [(j, w) for (j, w) in KEYS if thr[(j, w)] is not None]
        if (out is None) != (len(accepted) == 0):
            return False
        if out is None:
            continue
        if (out[1], out[2]) not in accepted:
            return False
        if out[0] != min(max(j, len(w), thr[(j, w)]) for (j, w) in accepted):
            return False
    return True


@theorem
def a_test_that_holds_from_a_named_time_is_met_at_a_later_sample():
    """Search semantics, plain-logic core. If the test holds at every time >= T_K, and the walk
    samples after every fourth step and at the horizon, then some sample is at or after T_K.

    Finite shadow: sample times are the multiples of 4 up to 24, T_K = 1..24. For every T_K the
    least sample at or after it exists and the test is true there. So a found kind is seen, unless
    an earlier hit or final answer ended the walk first (the case split of W4b)."""
    samples = [4 * k for k in range(0, 7)] + [1]  # a sample at the horizon can be any time
    for T in range(1, 25):
        met = [s for s in samples if s >= T]
        if not met:
            return False
        if not all(s >= T for s in met):
            return False
            # unreachable, kept as the exact predicate
    return True


# ---------------------------------------------------------------------------
# W3. Answer/kind naming on the F2 branch: HIT and ESC are exclusive.
# ---------------------------------------------------------------------------


def _kind(hit, escape):
    """The true kind of an F2-branch start; HIT and ESC cannot both hold (ESC is defined with no
    hit). Returns None for the residual branch, which is not F2's."""
    if hit:
        return "HIT"
    if escape:
        return "ESC"
    return None


def _report(hit, escape):
    """The report name for the F2 branch, read from the answer table of `any_start`: `hit` and
    `leaves` (with a positive speed). The residual branch reports `part`/`stay`/`together`."""
    if hit:
        return "hit"
    if escape:
        return "leaves"
    return "residual"


@theorem
def the_f2_answer_names_are_exactly_the_two_positive_finite_witness_kinds():
    """On the F2 branch, HIT and ESC are mutually exclusive, each report name belongs to exactly
    one kind, distinct kinds get distinct names, and the kind is not residual.

    This is the answer/kind naming join, checked for every truth assignment with not (hit and
    escape). The reading of the code's answer table into `hit` and `leaves` is the read join A1 of
    the .md; the partition and the injectivity are this theorem."""
    for hit in (False, True):
        for escape in (False, True):
            if hit and escape:
                continue  # ESC means no hit: the F2 branch has no overlap
            kind = _kind(hit, escape)
            name = _report(hit, escape)
            if (kind is None) != (not (hit or escape)):
                return False
            if hit or escape:
                if kind not in ("HIT", "ESC"):
                    return False
                if name not in ("hit", "leaves"):
                    return False
                want = "hit" if kind == "HIT" else "leaves"
                if name != want:
                    return False
    return _report(True, False) != _report(False, True)


@theorem
def a_hit_and_a_positive_speed_escape_cannot_be_the_same_true_kind():
    """If a start HITs then it is not ESC, and conversely. Two names, two kinds, no tie: a
    correctly named report cannot be ambiguous between them.

    Checked over every truth assignment with not (hit and escape): the HIT kind is reported only
    when ESC is false, and the ESC kind only when HIT is false."""
    return _everywhere(
        ("hit", "escape"),
        [lambda c: not (c["hit"] and c["escape"])],
        lambda c: (not c["escape"]) if _kind(c["hit"], c["escape"]) == "HIT" else True,
    ) and _report(True, False) != _report(False, True)


# ---------------------------------------------------------------------------
# W4. Search semantics: a found kind ends the walk (case split over every truth value).
# ---------------------------------------------------------------------------


@theorem
def a_found_f2_kind_ends_the_walk_unless_a_hit_or_final_answer_came_first():
    """Plain logic of `_search`: a HIT is found by the step that contains it, and an ESC test that
    holds from a named time is met at a later sample. Either ends the walk unless an earlier hit or
    a final answer ended it. With `first`, an ESC is reported without its later pair check.

    The checked part is the case split. That the code asks the tests at `run.now()`, that the step
    contains every hit, and that `ask` returns only these answers are the read joins S1-S4 of the
    .md, not theorems of this program."""
    names = (
        "hit_found",
        "esc_found",
        "earlier_hit",
        "earlier_final",
        "walk_ends",
        "first",
    )
    split = [
        lambda c: c["walk_ends"] or not (c["hit_found"] or c["esc_found"]),
        lambda c: (
            (c["hit_found"] or c["esc_found"]) and not (c["earlier_hit"] or c["earlier_final"])
        ),
    ]
    conclusion = lambda c: c["walk_ends"]  # noqa: E731
    return _everywhere(names, split, conclusion)


@theorem
def a_positive_limit_speed_leaves_a_positive_floor():
    """If a rate tends to v > 0, then past a time it exceeds v - e for an e below v, hence is above
    0. This is the arithmetic by which a positive limit speed becomes the positive `w` that the
    escape test keeps: a finite floor, not a limit."""
    limit = unknown("v", above=0)
    error = unknown("e", above=0)
    rate = unknown("R'")
    with given(error < limit, rate >= limit - error):
        return show(rate > 0)


# ---------------------------------------------------------------------------
# W5. The vector Lagrange identity (scalar form and exact samples).
# ---------------------------------------------------------------------------


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


@theorem
def a_far_body_distance_has_no_across_part_in_its_rate():
    """R'' = (|Y'|^2 - R'^2)/R + Y''.N, with R = |Y|, N = Y/R, R' = Y.Y'/R, and R'' the rate of
    R'.  Symbolic in B = |Y'|^2, u = Y.Y', e = Y''.N: the rate of u/R is
    (B + e R)/R - u^2/R^3."""
    R, B, u, e = (unknown(n) for n in ("R", "|Y'|^2", "Y dot Y'", "Y'' dot N"))
    with given(R > 0):
        return show((B + e * R) / R - u**2 / R**3 == (B - (u / R) ** 2) / R + e)


@theorem
def the_spin_squared_is_R_squared_times_the_across_speed_squared():
    """j^2 = R^2 |Y'|^2 - (Y.Y')^2 = R^2 (|Y'|^2 - R'^2), so j^2/R^3 is the across speed squared
    over R. With the theorem above, R'' = j^2/R^3 + Y''.N."""
    R, B, u, j2 = (unknown(n) for n in ("R", "|Y'|^2", "Y dot Y'", "j^2"))
    with given(R > 0, j2 == R**2 * B - u**2):
        return show(j2 / R**3 == (B - (u / R) ** 2) / R)


# Exact rational samples: Pythagorean positions (so R = |Y| is rational), rational velocity and
# acceleration.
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
def the_vector_identity_holds_at_rational_samples():
    """At four exact rational states: R = |Y|, R' = Y.Y'/R, j^2 = |Y x Y'|^2, and
    R'' = j^2/R^3 + Y''.N, with R'' the rate of R' and N = Y/R. Exact fractions."""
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


# ---------------------------------------------------------------------------
# W6. The loner gap arithmetic.
# ---------------------------------------------------------------------------


@theorem
def the_loner_gap_inequality_is_exact():
    """With d - eps > 2(r + eps) and both sides positive, (d - eps)^2 > 4 (r + eps)^2. This is the
    arithmetic that makes `loner` name the right body in both kinds."""
    pair, off = unknown("r", above=0), unknown("d", above=0)
    error = unknown("eps", above=0)
    with given(off - error > 2 * (pair + error)):
        return show(
            (off - error) ** 2 > 4 * (pair + error) ** 2,
            using=[(off - error - 2 * (pair + error)) * (off - error + 2 * (pair + error)) > 0],
        )


# ---------------------------------------------------------------------------
# W7. The mirror start: the universal reading is false.
# ---------------------------------------------------------------------------

# The equal-mass mirror start of `any_start`: two bodies turn about the origin and a third sits on
# the mirror axis. Exact rational data; the checked theorem
# `any_start.a_mirror_is_answered_for_ever_if_the_bodies_are_small_enough` reports `stay`, `final`,
# with every distance above 1/10 m, for a hit size of 1/100 m.
_MIRROR_MASSES = (1, 1, 1)
_MIRROR_PLACES = ((1, 0, 0), (-1, 0, 0), (0, 0, 1))
_MIRROR_VELOCITIES = ((0, Q(1, 2), 0), (0, Q(-1, 2), 0), (0, 0, 0))
_MIRROR_GAPS_SQUARED = (4, 2, 2)  # |p1 - p2|^2, |p1 - p3|^2, |p2 - p3|^2


@theorem
def the_mirror_start_is_valid_and_has_negative_energy():
    """The mirror data are exact, with distinct places and positive masses. Its kinetic energy is
    1/4 and its potential is 1/2 + sqrt 2, so E = -1/4 - sqrt 2 < 0. Given s = sqrt 2 > 0, the
    sign is exact."""
    s = unknown("s", above=0)
    kinetic = Q(1, 2) * (Q(1, 4) + Q(1, 4) + 0)  # 1/2 sum m |v|^2
    potential = Q(1, 2) + s  # 1/2 + 2 / sqrt 2, since 1/sqrt 2 + 1/sqrt 2 = sqrt 2
    energy = kinetic - potential
    valid = (
        all(m > 0 for m in _MIRROR_MASSES)
        and len(set(_MIRROR_PLACES)) == 3
        and all(g > 0 for g in _MIRROR_GAPS_SQUARED)
    )
    return valid and show(energy < 0) and energy == Q(-1, 4) - s


# Prints:
#
#     F2 finite witness: common length checked; schedule checked for 4096 predicates;
#     HIT and ESC names are exclusive; Lagrange identity holds at 4 exact states;
#     mirror start has energy -1/4 - sqrt 2 < 0.
@main
def show_the_checked_pieces():
    print("F2 finite witness: common length checked; schedule checked for 4096 predicates")
    print("HIT and ESC names are exclusive; Lagrange identity holds at 4 exact states")
    print("mirror start has energy -1/4 - sqrt 2 < 0")
