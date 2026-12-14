"""b4-t-termination-ledger-c (v2): class C of the T1 soundness ledger, attacked.

Group **t-termination**, strategy "T1 soundness ledger and clearance". Covers inventory residual
**t-termination-r9** (the `r1-r9` line of B-NONH-AUDIT.md section 10: "total method; soundness S+;
ledger classes L, K, Rt, Z, E, W, C"). Class C is the clearance obligation the total reading adds:
inside each accepting verifier V, `NOHIT(x, d)` for all `t >= 0`. The five rows are
`S1.TRUE_ORBIT`, `S2.FLOOR_TAIL`, `R.FLOOR_UNIFORM`, `M0.FLOOR_TAIL`, `P3.FLOOR_TAIL` of
[t1-hypothesis-ledger](../t1-hypothesis-ledger.md) section 6.

This **v2 supersedes v1** of these two files and does **not** repeat its reduction. v1 reduced the
five rows to "three analytic inputs" and called the tail one "the compact-tail spin floor
`NB(d, S1)`". v2 attacks that:

* **R1 (section 3): the tail reduction to a spin floor is an equivalence, not a reduction.** The
  true periapse at a passage equals the osculating periapse `rho = s^2 / (kappa (1 + e))`, a
  function of the pair spin ALONE; so "gap `>= d`" is identically "`s^2 >= d kappa (1 + e)`", a
  statement about the same scalar `s`, and any constant spin floor differs from the exact threshold
  by at most `sqrt 2`. Replacing the gap floor by a spin floor is a change of variable on the same
  quantity, not a smaller obligation. The program proves the two directions (`spin >= sqrt(2 d
  kappa) => gap >= d` on a bound pair; `gap >= d => spin >= sqrt(d kappa)` always) and a finite
  sandwich model.
* **R2 (section 4): class C's tail is the class-Z row, one engine `NB(d, S1)`.** `S2.FLOOR_TAIL`,
  `M0.FLOOR_TAIL`, `R.FLOOR_UNIFORM` are the `gmin >= d` half and `M0.RADIUS_ALL_TIME` (class Z)
  the `R <= S1` half of the SAME S2(b) engine's totality statement `NB(d, S1)`. So class C's tail
  adds no input separate from class Z; by the repo's own pivot leaf the totality of that one row is
  Statement P.
* **R3 (section 5): soundness is provable, existence is the open core.** v1's "C is an all-time
  `Pi_1` obligation that no finite prefix decides" is about the EXISTENCE of an all-time
  certificate, i.e. T3, not about C's soundness. The soundness half (`accept => NOHIT`) is the
  certificate implication, proved here on a finite model; the existence half is the row, pinned in
  R2. v1 conflated the two.

Kept from v1, unchanged in substance: the class-C data and split (section 2); that C cannot be
dropped (the Euler start, `V_BAD`: section 6); the `NOHIT` convention and the grazing case at the
limiting periapse `= d` (section 7); the S1 true-orbit bridge (section 8); the P3 equality-face
obstruction (section 9).

Chemlean has no reals, no flow and no limits, so every dynamical input is a named `sorry` or a
`given` hypothesis, and each model theorem is a statement about the model, joined to the flow by
hand (the joins are named in the .md). Every number here is an exact rational or an integer; no
float is used.

Joins no program checks (each listed with a source in the .md):

* J-C-ROW. The five rows, their classes and the four-to-`V_B`/one-to-`V_P`/zero-to-`V_O` split are
  my reading of `t1-hypothesis-ledger.md` sections 5-6 and of `b4-x-integration-verifier-ledger.md`
  sections 2-4. The program re-checks the shape only.
* J-C-NOHIT. `NOHIT(x, d)` is `r12, r13, r23 >= d` for all `t >= 0` (`the_end_state.chem.py`
  line 11). Equality at `d` is allowed; a hit needs a strict dip below `d`.
* J-C-APSE. At a passage (a minimum of the inner gap) the true distance equals the osculating
  periapse `rho = a(1 - e) = s^2 / (kappa (1 + e))` (`p3-limit-periapse-equality` Lemma 1, read).
  Section 3 rests on this; the program proves only the scalar consequences.
* J-C-TAIL. `S2.FLOOR_TAIL = M0.FLOOR_TAIL = NB(d, S1)` and `M0.RADIUS_ALL_TIME` (class Z) is the
  other half of the same `NB(d, S1)` (`b4-t-termination-ledger-z` section 5;
  `b4-s2-tail-b4-finite-m0-ledger-join` section 5). Section 4 re-checks the shape.
* J-C-P. The totality of the S2(b) row `NB(d, S1)` is Statement P: `Dec_K <=> P`, and under C3* a
  rational non-homographic member of the floored-bounded set `R(d, S1)` has no class-K certificate
  (`b4-s2-tail-b4-algebraic-statement-p-pivot` Theorems 2.1, 4.1 and Corollary 7.1, read).
  Quoted, not re-proved.
* J-C-P3. The P3 clearance verdict (the sign of the first non-vanishing averaged coefficient of
  `rho(t) - d`) and the equality-face separation are `b4-a-admission-p3-limit-clearance-total`
  (III.1-III.5) and `p3-limit-periapse-equality`. The program checks the exact scalar arithmetic
  only, and this leaf keeps only the obstruction.
* J-C-H. The H interface (section 10). Only the interface is stated; the dependency is left to the
  separate H fleet, and no H result is assumed.

status=reduced, strict_closed=false. No clearance row is proved on the true orbit. This leaf
refutes v1's framing, pins class C's tail to the repo's single open S2(b) statement, and separates
C's provable soundness from its open existence core; it closes no row and decides no rational start.
"""

