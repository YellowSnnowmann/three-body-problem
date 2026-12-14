"""b4-f-foundations-weierstrass-painleve.  See the `.md` of the same name.

What this file checks, in exact arithmetic and with no float:

1. A positive floor `d` on the pair distances bounds the energy of motion and so every pair speed
   (`a_floor_bounds_the_speeds`): `T <= E + sum k / d`, and
   `|v_ij|^2 <= 2 (m_i + m_j) T / (m_i m_j)`.
2. A positive floor `d` bounds the acceleration of each body
   (`a_floor_bounds_the_accelerations`): `|a_i| <= sum_j G m_j / d^2`, because
   `|x_j - x_i| / r_ij^3 = 1 / r_ij^2 <= 1 / d^2`.
3. A positive floor keeps every pair apart (`a_floor_keeps_the_pairs_apart`).
4. A positive floor, with a speed ceiling, bounds how fast a pair closes
   (`a_floor_bounds_how_fast_a_pair_closes`): `|r_ij'| <= 2 V`.  So a distance at least `d` drops by
   at most `d / 2` in a gap `d / (4 V)` (`a_floor_survives_a_short_gap`): the finite content of the
   limit state at a finite endpoint.

The parent `a_motion_ends_only_in_a_collision` has NO named `sorry` on its path. The extreme value
theorem it needs is already proved, with no `sorry`, in the repo as
`for_ever_escapes.distances_have_a_floor_up_to_any_time`, whose own argument is
`for_ever_escapes.a_function_above_zero_on_a_closed_stretch_has_a_floor` (the halving row of
`fact_a_motion_exists`, closed by the `settles` rule). The one analytic input of that theorem --
that a motion's distances change without jumps -- is a read join, the same continuity used in the
`.md`, section 3. The leaf cites that theorem here as
`weierstrass_a_continuous_positive_distance_has_a_least_value`.

The continuation step -- that a finite endpoint of a maximal motion is a collision -- is likewise
NOT a `sorry`: the local existence it needs is already in the repo, with no `sorry`, as
`fact_a_motion_in_four_directions.one_step_exists_in_four_directions` (the span theorem), and the
rest is completeness, a hand join listed in the `.md`.

The one `sorry` left in this file is the STRONG reading only:

  - `painleve_a_finite_time_singularity_is_a_collision`  (cited: Painleve 1897; needed only if
    "collide" means that one fixed pair meets, which the parent does not use).

Joins by reading, not checked here: that the equations of motion are the Newtonian ones of the repo
(`for_ever_time`, `fact_a_motion_in_four_directions`); that the energy `E` is conserved; that the
`d` of the bounds is one number; and that the span theorem continues a motion whose distances stay
above `d`.  No source rests on an unread paper.
"""

from chemlean import *

_esc = use("../for_ever_escapes")

# --- 1. A positive floor bounds the speeds. ---


@theorem
def a_floor_bounds_the_speeds():
    """While all distances are at least d, the energy of motion T is at most E + (sum of k) / d.

    Here k is G m_i m_j for each pair, and E = T - (sum of k / r) is the energy without the motion
    of the centre.  If each r >= d then each k / r <= k / d.  And T is the sum of
    m_i m_j |v_ij|^2 / (2 M), so |v12|^2 <= 2 (m1 + m2) T / (m1 m2), and the same for each pair.
    """
    pull, far = unknown("k", "kg m^3 s^-2", above=0), unknown("r", "m")
    least = unknown("d", "m", above=0)
    with given(far >= least):
        near = show(pull / far <= pull / least)
    motion = unknown("T", "kg m^2 s^-2")
    now = [unknown(f"k{i} over r{i}", "kg m^2 s^-2") for i in (12, 13, 23)]
    most = [unknown(f"k{i} over d", "kg m^2 s^-2") for i in (12, 13, 23)]
    with given(*(x <= y for x, y in zip(now, most, strict=True))):
        stored = show(motion <= (motion - sum(now)) + sum(most))
    m1, m2, m3 = (unknown(f"m{i}", "kg", above=0) for i in (1, 2, 3))
    u, w = unknown("v12", "m/s"), unknown("v13", "m/s")
    double = m1 * m2 * u**2 + m1 * m3 * w**2 + m2 * m3 * (w - u) ** 2  # This is 2 M T.
    side = unknown("m1 plus m2 v13 minus m2 v12", "kg m/s")
    room = (m1 + m2) * double - m1 * m2 * (m1 + m2 + m3) * u**2
    fast = show(room == m3 * ((m1 + m2) * w - m2 * u) ** 2) and show(m3 * side**2 >= 0)
    return near and stored and fast


