"""What a J must carry so that no two bodies ever hit: the gap between C at the turns and NOHIT.

`leaves_a_and_c` closes A and C for each kind of J, but its C speaks of the turns of the far body.
NOHIT is for all t, and a hit between two turns is excluded by nothing at the turns (its claim B2).
This program asks what a J would have to carry for NOHIT, takes the three ingredients that come
to mind, and judges each on exact motions. It proves no start to stay, and it does not find J.

**What came out.**

- **A hit needs the pair's spin to go to 0.** For a pair of reduced mass n and strength k = G m m',
  s^2 <= 2 n k r + 2 n r^2 E_pair (`a_pair_has_a_least_size_from_its_spin`). So E_pair <= 0 and
  s^2 >= 2 n k d give r >= d (`a_spin_floor_keeps_a_bound_pair_apart`). At d = 1/1000 m the floor is
  s_hit = sqrt(2 n k d). It is the whole of "J carries a spin floor". Note 8's v > 0 is a much
  higher floor, s >= s* with s*^2 = n k^2 / (2 W) (it keeps the margin, not the distance).
  Falling under s* on start 179 is not near a hit: the spin there is 0.997 s*.
- **The third body can change the spin only slowly, and the rate is exact.** With a, b the
  distances of the third body from the two, r the pair's size, and R its distance from their middle,
  the torque is tau = n m3 |r x R| |1/a^3 - 1/b^3| exactly (an identity of vectors, in the
  proof of `the_spin_changes_by_the_tide`, and checked on every pair of integer vectors below).
  From it:
  |tau| <= n G m3 r^2 (a + b) / (a^2 b^2) (Lemma T,
  `the_difference_of_two_pulls_is_this_small`) and,
  with R above r / 2, |tau| <= (3/2) n G m3 r^2 / R^3 * (1 + e/4) / (1 - e/4)^3 for e = r^2 / R^2
  (`the_spin_changes_by_the_tide`). The first factor is the textbook quadrupole torque, and it is
  reached: sin 2 theta = 1 gives it. The remainder is 1.6 % at r = R / 8. The rate that the older
  map used, n r G m3 (1 / a^2 + 1 / b^2), is bigger by a factor R / r.
- **The change in one trip is a product, and the sum has no bound from this.** A trip of time
  Theta changes s by at most Theta |tau|max (`a_trip_that_leaves_room_keeps_the_pair_apart`). A far
  body that stays gives infinitely many trips of about the same size, so the sum of these bounds
  does not converge. A floor for all t then needs cancellation between trips, and no inequality on
  one trip gives it. That is what B has to add (`b_must_add_the_spin_over_every_trip`, open).
- **The three ingredients are close to one.** For a bound pair with p = s^2 / (n k), the nearest
  it comes in its own orbit is p / (1 + e), between p / 2 and p
  (`the_three_floors_meet_in_p_over_1_plus_e`).
  A floor on s, a floor on r and a bound e <= 1 - delta are the same claim to within a factor 2,
  for the pair as it is now. They differ in what the tide does to them, as the runs show.

**The tables.** `data/j_nohit/spins.csv` has, for each of the 195 starts and each pair, s0 against
the hit floor. `data/j_nohit/runs.csv` has what 37 exact runs (`j_nohit_map.py`) never
dropped under, by the bounds of each step: s, r, and e. A bound `certified` holds for all times of
the run. A bound `reached` is a value that the true motion has at the end of a step, so the true
least is between the two. The runs go as far as the clock let them, as in note 8, and no further.
"""

import csv
import textwrap
from fractions import Fraction
from itertools import product
from math import isqrt
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent
_DATA = _HERE / "data" / "j_nohit"
_joule = "kg m^2 s^-2"
_pull_unit = "kg m^3 s^-2"
_D = Fraction(1, 1000)

# --- What a spin gives. ---