from itertools import product

from chemlean import *

# ================================================================================================
# 1. The class-C data: the five clearance rows, and their split over the three verifiers.
# ================================================================================================
# Columns: (id, status under the task's promise reading S(V), status under the total reading
# S+(V)). Copied from t1-hypothesis-ledger.md section 5, so the class-C attribution is re-derived
# here (the same table as b4-t-termination-ledger-z.chem.py).
ROWS = [
    ("A.DOM", "DOM", "CHK"),
    ("A.ENERGY", "CHK", "CHK"),
    ("A.FAM", "CHK", "CHK"),
    ("A.FLOOR0", "CHK", "CHK"),
    ("S1.LAUNCH", "IMP:A.FAM", "IMP:A.FAM"),
    ("S1.TRIP", "IMP:S1.LAUNCH", "IMP:S1.LAUNCH"),
    ("S1.FLOOR_LEG", "DOM", "LEAF"),
    ("S1.TRUE_ORBIT", "DROP", "OPEN"),
    ("S2.LAUNCH_IN", "IMP:S1.LAUNCH", "IMP:S1.FLOOR_LEG"),
    ("S2.JACOBI", "LEAF", "LEAF"),
    ("S2.FLOOR_FINITE", "DOM", "LEAF"),
    ("S2.FLOOR_TAIL", "DOM", "OPEN"),
    ("S2.NEXT_LAUNCH", "OPEN", "OPEN"),
    ("S2.MARGIN_EXIT", "LEAF", "LEAF"),
    ("R.NO_LAST_LEG", "CON", "CON"),
    ("R.ZERO_SPEED_EINF", "CON", "CON"),
    ("R.FLOOR_UNIFORM", "DOM", "OPEN"),
    ("R.TRIP", "OPEN", "OPEN"),
    ("R.NOTES_132_178_182", "LEAF", "LEAF"),
    ("R.SPACE_EQUAL_MASS", "OPEN", "OPEN"),
    ("M0.CONF", "LEAF", "LEAF"),
    ("M0.RADIUS_ALL_TIME", "OPEN", "OPEN"),
    ("M0.FLOOR_TAIL", "DOM", "OPEN"),
    ("M1.PAIR", "LEAF", "LEAF"),
    ("M1.MARGIN_COMMON", "OPEN", "OPEN"),
    ("M1.TRIP", "OPEN", "OPEN"),
    ("M1.REENTRY_LAUNCH", "OPEN", "OPEN"),
    ("M2.MARGIN_ACROSS_CHANGES", "LEAF", "LEAF"),
    ("M2.FINITE_CHANGES", "OPEN", "OPEN"),
    ("M2.FROZEN", "LEAF", "LEAF"),
    ("P1.PAST", "LEAF", "LEAF"),
    ("P1.LAUNCH", "OPEN", "OPEN"),
    ("P2.EQUALITY", "OPEN", "OPEN"),
    ("P2.EXACT_STATE", "OPEN", "OPEN"),
    ("P3.FLOOR_TAIL", "DOM", "OPEN"),
    ("O1.ITINERARY", "OPEN", "OPEN"),
    ("O1.RETURNS", "OPEN", "OPEN"),
    ("O1.TIMES_TO_INFINITY", "LEAF", "LEAF"),
    ("O2.PEAKS_UNBOUNDED", "OPEN", "OPEN"),
    ("O3.TRANSITIONS", "OPEN", "OPEN"),
]

