"""Leaf B for starts that are two nested Kepler ellipses: a tree of smaller claims.

`the_end_state` asks, for three bodies with E < 0 and no hit, for a set J that holds the start
(A), is carried from one turn of the far body to the next for ever (B), and gives at each turn a
margin e > 0 for the pair the far body left, with no two bodies near (C). B is open for every
start without a symmetry. Here B is cut for one case: **the start is two nested Kepler ellipses**,
a pair i, j going round each other and a far body k going round the pair's middle, the ellipses
not crossing. 65 of the 195 starts that are left are of this kind (`data/kam_for_the_195.csv`,
note 9). This file proves no start to stay. Note 14 has the long version.

**The small number.** With G = 1, n = mi mj / (mi + mj), Min = mi + mj, the far body pulls the pair
with a tidal term. Its first part is U_Q = -mk n (3 (r . R)^2 - r^2 R^2) / (2 R^5). Its size is at
most mk n r^2 / R^3, and the pair's own pull is mi mj / r = n Min / r, so the ratio is

    eps = (mk / Min) (r / R)^3  <=  (mk / Min) q^3,

where q = a_in (1 + e_in) / (a_out (1 - e_out)) is the farthest reach of the pair over the nearest
reach of the third (`one_over_the_far_body_is_at_most_q`). It is the mass ratio of the far body to
the pair, times the cube of the ratio of the sizes, and no other number. The rest of the tidal term
is smaller by a factor of r / R at each order (`the_rest_of_the_series_is_bounded`).

**The exact split.** E = E_in + E_out + U with E_in and E_out the two Kepler energies and U the
rest. This is the definition of U, and it makes the margin of C a statement about the far body's
orbit: E_in >= E + e if and only if E_out + U <= -e
(`the_margin_is_the_outer_energy_less_the_tide`).

```text
B for two nested Kepler ellipses                                              status
|- B0  the split E = E_in + E_out + U, and U_Q with a proved tail          P (every start, t = 0)
|- B1  the energy E_in changes per trip by a small amount
|  |- B1a  the tidal ratio eps is at most (mk / Min) q^3                       P
|  |- B1b  U - U_Q is at most the geometric tail, which is explicit            P
|  |- B1c  a bound on the change of E_in over a trip, with a proved remainder  O  (no rigorous
|  |        bound with an exponentially small size is carried here; the crude one is useless)
|  `- B1d  the measured change of E_in over a trip                             F  (floats, a guess)
|- B2  the changes of the trips add up to something controlled
|  |- B2a  a bound c on each trip holds the margin for (f / 2) / c trips        P  (a finite time)
|  |- B2b  if the changes shrink by a fixed factor, the margin holds for ever   P  (a hypothesis)
|  |- B2c  they do shrink by a fixed factor                                     R  (the floats say
|  |        no: signs alternate, sizes do not fall; `measured_changes_do_not_shrink`)
|  `- B2d  a bounded sum, as a KAM torus or a normal form gives                 A  (needs the start
|           ON a torus: note 9, part 3; or a time, not for ever: Nekhoroshev)
|- B3  the far body turns back at every trip: E_out < 0, with room
|  `- B3a  E_out + U <= -e at each turn is the same as the margin of C          P
|- B4  the pair stays an ellipse and does not hit
|  |- B4a  E_in < 0 and no hit are shown for the span that was followed         P  (376, 1098, 1101)
|  |- B4b  a pair of spin h has r >= h^2 / (2 Min)                              P
|  `- B4c  the inner spin stays away from 0 for ever                            O
`- B5  the closure by `repeats`                                                 P  (given B2b)
```

P: proved here, by the prover or by exact fractions. R: refuted for the starts and the span that
were followed (floats: a guess, with the numbers). A: assumed, naming the theorem and its source.
F: measured in floats. O: open.

**What is left.** The core is B2 for ever: some bounded quantity that gives a margin, carried from
trip to trip with no growth. For starts that are not symmetric the only known sources are a KAM
torus through the start (note 9: an infinite list of conditions on one number) and a Nekhoroshev
time (which ends). B4c is the second one, and is the secular problem of the pair: other agents
work on it (`three-body-j-secular`).

**What a reader has to check.** That `data/b_nested.csv` is what `b_nested.py --table` writes: its
bounds hold because the rounding goes outward. The floats of `data/b_nested_float*.csv` and
`data/b_nested_turns*.csv` are a guess and prove nothing.
"""