@theorem
def a_pair_has_a_least_size_from_its_spin():
    """For a pair of reduced mass n, strength k = G m m', size r, spin s and energy E_pair:
    s^2 <= 2 n k r + 2 n r^2 E_pair.

    E_pair = T - k / r, with T = n (vr^2 + vt^2) / 2 and s = n r vt. T is at least n vt^2 / 2, so
    s^2 = n^2 r^2 vt^2 <= 2 n r^2 T = 2 n r^2 E_pair + 2 n r k. It is one moment of the pair's own
    energy and spin, with nothing about the third body.
    """
    n = unknown("n", "kg", above=0)
    k = unknown("G m m'", _pull_unit, above=0)
    r = unknown("r", "m", above=0)
    vr, vt = unknown("vr", "m/s"), unknown("vt", "m/s")
    energy, motion = unknown("E of the pair", _joule), unknown("T", _joule)
    spin = n * r * vt
    with given(
        motion == n * (vr**2 + vt**2) / 2,
        energy == motion - k / r,
        example=[
            n == quantity("1 kg"),
            k == quantity("1 kg m^3 s^-2"),
            r == quantity("1 m"),
            vr == quantity("0 m/s"),
            vt == quantity("1 m/s"),
            motion == quantity("0.5 kg m^2 s^-2"),
            energy == quantity("-0.5 kg m^2 s^-2"),
        ],
    ):
        tangent = show(motion >= n * vt**2 / 2, using=[n * vr**2 >= 0 * motion])
        return show(
            spin**2 <= 2 * n * k * r + 2 * n * r**2 * energy,
            using=[
                tangent,
                spin**2 <= 2 * n * r**2 * motion,
                2 * n * r**2 * motion == 2 * n * r**2 * energy + 2 * n * r * k,
            ],
        )


@theorem
def a_spin_floor_keeps_a_bound_pair_apart():
    """X implies NOHIT, for the ingredient X = a spin floor: if E_pair <= 0 and s^2 >= 2 n k d, then
    r >= d, at that moment.

    From the theorem above s^2 <= 2 n k r, so 2 n k d <= 2 n k r. Applied at every time with the
    same d, it is NOHIT for that pair. What it asks of J: for each t, E_pair(t) <= 0 for the pair
    that is near, and s(t) >= s_hit = sqrt(2 n k d). `the_pair_energy_has_a_ceiling` gives the first
    when the third body is D away from both and W D > B.
    """
    n = unknown("n", "kg", above=0)
    k = unknown("G m m'", _pull_unit, above=0)
    r, d = unknown("r", "m", above=0), unknown("d", "m", above=0)
    s2 = unknown("s^2", "kg^2 m^4 s^-2", above=0)
    with given(
        s2 <= 2 * n * k * r,
        s2 >= 2 * n * k * d,
        example=[
            n == quantity("1 kg"),
            k == quantity("1 kg m^3 s^-2"),
            r == quantity("1 m"),
            d == quantity("1 m"),
            s2 == quantity("2 kg^2 m^4 s^-2"),
        ],
    ):
        return show(r >= d, using=[n * k > 0 * n * k])


@theorem
def the_pair_energy_has_a_ceiling():
    """If the third body is at least D from both of the pair, E_pair <= -W + B / D, below 0 if
    W D > B (W = -E, B = G m3 (m1 + m2)).

    The three bodies have E = E_pair + T_far + U, with T_far >= 0 and U = -G m3 (m1 / a + m2 / b).
    So E_pair = E - T_far - U <= E + G m3 (m1 / a + m2 / b) <= -W + B / D.
    """
    ceiling = unknown("E of the pair", _joule)
    lost = unknown("W equals minus E", _joule, above=0)
    cross = unknown("G m3 m1 over a plus m2 over b", _joule, above=0)
    big = unknown("B", _pull_unit, above=0)
    far = unknown("D", "m", above=0)
    with given(
        ceiling <= -lost + cross,
        cross <= big / far,
        lost * far > big,
        example=[
            ceiling == quantity("-3 kg m^2 s^-2"),
            lost == quantity("4 kg m^2 s^-2"),
            cross == quantity("1 kg m^2 s^-2"),
            big == quantity("1 kg m^3 s^-2"),
            far == quantity("1 m"),
        ],
    ):
        return show(ceiling < 0 * ceiling, using=[lost - big / far > 0 * ceiling])