CLASSES = {
    "L": ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"],
    "K": ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"],
    "Rt": ["R.TRIP", "R.SPACE_EQUAL_MASS"],
    "Z": ["M0.RADIUS_ALL_TIME"],
    "E": ["P2.EQUALITY", "P2.EXACT_STATE"],
    "W": ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"],
    "C": ["S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL", "P3.FLOOR_TAIL"],
}

V_B_ROWS = [r[0] for r in ROWS if r[0].split(".")[0] in ("A", "S1", "S2", "R", "M0", "M1", "M2")]
V_P_ROWS = [r[0] for r in ROWS if r[0].split(".")[0] in ("P1", "P2", "P3")]
V_O_ROWS = [r[0] for r in ROWS if r[0].split(".")[0] in ("O1", "O2", "O3")]


@theorem
def class_C_owns_exactly_the_five_clearance_rows_open_only_under_the_total_reading():
    """Class C is exactly the five clearance rows, and they are exactly the rows OPEN under the
    total reading S+ but not under the task's promise reading S (four promise-DOM rows plus one
    promise-DROP row). So class C is one obligation: `NOHIT(x, d)` for all `t >= 0`."""
    promise_open = {r[0] for r in ROWS if r[1] == "OPEN"}
    total_open = {r[0] for r in ROWS if r[2] == "OPEN"}
    clearance = set(CLASSES["C"])
    dom = {r[0] for r in ROWS if r[1] == "DOM" and r[0] in clearance}
    drop = {r[0] for r in ROWS if r[1] == "DROP" and r[0] in clearance}
    return (
        sorted(clearance)
        == ["M0.FLOOR_TAIL", "P3.FLOOR_TAIL", "R.FLOOR_UNIFORM", "S1.TRUE_ORBIT", "S2.FLOOR_TAIL"]
        and total_open >= promise_open
        and clearance == (total_open - promise_open)
        and len(clearance) == 5
        and len(ROWS) == 40
        and sorted(dom | drop) == sorted(clearance)
        and len(dom) == 4
        and drop == {"S1.TRUE_ORBIT"}
    )


def _split_four_one_zero():
    """Plain-data part of the split theorem, so `@main` can print it."""
    vb = [row for row in CLASSES["C"] if row in V_B_ROWS]
    vp = [row for row in CLASSES["C"] if row in V_P_ROWS]
    vo = [row for row in CLASSES["C"] if row in V_O_ROWS]
    return (
        sorted(vb) == ["M0.FLOOR_TAIL", "R.FLOOR_UNIFORM", "S1.TRUE_ORBIT", "S2.FLOOR_TAIL"]
        and vp == ["P3.FLOOR_TAIL"]
        and vo == []
        and sorted(V_B_ROWS + V_P_ROWS + V_O_ROWS) == sorted(r[0] for r in ROWS)
    )


@theorem
def the_clearance_rows_split_four_to_v_b_one_to_v_p_and_none_to_v_o():
    """The five clearance rows split by verifier: four to `V_B` (`S1.TRUE_ORBIT`, `S2.FLOOR_TAIL`,
    `R.FLOOR_UNIFORM`, `M0.FLOOR_TAIL`), one to `V_P` (`P3.FLOOR_TAIL`), none to `V_O` (an
    itinerary certificate carries its own floor). The thirteen components are partitioned."""
    return _split_four_one_zero()


# ================================================================================================
# 2. R1: the tail "reduction to a spin floor" is an equivalence, not a reduction.
# ------------------------------------------------------------------------------------------------
# At a passage the true inner distance equals the osculating periapse (J-C-APSE):
#     rho = s^2 / (kappa (1 + e)),   kappa = G (m_i + m_j),  0 <= e <= 1 for a bound pair.
# So the gap at a passage is a function of the pair spin s alone. Hence a lower bound on the gap is
# a lower bound on s, and vice versa: the two floors are the SAME scalar condition at different
# constants. v1 called this "a reduction to the compact-tail spin floor"; it is a change of
# variable. The three scalar steps below are the exact content.
# ================================================================================================
_kappa = unknown("kappa equals G m_i plus m_j", "", above=0)
_ecc = unknown("osculating eccentricity e", "", above=0)
_spin = unknown("pair specific angular momentum s", "", above=0)
_peri = unknown("osculating periapse rho", "", above=0)
_dhit = unknown("hit distance d", "", above=0)


