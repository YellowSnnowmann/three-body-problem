"""Leaf b6-focus-f-f2 (canonical): the finite HIT or positive-speed-escape witness.

Child f2 of node F of `LEAF_B.md`. The hand proof, the twelve join ledger and the verdict are in
`b6-focus-f-f2.md`. This program checks every part of the child that is algebra, exact arithmetic,
plain logic, a finite label walk, or a finite reachability model.

What is checked here:

  HIT       the 1% report margin, the initial check, the whole-step lower bound, the endpoint
            report at the tight and at the narrow bound, the halving budget, the bit restart
  ESC       the kept positive speed, clearance of the hit size, the loner inequality, and the
            E <= 0 energy sign that makes an escape leave a bound pair
  labels    the six terminal answers, the witness map, the four-step ask, finite witnesses
  Lagrange  |a|^2|b|^2 - (a.b)^2 = |a x b|^2, the radial rate identity, four exact states, the
            spin-rate bound, the root bound
  scope     the three kinds are a partition; the loose-pair kind needs `first`
  refuted   the exact-HIT reading (an exact counterexample) and the universal reading (the
            mirror start's negative energy)

What is NOT checked here: that a given Python function is passed a given object, and that a
Python body computes a stated formula. Those are the model-to-code joins, which chemlean has no
rule of proof for. They are the exact blocker, and the `.md` names each one. No code-read join is
falsely claimed closed.

No float is used as proof. Every number is an exact fraction, an exact integer, or a truth value.
"""

from fractions import Fraction as Q

from chemlean import *

# =====================================================================================
# A. The HIT witness: report margin, detection, halving, restart.
# =====================================================================================


@theorem
def a_reported_gap_inside_the_margin_is_a_hit():
    """A pair whose true gap is at most the reported upper bound, and that bound at most
    101/100 of the size, comes within the repository's hit margin (a gap at most 1.01 d).

    The repository reports `hit` at a distance within `d` * 101/100, not exactly `d`
    (`settled_by.chem.py` top, answer A). So this is the true content of a reported hit.
    """
    near, true, most = (unknown(n) for n in ("near", "true gap", "most gap"))
    with given(near > 0, true >= 0, true <= most, most <= Q(101, 100) * near):
        return show(true <= Q(101, 100) * near)


@theorem
def an_initial_pair_inside_the_margin_is_a_hit_at_once():
    """If the start's exact squared gap is at most (101/100 d)^2, the first check reports a hit;
    its true gap is then at most 101/100 d. This is `what_happens_to`'s and `settled_by`'s
    first branch (`apart <= (near * 101 / 100) ** 2`), and it is sound by the exact square.
    """
    near, apart, true = (unknown(n) for n in ("near", "squared gap", "true squared gap"))
    with given(near > 0, true >= 0, true <= apart, apart <= (Q(101, 100) * near) ** 2):
        return show(true <= (Q(101, 100) * near) ** 2)


@theorem
def a_step_lower_bound_below_the_size_is_not_a_clear_step():
    """`_no_nearer_than` returns a lower bound on the true gap at every moment of a step. If the
    true gap is at most `near` at some moment, that lower bound is at most `near`, so the step is
    not `clear` and must be looked at (report or halve). This is the detection rule, exactly.
    """
    lower, true, near = (unknown(n) for n in ("lower bound", "true gap", "near"))
    with given(near > 0, lower >= 0, lower <= true, true <= near):
        return show(lower <= near)


@theorem
def the_tightening_beats_the_report_margin():
    """The solver's per-step tightening is 1/256 (a true length is at least 255/256 of the
    polynomial), and the report margin is 1/100. The composition is below it:
    257/255 < 101/100, and 255/256 > 100/101. These two exact rational comparisons are what let a
    step that comes near `d` be reported within 1.01 d rather than missed.
    """
    return Q(257, 255) < Q(101, 100) and Q(255, 256) > Q(100, 101)


