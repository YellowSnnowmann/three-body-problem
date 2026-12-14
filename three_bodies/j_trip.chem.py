"""What one trip of the far body does to the energy of the pair, and what would close leaf B.

What is exact, what is measured, and what is open.

Leaf B of `the_end_state` asks for a number j of the state, the margin of the pair, with
j(n+1) >= j(n) from one turn of the far body to the next. Here j = E_pair - E, the energy that the
pair that the far body left keeps back, and what a trip adds to j is the change of E_pair across
the trip. This file studies that change. It proves no start to stay, and it does not close B.

**What is proved here (P), and what is read (R).**

- *The trip moves nothing but a share* (P). Write E = E_pair + E_far + Phi, with E_far the energy of
  the far body about the middle of the pair, and Phi what is left, the tide. Then whatever the pair
  gains across a trip, the far body and the tide lose
  (`the_pair_gains_what_the_far_body_and_the_tide_lose`),
  and the margin is the far body's binding energy less the tide
  (`the_margin_is_the_binding_less_the_tide`).
- *The tide has no term of first order* (P). The terms of first order in the width of the pair
cancel
  and the one of second order has the coefficient mu (`the_tide_has_no_first_order_term`). From
  this (R: Taylor's formula, with 1/|Y + sX| as a function of s, and |f''| <= 2 |X|^2 / rho^3) the
  tide at a turn obeys
  |Phi| <= G m3 mu r^2 / rho^3, with rho the distance of the third from the segment between the
  pair.
  It is small beyond a few times r, and it is **not** a bound on the change of E_pair from trip to
  trip: that is the open part. `a_far_orbit_that_binds_enough_gives_the_margin` shows that the
  margin
  at a turn is the far body's binding energy once the tide is allowed for.
- *B with a budget* (P). If each trip loses at most what its allowance has left, and the allowance
  is not negative at the start, the margin is kept (`a_trip_within_its_allowance_keeps_the_margin`).
  This is the form of B that a bound on the changes would prove. Without a budget, the changes add
  up to the change of j, and nothing more is said (`the_rises_add_up_to_the_change`).
- *What B needs is not that the changes sum* (R, measured). In far-field runs, the changes of u from
  turn to turn are of the size of the tide and do not die away, so no budget of their absolute
  values is finite. What stays bounded is their sum. `j_trip_map.py` measured this on 6 hierarchical
  triples and on 2 of the starts that are left, and note 13 reports it. That is a statement about
  runs that use floats: it guesses, and it is not part of what is proved.

**What a J can now include.** The far body's binding energy at the turn, and the tide bound. Not
"the changes are small" and not "the changes add up to something small": for a motion that stays,
they are neither.

```text
The exact bookkeeping of one trip (E, E_pair, E_far, Phi at turns n and n + 1)
|- E_pair(n+1) - E_pair(n) = -(E_far(n+1) - E_far(n)) - (Phi(n+1) - Phi(n))           P
|- E_pair - E = -E_far - Phi, so the margin is the far body's binding less the tide     P
|- Phi = O(G m3 mu r^2 / rho^3), with no term of first order                           P and R
|- B, with a budget: j(n) - c(n) >= e, c(n) >= 0, each trip loses at most c(n)       P
|- B, as stated: Sum of the changes bounded below by e - j(0)                        O
`- why summable is too much: measured                                                 `data/j_trip/`
```
"""

import csv
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent
_DATA = _HERE / "data" / "j_trip"

_joule = "kg m^2 s^-2"
_kg = "kg"


# --- 1. The bookkeeping of one trip: exact. ---

_ep0, _ep1 = unknown("E_pair at turn n", _joule), unknown("E_pair at turn n plus 1", _joule)
_ef0, _ef1 = unknown("E_far at turn n", _joule), unknown("E_far at turn n plus 1", _joule)
_ph0, _ph1 = unknown("Phi at turn n", _joule), unknown("Phi at turn n plus 1", _joule)
_energy = unknown("E", _joule)


@theorem
def the_pair_gains_what_the_far_body_and_the_tide_lose():
    """E_pair + E_far + Phi is E at both turns, so E_pair gains what E_far and Phi lose.

    E_far is the energy of the far body about the middle of the pair, with the pull of the whole
    pair
    as if it were one body. Phi is what is left of the energy, the interaction of the far body with
    the pair apart from that. Nothing is assumed of how small Phi is. So the trip's change of E_pair
    is exactly minus the change of E_far and of Phi: to bound it, one bounds those.
    """
    with given(_ep0 + _ef0 + _ph0 == _energy, _ep1 + _ef1 + _ph1 == _energy):
        return show(_ep1 - _ep0 == -(_ef1 - _ef0) - (_ph1 - _ph0))


_w = unknown("W equals minus E", _joule, above=0)
_bind = unknown("binding of the far body comma minus E_far", _joule)
_margin = unknown("e W", _joule)