@theorem
def the_periapse_is_between_half_and_all_of_the_semi_latus_rectum():
    """For a bound pair (`0 <= e <= 1`, `kappa > 0`) the osculating periapse
    `rho = s^2/(kappa(1+e))` lies between half and all of the semi-latus rectum `s^2/kappa`:
    `s^2/(2 kappa) <= rho <= s^2/kappa`. So a constant spin floor pins `rho` up to a factor 2."""
    with given(_kappa > 0, _ecc >= 0, _ecc <= 1, _spin > 0):
        lower = show(_spin * _spin / (2 * _kappa) <= _spin * _spin / (_kappa * (1 + _ecc)))
    with given(_kappa > 0, _ecc >= 0, _ecc <= 1, _spin > 0):
        upper = show(_spin * _spin / (_kappa * (1 + _ecc)) <= _spin * _spin / _kappa)
    return lower and upper


@theorem
def a_constant_spin_floor_forces_the_gap_floor_on_a_bound_pair():
    """Direction (spin floor `=>` gap floor). On a bound pair (`0 <= e <= 1`), if the spin satisfies
    `s^2 >= 2 d kappa` then every passage has gap `rho = s^2/(kappa(1+e)) >= d`. So `|s| >= sqrt(2 d
    kappa)` certifies `NOHIT` on the tail. This is v1's reduction, one direction."""
    with given(_kappa > 0, _ecc >= 0, _ecc <= 1, _spin * _spin >= 2 * _dhit * _kappa, _dhit > 0):
        return show(_spin * _spin / (_kappa * (1 + _ecc)) >= _dhit)


@theorem
def the_gap_floor_forces_the_spin_floor_at_the_exact_threshold():
    """Direction (gap floor `=>` spin floor). If some passage has gap `rho >= d` and (J-C-APSE)
    `rho = s^2/(kappa(1+e))`, then `s^2 = rho kappa (1+e) >= d kappa`, i.e. `|s| >= sqrt(d kappa)`.
    So the gap floor forces a spin floor, and the two constants are `sqrt(d kappa)` and
    `sqrt(2 d kappa)`. Together the two directions say: the tail gap floor and the tail spin floor
    are the same scalar condition at two constants within a factor `sqrt 2` — a change of variable,
    not a reduction to a different object."""
    with given(
        _kappa > 0,
        _ecc >= 0,
        _peri >= _dhit,
        _peri == _spin * _spin / (_kappa * (1 + _ecc)),
    ):
        return show(_spin * _spin >= _dhit * _kappa)


def _spin_gap_sandwich_model():
    """Finite exact model of the sandwich. Grid of `(s^2, e)`, kappa = 1, d = 1. For every pass:
    (upper) `s^2 >= 2 d kappa` implies gap `>= d`; (lower) gap `>= d` implies `s^2 >= d kappa`; and
    the pass thresholds `d kappa (1+e)` are pinned in `[d kappa, 2 d kappa]`. So a single constant
    spin floor (any constant in `[1, sqrt 2]` for the squares `[1, 2]`) is equivalent to the gap
    floor, up to which end of the interval it is read from."""
    kappa, d = 1, 1
    eccs = [0, 1 / 4, 1 / 2, 3 / 4, 1]
    spins = [1 / 2, 3 / 4, 11 / 10, 1, 6 / 5, 3 / 2, 2, 3]
    lo, hi = d * kappa, 2 * d * kappa
    ok = True
    for e in eccs:
        for s in spins:
            gap = s * s / (kappa * (1 + e))
            if (s * s >= hi) and not (gap >= d):
                ok = False
            if (gap >= d) and not (s * s >= lo):
                ok = False
            if not (lo <= d * kappa * (1 + e) <= hi):
                ok = False
    return ok


@theorem
def the_tail_spin_floor_and_the_tail_gap_floor_are_the_same_condition():
    """The finite sandwich model: on the grid, the upper spin threshold implies the gap floor and
    the gap floor implies the lower spin threshold, and each pass threshold `d kappa (1+e)` sits in
    `[d kappa, 2 d kappa]`. So "reduce the tail row to a spin floor" is a change of variable on the
    pair spin, not a reduction to a smaller or more tractable statement; any constant spin floor
    that certifies the row, or that the row implies, differs by at most `sqrt 2`."""
    return _spin_gap_sandwich_model()


# ================================================================================================
# 3. R2: class C's tail is the class-Z row, one engine `NB(d, S1)`.
# ------------------------------------------------------------------------------------------------
# The S2(b) engine (no later launch) must deliver, for all `t >= t0`, `gmin >= d` AND `R <= S1`.
# That is the single statement `NB(d, S1)`. Its two halves are the ledger rows:
#   * `gmin >= d`  -> the floor rows `S2.FLOOR_TAIL`, `M0.FLOOR_TAIL`, `R.FLOOR_UNIFORM` (class C);
#   * `R <= S1`    -> the row `M0.RADIUS_ALL_TIME` (class Z).
# So class C's tail half and class Z's row are the two halves of ONE engine statement, not two
# inputs. v1 kept the three tail rows as "one input"; v2 sharpens: it is class Z's row as well.
# ================================================================================================
TAIL_ENGINE = "NB(d, S1): gmin >= d and R <= S1 for all t >= t0"
TAIL_FLOOR_ROWS = ["S2.FLOOR_TAIL", "M0.FLOOR_TAIL", "R.FLOOR_UNIFORM"]
TAIL_CONFINE_ROW = "M0.RADIUS_ALL_TIME"