@theorem
def an_endpoint_at_the_tight_bound_is_reported():
    """If a step endpoint's polynomial value p is at most (256/255) d and its error is at most
    p/256, then the reported upper bound p + error is at most (257/255) d < (101/100) d, so the
    endpoint is a reported hit.

    This is the arithmetic of `_no_nearer_than` and `_advance`'s `reached.most <= near * 101/100`
    at the moment a sub-step endpoint first comes within the tightened bound of `d`.
    """
    p, err, near = (unknown(n) for n in ("p", "error", "near"))
    with given(
        near > 0,
        p >= 0,
        p <= Q(256, 255) * near,
        err >= 0,
        err <= p / 256,
    ):
        return show(
            p + err <= Q(101, 100) * near,
            using=[
                p + err <= p * Q(257, 256),
                p * Q(257, 256) <= Q(257, 255) * near,
                Q(257, 255) * near < Q(101, 100) * near,
            ],
        )


@theorem
def an_endpoint_with_a_narrow_bound_is_reported():
    """If the endpoint polynomial is at most (256/255) d and the endpoint enclosure error is at
    most d/200, the upper bound is at most (256/255 + 1/200) d < (101/100) d, so it is reported.

    Enough bits make the endpoint error at most d/200, so this is the report that fires once the
    bit restarts have tightened the endpoint.
    """
    p, err, near = (unknown(n) for n in ("p", "error", "near"))
    with given(near > 0, p >= 0, p <= Q(256, 255) * near, err >= 0, err <= near / 200):
        return show(
            p + err <= Q(101, 100) * near,
            using=[
                p + err <= Q(256, 255) * near + near / 200,
                Q(256, 255) + Q(1, 200) < Q(101, 100),
            ],
        )


@theorem
def a_narrow_endpoint_passes_the_width_test():
    """`_advance` raises `_Lost` only when `200 (most - least) > near`. If the endpoint enclosure
    is at most near/200 wide the test passes. A wider bound is not a miss: it forces a restart
    with more bits, and enough bits make the endpoint as narrow as asked.
    """
    near, width = (unknown(n) for n in ("near", "width"))
    with given(near > 0, width >= 0, width <= near / 200):
        return show(200 * width <= near)


@theorem
def the_halving_budget_grows_with_the_bits():
    """`_advance` refuses after `40 + bits // 16` halvings. For any required depth D >= 40, a bit
    count of at least 16 (D - 40) allows it. So more bits never block a needed halving; this is
    the code's sentence "The limit on halves grows with the bits ... so it blocks no answer".
    (The code floors `bits // 16`; using `bits / 16` only makes the requirement larger.)
    """
    bits, depth = unknown("bits"), unknown("depth")
    with given(depth >= 40, bits >= 0, bits >= 16 * (depth - 40)):
        return show(40 + bits / 16 >= depth, using=[bits / 16 >= depth - 40])


@theorem
def more_bits_reach_any_accuracy():
    """If n steps leave an error of at most L / p^6 with p = 2^c, then c is enough to make it at
    most `within`, provided c >= 1 and c * within >= L. As
    `any_start.some_number_of_bits_is_enough_for_any_accuracy` and the last part of
    `settled_by_proof.enough_bits_keep_every_error_below_any_margin`.
    """
    c, power = unknown("c"), unknown("2^c")
    within, scale = unknown("within", above=0), unknown("L", above=0)
    with given(power >= c, c >= 1, c * within >= scale):
        return show(
            within * power**6 >= scale,
            using=[power**6 >= power, within * power >= within * c],
        )


@theorem
def the_restart_by_three_halves_never_shrinks():
    """The outer loop executes `bits = bits * 3 // 2` on every `_Lost`.

    Write the actual floor as `3 bits = 2 more + rem`, `0 <= rem < 2`. For every `bits >= 2`,
    `more - bits = (bits - rem) / 2 > 0`, including at odd bit counts. The old real-division
    hypothesis `more >= 3 * bits / 2` was false at the reachable odd count 1215.
    """
    bits, more, rem = (unknown(n) for n in ("bits", "more bits", "remainder"))
    with given(bits >= 2, rem >= 0, rem < 2, 3 * bits == 2 * more + rem):
        return show(more > bits, using=[2 * more == 3 * bits - rem])


# =====================================================================================
# B. The positive-speed-escape witness.
# =====================================================================================


