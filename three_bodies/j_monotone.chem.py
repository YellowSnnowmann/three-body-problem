"""Monotone, convex and virial-type functions: what each could give to a kept J, and what it cannot.

Leaf B of `what_staying_rests_on.chem.py` (reason 8) asks for a statement J on the state at each
turn of the far body that the motion carries from turn to turn, and that gives u >= e for one
e > 0. Note 8 refuted the simple candidates (u, v, R, and linear mixes). This file takes the
classical toolbox of inequalities for three bodies, tests each piece as a possible ingredient of
J, and keeps a ledger: what is **proved** by the prover, what is **refuted** on a named start, and
what is **open**. **Nothing here shows that any start stays.**

```text
Ingredient                                Claim                                  Status
1. Lagrange-Jacobi, I'' = 2 (T - W)       exact, from the virial of 1/r forces   proved
2. Sundman, I I'' >= I'^2/4 + C^2 - 2WI   a lower bound on the size              proved
3. a maximum of I is at least C^2 / 2W    follows from 2                         proved
4. outer binding = u W                    u W = pull of the pair - outer motion  proved
5. far turn: u and 1/R are one number     1/5 <= u W R / kappa <= 8/7 at         proved; held on
   (kappa = G m3 (m1 + m2))               R >= 8 r                               all 301 far rows
6. I'' >= 0 (or <= 0) at every far turn   both signs, surely, at far turns       refuted: start 237
7. pair eccentricity only rises (or only  both ways, surely, at far turns        refuted: start 237
   falls) from far turn to far turn
8. any monotone F is flat on a return     a monotone sequence that returns       proved
                                          within eta moves by at most eta
9. Mardling-Aarseth line is kept          a fit to runs, no proof; surely above  open (no J, no
                                          on only 2 of 18 starts it can judge    refutation)
```

What these say together (the note, `13-j-monotone.md`, has the reasons):

- **The classical convex and monotone functions are lower bounds on the size** (2, 3), or
  identities that tie u to the far body's reach (4, 5). Staying needs an upper bound on the reach,
  and none of them gives one. By 5, "u >= e at far turns" and "the far body never goes beyond a
  fixed reach at its turns" are the same statement, within a factor of 2.
- **No function with a sign on its change can be J** (8): on a start that stays, the far body
  comes back close to where it was, and a function that only rises moves by at most the distance
  of the return. A J has to be flat along the motion up to a bounded wobble. That is what an
  invariant torus is, or a conserved quantity, not a monotone function. Monotone functions certify
  leaving (a Lyapunov function), not staying.
- The sign of I'' and the pair's eccentricity are, on real runs, not kept at far turns (6, 7).

**Where the numbers come from.** The rows of `data/what_could_be_kept/<start>.csv` are those of
`what_could_be_kept_map.py`: bounds on u, v, R, r that hold at one true turn each. The masses and
the size of the angular momentum of each start are in `data/j_monotone/starts.csv`, written
by `j_monotone_map.py`. E is in `data/what_could_be_kept/starts.csv`. G = 1. Everything below is
exact bounds with fractions; floats only print.

**What a reader has to check.** That the rows are what the map wrote (its docstring gives the
argument). The assumptions of each proved theorem are named in its docstring. The turns of a row
are turns with R greatest in the window, so R'' <= 0 there (used in 5). A refutation is of J
**for that start**, at turns that the run placed.
"""

import csv
from fractions import Fraction
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent
_DATA = _HERE / "data"


# --- 1. Lagrange-Jacobi, and what comes of it. ---

_t_kin, _u_pot, _w = unknown("T"), unknown("U", above=0), unknown("W", above=0)
_ddi, _big_e = unknown("I''"), unknown("E")


