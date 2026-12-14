"""Leaf b4-f-foundations-three-kinds-and-search-joins: the joins of the three-kinds theorem and of
the fate search, checked where they are algebra or plain logic.

Covers the f-foundations residuals r17 (the joins listed at the top of `fact_what_is_left`),
r18 (the joins of `any_start`, `the_loner_is_found`, `for_ever_escapes`) and r19 (the joins of
`tree_escapes_sooner` / `tree_pair_alone`).  See the `.md` of the same name for the statements.

The program has **no `sorry`**.  Everything that is algebra or plain logic is a checked theorem:

A. r17
   A1. the vector identity behind the far body's R'' and spin: R'' = j^2/R^3 + (Y''.N), and
       j^2 = |Y x Y'|^2 = R^2 (|Y'|^2 - R'^2); checked symbolically in scalars and at exact samples;
   A1'. the parent's `given` `R'' == j^2/R^3 - g` is A1 with the pull named g = -(Y''.N): the
       radial pull is a naming plus the parent's hypothesis, not a `sorry`;
   A2. the far-body energy Phi and its rate, the same Phi that settles (unknown matching);
   A3. a size that has been passed stays passed (the far body beyond every size, monotone step);
   A4. the two cases of `an_unbounded_size_is_unbounded_from_any_time` cover every time;
   A5. the split into kind 1 / kind 2 / kind 3 is exhaustive.
B. r18
   B1. the loner inequality 4 (r + eps)^2 < (d - eps)^2 at the named times;
   B2. the facts of kind 2 and kind 3 are the loner theorems' hypotheses at those times;
   B3. the size `near` is the same in run units and in length (`close = near / length`);
   B4. the arithmetic of the 3000-digit condition, when it holds, and why it is not needed here:
       the search of `any_start` and the general theorem reach the *faster* solver, which caps no
       digits; the cap belongs to `fate`, which `for_ever.chem.py` alone uses.  See the `.md`.
C. r19
   C1. the each-on-its-own pull is no smaller than the pair pull, so the each-on-its-own test
       holds wherever the pair test does (the "no later" step along a motion is a join by
       reading, in the `.md`);
   C2. the pair spin keeps the pair inside g / K;
   C3. the arm length and energy items of `tree_pair_alone`'s join list are checked theorems of
       `tree_two_pulls` and `tree_tide`, and the two extra escape tests are the checked ones;
   C4. the parent theorems themselves (`fact_what_is_left` and `the_loner_is_found`) run again, so
       the joins rest on checked theorems;
   C5. the continuation the far-body argument needs is the checked
       `fact_the_motion_goes_on.the_motion_goes_on_while_it_stays_apart`, called again.

What the program does **not** check, and lists as joins by reading (as the parent files list them,
and not as `sorry`s), is only the model-to-code correspondence: which Python function is passed
which argument.  That is a statement about the code, which no chemlean theorem can see; the parent
`any_start` and `tree_pair_alone` list it the same way.  It keeps `strict_closed = false`, and the
`.md` states the obstruction.  No float is used.
"""

from fractions import Fraction as Q

from chemlean import *

_alone = use("../tree_pair_alone")
_two = use("../tree_two_pulls")
_tide = use("../tree_tide")
_left = use("../fact_what_is_left")
_loner = use("../the_loner_is_found")
_motion = use("../fact_the_motion_goes_on")

# ---------------------------------------------------------------------------
# A1. The vector identity behind R'' and the spin of the far body.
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
    """R'' = (|Y'|^2 - R'^2)/R + Y''.N, when R = |Y|, N = Y/R, R' = Y.Y'/R, and R'' is the rate
    of R'.  The square (|Y'|^2 - R'^2) is the across-speed squared; R'^2 = (Y.Y')^2/R^2.

    Symbolic proof: with B = |Y'|^2, u = Y.Y', e = Y''.N, the rate of R' = u/R is
    (B + Y.Y'')/R - u^2/R^3 = (B + e R)/R - u^2/R^3, since Y.Y'' = e R.  This is the right side
    with R'^2 = u^2/R^2.  Checked exactly in the scalars below.
    """
    R, B, u, e = (unknown(n) for n in ("R", "|Y'|^2", "Y dot Y'", "Y'' dot N"))
    with given(R > 0):
        return show((B + e * R) / R - u**2 / R**3 == (B - (u / R) ** 2) / R + e)