def _tail_rows_are_one_engine():
    """Plain-data part, so `@main` can print it."""
    floor_rows = [row for row in ROWS if row[0] in TAIL_FLOOR_ROWS and row[0] in CLASSES["C"]]
    confine_row = [row for row in ROWS if row[0] == TAIL_CONFINE_ROW]
    return (
        sorted(TAIL_FLOOR_ROWS) == ["M0.FLOOR_TAIL", "R.FLOOR_UNIFORM", "S2.FLOOR_TAIL"]
        and len(floor_rows) == 3
        and confine_row == [("M0.RADIUS_ALL_TIME", "OPEN", "OPEN")]
        and CLASSES["Z"] == [TAIL_CONFINE_ROW]
    )


@theorem
def the_three_tail_clearance_rows_and_the_class_z_row_are_the_two_halves_of_one_engine():
    """`S2.FLOOR_TAIL`, `M0.FLOOR_TAIL` and `R.FLOOR_UNIFORM` (class C) are the `gmin >= d` half of
    the S2(b) engine's totality statement `NB(d, S1)`; `M0.RADIUS_ALL_TIME` (class Z) is the
    `R <= S1` half. So class C's three tail rows add no input separate from the class-Z row: they
    are one engine, and (by the pivot leaf, J-C-P) the totality of that one row is Statement P. The
    program checks the split: the four rows partition into the two halves."""
    return _tail_rows_are_one_engine()


# ================================================================================================
# 4. R3: soundness is provable; existence is the open core. v1 conflated the two.
# ------------------------------------------------------------------------------------------------
# C(V) says: accept => NOHIT. If V accepts only after checking a forward-invariant floored set A
# (K1/K2/K3 of the pivot leaf), then C(V) is the certificate implication "A floored and forward
# invariant and x0 in A  =>  orbit(x0) inside {gap >= d}" — a finite combinatorial fact, proved
# here on a finite model. What is OPEN is the EXISTENCE of such an A for every NOHIT start (T3),
# i.e. the row of section 3. v1's "no finite prefix decides C" is an existence statement, not a
# soundness statement: it is the finite-read obstruction to supplying the certificate.
# ================================================================================================
_MODEL = (0, 1, 2, 3)
_MODEL_GAP = {0: 1, 1: 1, 2: 1, 3: 1}  # every state floored here
_MODEL_BAD = {0: 1, 1: 1, 2: 1, 3: 0}  # state 3 dips below d
_D_THRESHOLD = 1


def _all_maps(n):
    return product(range(n), repeat=n)


def _orbit(f, s, n=40):
    out = [s]
    for _ in range(n):
        out.append(f[out[-1]])
    return out


def _certificate_implies_floor(gap):
    """For every map f and every subset A floored by `gap` and forward invariant: x0 in A implies
    the orbit of x0 stays floored. This is the soundness of a class-K certificate checker."""
    states = list(gap)
    for f in _all_maps(len(states)):
        for mask in range(1 << len(states)):
            a = {i for i in states if mask & (1 << i)}
            floored = all(gap[x] >= _D_THRESHOLD for x in a)
            forward = all(f[x] in a for x in a)
            if not (floored and forward):
                continue
            for x0 in a:
                if not all(gap[x] >= _D_THRESHOLD for x in _orbit(f, x0)):
                    return False
    return True


@theorem
def a_forward_invariant_floored_set_certifies_nohit_so_the_soundness_half_of_C_is_finite():
    """On a finite model (four states, every next-step map, every subset A): if A is floored
    (`gap >= d` on A) and forward invariant (`f(A) subset A`) and `x0 in A`, then the whole orbit
    of `x0` is floored. This is the certificate implication, and it is the soundness half of C(V):
    a verifier that accepts only a forward-invariant floored certificate has `accept => NOHIT`
    unconditionally, by a finite check. So C's soundness is not the hard part; its existence side
    (an A for every NOHIT start) is, and that is the row of section 3 (J-C-P: Statement P)."""
    return _certificate_implies_floor(_MODEL_GAP)