@theorem
def a_positive_speed_keeps_the_leaver_out_for_good():
    """If the leaver's distance from the pair centre grows at a rate at least w > 0, then at every
    later time its distance is at least R0 + w t, and it passes any bound. This is what a
    positive-speed witness asserts, and it does not depend on the rest of the motion.
    """
    start, rate, speed, now = (unknown(n) for n in ("R0", "R'", "w", "t"))
    far = unknown("B")
    with given(speed > 0, now >= 0, rate >= speed, start >= 0):
        grows = show(start + speed * now <= start + rate * now)
    with given(speed > 0, start >= 0, speed * now > far - start):
        passes = show(start + speed * now > far)
    return grows and passes


@theorem
def the_leaver_clears_the_size_after_the_named_time():
    """If the pair stays within A and the leaver's centre distance is at least w t with w > 0,
    then after t > (D + A)/w the leaver's gap to each pair body is above D. So a found positive
    speed really is an escape past the hit size, not a bound on the pair alone.
    """
    pair, far, size = (unknown(n) for n in ("r", "R", "A"))
    speed, now, clear = (unknown(n) for n in ("w", "t", "D"))
    with given(
        size >= 0,
        speed > 0,
        clear > 0,
        pair <= size,
        far >= speed * now,
        speed * now > clear + size,
    ):
        return show(
            far - pair > clear,
            using=[far - pair >= speed * now - size, speed * now - size > clear],
        )


@theorem
def the_leaver_is_named_by_the_least_square():
    """If d - eps > 2 (r + eps), then (d - eps)^2 > 4 (r + eps)^2: the pair's squared distance is
    less than a quarter of each distance to the leaver, so `loner` picks the leaver. This is the
    bound-pair inequality of `the_loner_is_found.loner_names_the_leaver_of_a_bound_pair`.
    """
    pair, off, error = (unknown(n) for n in ("r", "d", "eps"))
    with given(pair >= 0, error >= 0, off - error > 2 * (pair + error)):
        return show(
            (off - error) ** 2 > 4 * (pair + error) ** 2,
            using=[
                (off - error) ** 2 > (2 * (pair + error)) ** 2,
                (2 * (pair + error)) ** 2 == 4 * (pair + error) ** 2,
            ],
        )


@theorem
def a_low_energy_escape_leaves_a_bound_pair():
    """At E <= 0, a positive-speed escape cannot leave a loose pair: the pair energy is negative.

    With the centre of mass at rest, E = mu h + mu3 V^2 / 2, mu, mu3 > 0. If V^2 > 0 and E <= 0,
    then mu h = E - mu3 V^2 / 2 < 0, so h < 0: the pair is bound. So on the E <= 0 part of F2's
    domain the phrase "escape from a bound pair" is no restriction; the loose-pair escape is
    E > 0 only, where `first` returns its witness.
    """
    mu, mu3, h, v2, total = (unknown(n) for n in ("mu", "mu3", "h", "V^2", "E"))
    with given(
        mu > 0,
        mu3 > 0,
        v2 > 0,
        total <= 0,
        total == mu * h + mu3 * v2 / 2,
    ):
        return show(mu * h < 0, using=[mu * h == total - mu3 * v2 / 2, total - mu3 * v2 / 2 < 0])


# =====================================================================================
# C. Search semantics, the labels, and the common certificate length.
# =====================================================================================

ANSWERS = ("stay", "part", "leaves_final", "leaves_open", "hit", "together")


def search_labels():
    """The terminal labels of `what_happens_to -> _search`, read from the code's flow.

    Read from `any_start.chem.py` lines 146-235 and `settled_by.chem.py` `_walk` lines 314-334:
    `what_happens_to` returns `stay` before the search, or a first-step `hit`; `_search` returns
    an `ask` answer (`part`, `leaves` with `within` final, or `leaves` without `first`), a `_walk`
    hit, or, at the horizon with a leaver and no pair floor, `leaves` not final, or `together`.
    This is the graph read from the code, not a check of the code.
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
def the_search_returns_only_the_six_answers():
    """The terminal labels of the search are exactly the six the parent theorem lists."""
    return search_labels() == set(ANSWERS)


WITNESS = {
    "hit": "hit",
    "part": "escape",
    "leaves_final": "escape",
    "leaves_open": "escape",
    "stay": "nohit",
    "together": "none_before_horizon",
}


@theorem
def the_hit_label_is_the_hit_witness():
    """`hit` is the only terminal that carries a hit witness; every other terminal does not.
    The map is the code's answer set of `settled_by` (A is a hit; B is a leaver; C is together)."""
    return (
        all((WITNESS[name] == "hit") == (name == "hit") for name in ANSWERS)
        and WITNESS["part"] == WITNESS["leaves_final"] == WITNESS["leaves_open"] == "escape"
    )