import csv
from fractions import Fraction
from itertools import pairwise
from math import isqrt
from pathlib import Path

from totum import *

_HERE = Path(__file__).resolve().parent
_DATA = _HERE / "data"
CASTAN = Fraction(1, 10**85)  # Castan 2017 (note 9).
NIEDERMAN = Fraction(1, 10**13)  # Niederman 1996, six billion years (note 9).
CELLETTI = Fraction(1, 10**3)  # Celletti and Chierchia 2007, restricted problem (note 9).
SETTLED = ("leaves", "hit")

# --- B3, B1a, B1b: the exact algebra that the prover carries. G is 1, energies have no unit. ---

_e_in, _e_out, _tide, _total, _e = (unknown(n) for n in ("E_in", "E_out", "U", "E", "e"))
_f = unknown("f", above=0)


@theorem
def the_margin_is_the_outer_energy_less_the_tide():
    """B3a: with E = E_in + E_out + U, E_in >= E + e if and only if E_out + U <= -e.

    E_in is the energy of the pair that the far body left. So the margin of leaf C at a turn is the
    room that the far body's energy, with the tide counted, has under 0. Nothing is assumed of U.
    """
    with given(_e_in + _e_out + _tide == _total, _e_out + _tide <= -_e):
        one = show(_e_in >= _total + _e)
    with given(_e_in + _e_out + _tide == _total, _e_in >= _total + _e):
        other = show(_e_out + _tide <= -_e)
    return one and other


@theorem
def an_outer_margin_gives_the_pair_a_margin():
    """B3: if E_out <= -f and the tide U is at most f / 2, then E_in >= E + f / 2 > E.

    So a far body with room f under 0 and a tide of at most half of it keeps the margin e = f / 2.
    """
    with given(_e_in + _e_out + _tide == _total, _e_out <= -_f, _tide <= _f / 2):
        return show(_e_in >= _total + _f / 2)


_r, _big, _q = unknown("r", above=0), unknown("R", above=0), unknown("q", above=0)


@theorem
def one_over_the_far_body_is_at_most_q():
    """B1a, first part: if r <= q R then (r / R)^3 <= q^3.

    r is at most a_in (1 + e_in), the far end of the inner ellipse, and R is at least a_out
    (1 - e_out), the near end of the outer one, so r <= q R for q as in the docstring above.
    """
    with given(_r <= _q * _big):
        return show(_r**3 <= _q**3 * _big**3)


_ma, _mb, _mk = (unknown(n, above=0) for n in ("mi", "mj", "mk"))
_qabs, _spin2 = unknown("|U_Q|", above=0), unknown("h^2", above=0)


@theorem
def the_quadrupole_is_a_small_share_of_the_pairs_pull():
    """B1a: |U_Q| R^3 <= mk n r^2 gives |U_Q| / (mi mj / r) <= (mk / Min) (r / R)^3.

    The first is |P2| <= 1 for the Legendre polynomial of the angle between r and R (**textbook**).
    With n Min = mi mj, cross-multiplied so that nothing is divided: |U_Q| R^3 Min <= mk mi mj r^2.
    """
    n = unknown("n", above=0)
    with given(
        _qabs * _big**3 <= _mk * n * _r**2,
        n * (_ma + _mb) == _ma * _mb,
        example=[
            _qabs == Fraction(1, 2),
            _big == 1,
            _mk == 1,
            n == Fraction(1, 2),
            _r == 1,
            _ma == 1,
            _mb == 1,
        ],
    ):
        return show(_qabs * _big**3 * (_ma + _mb) <= _mk * _ma * _mb * _r**2)