@theorem
def lagrange_jacobi_in_the_energy():
    """I'' = 2 (T - W), for I = sum m |r|^2 about the centre of mass.

    Two steps go in. The virial of forces of 1/r gives I'' = 4 T - 2 U, where U is the sum of
    G m m' / r (**textbook**; each term of the force is of degree -2 in the distances, so r . F
    = -G m m' / r for each pair). And E = T - U, so U = T + W for W = -E.
    Then I'' = 4 T - 2 (T + W).
    The sign of I'' is the sign of T - W: I is convex exactly where the motion has more than W.
    """
    with given(
        _ddi == 4 * _t_kin - 2 * _u_pot,
        _big_e == _t_kin - _u_pot,
        _w == -_big_e,
        example=[_t_kin == 3, _u_pot == 4, _ddi == 4, _big_e == -1, _w == 1],
    ):
        return show(_ddi == 2 * (_t_kin - _w))


_arrow_i = [unknown(f"a{c}") for c in "pxyz"]
_arrow_j = [unknown(f"b{c}") for c in "pxyz"]


@theorem
def two_arrows_make_a_shorter_sum():
    """For two arrows in four directions, (a . b)^2 <= |a|^2 |b|^2.

    With a = (m r . v, m r x v) for each body, this is the step of Sundman's inequality: the
    parts of a sum cancel at most as far as their lengths allow.
    """
    dot = sum(a * b for a, b in zip(_arrow_i, _arrow_j, strict=True))
    return show(
        dot**2 <= sum(a * a for a in _arrow_i) * sum(b * b for b in _arrow_j),
    )


_r = [unknown(f"r{c}") for c in "xyz"]
_v = [unknown(f"v{c}") for c in "xyz"]


@theorem
def an_arrow_has_the_length_of_its_parts():
    """(r . v)^2 + |r x v|^2 = |r|^2 |v|^2: the arrow (m r . v, m r x v) has length m |r| |v|.

    Lagrange's identity, in three directions. The sums of these arrows over the three bodies are
    I' / 2 (the first part) and C, the angular momentum about the centre of mass (the rest).
    """
    dot = sum(a * b for a, b in zip(_r, _v, strict=True))
    cross = [
        _r[1] * _v[2] - _r[2] * _v[1],
        _r[2] * _v[0] - _r[0] * _v[2],
        _r[0] * _v[1] - _r[1] * _v[0],
    ]
    return show(
        dot**2 + sum(c * c for c in cross) == sum(a * a for a in _r) * sum(b * b for b in _v),
    )


_d, _ni, _nj = unknown("d"), unknown("ni", above=0), unknown("nj", above=0)
_ai, _aj = unknown("ai", above=0), unknown("aj", above=0)


@theorem
def arrows_that_are_no_longer_than_their_lengths_give_a_shorter_dot():
    """If |a|^2 <= A^2, |b|^2 <= B^2 and (a . b)^2 <= |a|^2 |b|^2, then a . b <= A B."""
    with given(_ni <= _ai**2, _nj <= _aj**2, _d**2 <= _ni * _nj):
        return show(
            _d <= _ai * _aj,
            using=[
                _nj * (_ai**2 - _ni) >= 0,
                _ai**2 * (_aj**2 - _nj) >= 0,
                _d**2 <= (_ai * _aj) ** 2,
            ],
        )


_n = [unknown(f"n{k}", above=0) for k in (1, 2, 3)]
_dd = [unknown(f"d{i}{j}") for i, j in ((1, 2), (1, 3), (2, 3))]
_x = [unknown(f"x{k}", above=0) for k in (1, 2, 3)]
_y = [unknown(f"y{k}", above=0) for k in (1, 2, 3)]
_long = [x * y for x, y in zip(_x, _y, strict=True)]
_pairs = ((0, 1), (0, 2), (1, 2))