@theorem
def the_three_floors_meet_in_p_over_1_plus_e():
    """For a bound pair with p = s^2 / (n k) and eccentricity e (0 <= e < 1), the nearest it comes
    in its own orbit is q = p / (1 + e). So q is between p / 2 and p, and with e <= 1 - delta,
    q >= p / (2 - delta).

    A floor on s is a floor on p, a bound on e is a bound on q / p. The three are one claim up
    to a factor of 2, for the pair as it is at one moment. This is a Kepler orbit, which the pair is
    when the third body is not there. It is the claim of what the three have in common, and not a
    bound on the true motion.
    """
    p, q = unknown("p", "m", above=0), unknown("q", "m", above=0)
    e, delta = unknown("e", ""), unknown("delta", "", above=0)
    with given(
        q * (1 + e) == p,
        e >= 0,
        e <= 1 - delta,
        example=[
            p == quantity("3 m"),
            q == quantity("2 m"),
            e == exact("1/2"),
            delta == exact("1/4"),
        ],
    ):
        return (
            show(q <= p, using=[q * e >= 0 * q])
            and show(2 * q >= p, using=[q * (1 - e) >= 0 * q])
            and show(q * (2 - delta) >= p, using=[q * (1 - delta - e) >= 0 * q])
        )


# --- How fast the third body can turn the pair. ---


@theorem
def the_difference_of_two_pulls_is_this_small():
    """Lemma T: for vectors a, b with lengths a, b > 0 and c = |a - b|, the field g(x) = x / |x|^3
    has |g(a) - g(b)| <= c (a + b) / (a^2 b^2).

    |g(a) - g(b)|^2 = 1 / a^4 + 1 / b^4 - 2 a.b / (a^3 b^3), and 2 a.b = a^2 + b^2 - c^2. So
    a^4 b^4 |g(a) - g(b)|^2 = a^4 + b^4 - a b (a^2 + b^2 - c^2)
    = (a - b)^2 (a^2 + a b + b^2) + a b c^2.
    By the triangle inequality (a - b)^2 <= c^2, so this is at most c^2 (a + b)^2. This is the part
    that the prover shows, from the identity (a hypothesis here, checked on integer vectors by
    `main`) and the triangle inequality. No calculus is used, and none is lost: for a = b it is the
    gradient bound 2 c / a^3.
    """
    a, b, c = unknown("a", "m", above=0), unknown("b", "m", above=0), unknown("c", "m", above=0)
    with given(
        a - b <= c,
        b - a <= c,
        example=[a == quantity("1 m"), b == quantity("2 m"), c == quantity("1 m")],
    ):
        return show(
            a**4 + b**4 - a * b * (a**2 + b**2 - c**2) <= c**2 * (a + b) ** 2,
            using=[(a - b) ** 2 * (a**2 + a * b + b**2) <= c**2 * (a**2 + a * b + b**2)],
        )


@theorem
def the_pieces_of_the_sharp_torque():
    """With R the distance of the third body from the middle of the pair, r the pair's size, and a,
    b its distances from the two: a^2 + b^2 = 2 R^2 + r^2 / 2, a b >= R^2 - r^2 / 4, and then
    (a + b)^2 >= 4 R^2 and a^2 + a b + b^2 <= 3 (R^2 + r^2 / 4).

    The first two are the law of cosines in the triangle of the two ends and the third body, and
    a^2 b^2 = (R^2 + r^2 / 4)^2 - (R.r)^2 >= (R^2 - r^2 / 4)^2.
    """
    a, b = unknown("a", "m", above=0), unknown("b", "m", above=0)
    big, r = unknown("R", "m", above=0), unknown("r", "m", above=0)
    with given(
        a**2 + b**2 == 2 * big**2 + r**2 / 2,
        a * b >= big**2 - r**2 / 4,
        r <= big,
        example=[
            a == quantity("1 m"),
            b == quantity("3 m"),
            big == quantity("2 m"),
            r == quantity("2 m"),
        ],
    ):
        first = show((a + b) ** 2 >= 4 * big**2)
        second = show(
            a**2 + a * b + b**2 <= 3 * (big**2 + r**2 / 4), using=[a * b <= (a**2 + b**2) / 2]
        )
        return first and second