@theorem
def the_margin_is_the_binding_less_the_tide():
    """E_pair - E equals the far body's binding energy less the tide: E_pair - E = -E_far - Phi."""
    with given(_ep0 + _ef0 + _ph0 == _energy):
        return show(_ep0 - _energy == -_ef0 - _ph0)


_tide = unknown("T", _joule, above=0)


@theorem
def a_far_orbit_that_binds_enough_gives_the_margin():
    """If -E_far >= e W + T at a turn and |Phi| <= T, then E_pair - E >= e W.

    This is leaf C written in the far body's own numbers. The far body's binding energy at a turn is
    a function of R and of its angular momentum about the pair (at a turn R' = 0, so only the
    tangential part of its speed is left). T is the tide bound, which is small once R is large.
    """
    with given(
        _ep0 + _ef0 + _ph0 == _energy,
        -_ef0 >= _margin + _tide,
        _ph0 <= _tide,
    ):
        return show(_ep0 - _energy >= _margin, using=[-_ph0 >= -_tide])


_m1, _m2 = unknown("m1", _kg, above=0), unknown("m2", _kg, above=0)
_big = unknown("M equals m1 plus m2", _kg, above=0)
_l1, _l2 = unknown("l1 equals m1 over M"), unknown("l2 equals m2 over M")
_mu = unknown("mu equals m1 m2 over M", _kg)


@theorem
def the_tide_has_no_first_order_term():
    """With the pair at X from each other, m1 sits l2 X from the middle and m2 sits l1 X: m1 l2 =
    m2 l1.
    The coefficient of second order is m1 l2^2 + m2 l1^2 = mu.

    The first-order terms of 1/|Y + l2 X| and 1/|Y - l1 X| are l2 and l1 times the same vector, so
    they cancel in m1 (...) + m2 (...) if m1 l2 = m2 l1, and the pull of the far body on the
    middle of the pair is the pull on a body of mass M. Times M^2 (to avoid dividing), the second
    coefficient is m1 m2^2 + m2 m1^2 = M^2 mu.
    """
    with given(
        _big == _m1 + _m2,
        _big * _l1 == _m1,
        _big * _l2 == _m2,
        _big * _mu == _m1 * _m2,
        example=[
            _big == quantity("3 kg"),
            _m1 == quantity("1 kg"),
            _m2 == quantity("2 kg"),
            _l1 == exact("1/3"),
            _l2 == exact("2/3"),
            _mu == quantity("2 kg") / 3,
        ],
    ):
        return show(
            _big * (_m1 * _l2 - _m2 * _l1) == 0 * _big * _m1
            and _big * _big * (_m1 * _l2 * _l2 + _m2 * _l1 * _l1) == _big * _big * _mu,
            using=[
                _big * (_m1 * _l2) == _m1 * _m2,
                _big * (_m2 * _l1) == _m1 * _m2,
                _m1 * (_big * _l2) * (_big * _l2) == _m1 * _m2 * _m2,
                _m2 * (_big * _l1) * (_big * _l1) == _m2 * _m1 * _m1,
                _big * (_big * _mu) == _big * _m1 * _m2,
            ],
        )


# --- 2. The induction: B with a budget, and B as it is. ---

_e = unknown("e", _joule, above=0)
_j, _j0 = unknown("j at turn n", _joule), unknown("j at the first turn", _joule)
_c, _c0 = unknown("allowance left at turn n", _joule), unknown("allowance at the start", _joule)
_rise = unknown("what the trip adds to j", _joule)
_loss = unknown("what the trip uses of its allowance", _joule)
_added = unknown("sum of what the trips added", _joule)


@theorem
def a_trip_within_its_allowance_keeps_the_margin():
    """B with a budget: j - c >= e and c >= 0 at every turn, if each trip loses at most `loss`.

    `each` is the assumption, and it is the whole open claim: the trip adds at least minus `loss`,
    `loss` is not negative, and the allowance has `loss` left to give. The start has `j >= e + c`
    and `c >= 0`. Then j >= e at every turn, and `c` falls by what is lost, so the total of what
    all trips lose is at most `c0`. Nothing says that a trip loses little: the claim is that the
    total is finite and the start leaves room for it. The measured trips do not satisfy it with
    `loss` the size of a change (`data/j_trip/`).
    """
    with given(_j0 - _c0 >= _e, _c0 >= 0 * _c0):
        return repeats(
            [(_j, _j + _rise), (_c, _c - _loss)],
            start=[(_j, _j0), (_c, _c0)],
            keeps=[_j - _c >= _e, _c >= 0 * _c],
            new=[_rise, _loss],
            each=[_rise + _loss >= 0 * _rise, _loss >= 0 * _loss, _c >= _loss],
        )


@theorem
def the_rises_add_up_to_the_change():
    """After any number of trips, j less the sum of what they added is j at the first turn.

    So j >= e at every turn is exactly: the partial sums of the changes stay at or above e - j0.
    A bound on each change alone is not that. The sum may be bounded while the changes are not
    small.
    """
    return repeats(
        [(_j, _j + _rise), (_added, _added + _rise)],
        start=[(_j, _j0), (_added, 0 * _j0)],
        keeps=[_j - _added == _j0],
        new=[_rise],
    )