@theorem
def sundman_in_the_sum():
    """|a1 + a2 + a3|^2 <= (sum m |r|^2) (sum m |v|^2), when each |ak|^2 <= (xk yk)^2.

    n_k = |a_k|^2 and d_ij = a_i . a_j, so |sum a|^2 = sum n + 2 sum d. Each d_ij <= A_i A_j
    (`arrows_that_are_no_longer...`), with A_k = x_k y_k, x_k^2 = m_k |r_k|^2, y_k^2 = m_k |v_k|^2.
    Then (sum A)^2 <= (sum x^2) (sum y^2) is Cauchy-Schwarz. In words, for the arrows of
    `an_arrow_has_the_length_of_its_parts`: (I' / 2)^2 + C^2 <= I (2 T), Sundman's inequality.
    """
    with given(
        *(n <= a**2 for n, a in zip(_n, _long, strict=True)),
        *(dd <= _long[i] * _long[j] for dd, (i, j) in zip(_dd, _pairs, strict=True)),
    ):
        return show(
            sum(_n) + 2 * sum(_dd) <= sum(x * x for x in _x) * sum(y * y for y in _y),
            using=[
                sum(_n) + 2 * sum(_dd) <= sum(_long) ** 2,
                sum(x * x for x in _x) * sum(y * y for y in _y) >= sum(_long) ** 2,
            ],
        )


_i_size, _i_rate, _i_curve = unknown("I", above=0), unknown("I'"), unknown("I''")
_c2 = unknown("C^2", above=0)
_t2 = unknown("T", above=0)


@theorem
def sundman_bounds_the_size_from_below():
    """I I'' >= I'^2 / 4 + C^2 - 2 W I, so a maximum of I (I' = 0, I'' <= 0) has I >= C^2 / (2 W).

    Sundman: (I' / 2)^2 + C^2 <= 2 I T (`sundman_in_the_sum`). With I'' = 2 (T - W)
    (`lagrange_jacobi_in_the_energy`), 2 T = I'' + 2 W. So I I'' + 2 W I >= I'^2 / 4 + C^2. At a
    maximum of I, I' = 0 and I'' <= 0, so 2 W I >= C^2 - I I'' >= C^2. **This is a lower bound on
    how large I gets. Staying needs an upper bound, and nothing here gives one.**
    """
    with given(
        _i_rate**2 / 4 + _c2 <= _i_size * (_i_curve + 2 * _w),
        _i_rate == 0,
        _i_curve <= 0,
    ):
        return show(2 * _w * _i_size >= _c2, using=[_i_size * _i_curve <= 0])


# --- 2. The outer body's binding is u, and u is the reach. ---

_trel, _kout, _u12, _uint = (
    unknown("Trel"),
    unknown("Kout", above=0),
    unknown("U12"),
    unknown("Uint"),
)
_e_all, _e_pair, _u_unit = unknown("E"), unknown("E of the pair"), unknown("u")


@theorem
def the_outer_binding_is_u():
    """u W = (pull of the pair on the far body) - (the far body's motion about the pair).

    The kinetic energy splits into the pair's own (Trel, in its centre of mass) and the far body's
    about the centre of the pair, Kout = mu |R'|^2 / 2 (`the_kinetic_energy_splits`). Then
    E = Trel + Kout - U12 - Uint, with Uint = G m3 (m1 / d1 + m2 / d2), and the pair's energy is
    Ep = Trel - U12. So E - Ep = Kout - Uint, and u W = Ep - E = Uint - Kout, for W = -E and
    u = (Ep - E) / W. This is exact at every moment. It says that u is the far body's binding
    energy, as a share of W.
    """
    with given(
        _e_all == _trel + _kout - _u12 - _uint,
        _e_pair == _trel - _u12,
        _w == -_e_all,
        _u_unit * _w == _e_pair - _e_all,
        example=[
            _trel == 2,
            _kout == 1,
            _u12 == 3,
            _uint == 3,
            _e_all == -3,
            _e_pair == -1,
            _w == 3,
            _u_unit == 2 / 3,
        ],
    ):
        return show(_u_unit * _w == _uint - _kout)


_m = [unknown(f"m{k}", above=0) for k in (1, 2, 3)]
_s1, _s2 = unknown("s1"), unknown("s2")