# --- 2. A positive floor bounds the accelerations. ---


@theorem
def a_floor_bounds_the_accelerations():
    """While all distances are at least d, the pull on each body is at most sum_j G m_j / d^2.

    The pull on body i is a_i = sum_j G m_j (x_j - x_i) / r_ij^3.  The size of x_j - x_i is r_ij,
    so each term has size G m_j / r_ij^2, which is at most G m_j / d^2.  The three add.
    """
    g, m = unknown("G", "m^3 kg^-1 s^-2", above=0), unknown("m", "kg", above=0)
    r, d = unknown("r", "m"), unknown("d", "m", above=0)
    with given(r >= d, d > 0):
        one = show(g * m / r**2 <= g * m / d**2)
    terms = [unknown(f"G m{j} over r{j}^2", "m s^-2") for j in (1, 2, 3)]
    caps = [unknown(f"G m{j} over d^2", "m s^-2") for j in (1, 2, 3)]
    with given(*(x <= y for x, y in zip(terms, caps, strict=True))):
        total = show(sum(terms) <= sum(caps))
    return one and total


# --- 3. A positive floor keeps the pairs apart. ---


@theorem
def a_floor_keeps_the_pairs_apart():
    """If each of the three distances is at least d > 0, then each is above 0, and so is their sum.

    This is the finite step: with three pairs, a floor on the least is a floor on each, and a small
    least means a small pair.  The least is one of the three, so no fourth case is missed.
    """
    d = unknown("d", "m", above=0)
    r12, r13, r23 = (unknown(f"r{i}", "m") for i in (12, 13, 23))
    with given(r12 >= d, r13 >= d, r23 >= d):
        apart = show(r12 > 0) and show(r13 > 0) and show(r23 > 0)
        least = show(r12 + r13 + r23 >= 3 * d)
    return apart and least


# --- 4. A positive floor, with a speed ceiling, bounds how fast a pair closes. ---


@theorem
def a_floor_bounds_how_fast_a_pair_closes():
    """While the distances are at least d and the speeds at most V, no pair closes faster than 2 V.

    The rate of r = |x_i - x_j| is (x_i - x_j) . (v_i - v_j) / r, whose size is at most
    |v_i - v_j|, which is at most |v_i| + |v_j|, which is at most 2 V.  This is the mean-value
    bound that makes the state Cauchy as the endpoint is approached; the limit itself is by hand.
    """
    vi, vj = unknown("|v_i|", "m/s", above=0), unknown("|v_j|", "m/s", above=0)
    cap = unknown("V", "m/s", above=0)
    closing = unknown("|v_i minus v_j|", "m/s")
    with given(closing <= vi + vj, vi <= cap, vj <= cap):
        slow = show(closing <= 2 * cap)
    return slow


# --- 5. The extreme value input of the parent (cited, not open). ---


@theorem
def weierstrass_a_continuous_positive_distance_has_a_least_value():
    """On a closed stretch [0, T] where every pair distance is above 0 at each time, the least pair
    distance is above 0.

    This is the extreme value theorem (a continuous function on a closed bounded interval attains
    its least value), applied to the least of the three continuous distances.  The repo already
    proves it, with no `sorry`, as `for_ever_escapes.distances_have_a_floor_up_to_any_time`: its
    distance floor is this theorem, and its distance and speed ceilings are more.  That proof halves
    a stretch and closes with the `settles` rule (`fact_a_motion_exists`); the one analytic input --
    that a motion's distances change without jumps -- is a read join, the same continuity used in
    the `.md`, section 3.  So this is cited, not open.
    """
    return _esc.distances_have_a_floor_up_to_any_time()