@theorem
def the_spin_changes_by_the_tide():
    """The sharp torque: tau * 2 R q^3 <= mu R^2 r^2 * 3 (R^2 + r^2 / 4), with q = R^2 - r^2 / 4
    above 0 and mu = n G m3. That is |tau| <= (3/2) mu r^2 / R^3 * (1 + e/4) / (1 - e/4)^3 for
    e = r^2 / R^2.

    The torque on the pair's spin is tau = mu |r x R| (1 / a^3 - 1 / b^3) in size, as r x a = r x b
    = r x R, so
    tau (a + b) (a b)^3 = mu X 2 y (a^2 + a b + b^2) with X = |r x R| and y = |R . r|
    (as b^3 - a^3 = (b - a) (a^2 + a b + b^2) and b^2 - a^2 = 2 R.r). Also X^2 + y^2 = R^2 r^2,
    so 2 X y <= R^2 r^2. With the pieces: a b >= q, a + b >= 2 R and the bound on
    a^2 + a b + b^2. Dividing by 2 R q^3 gives the form in the first line, and that is the
    quadrupole (3/2) mu r^2 / R^3 with a factor 1 + O(e).
    """
    a, b = unknown("a", "m", above=0), unknown("b", "m", above=0)
    big, r = unknown("R", "m", above=0), unknown("r", "m", above=0)
    x, y = unknown("X", "m^2", above=0), unknown("y", "m^2", above=0)
    tau = unknown("tau", _joule, above=0)
    mu = unknown("n G m3", _pull_unit, above=0)
    q = unknown("q", "m^2", above=0)
    with given(
        q == big**2 - r**2 / 4,
        a * b >= q,
        a + b >= 2 * big,
        a**2 + a * b + b**2 <= 3 * (big**2 + r**2 / 4),
        x * y * 2 <= big**2 * r**2,
        tau * (a + b) * (a * b) ** 3 == mu * x * 2 * y * (a**2 + a * b + b**2),
        example=[
            a == quantity("1 m"),
            b == quantity("3 m"),
            big == quantity("2 m"),
            r == quantity("2 m"),
            x == quantity("1 m^2"),
            y == quantity("1 m^2"),
            tau == exact("13/54") * quantity("1 kg m^2 s^-2"),
            mu == quantity("1 kg m^3 s^-2"),
            q == quantity("3 m^2"),
        ],
    ):
        top = show(
            mu * x * 2 * y * (a**2 + a * b + b**2) <= mu * big**2 * r**2 * 3 * (big**2 + r**2 / 4),
            using=[x * y * 2 <= big**2 * r**2, a**2 + a * b + b**2 <= 3 * (big**2 + r**2 / 4)],
        )
        low = show(
            (a + b) * (a * b) ** 3 >= 2 * big * q**3,
            using=[a * b >= q, a + b >= 2 * big, q > 0 * q],
        )
        return show(
            tau * 2 * big * q**3 <= mu * big**2 * r**2 * 3 * (big**2 + r**2 / 4),
            using=[top, low, tau * (a + b) * (a * b) ** 3 >= tau * 2 * big * q**3],
        )


@theorem
def a_trip_that_leaves_room_keeps_the_pair_apart():
    """If at the start of a trip s >= s_hit + Theta tau_max, and over the trip |ds/dt| <= tau_max
    and E_pair <= 0, then s >= s_hit all along the trip, so r >= d.

    This is the use of the torque bound for NOHIT between two turns (B2). It needs tau_max over the
    trip, which is `the_spin_changes_by_the_tide` with the least R and the greatest r of the trip.
    It is not a closed claim for any start: R and r of the trip are not known in advance.
    """
    start, hit = (
        unknown("s at the start", "kg m^2 s^-1", above=0),
        unknown("s_hit", "kg m^2 s^-1", above=0),
    )
    rate = unknown("tau max", _joule, above=0)
    trip = unknown("Theta", "s", above=0)
    now = unknown("s at t", "kg m^2 s^-1")
    gone = unknown("t from the start", "s", above=0)
    with given(
        start >= hit + trip * rate,
        now >= start - gone * rate,
        gone <= trip,
        example=[
            start == quantity("3 kg m^2 s^-1"),
            hit == quantity("1 kg m^2 s^-1"),
            rate == quantity("1 kg m^2 s^-2"),
            trip == quantity("2 s"),
            now == quantity("2 kg m^2 s^-1"),
            gone == quantity("1 s"),
        ],
    ):
        return show(now >= hit, using=[gone * rate <= trip * rate])