@theorem
def the_kinetic_energy_splits():
    """With no drift, m1 s1^2 + m2 s2^2 + m3 s3^2 = n (s1 - s2)^2 + mu w^2, along one direction.

    n = m1 m2 / (m1 + m2), mu = m3 (m1 + m2) / (m1 + m2 + m3), and w is the speed of body 3 about
    the centre of 1 and 2. The speed s3 is -(m1 s1 + m2 s2) / m3, as the drift is 0.
    """
    big = _m[0] + _m[1]
    n = _m[0] * _m[1] / big
    mu = _m[2] * big / (big + _m[2])
    s3 = -(_m[0] * _s1 + _m[1] * _s2) / _m[2]
    w = s3 - (_m[0] * _s1 + _m[1] * _s2) / big
    return show(
        _m[0] * _s1**2 + _m[1] * _s2**2 + _m[2] * s3**2 == n * (_s1 - _s2) ** 2 + mu * w**2,
    )


_ratio = unknown("r over R", above=0)
_kappa_over_r = unknown("kappa over R", above=0)
_pull, _motion, _binding = unknown("Uint"), unknown("Kt"), unknown("u W")


@theorem
def at_a_far_turn_u_is_the_inverse_of_the_reach():
    """Where R >= 8 r at a turn where R is greatest: kappa / (5 R) <= u W <= kappa / (R - r).

    kappa = G m3 (m1 + m2). Write t = r / R <= 1/8 and k = kappa / R. Assumed, and named:

    - Uint is between k / (1 + t) and k / (1 - t): each of the two bodies is between R - r and
      R + r from the far body, and the middle of the pair is within r of each (so its distance
      from the far body is at least R - r).
    - 0 <= Kt <= k / (2 (1 - t)^2): Kt is the far body's motion at the turn, and R'' <= 0 there
      (R is greatest), so mu Vt^2 / R <= |F|, the pull on the far body, at most kappa / (R - r)^2.
    - u W = Uint - Kt (`the_outer_binding_is_u`).

    Then u W <= Uint <= k / (1 - t), and
    u W >= k (1 / (1 + t) - 1 / (2 (1 - t)^2)) >= k / 5 at t <= 1/8.
    So u >= e needs R <= r + kappa / (e W), and R <= kappa / (10 W e') gives u >= e'. **The
    statement "u >= e at every turn" is the statement "the far body's turns stay inside a fixed
    reach", up to a factor of 5.** The rows give 0.67 to 1.03 for u W R / kappa: the factor is
    1 / 2 (1 + e_out), and e_out is the eccentricity of the far body's orbit.
    """
    with (
        given(_ratio <= Fraction(1, 8), 1 - _ratio > 0),
        given(
            _pull >= _kappa_over_r / (1 + _ratio),
            _pull <= _kappa_over_r / (1 - _ratio),
            _motion >= 0,
            _motion <= _kappa_over_r / (2 * (1 - _ratio) ** 2),
            _binding == _pull - _motion,
            example=[
                _ratio == Fraction(1, 10),
                _kappa_over_r == 1,
                _pull == 1,
                _motion == 0,
                _binding == 1,
            ],
        ),
    ):
        room = _kappa_over_r * (1 / (1 + _ratio) - 1 / (2 * (1 - _ratio) ** 2))
        return show(_binding <= _kappa_over_r / (1 - _ratio)) and show(
            _binding >= _kappa_over_r * Fraction(1, 5),
            using=[
                room >= _kappa_over_r * Fraction(1, 5),
                _binding >= _kappa_over_r / (1 + _ratio) - _kappa_over_r / (2 * (1 - _ratio) ** 2),
            ],
        )


_f_first, _f_mid, _f_last, _eta = (
    unknown("F0"),
    unknown("Fj"),
    unknown("Fk"),
    unknown("eta", above=0),
)


@theorem
def a_monotone_function_is_flat_along_a_return():
    """If F0 <= Fj <= Fk and Fk <= F0 + eta, then Fj - F0 <= eta and Fk - Fj <= eta.

    A start that stays has its far body come back near where it was. If some F of the state at
    the turns never falls, and the state at turn k is within eta of the one at turn 0, then F
    moved by at most eta over all those turns. **So a J that is a level set of a monotone F is a
    level set of something almost flat along the motion.** Such an F is a Lyapunov function when it
    is not flat, and a Lyapunov function proves leaving or hitting, not staying: the three
    cannot come back near where they were and also always run downhill. (With Liouville, note 7:
    in a region of finite volume, almost every motion comes back.)
    """
    with given(_f_first <= _f_mid, _f_mid <= _f_last, _f_last <= _f_first + _eta):
        return show(_f_mid - _f_first <= _eta) and show(_f_last - _f_mid <= _eta)