# s is a sum that starts at 0, so it is not above 0 (totum checks the start against `above`).
_t, _s, _p = unknown("t", above=0), unknown("s"), unknown("p", above=0)


@theorem
def the_rest_of_the_series_is_bounded():
    """B1b: for 0 < t < 1, t^3 + t^4 + ... + t^N is at most t^3 / (1 - t), for every N.

    Each body of the pair is at distance x_i from the pair's middle, t = x_i / R, and
    1 / |R - x_i| = (1 / R) (1 + t P1 + t^2 P2 + t^3 P3 + ...) with |Pl| <= 1 (**textbook**: the
    generating function of the Legendre polynomials). The terms with l >= 3 are at most
    t^3 + t^4 + ..., and l = 1 cancels for the centre of the pair, so the rest after the
    quadrupole is bounded by that sum. Here the sum, by steps: s and p change as s += p, p *= t,
    and (1 - t) s + p = t^3 is kept, so s <= t^3 / (1 - t) whatever the number of steps.
    """
    with given(_t < 1):
        stays = repeats(
            [(_s, _s + _p), (_p, _t * _p)],
            start=[(_s, 0 * _s), (_p, _t**3)],
            keeps=[_s * (1 - _t) + _p == _t**3, _p > 0],
        )
    with given(
        _t < 1,
        _s * (1 - _t) + _p == _t**3,
        _p > 0,
        example=[_t == Fraction(1, 2), _s == Fraction(1, 10), _p == Fraction(3, 40)],
    ):
        return stays and show(_s <= _t**3 / (1 - _t))


# --- B2 and B5: carrying the margin from trip to trip. ---

_c, _d, _count = unknown("c", above=0), unknown("d", above=0), unknown("n trips", above=-1)
_rho = unknown("rho", above=0)
_out0, _out, _step = unknown("E_out at turn 0"), unknown("E_out at a turn"), unknown("change")


@theorem
def a_bound_on_each_trip_holds_the_margin_for_finitely_many_trips():
    """B2a: if each trip lifts E_out by at most c, then after n trips E_out <= E_out0 + n c.

    So with E_out0 <= -f and n c <= f / 2, E_out <= -f / 2 at turn n. That is a time, f / (2 c)
    trips, and not for ever: the bound grows with n. It is what a Nekhoroshev estimate or any
    exact run gives. It cannot close B by itself.
    """
    with given(_out0 <= -_f):
        return repeats(
            [(_out, _out + _step), (_count, _count + 1)],
            start=[(_out, _out0), (_count, 0 * _count)],
            keeps=[_out <= _out0 + _count * _c],
            new=[_step],
            each=[_step <= _c],
        )


@theorem
def if_the_changes_shrink_by_a_fixed_factor_the_margin_holds_for_ever():
    """B2b and B5: if each change is at most rho times the last (0 < rho < 1), the sum is bounded.

    Let s be the sum of the changes so far and d the next one. The step is s += d, d *= rho, and
    (1 - rho) s + d <= c is kept, so s <= c / (1 - rho) for every number of trips. Then
    E_out <= E_out0 + c / (1 - rho) at every turn, which with
    `an_outer_margin_gives_the_pair_a_margin` is a margin for ever. The hypothesis is the whole
    content: B2c measures it, and it fails.
    """
    d0 = unknown("first change", above=0)
    with given(_rho < 1, d0 <= _c):
        return repeats(
            [(_s, _s + _d), (_d, _rho * _d)],
            start=[(_s, 0 * _s), (_d, d0)],
            keeps=[_s * (1 - _rho) + _d <= _c, _d > 0],
        )


# --- The rows. ---


def _frac(text):
    return Fraction(text) if text else None