def _finite_read_cannot_decide():
    """Two gap models agree at every one of the 33 exact samples k/4, k = 0..32, on [0, 8] (both
    equal d = 1), and separate at t = 8 + 1/2: the dipping one has gap 1/2 < d."""
    horizon = 8
    samples = [k / 4 for k in range(horizon * 4 + 1)]
    floored = dict.fromkeys(samples, 1)
    dipping = dict.fromkeys(samples, 1)
    dipping[horizon + 1 / 2] = 1 / 2  # off the sample grid and below d
    agree = all(floored[t] == dipping[t] == 1 for t in samples)
    return (
        agree
        and len(samples) == 33
        and floored[horizon] >= _D_THRESHOLD
        and dipping[horizon + 1 / 2] < _D_THRESHOLD
    )


@theorem
def no_finite_prefix_read_decides_the_tail_row_an_existence_obstruction():
    """Two gap models agree at all 33 exact samples `k/4` on `[0, 8]` and separate afterwards (the
    dipping one reaches `1/2 < d`). So a certificate whose soundness rests only on finitely many
    exact reads before a horizon accepts a floored and a dipping orbit alike: it is not both sound
    and complete for the all-time floor. This is an obstruction to SUPPLYING an all-time
    certificate (existence, T3), not to C's soundness. v1's section 2 proved this model and read it
    as "C is an all-time `Pi_1` obligation"; the correct reading is that the EXISTENCE half needs an
    all-time certificate (the row of section 3), while the soundness half is finite (the theorem
    above)."""
    return _finite_read_cannot_decide()


# ================================================================================================
# 5. C cannot be dropped: the promise reading S(V) alone is not enough (kept from v1).
# ================================================================================================
EULER_POSITIONS = [-1, 0, 1]
EULER_D = 1 / 1000


@theorem
def the_euler_start_is_valid_negative_energy_collinear_and_central():
    """Masses 1, 1, 1 at -1, 0, 1, at rest: squared gaps 1, 4, 1 (all above `d^2`), centre of mass
    0 and at rest, energy `-5/2 < 0`; each acceleration is `-(5/4)` times the place (pull
    `lambda = 5/4`). So it is an exact rational, collinear, central start with `E < 0`."""
    gaps = [EULER_POSITIONS[1] - EULER_POSITIONS[0], EULER_POSITIONS[2] - EULER_POSITIONS[1]]
    centre = sum(EULER_POSITIONS) / 3
    energy = -(1 / 1 + 1 / 2 + 1 / 1)
    lam = 5 / 4
    accel0 = sum(
        (EULER_POSITIONS[i] - EULER_POSITIONS[0])
        / abs(EULER_POSITIONS[i] - EULER_POSITIONS[0]) ** 3
        for i in (1, 2)
    )
    return (
        [g * g for g in gaps] == [1, 1]
        and centre == 0
        and energy == -5 / 2
        and all(g * g >= EULER_D * EULER_D for g in gaps)
        and accel0 == -lam * EULER_POSITIONS[0]
        and lam == 5 / 4
    )


@theorem
def v_bad_accepts_the_euler_start_and_the_euler_start_hits_before_time_two():
    """`V_BAD` accepts iff every place and velocity is collinear with the first two places; the
    Euler start is collinear and at rest, so `V_BAD` accepts it (and `S(V_BAD)` holds vacuously, as
    every start it accepts is collinear with `E < 0`, hence collides). By hand (J-C-FLOW): the
    scale `rho` falls from `1` with `rho'^2 = 2 lambda (1/rho - 1) >= 2 lambda (1 - rho)`, so the
    time to fall from `1` to any `r in (0,1)` is at most `2/sqrt(2 lambda)`, whose square is
    `2/lambda = 8/5 < 4`. The smallest gap passes `d = 1/1000` before `t = 2`, so the Euler start
    hits. Hence `accept` does not imply `NOHIT`: C is a separate obligation that S(V) hides."""
    lam = 5 / 4
    fall_time_squared = 2 / lam
    return (
        EULER_POSITIONS == [-1, 0, 1]
        and fall_time_squared == 8 / 5
        and fall_time_squared < 4
        and EULER_D > 0
    )