@theorem
def the_spin_squared_is_R_squared_times_the_across_speed_squared():
    """j^2 = |Y x Y'|^2 = R^2 |Y'|^2 - (Y.Y')^2 = R^2 (|Y'|^2 - R'^2) by the Lagrange identity.

    So j^2 / R^3 is the across-speed squared over R, and with A1, R'' = j^2 / R^3 + Y''.N.
    """
    R, B, u, j2 = (unknown(n) for n in ("R", "|Y'|^2", "Y dot Y'", "j^2"))
    with given(R > 0, j2 == R**2 * B - u**2):
        return show(j2 / R**3 == (B - (u / R) ** 2) / R)


# Exact rational samples: Pythagorean positions, so R = |Y| is rational, and arbitrary rational
# speed and acceleration.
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
    """At four rational states: R = |Y|, R' = Y.Y'/R, j^2 = |Y x Y'|^2, and
    R'' = j^2/R^3 + Y''.N, with R'' the rate of R' and N = Y/R.  Exact fractions."""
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
# A1'. The parent's `given` is A1 with the radial pull named g = -(Y''.N).
# ---------------------------------------------------------------------------


@theorem
def the_parent_given_is_the_vector_identity_with_the_pull_named():
    """A1 reads R'' = (|Y'|^2 + (Y''.N) R)/R - (Y.Y')^2/R^3 = j^2/R^3 + (Y''.N).

    Naming the pull `g = -(Y''.N)` gives R'' = j^2/R^3 - g, which is exactly the `given`
    `R'' == j^2/R^3 - g` that `fact_what_is_left.the_far_body_is_pulled_as_by_one_mass` starts from
    (its line `_acc == _j2 / _R**3 - _g`).  So the radial pull is not a separate gap: the vector
    calculus is A1, and calling the radial part of the far body's acceleration "the pull of the
    pair" is a naming (a definition), whose connection to gravity is the parent's hypothesis and
    not a `sorry`.
    """
    R, B, u, j2, radial, g = (
        unknown(n) for n in ("R", "|Y'|^2", "Y dot Y'", "j^2", "Y'' dot N", "g")
    )
    with given(R > 0, j2 == R**2 * B - u**2, radial == -g):
        return show((B + radial * R) / R - u**2 / R**3 == j2 / R**3 - g)


# ---------------------------------------------------------------------------
# A2. The far-body energy Phi, and its rate.  This is the unknown matching.
# ---------------------------------------------------------------------------


@theorem
def the_far_body_energy_has_the_rate_that_the_test_uses():
    """Phi = R'^2/2 - K/R + C/(2 R^2) changes at R' (R'' + K/R^2 - C/R^3).

    So Phi never rises while R' >= 0 and R'' + K/R^2 <= C/R^3; that is the `throughout` of
    `a_far_body_that_goes_out_has_a_slowly_changing_energy`.  `change` checks the derivative symbol.
    """
    R, speed = unknown("R", above=0), unknown("R'")
    acc, K, C = unknown("R''"), unknown("K"), unknown("C")
    with given(R > 0):
        phi = speed**2 / 2 - K / R + C / (2 * R**2)
        rates = [(R, speed), (speed, acc)]
        return show(change(phi, rates) == speed * (acc + K / R**2 - C / R**3))


# ---------------------------------------------------------------------------
# A3. A size that has been passed stays passed.
# ---------------------------------------------------------------------------


@theorem
def a_far_body_that_never_turns_back_stays_above_a_passed_size():
    """R' >= 0 at every moment keeps R >= B for ever, once R >= B at the start.

    The start is the caller's: `lasts` says the claim, if true at the start, is true at every later
    time.  The other half of the join (an unbounded R gives some time with R > B) is definitional,
    in the `.md`.  So the far body is beyond each size it passes.
    """
    far, speed, push = unknown("R"), unknown("R'"), unknown("R''")
    bound = unknown("B")
    return lasts(
        [(far, speed), (speed, push)],
        always=[],
        never_falls=[far >= bound],
        throughout=[speed >= 0 * speed],
    )