def starts():
    """The 65 nested starts: the bounds of note 9 and of `data/b_nested.csv`, and how they ended."""
    with (_DATA / "kam_for_the_195.csv").open(newline="") as file:
        kam = {r["number"]: r for r in csv.DictReader(file)}
    with (_DATA / "any_start_longer.csv").open(newline="") as file:
        longer = {r["number"]: r["answer"] for r in csv.DictReader(file)}
    with (_DATA / "b_nested.csv").open(newline="") as file:
        mine = {r["number"]: r for r in csv.DictReader(file)}
    found = []
    for number, row in kam.items():
        if row["class"] != "nested":
            continue
        masses = [Fraction(x) for x in row["masses"].split()]
        i, j, k = int(row["pair"][0]), int(row["pair"][1]), int(row["far"])
        ratio = masses[k] / (masses[i] + masses[j])
        now = mine[number]
        entry = {
            "number": int(number),
            "answer": longer[number],
            "plane": row["plane"] == "yes",
            "ratio": ratio,
            "mu": Fraction(row["mu"]),
            "alpha": Fraction(row["alpha most"]),
            "q": Fraction(row["q most"]),
            "e in": Fraction(row["e in most"]),
            "e out": Fraction(row["e out most"]),
        }
        entry["eps_q"] = ratio * entry["q"] ** 3
        entry["eps_alpha"] = ratio * entry["alpha"] ** 3
        for key in ("E", "E in", "E out", "U", "U_Q", "tail", "identity", "eps", "r/R"):
            entry[key] = (Fraction(now[f"{key} least"]), Fraction(now[f"{key} most"]))
        entry["kappa"] = entry["eps_q"] * -entry["E in"][0] / -entry["E out"][1]
        found.append(entry)
    return sorted(found, key=lambda e: e["alpha"])


def settled(entry):
    """Whether the long runs settled the start: one leaves, or two hit."""
    return entry["answer"] in SETTLED


@theorem
def sixty_five_starts_are_nested_and_the_split_holds_for_each_of_them():
    """B0: 65 starts, and for each the exact bounds put E - E_in - E_out - U at 0 within 2^-64.

    The table of `b_nested.py --table` has, for each, bounds on E, on the two Kepler energies, and
    on U found from the three distances, all rounded outward. The enclosure of the sum holds 0.
    The count of settled ones follows `data/any_start_longer.csv`.
    """
    table = starts()
    return (
        len(table) == 65
        and all(e["identity"][0] <= 0 <= e["identity"][1] for e in table)
        and all(e["E in"][1] < 0 and e["E out"][1] < 0 for e in table)
        and sum(not settled(e) for e in table) == 45
    )


@theorem
def the_quadrupole_with_its_tail_encloses_the_tide_at_the_start_of_each():
    """B1b, run: U - U_Q is between -tail and tail at t = 0, for every nested start with t < 1.

    The tail is mk (mi t_i^3 + mj t_j^3) / (R (1 - t)), t_i = mj r / (Min R), t_j = mi r / (Min R),
    and t the larger of them, from `the_rest_of_the_series_is_bounded`. Bounds on U, U_Q and the
    tail are intervals, so the test is: the interval of U - U_Q lies inside [-tail, tail].
    """
    table = starts()
    inside = 0
    for e in table:
        low = e["U"][0] - e["U_Q"][1]
        high = e["U"][1] - e["U_Q"][0]
        inside += -e["tail"][1] <= low and high <= e["tail"][1]
    return inside == len(table)


@theorem
def the_tidal_ratio_at_the_start_is_below_the_mass_ratio_times_q_cubed():
    """B1a, run: eps at t = 0 is at most (mk / Min) q^3 for each of the 65, with q of note 9."""
    table = starts()
    return all(e["eps"][1] <= e["eps_q"] for e in table)