@theorem
def a_terminating_non_nohit_answer_carries_a_witness():
    """If the search terminates with an answer other than `stay` or `together`, it carries a hit
    or an escape witness. So on a start whose fate is a hit or a positive-speed escape, the
    search's finite answer, when it is one, is one of the two the child asks for.
    """
    return all(
        WITNESS[name] in ("hit", "escape") for name in ANSWERS if name not in ("stay", "together")
    ) and set(ANSWERS) == set(WITNESS)


@theorem
def among_four_steps_one_is_asked():
    """The walk asks the tests after every 4th step (and at the horizon). Among any four
    consecutive step indices, one is a multiple of 4: the common certificate length is 4 steps.
    This is `a_try_comes_within_four_steps` of `for_ever_escapes` and `_walk`'s `run.steps % 4`.
    """
    return all(any((start + i) % 4 == 0 for i in range(4)) for start in range(4))


@theorem
def a_witness_has_a_finite_length():
    """Every witness has a fixed finite tuple of fields: a hit is (pair, time, distance); an escape
    is (leaver, time, speed, within) or (leaver, time, speed); a stay is (least). Each is at most
    four fields. A numeric field may be an exact rational or a three-integer inexact ball, so
    checking one is finitely many exact comparisons. No witness waits on a limit.
    """
    hit = ("pair", "time", "distance")
    escape = ("leaver", "time", "speed", "within")
    part = ("leaver", "time", "speed")
    stay = ("least",)
    return {len(w) for w in (hit, escape, part, stay)} == {1, 3, 4} and max(
        len(w) for w in (hit, escape, part, stay)
    ) <= 4


@theorem
def a_distance_below_near_is_below_close():
    """`close = near / length` is the run unit of the hit size (`settled_by._walk`), length > 0.
    If x * length < near then x < close, so a distance below `near` is below `close`. This is the
    unit conversion of the search semantics, checked without a division by using the product form.
    """
    x, near, close, length = (unknown(n) for n in ("x", "near", "close", "length"))
    with given(length > 0, close * length == near, x * length < near):
        return show(x < close, using=[x * length < close * length])


# A finite model of the `first` switch: with `first` a leaver is returned at the sample; without
# it the code waits for `never_this_near`, which needs a bound pair.
def _first_search(event, first):
    """The answer at a sample where `event` is "none", "hit", "bound" or "loose", or None.

    Read from `_search.ask` and `_one_that_leaves`: a hit is returned by `_walk` before `ask`; a
    leaver is returned at once when `first`; otherwise only after `never_this_near` (a bound
    pair) says the two never come within d. A loose pair can never pass `never_this_near`.
    """
    if event == "hit":
        return "hit"
    if event in ("bound", "loose") and first:
        return "leaves"
    if event == "bound" and not first:
        return "still_walking"
    return None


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
# D. The vector Lagrange identity and its rational samples.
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
def a_far_body_distance_has_no_across_part_in_its_rate():
    """With R = |Y|, R' = Y.Y'/R and R'' the rate of R', R'' = (|Y'|^2 - R'^2)/R + Y''.N.

    Symbolically, with B = |Y'|^2, u = Y.Y', e = Y''.N = (Y.Y'')/R:
    the rate of u/R is (B + e R)/R - u^2/R^3 = (B - R'^2)/R + e.
    """
    R, B, u, e = (unknown(n) for n in ("R", "|Y'|^2", "Y dot Y'", "Y'' dot N"))
    with given(R > 0):
        return show((B + e * R) / R - u**2 / R**3 == (B - (u / R) ** 2) / R + e)