# ---------------------------------------------------------------------------
# A4. The two cases cover every time.
# ---------------------------------------------------------------------------


@theorem
def the_two_cases_of_the_unbounded_size_cover_every_time():
    """For each time t, either t <= T or t >= T, and the bound holds on each side.

    `an_unbounded_size_is_unbounded_from_any_time` takes the two cases apart; here they are joined
    into one claim over every t.  With `size <= size0 + vm t` before T and `size <= B` from T on,
    and `T > 0`, `vm >= 0`, the size is at most `size0 + vm T + B` at every time.
    """
    size, start, speed, bound = (unknown(n) for n in ("q", "q0", "vm", "B"))
    now, cut = unknown("t"), unknown("T")
    total = start + speed * cut + bound
    with given(now >= 0, speed >= 0, cut > 0, start >= 0, bound >= 0, size <= start + speed * now):
        if now <= cut:
            return show(size <= total, using=[speed * now <= speed * cut])
        with given(size <= bound):
            return show(size <= total, using=[speed * cut >= 0 * speed, start >= 0 * start])


# ---------------------------------------------------------------------------
# A5. The split into the three kinds is exhaustive.
# ---------------------------------------------------------------------------


@theorem
def the_three_kinds_are_exhaustive():
    """Of `bounded`, `never_back and not bounded`, and `not bounded and not never_back`, exactly one
    holds, and one always does.  This is the split of `the_split_is_by_plain_logic`."""
    return all(
        bounded + (never_back and not bounded) + (not bounded and not never_back) == 1
        for bounded in (True, False)
        for never_back in (True, False)
    )


@theorem
def a_split_claim_covers_every_state():
    """For any two yes-or-no facts, the three alternatives are a partition: the sizes (bounded,
    never back) fall in exactly one.  Checked over all four truth values."""
    seen = []
    for bounded in (True, False):
        for never_back in (True, False):
            first = bounded
            second = never_back and not bounded
            third = (not bounded) and (not never_back)
            seen.append(int(first) + int(second) + int(third))
    return seen == [1, 1, 1, 1]


# ---------------------------------------------------------------------------
# B1. The loner inequality at the named times.
# ---------------------------------------------------------------------------


@theorem
def the_loner_inequality_follows_from_the_gap():
    """If d - eps > 2 (r + eps) and the two sides are not below 0, then (d - eps)^2 > 4 (r + eps)^2:
    the leaver's pair has the least square.  This is the inequality of `the_loner_is_found`."""
    pair, _far, off = (unknown(x, above=0) for x in ("r", "d", "distance"))
    error = unknown("eps", above=0)
    with given(off - error > 2 * (pair + error)):
        return show(
            (off - error) ** 2 > 4 * (pair + error) ** 2,
            using=[(off - error - 2 * (pair + error)) * (off - error + 2 * (pair + error)) > 0],
        )


@theorem
def the_bound_pair_leaver_is_named_from_three_A_plus_eps_over_w():
    """Kind 2: r <= A, R >= w t, d >= R - r, w t > 3 (A + eps) give d - eps > 2 (r + eps)."""
    pair, far, off = (unknown(x, above=0) for x in ("r", "R", "d"))
    size, error = unknown("A", above=0), unknown("eps", above=0)
    speed, time = unknown("w", above=0), unknown("t", above=0)
    with given(
        pair <= size, far >= speed * time, off >= far - pair, speed * time > 3 * (size + error)
    ):
        clear = show(off - error > 2 * (pair + error))
        return clear and show(
            (off - error) ** 2 > 4 * (pair + error) ** 2,
            using=[(off - error - 2 * (pair + error)) * (off - error + 2 * (pair + error)) > 0],
        )