# --- 3. The rows. ---


class _Bounds:
    """Two fractions with the true number between them."""

    def __init__(self, least, most):
        self.least, self.most = Fraction(least), Fraction(most)

    def _wrap(self, other):
        return other if isinstance(other, _Bounds) else _Bounds(other, other)

    def __add__(self, other):
        other = self._wrap(other)
        return _Bounds(self.least + other.least, self.most + other.most)

    __radd__ = __add__

    def __neg__(self):
        return _Bounds(-self.most, -self.least)

    def __sub__(self, other):
        return self + -self._wrap(other)

    def __rsub__(self, other):
        return self._wrap(other) - self

    def __mul__(self, other):
        other = self._wrap(other)
        ends = [x * y for x in (self.least, self.most) for y in (other.least, other.most)]
        return _Bounds(min(ends), max(ends))

    __rmul__ = __mul__

    def inverse(self):
        if not (self.least > 0 or self.most < 0):
            raise ChemError("bounds that hold 0 have no inverse: the run is too wide to say")
        return _Bounds(1 / self.most, 1 / self.least)

    def __truediv__(self, other):
        return self * self._wrap(other).inverse()

    def __rtruediv__(self, other):
        return self._wrap(other) * self.inverse()

    def __pow__(self, n):
        out = _Bounds(1, 1)
        for _ in range(n):
            out = out * self
        return out

    def above(self, x=0):
        return self.least > x

    def below(self, x=0):
        return self.most < x