@theorem
def the_spin_squared_is_R_squared_times_the_across_speed_squared():
    """j^2 = |Y x Y'|^2 = R^2 |Y'|^2 - (Y.Y')^2 = R^2 (|Y'|^2 - R'^2), the Lagrange identity.
    With the theorem above this is R'' = j^2 / R^3 + Y''.N, the identity F2's escape theorem uses.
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


@theorem
def the_spin_rate_grows_at_most_with_the_pair_size():
    """While the pair stays within A, the tidal spin rate obeys
    -2 G m3 r^2 / (R - A)^3 >= -2 G m3 A^2 / (R - A)^3 (r <= A, R > A). This is the spin-rate
    step of `tree_pair_alone` used by the escape test.
    """
    r, size, far, mass, g = (unknown(n) for n in ("r", "A", "R", "m3", "G"))
    with given(far > size, size >= r, r >= 0, mass > 0, g > 0):
        return show(
            -2 * g * mass * size**2 / (far - size) ** 3 <= -2 * g * mass * r**2 / (far - size) ** 3,
            using=[r**2 <= size**2, (far - size) ** 3 > 0],
        )


@theorem
def a_root_inside_the_quadratic_is_inside_g_over_K():
    """If K r^2 - g r + s <= 0 with K > 0, g >= 0, s >= 0, r >= 0, then r <= g/K: the larger root
    is at most g/K. This is `tree_pair_alone.the_pair_within_the_quadratic_is_within_g_over_K`,
    the step that keeps the pair inside the root once K exceeds the threshold.
    """
    K, g, s, r = (unknown(n) for n in ("K", "g", "s", "r"))
    with given(K > 0, g >= 0, s >= 0, r >= 0, K * r**2 - g * r + s <= 0):
        if r > 0:
            return show(r <= g / K, using=[K * r <= g])
        return show(r <= g / K)


# =====================================================================================
# E. Execution/specification: the digit cap is outside the served chain.
# =====================================================================================

# The `use` graph at theorem granularity, read from the files. Only the nodes that decide whether
# the 3000-digit condition of `fate` reaches the general theorem are kept.
_USE = {
    "general_theorem": [
        "what_goes_on_for_ever",
        "above_zero_energy_the_method_ends",
        "each_kind_of_leaving_is_found",
        "a_clean_escape_is_found_by_the_faster_solver",
    ],
    "each_kind_of_leaving_is_found": [
        "a_clean_escape_is_found_by_the_faster_solver",
        "three_that_part_are_found_some_day",
        "a_leaver_of_a_loose_pair_is_found_some_day",
    ],
    "a_clean_escape_is_found_by_the_faster_solver": [
        "the_test_holds_from_some_time_on",
        "a_distance_has_a_ceiling_up_to_any_time",
        "a_try_comes_within_four_steps",
        "steps_reach_every_time",
        "the_test_passes_on_tight_bounds",
    ],
    "what_goes_on_for_ever": ["three_kinds_below_zero"],
    "above_zero_energy_the_method_ends": ["above_zero_energy_someone_leaves"],
    "for_ever": ["every_clean_escape_is_found"],
    "every_clean_escape_is_found": ["three_body_fates", "the_3000_digit_cap"],
    "three_body_fates": ["the_3000_digit_cap"],
}


def reachable(graph, start):
    """The nodes reachable from `start` by the read `use` graph."""
    seen, stack = set(), [start]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        stack.extend(nxt for nxt in graph.get(node, ()) if nxt not in seen)
    return seen


@theorem
def the_digit_cap_is_outside_the_served_chain():
    """The general theorem reaches `a_clean_escape_is_found_by_the_faster_solver`, which reaches
    the test and the four-step ask, but not `every_clean_escape_is_found`, `three_body_fates`, or
    the 3000-digit cap. The only edge to the cap is through `for_ever`, which the general theorem
    does not use. This checks the reachability; the graph itself is read from the files.
    """
    served = reachable(_USE, "general_theorem")
    return (
        "a_clean_escape_is_found_by_the_faster_solver" in served
        and "a_try_comes_within_four_steps" in served
        and "every_clean_escape_is_found" not in served
        and "three_body_fates" not in served
        and "the_3000_digit_cap" not in served
        and "the_3000_digit_cap" in reachable(_USE, "for_ever")
    )


# =====================================================================================
# F. Answer/kind naming and the kind-3 scope.
# =====================================================================================


@theorem
def the_three_kinds_are_exhaustive():
    """Of bounded, never back and not bounded, and not bounded and not never back, exactly one
    holds. This is the split `fact_what_is_left` calls plain logic."""
    return all(
        bounded + (never_back and not bounded) + (not bounded and not never_back) == 1
        for bounded in (True, False)
        for never_back in (True, False)
    )


@theorem
def the_loose_pair_kind_needs_the_first_ask():
    """The documented termination table of the general theorem's part 2: with `first`, every
    E > 0 start ends; without it, kind 3 (the loose pair) may not. So a finite positive-speed
    witness for the loose-pair kind is returned by `first`, not by the plain call.
    """
    ends_first = {"kind1": True, "kind2": True, "kind3": True}
    ends_plain = {"kind1": True, "kind2": True, "kind3": False}
    return (
        all(ends_first.values())
        and not ends_plain["kind3"]
        and ends_plain["kind1"]
        and ends_plain["kind2"]
    )


@theorem
def the_bound_pair_escape_is_the_final_leaves_answer():
    """A bound-pair escape (`never_this_near` says yes) is the final `leaves` answer, and it
    asserts no later hit of the pair. The two other leaving answers keep less: `leaves_open`
    does not decide the pair's later hit, and `part` is all three.
    """
    escapes = {
        "leaves_final": ("bound_pair", True),
        "leaves_open": ("bound_pair", False),
        "part": ("all_three", True),
    }
    return (
        escapes["leaves_final"] == ("bound_pair", True)
        and escapes["leaves_open"][1] is False
        and escapes["part"][0] == "all_three"
    )


# =====================================================================================
# G. The refuted readings: exact HIT, and the universal reading.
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
    """T - U for the symmetric line start, with G exact. All numbers are exact fractions."""
    kinetic = sum(Q(1, 2) * m * v**2 for m, v in zip(_MASSES, _VELOCITIES, strict=True))
    potential = sum(_G * _MASSES[i] * _MASSES[j] / abs(_PLACES[i] - _PLACES[j]) for i, j in _PAIRS)
    return kinetic - potential


def _all_part_arithmetic():
    """The six conditions of `for_ever_parting.all_part` at the start, as exact fractions.

    `growing` is the rate of each gap; `slow` is half of it; `share` is 1 / (w r). The test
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
    """T = 1, U = 1/400, so E = 399/400 > 0. The code skips `_least_for_ever` and reads the
    first-step hit test."""
    return _energy() == Q(399, 400) and _energy() > 0