@theorem
def b_must_add_the_spin_over_every_trip():
    """What B has to add to carry NOHIT: for the pair near at a turn of J, s >= s_hit at every later
    time, that is, over every trip. The tide gives |Delta s| <= Theta_k tau_k for trip k, and a far
    body that stays has Theta_k about the same for every k, so the sum of the bounds diverges and
    the floor is not a consequence of them. A floor for all t needs the signs of the torque to
    cancel between trips (in the planar quadrupole term, averaged over the two orbits, the
    pair's spin is kept: textbook, not read here). That cancellation is a statement about the
    whole motion, as B is.
    """
    return sorry(
        "open: for a start with E < 0, the near pair has s >= s_hit at every time, which does not"
        " follow from any bound on one trip, as a far body that stays has trips without end"
    )


# --- What was run. ---


def _frac(text):
    return Fraction(text)


def _integer_vectors(limit):
    """Vectors of whole numbers up to `limit` whose length is a whole number, 0 left out."""
    found = []
    for v in product(range(-limit, limit + 1), repeat=3):
        total = v[0] ** 2 + v[1] ** 2 + v[2] ** 2
        root = isqrt(total)
        if total and root * root == total:
            found.append((v, root))
    return found


def _cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def _dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def scan_the_torque():
    """Check the torque identity and both bounds on pairs of integer vectors, in exact numbers.

    a and b are the vectors from the two ends of the pair to the third body, r = b - a,
    and R = (a + b) / 2. All squares here are fractions. Returns the number of cases and the
    least ratio of a bound to the torque, squared.
    """
    vectors = _integer_vectors(7)[::3]
    cases, sharp_cases, worst_t, worst_sharp = 0, 0, None, None
    for (a, la), (b, lb) in product(vectors, repeat=2):
        r = tuple(y - x for x, y in zip(a, b, strict=True))
        r2 = _dot(r, r)
        if r2 == 0:
            continue
        big = tuple(Fraction(x + y, 2) for x, y in zip(a, b, strict=True))
        pull_a = tuple(Fraction(x, la**3) for x in a)
        pull_b = tuple(Fraction(x, lb**3) for x in b)
        diff = tuple(x - y for x, y in zip(pull_a, pull_b, strict=True))
        tau = _cross(r, diff)
        tau2 = _dot(tau, tau)
        # The identity: tau = (r x R) (1 / a^3 - 1 / b^3), in size, so squares agree.
        spin_arm = _cross(r, big)
        exact_tau2 = _dot(spin_arm, spin_arm) * (Fraction(1, la**3) - Fraction(1, lb**3)) ** 2
        if tau2 != exact_tau2:
            raise AssertionError("the torque identity fails")
        # Lemma T, squared: |g(a) - g(b)|^2 <= r^2 (a + b)^2 / (a^4 b^4).
        if _dot(diff, diff) > Fraction(r2 * (la + lb) ** 2, la**4 * lb**4):
            raise AssertionError("Lemma T fails")
        bound = Fraction(r2 * r2 * (la + lb) ** 2, la**4 * lb**4)
        if tau2 > bound:
            raise AssertionError("the crude torque bound fails")
        cases += 1
        if tau2:
            ratio = bound / tau2
            worst_t = ratio if worst_t is None else min(worst_t, ratio)
        r2_big = _dot(big, big)
        if 4 * r2_big > r2:
            eps = r2 / r2_big
            factor = (1 + eps / 4) / (1 - eps / 4) ** 3
            sharp = Fraction(9, 4) * r2 * r2 / r2_big**3 * factor**2
            if tau2 > sharp:
                raise AssertionError("the sharp torque bound fails")
            sharp_cases += 1
            if tau2:
                ratio = sharp / tau2
                worst_sharp = ratio if worst_sharp is None else min(worst_sharp, ratio)
    return cases, sharp_cases, worst_t, worst_sharp


def _read(name):
    with (_DATA / name).open() as file:
        return list(csv.DictReader(file))


def read_the_starts():
    """The exact spin of each pair at each of the 195 starts against the hit floor, per start."""
    least = {}
    for row in _read("spins.csv"):
        ratio = Fraction(row["s0^2"]) / Fraction(row["s_hit^2"])
        number = row["start"]
        if number not in least or ratio < least[number][0]:
            least[number] = (ratio, row["pair"], row["answer"])
    return least