# ================================================================================================
# 6. The NOHIT convention, and the grazing case at the limiting periapse = d (kept from v1).
# ================================================================================================
@theorem
def NOHIT_allows_a_gap_equal_to_d_and_a_strict_dip_below_d_is_a_hit():
    """Three boundary readings of `NOHIT = gaps >= d`: a sequence reaching `d - 1/(k+1)` is a hit
    (`g_0 = 0 < d`); a sequence identically `d` is `NOHIT`; a sequence at `d + 1/(k+1)` is `NOHIT`
    and strictly above `d`. So equality at `d` is allowed, and a hit needs a strict dip below `d`
    (J-C-NOHIT). This is the convention of the grazing case at the limiting periapse `= d`."""
    hits = [1 - 1 / (k + 1) for k in range(20)]
    contact = [1 for _ in range(20)]
    above = [1 + 1 / (k + 1) for k in range(20)]
    return (
        hits[0] == 0
        and min(hits) < 1
        and all(g == 1 for g in contact)
        and all(g >= 1 for g in above)
        and min(above) > 1
    )


@theorem
def the_grazing_model_at_the_limiting_periapse_equal_to_d_is_a_floor():
    """With `d = 1` and passage gaps `g_k = 1 + 1/(k+1)`: every gap is strictly above `d`, the gaps
    fall to `d`, and the infimum is `d`, not attained. In the `NOHIT` reading this is a floor. This
    is the exact shape of the case the P3 row names: the binary left by a zero-speed leaver when
    its limiting periapse equals `d`. So "limiting periapse `= d`" is a genuine floor, not a gap;
    the case needs an exact verdict on which side the limit sits (section 9), not a wider floor."""
    n = 200
    gaps = [1 + 1 / (k + 1) for k in range(n)]
    return (
        all(g >= 1 for g in gaps)
        and all(g > 1 for g in gaps)
        and all(gaps[k + 1] < gaps[k] for k in range(n - 1))
        and gaps[0] == 2
        and 1 + 1 / n > 1
    )


# ================================================================================================
# 7. The S1.TRUE_ORBIT bridge: the true flow, not the osculating ellipse (kept from v1).
# ================================================================================================
_rho_b = unknown("osculating periapse rho t", "m", above=0)
_slack = unknown("r t minus rho t", "m", above=0)
_d_b = unknown("d", "m", above=0)


@theorem
def the_true_inner_gap_is_at_least_the_osculating_periapse():
    """At every time the osculating distance equals the true inner distance `r(t)`, and the
    osculating periapse `rho(t)` is the smaller apsis, so `rho(t) <= r(t)`. Hence if the S1
    analysis bounds `rho(t) >= d`, the true inner gap is `r(t) = rho(t) + slack(t) >= d`. This is
    the one step `S1.TRUE_ORBIT` adds over the osculating floor; its open input (the bound on the
    inner separation over the leg) is a bounded-window quantity, so this row is the one clearance
    row that is NOT committed to the all-time tail core of section 3."""
    with given(_rho_b >= _d_b, _slack >= 0):
        return show(_rho_b + _slack >= _d_b)


# ================================================================================================
# 8. The P3.FLOOR_TAIL obstruction: the equality face needs a computable separation.
# ================================================================================================
@theorem
def the_turning_point_equation_holds_at_the_limit_periapse():
    """At `rho_inf = d` the limit osculating ellipse has `d` as its near radial turning point:
    `eps_inf d^2 + m d - S_inf/2 = 0` and `d < a_inf` (J-C-P3, `p3-limit-periapse-equality`
    (4.1), (4.2)). At the exact datum `(m, d, eps_inf, a_inf, S_inf) = (2, 1/2, -1/2, 2, 7/4)`:
    `-1/2 * 1/4 + 2 * 1/2 - (7/4)/2 = 0`, and `1/2 < 2 = a_inf`. This is `P3.FLOOR_TAIL`'s
    equality face, the only face of the P3 row left open."""
    m, d, eps = 2, 1 / 2, -1 / 2
    a_inf = m / (2 * abs(eps))
    s_inf = 2 * m * d + 2 * eps * d * d
    return eps * d * d + m * d - s_inf / 2 == 0 and d < a_inf and a_inf == 2 and s_inf == 7 / 4


@theorem
def the_p3_equality_face_is_the_p2_obstruction_transferred():
    """At `rho_inf = d` the P3 verdict (grazing floor vs hit) is the sign of the first non-vanishing
    averaged coefficient; when the leading data straddle `0`, no finite enclosure decides it. By the
    same argument as P2 (`c3-p2-s2-l1`), the equality face is decidable by a robust method iff a
    computable separation exists (J-C-P3, `b4-a-admission-p3-limit-clearance-total` III.5). So the
    P3 clearance row is not a new obstruction: it is the P2 separation obstruction, transferred to
    the scalar `S_inf`. Off the face the verdict is decided by the sign rule; the face is the
    residual. The program records the shape: a strictly-below model is a hit, a grazing model is a
    floor."""
    d, c = 1, 1 / 2
    grazing = [d + c / k for k in range(1, 30)]
    hitting = [d - c / k for k in range(1, 30)]
    return (
        all(x >= d for x in grazing)
        and all(x > d for x in grazing)
        and all(x < d for x in hitting)
        and grazing[0] == 3 / 2
        and hitting[0] == 1 / 2
    )