@theorem
def every_gap_of_the_counterexample_at_time_zero_is_strictly_above_the_size():
    """The three gaps are 1, 2, 1; the least is 1 > d = 100/101. So there is no exact HIT(d) at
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


# The equal-mass mirror start of `any_start`: two bodies turn about the origin and a third sits on
# the mirror axis. Exact rational data; the checked theorem
# `any_start.a_mirror_is_answered_for_ever_if_the_bodies_are_small_enough` reports `stay`, `final`,
# with every distance above 1/10 m, for a hit size of 1/100 m.
_MIRROR_MASSES = (1, 1, 1)
_MIRROR_PLACES = ((1, 0, 0), (-1, 0, 0), (0, 0, 1))
_MIRROR_VELOCITIES = ((0, Q(1, 2), 0), (0, Q(-1, 2), 0), (0, 0, 0))
_MIRROR_GAPS_SQUARED = (4, 2, 2)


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
#     f2 finite-witness: hit margin and endpoint report checked; halving/bit restart checked
#     escape persistence and loner naming checked; bound-pair energy sign checked
#     six labels, four-step ask, witness length, Lagrange identity checked
#     digit cap outside the served chain; kind-3 scope; both refuted readings checked
#     12 code/read joins: algebra checked, model-to-code join read (strict_closed false)
@main
def the_finite_witness_checks():
    print("f2 finite-witness: hit margin and endpoint report checked; halving/bit restart checked")
    print("escape persistence and loner naming checked; bound-pair energy sign checked")
    print("six labels, four-step ask, witness length, Lagrange identity checked")
    print("digit cap outside the served chain; kind-3 scope; both refuted readings checked")
    print("12 code/read joins: algebra checked, model-to-code join read (strict_closed false)")