def read_the_runs():
    """What the runs kept, with the checks that must hold of any run, in exact numbers."""
    runs = _read("runs.csv")
    for row in runs:
        n, k = Fraction(row["n"]), Fraction(row["k"])
        s_lo = Fraction(row["s least over run, certified"])
        s_hi = Fraction(row["s least over run, reached"])
        r_lo = Fraction(row["r least over run, certified"])
        r_hi = Fraction(row["r least over run, reached"])
        if not (s_lo <= s_hi and r_lo <= r_hi):
            raise AssertionError(f"a certified bound over a reached one on start {row['start']}")
        if row["steps not surely bound"] == "0" and r_hi < s_lo * s_lo / (2 * n * k):
            raise AssertionError(
                f"the spin forces more room than the run left, start {row['start']}"
            )
    return runs


def table():
    """The counts that the note reports."""
    starts = read_the_starts()
    open_ = {n: v for n, v in starts.items() if v[2] in ("late", "waiting", "")}
    under = sorted((r, n) for n, (r, _, _) in starts.items() if r < 5)
    lines = [
        f"starts in spins.csv: {len(starts)}, undecided {len(open_)}",
        "least s0^2 / s_hit^2 over the pairs, under 5: "
        + ", ".join(f"{n} {float(r):.2f} ({starts[n][2]})" for r, n in under),
        "under 1 (the spin alone does not exclude a hit at d = 1/1000 m at the start): "
        + ", ".join(n for n, (r, _, _) in sorted(starts.items(), key=lambda x: int(x[0])) if r < 1),
    ]
    runs = read_the_runs()
    names = {r["start"] for r in runs}
    lines.append(f"starts followed: {len(names)}; rows of pairs: {len(runs)}")
    cases, sharp_cases, worst_t, worst_sharp = scan_the_torque()
    lines.append(
        f"torque identity and Lemma T on {cases} pairs of integer vectors, the sharp form on"
        f" {sharp_cases}: all hold; tightest ratio of bound to torque^2, crude"
        f" {float(worst_t):.3f}, sharp {float(worst_sharp):.3f}"
    )
    kept = _read("ingredients.csv")
    lines.append(
        f"pairs surely bound at every step: {len(kept)},"
        f" on {len({r['start'] for r in kept})} starts"
    )
    for key, name in (
        ("spin fell to half", "spin"),
        ("size fell to half", "size"),
        ("delta fell to half", "1 - e"),
    ):
        hit = sorted({r["start"] for r in kept if r[key] == "1"}, key=int)
        undecided = [
            n
            for n in hit
            if any(r["start"] == n and r["answer"] in ("late", "waiting") for r in kept)
        ]
        lines.append(
            f"fell to half, {name}: {len(hit)} starts; undecided among them: {' '.join(undecided)}"
        )
    wrapped = []
    for line in lines:
        wrapped += textwrap.wrap(line, 90, subsequent_indent="    ")
    return "\n".join(wrapped)


# Prints:
#
#     starts in spins.csv: 195, undecided 89
#     least s0^2 / s_hit^2 over the pairs, under 5: 1171 0.59 (leaves), 98 1.19 (late), 1292
#         1.36 (leaves), 1101 2.48 (late), 422 4.45 (late)
#     under 1 (the spin alone does not exclude a hit at d = 1/1000 m at the start): 1171
#     starts followed: 37; rows of pairs: 111
#     torque identity and Lemma T on 6006 pairs of integer vectors, the sharp form on 2832: all
#         hold; tightest ratio of bound to torque^2, crude 1.226, sharp 1.283
#     pairs surely bound at every step: 52, on 35 starts
#     fell to half, spin: 5 starts; undecided among them: 350 1126
#     fell to half, size: 33 starts; undecided among them: 71 89 98 100 101 124 192 220 237 262
#         292 306 317 341 350 376 379 380 460 646 1102 1126 1505 1544 1947 1987
#     fell to half, 1 - e: 11 starts; undecided among them: 101 179 292 350 460 1126
@main
def show_what_a_j_must_carry():
    """The tide, the floors, and the runs."""
    print(table())