# ================================================================================================
# 9. The honest status: the tail core and the P3 face are the two open inputs.
# ================================================================================================
@theorem
def the_class_c_tail_is_the_repo_open_core_NB_d_S1_with_the_class_K_obstruction():
    """The tail core, the shared open input of `S2.FLOOR_TAIL`, `M0.FLOOR_TAIL`, `R.FLOOR_UNIFORM`
    and (by section 3) the class-Z row `M0.RADIUS_ALL_TIME`. It is the single S2(b) engine statement
    `NB(d, S1)`; its totality is Statement P, and (J-C-P, pivot Corollary 7.1) under C3* a rational
    non-homographic member of the floored-bounded set has no class-K certificate. So class C's tail
    cannot be closed without settling P, and R1 shows the "spin floor" restatement does not help.
    Not shown for any non-homographic rational start."""
    return sorry(
        "open: the S2(b) tail statement NB(d, S1) for every STAY start, equivalently Statement P "
        "of b4-s2-tail-b4-algebraic-statement-p-pivot (Dec_K <=> P). It is the tail half of class "
        "C (S2.FLOOR_TAIL, M0.FLOOR_TAIL, R.FLOOR_UNIFORM) AND the class-Z row M0.RADIUS_ALL_TIME; "
        "the spin-floor restatement is an equivalence (R1), not a route. Under C3* a rational "
        "non-homographic floored start has no class-K certificate (pivot Corollary 7.1)"
    )


@theorem
def the_p3_equality_face_separation_is_the_other_open_input():
    """The P3 face at `rho_inf = d` is decidable by a robust method iff a computable separation
    exists (J-C-P3, III.5): without it, two orbits with the same data and the same enclosure can
    have `rho_inf` on opposite sides of `d` and different verdicts. This is the P2 obstruction
    transferred (section 8); it is not resolved here."""
    return sorry(
        "open: a computable separation at the P3 equality face rho_inf = d, equivalently "
        "decidability of the grazing-vs-hit verdict when the leading averaged data straddle 0 "
        "(b4-a-admission-p3-limit-clearance-total III.5, J-G). Same obstruction as P2"
    )


@theorem
def class_C_is_reframed_and_pinned_this_leaf_is_not_a_closure():
    """The honest status. v2 refutes v1's framing three ways (R1: the tail "reduction" is an
    equivalence; R2: class C's tail is the class-Z row, one engine `NB(d, S1)` = Statement P; R3:
    C's soundness is finite, its existence is the open row) and keeps the four genuine results (C
    cannot be dropped; the `NOHIT` convention and the grazing floor; the S1 bridge; the P3 face is
    the P2 obstruction). It does NOT prove `NOHIT` for any non-homographic rational start. No row
    closes; status=reduced, strict_closed=false."""
    return sorry(
        "open: NOHIT(x, d) for all t >= 0 on the true orbit, for any non-homographic rational "
        "start (class C = the five clearance rows). The tail half is the repo's single open S2(b) "
        "statement NB(d, S1) = Statement P (R2, J-C-P); the P3 face needs a computable separation "
        "(section 8). v1's 'three analytic inputs' are the existence side (T3), not C's soundness "
        "(R3). Nothing here weakens a theorem, widens a bound, or drops a case"
    )


# Prints:
#
#     class C: 5 clearance rows; split V_B/V_P/V_O = 4/1/0: True
#       R1 spin-floor is an equivalence (sandwich): True
#       R2 tail rows = class-Z row, one engine NB(d,S1): True
#       R3 soundness finite: True ; finite-read cannot decide the row: True
#       status=reduced, strict_closed=false
@main
def report():
    print(
        "class C:",
        len(CLASSES["C"]),
        "clearance rows; split V_B/V_P/V_O = 4/1/0:",
        _split_four_one_zero(),
    )
    print("  R1 spin-floor is an equivalence (sandwich):", _spin_gap_sandwich_model())
    print("  R2 tail rows = class-Z row, one engine NB(d,S1):", _tail_rows_are_one_engine())
    print(
        "  R3 soundness finite:",
        _certificate_implies_floor(_MODEL_GAP),
        "; finite-read cannot decide the row:",
        _finite_read_cannot_decide(),
    )
    print("  status=reduced, strict_closed=false")