@theorem
def no_nested_start_is_under_a_published_number():
    """Among the nested, mu >= 11/841 and (mk / Min) q^3 >= 4e-5, far above Niederman and Castan.

    Niederman 1996: stability for six billion years if the planet over the Sun is below 1e-13 (a
    time, planets, not for ever). Celletti and Chierchia 2007: 1e-3, for the restricted problem.
    Fejoz 2002 and Zhao 2015 (hierarchical, any masses) give no number (note 9, sources read there;
    nothing new was read for this file). So the one hypothesis that a KAM theorem here would need,
    "small enough", has no number to meet or to fail, for any of the 65.
    """
    table = starts()
    least_mu = min(e["mu"] for e in table)
    least_eps = min(e["eps_q"] for e in table)
    return (
        least_mu == Fraction(11, 841)
        and least_eps > NIEDERMAN * 10**8
        and least_mu > CASTAN * 10**80
    )


@theorem
def smallness_at_the_start_does_not_separate_who_leaves_or_hits_from_who_is_open():
    """The settled starts (8 leave, 12 hit) are not the ones with a large tide, at t = 0.

    With kappa = eps_q |E_in| / |E_out| the tide's share of the far body's own binding (the far
    body's energy changes by as much as the pair's, and its own binding is |E_out|), one settled
    start has kappa below 1e-2 (314, a hit) and two have eps_q below 1e-2 (314 and 35, which
    leaves). So "eps small at the start" is not the hypothesis that decides. It is not meant to
    be: the three bodies are only osculating ellipses at t = 0, and 20 of the 65 end in a hit or a
    leaving all the same. This is a measured fact about the table, which a hypothesis of the
    KAM kind must not contradict: any theorem whose only hypothesis is "alpha small enough, at a
    start" has to say which of these 20 it excludes.
    """
    table = starts()
    done = [e for e in table if settled(e)]
    return (
        len(done) == 20
        and sum(e["answer"] == "leaves" for e in done) == 8
        and any(e["kappa"] < Fraction(1, 100) for e in done)
        and sum(e["eps_q"] < Fraction(1, 100) for e in done) == 2
    )


# --- B4a: what was followed exactly. ---


def followed(number):
    """The joined exact bounds of `data/kam_follow_N.csv`, for N = 376, 1098, 1101."""
    with (_DATA / f"kam_follow_{number}.csv").open(newline="") as file:
        rows = list(csv.DictReader(file))
    big = {
        key: [(_frac(r[f"{key} least"]), _frac(r[f"{key} most"])) for r in rows]
        for key in ("E in", "E out", "q", "alpha", "e in", "e out")
    }
    return rows, big