# --- 3. What is open. ---


@theorem
def the_far_orbit_does_not_leak():
    """B in the form that the trips give: the changes of E_pair across the trips beyond S1 add up
    from
    below by at least e - j(0), with e > 0, for an exact start with E < 0, no hit, and no symmetry.

    Equivalently (`the_pair_gains_what_the_far_body_and_the_tide_lose`): the far body's binding
    energy stays within what the tide allows of E - E_pair(0) + e W. It is leaf B said in the
    trip's own
    terms. Measured on 6 hierarchical triples and 2 of the starts that are left, the changes have
    the size of the tide and do not die away, so the budget form needs a loss that cancels in the
    sum: an averaging or a torus, and no bound on |change| in the trip alone.
    """
    return sorry(
        "open: partial sums of the changes of E_pair, across the trips of the far body beyond S1,"
        " stay above e - j(0). A bound on the size of each change is not enough: they do not die"
        " away"
    )


@theorem
def the_trip_form_of_leaf_b():
    """The identities of this file, the induction with a budget, and the open claim."""
    return (
        the_pair_gains_what_the_far_body_and_the_tide_lose()
        and the_margin_is_the_binding_less_the_tide()
        and a_far_orbit_that_binds_enough_gives_the_margin()
        and the_tide_has_no_first_order_term()
        and a_trip_within_its_allowance_keeps_the_margin()
        and the_rises_add_up_to_the_change()
        and the_far_orbit_does_not_leak()
    )


# --- 4. The measurements. ---


def _read(name):
    with open(_DATA / name, newline="") as f:
        return list(csv.DictReader(f))


def _open_line(row):
    return (
        f"{row['start']:>6} {row['turns']:>5} {row['pairs of turns, same pair']:>5} "
        f"{row['u rose surely']:>5} {row['u fell surely']:>5} {row['unsure']:>6}"
    )


def _run_line(row):
    return (
        f"{row['name'].removeprefix('hierarchical_'):>5} "
        f"{row['turns of the longest run of one pair']:>5} {row['R at the turns, most']:>6} "
        f"{row['range of u, all']:>9} {row['rms of the change of u']:>9} "
        f"{row['sum of |change|']:>8} {row['net change']:>10}"
    )


# Prints:
#
#     Exact bounds (data/what_could_be_kept): changes of u between turns of one pair
#      start turns pairs  rose  fell  unsure
#     mirror    45    44    20    19      5
#         89     2     1     0     1      0
#        100   328    76    13    28     35
#        101    72    71    20    30     21
#        124    14     5     1     4      0
#        179     5     4     1     3      0
#        192   110    75    33    39      3
#        220   284    69    30    35      4
#        237   162    70    35    35      0
#        341    30    29    13    15      1
#        376    22    21     0     0     21
#        460   128   127    13    10    104
#        646   178   177    55    64     58
#       1102     7     6     2     3      1
#       1126   170   169     0     2    167
#       1334   100    17    11     3      3
#       1400    89    17     9     7      1
#       1505    30    29    17     9      3
#       1544    16    15     6     6      3
#       1777     3     2     1     1      0
#       1947    46    45     0     0     45
#       1987     3     2     0     1      1
#     u surely fell on a trip: 20 of 22 starts; rose: 17; both: 17
#     Float runs (data/j_trip): u over the turns of the longest run of one pair
#        run turns   Rmax   range u   rms du  sum|du|  net du
#        h1   600   10.4  0.000894  0.000339    0.173  -0.000112
#        h2   600   15.6   0.00027  8.84e-05   0.0464  -1.99e-05
#        h3   600     26  5.95e-05  2.18e-06  0.00117   4.41e-05
#        h4   600   15.6  0.000185  0.000108   0.0584  -0.000134
#        h6   600   8.03   0.00141  0.000386    0.183   0.000215
#        h8    60     12  0.000724  0.000331   0.0166  -7.58e-05
#     real_192    22   5.34   0.00302   0.00119   0.0225   0.000423
#     real_460    27   2.46   0.00087  0.000168  0.00361   0.000211
@main
def what_a_trip_does():
    opened = _read("open_starts.csv")
    print("Exact bounds (data/what_could_be_kept): changes of u between turns of one pair")
    print(" start turns pairs  rose  fell  unsure")
    for row in opened:
        print(_open_line(row))
    fell = [row["start"] for row in opened if int(row["u fell surely"]) > 0]
    rose = [row["start"] for row in opened if int(row["u rose surely"]) > 0]
    both = sorted(set(fell) & set(rose), key=lambda name: (name != "mirror", len(name), name))
    print(
        f"u surely fell on a trip: {len(fell)} of {len(opened)} starts; "
        f"rose: {len(rose)}; both: {len(both)}"
    )
    print("Float runs (data/j_trip): u over the turns of the longest run of one pair")
    print("   run turns   Rmax   range u   rms du  sum|du|  net du")
    for row in _read("summary.csv"):
        print(_run_line(row))