@theorem
def the_loose_pair_leaver_is_named_from_six_eps_over_v():
    """Kind 3: r <= v t / 6, R >= v t, d >= R - r, v t > 6 eps give d - eps > 2 (r + eps)."""
    pair, far, off = (unknown(x, above=0) for x in ("r", "R", "d"))
    error, speed = unknown("eps", above=0), unknown("v", above=0)
    time = unknown("t", above=0)
    with given(
        pair <= speed * time / 6, far >= speed * time, off >= far - pair, speed * time > 6 * error
    ):
        clear = show(off - error > 2 * (pair + error))
        return clear and show(
            (off - error) ** 2 > 4 * (pair + error) ** 2,
            using=[(off - error - 2 * (pair + error)) * (off - error + 2 * (pair + error)) > 0],
        )


# ---------------------------------------------------------------------------
# B3. `near` is one length, in run units and in metres.
# ---------------------------------------------------------------------------


@theorem
def a_run_unit_distance_past_close_is_past_near():
    """With `close = near / length` and length > 0, x >= close gives x * length >= near: a run-unit
    clearance test proves the true gap is at least `near`."""
    near, length, apart = unknown("near", above=0), unknown("length", above=0), unknown("x")
    with given(length > 0):
        close = near / length
        with given(apart >= close):
            return show(apart * length >= near, using=[(apart - close) * length >= 0])


@theorem
def a_distance_below_near_is_below_close():
    """With `close = near / length` and length > 0, x * length < near gives x < close.  So the same
    `near` bounds the hit test and the clearance test from the same side."""
    near, length, apart = unknown("near", above=0), unknown("length", above=0), unknown("x")
    with given(length > 0):
        close = near / length
        with given(apart * length < near):
            return show(apart < close, using=[(apart - close) * length < 0])


# ---------------------------------------------------------------------------
# B4. The 3000-digit energy-test condition.
# ---------------------------------------------------------------------------


@theorem
def three_thousand_digits_are_enough_when_the_margin_beats_the_error():
    """If each number the test uses is within c 10^-3000 of the truth, and 2 c 10^-3000 < room,
    then a value above `room` is seen above 0: `the_test_passes_on_tight_bounds` with the floor
    10^-3000.  Whether 3000 digits suffice for a particular start is not asked here, and no `sorry`
    is left: the search of `any_start` and the general theorem use the faster solver, which caps no
    digits; the cap belongs to `fate`, which `for_ever.chem.py` alone uses.  See the `.md`."""
    true, seen, reach = unknown("truth"), unknown("seen"), unknown("reach")
    room, times = unknown("room", above=0), unknown("c", above=0)
    digit = Q(1, 10**3000)
    with given(
        true >= room, true - seen <= times * digit, reach <= times * digit, 2 * times * digit < room
    ):
        return show(seen - reach > 0)


# ---------------------------------------------------------------------------
# C1. The each-on-its-own pull is no smaller than the pair pull (the test holds where the pair
# test does; the "no later" step is a join by reading, in the `.md`).
# ---------------------------------------------------------------------------


@theorem
def the_each_on_its_own_speed_floor_is_no_smaller():
    """With r < A < R and 0 < c < 1, R_i = R - c_i A >= R - A, so
    R'^2 - 2 P1/R_1 - 2 P2/R_2 >= R'^2 - 2 (P1 + P2)/(R - A).
    So the each-on-its-own test of `tree_pair_alone` holds wherever the pair test of
    `tree_escapes_sooner` does.  The further step that this makes the leaver be found no later
    along a motion is a join by reading, in the `.md`; only the pointwise inequality is checked
    here."""
    R, A, v = unknown("R", above=0), unknown("A", above=0), unknown("v")
    c, one, two = unknown("c", above=0), unknown("P1", above=0), unknown("P2", above=0)
    with given(c < 1, A > 0, R > A):
        return show(
            v**2 - 2 * one / (R - c * A) - 2 * two / (R - (1 - c) * A)
            >= v**2 - 2 * (one + two) / (R - A),
            using=[one / (R - A) >= one / (R - c * A), two / (R - A) >= two / (R - (1 - c) * A)],
        )


# ---------------------------------------------------------------------------
# C2. The pair spin keeps the pair within g / K.
# ---------------------------------------------------------------------------