def _up(x):
    """A fraction that is at least x, to 2^-40."""
    return Fraction(-((-x.numerator << 40) // x.denominator), 1 << 40)


def outer_turns_at_least(number):
    """A lower bound on the turns of the outer ellipse in the followed span: span / longest period.

    P = 2 pi sqrt(a_out^3 / M), a_out = mk Min / (2 |E_out|), M = 1 here (the three masses add to
    1), pi < 22 / 7. The longest period uses the least |E_out| over the blocks, rounded up.
    """
    rows, big = followed(number)
    row = next(r for r in starts() if r["number"] == number)
    least_out = min(-hi for _, hi in big["E out"])
    masses_far = row["ratio"]  # mk / Min, with M = 1: mk Min = ratio (1 - mk)... see below.
    with (_DATA / "kam_for_the_195.csv").open(newline="") as file:
        line = next(r for r in csv.DictReader(file) if int(r["number"]) == number)
    ms = [Fraction(x) for x in line["masses"].split()]
    k = int(line["far"])
    a_out = ms[k] * (1 - ms[k]) / (2 * least_out)
    root = Fraction(isqrt(int(_up(a_out**3) * 2**80)) + 1, 2**40)
    longest = 2 * Fraction(22, 7) * root
    span = Fraction(rows[-1]["to"])
    del masses_far
    return int(span / longest)


@theorem
def three_starts_were_followed_exactly_as_two_nested_ellipses_with_a_margin():
    """B4a and B3 for a time: for 376, 1098, 1101 each followed block has E_in, E_out < 0 and q < 1.

    The rows of `data/kam_follow_N.csv` are exact bounds, joined over blocks of 1000 steps of
    `settled_by`, at the end of each step. `E in least - E most` over the blocks is a margin e > 0
    for the whole stretch (leaf C for that time, by `the_margin_is_the_outer_energy_less_the_tide`).
    That is a time, and it says nothing of the turn after the last. The number of turns of the
    outer ellipse is a lower bound (`outer_turns_at_least`).
    """
    table = {e["number"]: e for e in starts()}
    for number in (376, 1098, 1101):
        _, big = followed(number)
        if not (
            all(hi < 0 for _, hi in big["E in"])
            and all(hi < 0 for _, hi in big["E out"])
            and all(hi < 1 for _, hi in big["q"])
        ):
            return False
        total_most = table[number]["E"][1]
        if not all(lo - total_most > 0 for lo, _ in big["E in"]):
            return False
    return True


# --- B2c, B1d: what the floats say. A guess. ---


def turns_of(suffix):
    """The rows of `data/b_nested_turns{suffix}.csv` as exact decimals. They are floats of a run."""
    found = {}
    path = _DATA / f"b_nested_turns{suffix}.csv"
    if not path.exists():
        return found
    with path.open(newline="") as file:
        for row in csv.DictReader(file):
            found.setdefault(int(row["number"]), []).append(
                {k: Fraction(v) for k, v in row.items() if k != "number"}
            )
    return found


def all_turns():
    """The turns of the first float run and of the second (the least alpha); the longer is kept."""
    first, second = turns_of(""), turns_of("_long")
    return {
        n: second[n] if len(second.get(n, [])) > len(first.get(n, [])) else first[n]
        for n in set(first) | set(second)
    }


def trip_changes(turns):
    """|E_in at turn n+1 - E_in at turn n| over |E_out at turn 0|, for each trip."""
    base = abs(turns[0]["E out"])
    return [abs(b["E in"] - a["E in"]) / base for a, b in pairwise(turns)]


def _median(xs):
    xs = sorted(xs)
    return xs[len(xs) // 2]


@theorem
def measured_changes_do_not_shrink():
    """B2c, measured, a guess: in the float runs the changes of E_in per trip do not fall.

    For each start with 20 turns or more, the median of the last 10 changes over the median of the
    first 10 is at least 1/4: no fixed factor rho < 1 gives B2b
    (`if_the_changes_shrink_by_a_fixed_factor_the_margin_holds_for_ever`) here. The signs alternate
    too. Floats prove nothing, and a float run leaves the true motion
    after some turns; this is a reason to give up B2b, not a proof that it fails.
    """
    long = [(n, t) for n, t in all_turns().items() if len(t) >= 20]
    steady = 0
    for _, t in long:
        c = trip_changes(t)
        steady += _median(c[-10:]) * 4 >= _median(c[:10])
    return len(long) >= 5 and steady == len(long)


def summary():
    """For each start with some turns: how many, the median change per trip, the largest drift."""
    out = []
    for number, t in sorted(all_turns().items()):
        if len(t) < 5:
            continue
        c = trip_changes(t)
        base = abs(t[0]["E out"])
        drift = max(abs(x["E out"] - t[0]["E out"]) for x in t) / base
        out.append((number, len(t), _median(c), max(c), drift, max(x["e in"] for x in t)))
    return sorted(out, key=lambda row: row[2])


# --- What looks best for a later computer-assisted attack. ---


def best():
    """Starts that are open, in a plane, with the least kappa, as a guide only."""
    rows = [e for e in starts() if not settled(e) and e["plane"]]
    return sorted(rows, key=lambda e: e["kappa"])


def _line(e):
    return (
        f"{e['number']:>5}  alpha {float(e['alpha']):.4f}  q {float(e['q']):.3f}"
        f"  e in {float(e['e in']):.3f}  e out {float(e['e out']):.3f}"
        f"  mk/Min {float(e['ratio']):.3f}  eps_q {float(e['eps_q']):.4f}"
        f" {'plane' if e['plane'] else 'space'} {e['answer']}"
    )


# Prints:
# nested starts: 65, of which not settled: 45
# least mu 11/841, least (mk/Min) q^3 0.00004
# the most hierarchical (alpha), with how the long runs ended:
#    1564  alpha 0.0076  q 0.237  e in 0.907  e out 0.939  mk/Min 1.498  eps_q 0.0199 space late
#      71  alpha 0.0077  q 0.518  e in 0.961  e out 0.971  mk/Min 0.406  eps_q 0.0565 space late
#     979  alpha 0.0101  q 0.764  e in 0.965  e out 0.974  mk/Min 0.215  eps_q 0.0960 plane hit
#    1101  alpha 0.0142  q 0.152  e in 0.925  e out 0.820  mk/Min 0.052  eps_q 0.0002 plane late
#    1098  alpha 0.0230  q 0.157  e in 0.836  e out 0.731  mk/Min 3.440  eps_q 0.0133 plane late
# least kappa 0.0023; settled: 20
# open, in a plane, by kappa:
#    1772  alpha 0.0629  q 0.345  e in 0.562  e out 0.715  mk/Min 0.260  eps_q 0.0107 plane waiting
#    1505  alpha 0.0949  q 0.400  e in 0.147  e out 0.728  mk/Min 0.074  eps_q 0.0047 plane late
#     726  alpha 0.0252  q 0.292  e in 0.978  e out 0.830  mk/Min 0.004  eps_q 0.0001 plane late
#     376  alpha 0.0555  q 0.150  e in 0.736  e out 0.358  mk/Min 0.279  eps_q 0.0009 plane late
#    1098  alpha 0.0230  q 0.157  e in 0.836  e out 0.731  mk/Min 3.440  eps_q 0.0133 plane late
# followed exactly: 376, at least 23 turns of the outer ellipse
# followed exactly: 1098, at least 2 turns of the outer ellipse
# followed exactly: 1101, at least 1 turns of the outer ellipse
# floats (a guess), least change per trip / |E_out|: start, turns, median, drift, e in
#     726  10 9.8e-08 1.2e-06 0.98
#    1098  12 2.8e-06 6.8e-06 0.88
#    1101   6 5.4e-06 2.8e-07 0.93
#    1320  12 1.2e-04 9.5e-06 0.96
#    1149   8 1.2e-04 1.5e-04 0.95
#    1743  12 1.4e-04 3.1e-04 0.93
#    1916   5 1.7e-04 7.2e-04 0.86
#     460  30 2.0e-04 1.0e-03 0.86
@main
def where_the_nested_starts_sit():
    table = starts()
    open_ = [e for e in table if not settled(e)]
    print(f"nested starts: {len(table)}, of which not settled: {len(open_)}")
    print(
        f"least mu {min(e['mu'] for e in table)}, "
        f"least (mk/Min) q^3 {float(min(e['eps_q'] for e in table)):.5f}"
    )
    print("the most hierarchical (alpha), with how the long runs ended:")
    for e in table[:5]:
        print("  " + _line(e))
    print(
        f"least kappa {float(min(e['kappa'] for e in table)):.4f}; "
        f"settled: {sum(settled(e) for e in table)}"
    )
    print("open, in a plane, by kappa:")
    for e in best()[:5]:
        print("  " + _line(e))
    for number in (376, 1098, 1101):
        print(
            f"followed exactly: {number}, "
            f"at least {outer_turns_at_least(number)} turns of the outer ellipse"
        )
    print("floats (a guess), least change per trip / |E_out|: start, turns, median, drift, e in")
    for number, n, med, _top, drift, ein in summary()[:8]:
        print(f"  {number:>5} {n:>3} {float(med):.1e} {float(drift):.1e} {float(ein):.2f}")