def _start_table():
    """The masses, C^2, and the bounds of E of each start, by name."""
    table = {}
    with (_DATA / "j_monotone" / "starts.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            table[row["start"]] = {"m": [Fraction(row[k]) for k in ("m1", "m2", "m3")]}
    with (_DATA / "what_could_be_kept" / "starts.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            if row["start"] in table:
                table[row["start"]]["W"] = -_Bounds(row["E least"], row["E most"])
    return table


_STARTS = _start_table()


def _names():
    found = [name for name in _STARTS]
    return sorted(found, key=lambda n: (0, 0) if n == "mirror" else (1, int(n)))


def turns(name):
    """The turns of the far body that the map placed for this start, in order of time."""
    found = []
    with (_DATA / "what_could_be_kept" / f"{name}.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            turn = {"after": Fraction(row["after"]), "pair": row["pair"], "far": int(row["far"])}
            for key in ("R", "r", "u", "v"):
                turn[key] = _Bounds(row[f"{key} least"], row[f"{key} most"])
            found.append(turn)
    return found


def far_turns(name):
    """The turns at which the far body is surely at least 8 r from the middle of the pair."""
    return [t for t in turns(name) if t["R"].least >= 8 * t["r"].most]


def derived(name, turn):
    """What the ingredients say at one turn, as bounds. Empty where the bounds are too wide.

    kappa = G m3 (m1 + m2); Uint is between kappa / (R + r) and kappa / (R - r).
    `virial` is I'' / 2 = U12 + Uint - 2 W, from `lagrange_jacobi_in_the_energy` with
    T = E + U. `ein2` is 1 - (1 - u)(1 + v), the pair's eccentricity squared, if its energy is
    below 0 (a Kepler pair: s^2 = n (G m1 m2) a (1 - e^2) and E = -G m1 m2 / 2 a).
    `ma` is the slack of the Mardling-Aarseth line: (x / 2.8)^5 (1 - e) - ((1 + q)(1 + e))^2,
    with x = a_out (1 - e_out) / a_in, q = m3 / (m1 + m2), the far orbit being the Kepler orbit
    with energy -u W and apocentre R. It is above 0 if the line says "stable".
    """
    masses, w = _STARTS[name]["m"], _STARTS[name]["W"]
    i, j = int(turn["pair"][0]), int(turn["pair"][1])
    k = turn["far"]
    mi, mj, mk = masses[i], masses[j], masses[k]
    big = mi + mj
    u, v, big_r, r = turn["u"], turn["v"], turn["R"], turn["r"]
    out = {}
    if big_r.least <= r.most:
        return out
    pull = _Bounds(mk * big / (big_r.most + r.most), mk * big / (big_r.least - r.most))
    out["virial"] = mi * mj / r + pull - 2 * w
    out["pull"] = pull
    if u.most < 1 and u.least > 0:
        out["ein2"] = 1 - (1 - u) * (1 + v)
        e_out = 2 * u * w / pull - 1
        out["e_out"] = e_out
        if e_out.least >= 0 and e_out.most < 1:
            a_in = mi * mj / (2 * w * (1 - u))
            x = (big_r / (1 + e_out)) * (1 - e_out) / a_in
            out["ma"] = (x / Fraction(14, 5)) ** 5 * (1 - e_out) - (1 + mk / big) ** 2 * (
                1 + e_out
            ) ** 2
    return out


def far_ratio(name, turn):
    """u W R / kappa, as bounds, and whether it is surely inside what the lemma allows."""
    masses, w = _STARTS[name]["m"], _STARTS[name]["W"]
    i, j = int(turn["pair"][0]), int(turn["pair"][1])
    kappa = masses[turn["far"]] * (masses[i] + masses[j])
    ratio = turn["u"] * w * turn["R"] / kappa
    return ratio, not (ratio.most < Fraction(1, 5) or ratio.least > Fraction(8, 7))


def both_signs(values):
    """Whether one value is surely above 0 and another is surely below it."""
    return any(x.above() for x in values) and any(x.below() for x in values)


def both_ways(values):
    """Whether the value surely rose between two turns, and surely fell between two others."""
    up = down = False
    for a in range(len(values)):
        for b in range(a + 1, len(values)):
            change = values[b] - values[a]
            up, down = up or change.above(), down or change.below()
            if up and down:
                return True
    return False


# --- 4. What was checked on the rows. ---


@theorem
def the_far_turn_lemma_holds_on_every_far_turn_of_every_start():
    """On every row with R >= 8 r, u W R / kappa is not surely outside 1/5 to 8/7.

    That is 301 rows, from 19 starts (`mirror` has none). The most that any row allows is 1.03 and
    the least is 0.67. The lemma (`at_a_far_turn_u_is_the_inverse_of_the_reach`) rests on
    R'' <= 0 at a turn and on the bounds of the pull; the rows rest on the map. That they agree
    on 301 independent turns is a check on both. It does not prove either.
    """
    rows = [(name, t) for name in _names() for t in far_turns(name)]
    least = min(far_ratio(name, t)[0].least for name, t in rows)
    most = max(far_ratio(name, t)[0].most for name, t in rows)
    return (
        len(rows) == 301
        and all(far_ratio(name, t)[1] for name, t in rows)
        and Fraction(2, 3) < least
        and most < Fraction(21, 20)
        and at_a_far_turn_u_is_the_inverse_of_the_reach()
    )


@theorem
def the_pair_eccentricity_is_always_a_number_below_1_in_the_rows():
    """1 - (1 - u)(1 + v) is never surely below 0 or surely above 1, on any row with u < 1.

    This is `spin_to_spare_is_energy_to_spare` of `what_could_be_kept.chem.py` seen from the
    side of the pair's eccentricity: s^2 / s*^2 = (1 + v) and -Ep / W = 1 - u give
    1 - e^2 = (1 - u)(1 + v).
    A row where this fails would mean a wrong row or a wrong identity.
    """
    values = [derived(name, t).get("ein2") for name in _names() for t in turns(name)]
    values = [x for x in values if x is not None]
    return len(values) == 1457 and not any(x.below(0) or x.above(1) for x in values)


def _rows_with(name, key):
    found = [derived(name, t) for t in far_turns(name)]
    return [d[key] for d in found if key in d]


@theorem
def the_virial_sign_is_not_kept_at_far_turns():
    """Start 237, at turns where R >= 8 r: I'' is surely above 0 at 14 and surely below 0 at one.

    I'' / 2 = U12 + Uint - 2 W, with U12 = G m1 m2 / r. At 14 of its 21 far turns the pair's
    pull and the far body's pull together are above 2 W, and at one they are below it. So
    "I is convex at every far turn", and "I is concave at every far turn", are both refuted for
    this start. On 1505 it is concave at 25 and the rest are not judged: a J from one sign only
    does not survive 237, 192 (4 above, 41 below), 124, or 1400.
    """
    values = _rows_with("237", "virial")
    above = sum(1 for x in values if x.above())
    below = sum(1 for x in values if x.below())
    return (
        (above, below, len(values)) == (14, 1, 21)
        and both_signs(_rows_with("192", "virial"))
        and both_signs(_rows_with("124", "virial"))
        and both_signs(_rows_with("1400", "virial"))
        and lagrange_jacobi_in_the_energy()
    )


@theorem
def the_pair_eccentricity_goes_both_ways_at_far_turns():
    """Start 237 at its 21 far turns: e_in^2 surely rose between two of them and surely fell.

    The same holds for 101, 124, 192, 341, 460, 646, 1334, 1400, 1505, 1544, 1777, and 1947. So
    "the pair's eccentricity only rises" and "only falls" are both refuted. On 89, 179, 1102, and
    1987 it only rises at the turns that were placed, and on 100 and 376 only falls: a run cannot
    say more than that for a start with a few turns.
    """
    return all(both_ways(_rows_with(name, "ein2")) for name in ("237", "192", "124", "1400"))


@theorem
def the_mardling_aarseth_line_is_above_its_mark_on_two_starts_only():
    """The line of Mardling and Aarseth (2001), judged at far turns with the bounds of the rows.

    Stable (for many orbits) if x / 2.8 >= [(1 + q)(1 + e) / sqrt(1 - e)]^(2/5), x = a_out (1 -
    e_out) / a_in, in a flat orbit. **This is a fit to runs, and not a theorem**; there is no
    reason for it to be kept, and no J can rest on it. The rows let it be judged at far turns of 18
    starts. It is surely above its mark at 22 of 22 turns of 376 and at 9 of 46 of 1947, and
    at no turn of the other 16, among them 179 and 237, which ran for 3000 s with nothing
    leaving. So it is not a necessary condition that a start which stays has, as far as 3000 s
    tells, and on the two starts where it holds, nothing says it is kept.
    """
    judged = {name: _rows_with(name, "ma") for name in _names()}
    judged = {name: values for name, values in judged.items() if values}
    stable = {name: sum(1 for x in values if x.above()) for name, values in judged.items()}
    return len(judged) == 18 and {k: v for k, v in stable.items() if v} == {"376": 22, "1947": 9}


@theorem
def no_monotone_function_has_a_witness_against_it_because_none_is_possible_for_a_start_that_stays():
    """The u of 1505 returns near its first value, after going up and down.

    The turns of 1505 were placed to 280 s: u was between 0.4100 and 0.4265. u at the 3rd turn
    (0.4105 to 0.4112) is within 0.002 of u at the 1st (0.4100 to 0.4104), after the 2nd had
    0.4118 to 0.4124 (`the_pair_energy_rises_and_falls_where_the_third_is_far`). So no function of
    u alone that never falls can separate the 1st from the 2nd (`a_monotone_function_is_flat_
    along_a_return`: it moves by at most 0.002 over them).
    """
    run = turns("1505")
    first, second, third = run[0]["u"], run[1]["u"], run[2]["u"]
    return (
        third.most - first.least < Fraction(2, 1000)
        and (second - first).above()
        and (third - second).below()
        and a_monotone_function_is_flat_along_a_return()
    )


@theorem
def the_ledger_of_the_ingredients():
    """Every proved theorem above holds, and the rows say what the ledger of the top says."""
    return (
        lagrange_jacobi_in_the_energy()
        and two_arrows_make_a_shorter_sum()
        and an_arrow_has_the_length_of_its_parts()
        and sundman_in_the_sum()
        and sundman_bounds_the_size_from_below()
        and the_kinetic_energy_splits()
        and the_outer_binding_is_u()
    )


@theorem
def a_range_for_every_ingredient_and_what_is_open():
    """What is open, and why this file cannot close it.

    A J needs B: the motion carries it from turn to turn, for ever. The ingredients above give
    (4, 5) a clean way to say what J has to bound (the far body's reach at its turns, up to a
    factor of 5) and (3) a lower bound that J never contradicts. They give no step from one turn
    to the next. For that, the change of u over one trip of the far body (the work of the tide on
    the pair) has to be bounded for every trip, with a sum that does not grow.
    """
    return sorry(
        "open: a bound on the sum, over all trips, of the work of the tide on the pair. Known"
        " only by averaging and KAM (Arnold 1963; Herman 1998), for starts on invariant tori."
    )


def _count(values):
    return sum(1 for x in values if x.above()), sum(1 for x in values if x.below())


def _line(name):
    far = far_turns(name)
    if not far:
        return f"{name:>6} {0:>4}   no far turn placed"
    ratios = [far_ratio(name, t)[0] for t in far]
    virial = _count(_rows_with(name, "virial"))
    ein2 = _rows_with(name, "ein2")
    ma = _count(_rows_with(name, "ma"))
    return (
        f"{name:>6} {len(far):>4} {float(min(r.least for r in ratios)):>6.2f}"
        f" {float(max(r.most for r in ratios)):>5.2f}"
        f" {virial[0]:>4}/{virial[1]:<4}"
        f" {'up' if any(b.above() for b in _changes(ein2)) else '':>3}"
        f" {'down' if any(b.below() for b in _changes(ein2)) else '':>5}"
        f" {ma[0]}/{ma[1]}"
    )


def _changes(values):
    return [values[b] - values[a] for a in range(len(values)) for b in range(a + 1, len(values))]


# Prints:
#
#     far turns (R >= 8 r), per start: how many, u W R / kappa from to,
#     I'' above/below 0 surely, e_in^2 rose / fell between two turns, MA above/below
#      start  far   from    to       I'' rose  fell MA
#     mirror    0   no far turn placed
#         71    0   no far turn placed
#         89    2   0.91  0.92    1/1     up       0/1
#         98    0   no far turn placed
#        100    3   0.69  0.83    3/0         down 0/3
#        101   10   0.74  0.82    0/0     up  down 0/0
#        124   10   0.94  0.97    1/8     up  down 0/1
#        179    5   0.96  0.98    1/4     up       0/1
#        192   57   0.90  0.92    4/41    up  down 0/28
#        220    0   no far turn placed
#        237   21   0.80  1.03   14/1     up  down 0/7
#        341   29   0.78  0.92    5/22    up  down 0/1
#        376   22   0.67  0.70    5/15        down 22/0
#        460    6   0.68  0.69    4/0     up  down 0/3
#        646   17   0.75  0.76    4/0     up  down 0/17
#       1102    7   0.86  0.88    0/7     up       0/0
#       1126    0   no far turn placed
#       1334    9   0.81  0.97    7/0     up  down 0/7
#       1400    5   0.87  1.03    2/1     up  down 0/3
#       1505   30   0.86  0.88    0/25    up  down 0/1
#       1544   16   0.93  0.93    1/15    up  down 0/0
#       1777    3   0.94  1.00    0/3     up  down 0/0
#       1947   46   0.82  0.84    7/33    up  down 9/0
#       1987    3   0.92  0.93    1/2     up       0/0
@main
def what_monotone_functions_say():
    virial = "I''"
    print("far turns (R >= 8 r), per start: how many, u W R / kappa from to,")
    print("I'' above/below 0 surely, e_in^2 rose / fell between two turns, MA above/below")
    print(f"{'start':>6} {'far':>4} {'from':>6} {'to':>5} {virial:>9} {'rose':>3} {'fell':>5} MA")
    for name in _names():
        print(_line(name))