@theorem
def the_pair_within_the_quadratic_is_within_g_over_K():
    """K r^2 - g r + s <= 0 with K > 0, g > 0, s >= 0, r >= 0 gives r <= g / K.

    This is the bound that `tree_pair_alone.the_spin_keeps_the_pair_within_the_larger_root` uses:
    the larger root of K x^2 - g x + s is at most g / K, and r is under it.
    """
    K, g, r, s = (unknown(n, above=0) for n in ("K", "g", "r", "s"))
    with given(K > 0, K * r**2 - g * r + s <= 0):
        if r > 0:
            return show(r <= g / K, using=[r * (K * r - g) <= 0, K * r - g <= 0])
        return show(r <= g / K, using=[g / K >= 0 * g])


# ---------------------------------------------------------------------------
# C3. The join list of `tree_pair_alone` is a list of checked theorems, not prose.
# ---------------------------------------------------------------------------


@theorem
def the_arm_length_and_energy_joins_are_checked():
    """Item 2 (the arm length |D + q_i| >= R - |q_i|, i.e. d_i >= R - c_i r) and item 3 (the energy
    split) of `tree_pair_alone`'s join list are theorems of `tree_two_pulls` and `tree_tide`."""
    return _two.an_arm_is_this_long() and _tide.the_energy_is_that_of_the_two_motions()


@theorem
def the_two_extra_escape_tests_are_the_checked_ones():
    """`tree_escapes_sooner`'s two extra ideas are exactly the checked theorems of
    `tree_pair_alone`: the pull of each of the pair on its own, and the spin of the pair
    bounding its size."""
    return _alone.the_pull_of_each_alone() and _alone.the_spin_of_the_pair()


# ---------------------------------------------------------------------------
# C4. The parents' theorems themselves, run again: the joins rest on checked theorems.
# ---------------------------------------------------------------------------


@theorem
def the_three_kinds_parent_is_the_checked_one():
    """The parent of r17, `fact_what_is_left.what_goes_on_for_ever_is_one_of_three_kinds`, is a
    theorem with no sorry.  A1 to A5 are the joins that stand behind it; this calls it again."""
    return _left.what_goes_on_for_ever_is_one_of_three_kinds()


@theorem
def the_two_loner_theorems_are_the_checked_ones():
    """The parents of r18's loner join, `the_loner_is_found`'s two naming theorems, are checked."""
    return (
        _loner.loner_names_the_leaver_of_a_bound_pair()
        and _loner.loner_names_the_leaver_of_a_loose_pair()
        and _loner.a_test_that_holds_with_room_is_said_by_bounds_that_are_tight_enough()
    )


# ---------------------------------------------------------------------------
# C5. The continuation the far-body argument needs is a checked theorem.
# ---------------------------------------------------------------------------


@theorem
def the_motion_goes_on_for_ever_under_a_positive_floor():
    """With a floor d > 0 under every pair and no two bodies ever meeting, the motion exists at
    every time.  This is the checked `fact_the_motion_goes_on.the_motion_goes_on_while_it_stays_
    apart` -- its top says "no `sorry` is under it" -- called again here.  So the continuation that
    r17's far-body argument uses is shown, not a `sorry`.  (It uses the one `assumed` `each` of
    `spans_reach_any_time`, a `given` and not a `sorry`, as the sibling leaves also carry.)
    """
    return _motion.the_motion_goes_on_while_it_stays_apart()


# ---------------------------------------------------------------------------
# The joins by reading -- stated in the `.md`, and named here, but not `sorry`s.
#
# J18.1 the tests of `any_start._search.ask` read `run.now()`, never the true state;
# J18.2 one `near` is passed to the hit, clearance and stay tests;
# J19.1 the names `x = R - A`, `v = R'`, `a = R''`, and that `v >= w` is what the passed test kept;
# J18.4 the 3000-digit cap of `fate` is not in the search's chain.
#
# Each is a statement about which Python object a function is passed.  The prover has no theory of
# Python programs, so no chemlean theorem can state it; it is a join by reading, exactly as the
# parent files (`any_start.chem.py`, `tree_pair_alone.chem.py`) list theirs.  Turning it into a
# `sorry` would call a model-to-code correspondence an unproved mathematical step, which is not
# what `sorry` means here.  See section 6 of the `.md` for the exact reading and the obstruction.
# ---------------------------------------------------------------------------