# --- 6. The parent. ---


@theorem
def a_motion_ends_only_in_a_collision():
    """If nothing collides up to a time T, all distances stay above some d > 0 until then.

    This is `for_ever_time.a_motion_ends_only_in_a_collision`.  The floor it gives feeds the three
    bounds, which are the checkable core of the continuation.  Its one analytic input, Weierstrass
    on [0, T], is cited from `for_ever_escapes` and is not a `sorry`.  The continuation itself is
    `the_motion_goes_on_while_the_distances_stay_apart`, which adds no new gap.
    """
    return (
        a_floor_bounds_the_speeds()
        and a_floor_bounds_the_accelerations()
        and a_floor_keeps_the_pairs_apart()
        and weierstrass_a_continuous_positive_distance_has_a_least_value()
    )


@theorem
def a_floor_survives_a_short_gap():
    """A distance at least d, falling no faster than 2 V, drops by at most d / 2 in a gap d / (4 V).

    This is the finite content of "the state has a limit at the endpoint": the closing-rate bound
    gives a definite time, d / (4 V), in which the floor can only halve, so the region "all
    distances at least d / 2" cannot be left suddenly.  The step from a family whose members shrink
    together to an actual limit state is completeness of the space of states, joined by hand, and
    the span theorem (`one_step_exists_in_four_directions`) then restarts the motion at the limit.
    """
    d = unknown("d", "m", above=0)
    v = unknown("V", "m/s", above=0)
    gap = unknown("gap", "s", above=0)
    way = unknown("|r t0 plus gap minus r t0 |", "m", above=0)
    with given(gap <= d / (4 * v), way <= 2 * v * gap):
        still = show(way <= d / 2)
    return still


@theorem
def the_motion_goes_on_while_the_distances_stay_apart():
    """A motion that stays collision-free with a floor on a tail cannot stop at a finite time.

    No new `sorry`: the local existence is `fact_a_motion_in_four_directions`'s span theorem
    `one_step_exists_in_four_directions`, which has no `sorry`; the limit state at the endpoint
    exists by completeness (a hand join; the finite content is `a_floor_survives_a_short_gap`); the
    two glue by uniqueness (`fact_the_motion_goes_on.two_motions_from_one_start_are_one`).  So a
    finite maximal time forces the least distance to 0.  This is the weak reading of "collide".
    """
    return (
        a_motion_ends_only_in_a_collision()
        and a_floor_bounds_how_fast_a_pair_closes()
        and a_floor_survives_a_short_gap()
    )


# --- 7. The strong reading, cited. ---


@theorem
def painleve_a_finite_time_singularity_is_a_collision():
    """For three bodies, a motion whose maximal time is finite has some pair distance tending to 0.

    This is the strong reading: not merely that the least distance goes to 0, but that one fixed
    pair meets.  It is Painleve's theorem for n = 3.  Cited: Painleve 1897, *Lecons sur la theorie
    analytique des equations differentielles* (Hermann, Paris), from the 1895 Stockholm lectures;
    the secondary restatement was read, the primary was not.  The parent does NOT use this.
    """
    return sorry(
        "cited: Painleve 1897, for n = 3 every finite-time singularity of the Newtonian three-body"
        " problem is a collision (the positions have a finite limit and some pair distance tends"
        " to 0)"
    )


@theorem
def a_collision_is_one_pair_meeting():
    """The stronger reading of the parent: the pair that meets is one fixed pair (Painleve).

    `for_ever_after` reads the parent with "collide" meaning the least distance goes to 0, and says
    so.  If instead "collide" means one pair meets, Painleve's theorem is needed, and is named.
    """
    return (
        the_motion_goes_on_while_the_distances_stay_apart()
        and painleve_a_finite_time_singularity_is_a_collision()
    )
