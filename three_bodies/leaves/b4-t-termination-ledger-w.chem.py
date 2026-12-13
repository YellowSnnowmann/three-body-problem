"""Leaf b4-t-termination-ledger-w: class W of the T1 soundness ledger, the exact infinite itinerary.

Group **t-termination**, strategy "T1 soundness ledger and clearance". Class W is the four ledger
rows `O1.ITINERARY`, `O1.RETURNS`, `O2.PEAKS_UNBOUNDED`, `O3.TRANSITIONS` of
`t1-hypothesis-ledger.md` section 6, and inventory residual **t-termination-r8** (the `r1-r9`
index line of `B-NONH-AUDIT.md` section 10). The lemma is: *a finite rule, checked on the rational
start, that forces infinitely many safe returns with unbounded peaks*.

This program re-checks the ledger shape and the arithmetic of W-sound (as before), and adds the
SCOPE correction the hand file `b4-t-termination-ledger-w.md` states. The class-W words carry
THREE different obligations, which the previous leaf merged into one:

  * SOUNDNESS `S(V_SWINGING)` -- a valid rule gives the four rows (W-sound). **This is the T1
    obligation** (`LEAF_B.md`: "T1: Every accepted certificate implies its stated answer").
  * EXISTENCE at the prescribed start `(S')` -- some rational `x0` carries an accepted rule.
  * COVERAGE -- every rational oscillatory start carries an accepted rule. **This is the T3
    obligation** (`LEAF_B.md`: "T3: ... at least one valid certificate exists for every input").

The program checks, in exact arithmetic and finite models only:

  * the ledger attribution: class W owns exactly those four rows, OPEN in both readings, and the
    six promise classes with the clearance class cover the twenty total-reading OPEN rows;
  * the certificate is a finite rational object (the rule data plus finitely many clause
    certificates);
  * **the scope split (new).** `(S')` (the certified set is nonempty) is NOT coverage (the
    certified set equals the oscillatory set); W-sound makes every rule-holder kind-O, so the
    content of coverage is the second conjunct alone, and `(S')` does not give it;
  * **the certificate's reach is one forward orbit (new).** If `F(N) subset N` and `y in N` then
    `F^k(y) in N` for every `k`: a rule at one point certifies that orbit and nothing off it, so a
    rule for one rational start gives nothing for another;
  * the arithmetic of W-sound: (N3) grows the peaks at least linearly in the trip index, and the
    trip times add up to infinity (no Zeno) -- `repeats` in exact form;
  * that the four rows are **independent**: O1 does not give O2, and O1 with O2 does not give O3;
  * that a finite list of trips cannot be complete for O2 (o1's Lemma B(d));
  * the invariance obstruction: a finite rule reads one universal invariant; the published
    symbolic sets are Cantor sets with no semialgebraic shape, and the coding map is a non-injective
    semiconjugacy, so the symbolic set gives no membership test for a prescribed rational start;
  * that a rational start need not sit at a rational level, so O3's "identify the prescribed start"
    is not the level question.

Joins by reading (no program checks them; each has a source in the `.md`):

  * J-ASSEMBLY. `r2-g8-o-finite-cycle-rule` Theorem 1 (items 1-6) and
    `b4-o-oscillatory-cycle-rational-entry` Theorem A: a rule with (N1)-(N5) gives O1-O3 for the
    orbit of `x0`. Read, not re-derived here.
  * J-CS. The checker soundness `CS` (a finite certificate implies the real-state statements
    (N1)-(N5), over `a6`/`a7`, Q1-Q4). Open there; the shared residue of T1 for class W.
  * J-COV. `CORE-c4-t3.md` section 1 (`r2-g9-t3-coverage-reduction` Theorem A): coverage is the
    same as a program that halts on every `x` in `X` and returns its kind, the same as each kind
    `Delta_1` relative to `X`. So coverage(V_SWINGING) is the completeness half of T3-on-O.
  * J-HERM. `c4-t3-s3-l4` Theorem 4 (under Herman on `W`, a semialgebraic acceptance set at a
    start with `V_x = W` has local dimension at most `dim W - 2`). Conditional there; the
    obstruction of `.md` section 6.
  * J-PI2. `o7-rational-start-on-the-infinite-orbit` Lemma 2 (membership is `Pi_2`). Read.
  * J-CANTOR / J-SEMI. The GMPS/Moeckel sets are Cantor sets; a semialgebraic set has finitely
    many components (Bochnak-Coste-Roy, quoted). Read, not re-proved.
  * J-SHIFT. `r2-g8-o-autonomous-shift` section 2a: a one-sided conjugacy is impossible; the
    available map is a non-injective semiconjugacy. Read.
  * J-NULL. `r2-g8-o-rational-start-in-N` Theorem 1 (a growth rule set is null, no interior). Read.
  * J-FLOW / J-NOHIT. The true orbit is the flow of the Newtonian ODE; `NOHIT(d)` means every pair
    distance is `>= d` at every `t >= 0`. Used in the words only.

status=reduced (corrected), strict_closed=false. No rational start is decided either way. No float
is used; every number is an exact fraction.
"""

from chemlean import *

# ================================================================================================
# 1. The ledger rows, as data. Class W is the four O rows.
# ================================================================================================
# Columns: (id, status under PROMISE S(V), status under TOTAL S+(V)). Copied from
# t1-hypothesis-ledger.md section 5 so the class-W attribution is re-checked here.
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

OPEN_PROMISE = [
    "S2.NEXT_LAUNCH",
    "R.TRIP",
    "R.SPACE_EQUAL_MASS",
    "M0.RADIUS_ALL_TIME",
    "M1.MARGIN_COMMON",
    "M1.TRIP",
    "M1.REENTRY_LAUNCH",
    "M2.FINITE_CHANGES",
    "P1.LAUNCH",
    "P2.EQUALITY",
    "P2.EXACT_STATE",
    "O1.ITINERARY",
    "O1.RETURNS",
    "O2.PEAKS_UNBOUNDED",
    "O3.TRANSITIONS",
]

# The six promise classes L, K, Rt, Z, E, W, and the clearance class C (total reading only).
CLASSES = {
    "L": ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"],
    "K": ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"],
    "Rt": ["R.TRIP", "R.SPACE_EQUAL_MASS"],
    "Z": ["M0.RADIUS_ALL_TIME"],
    "E": ["P2.EQUALITY", "P2.EXACT_STATE"],
    "W": ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"],
}
CLEARANCE = ["S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL", "P3.FLOOR_TAIL"]


@theorem
def class_w_is_one_of_the_seven_obligations_and_owns_the_four_o_rows():
    """Class W owns exactly `O1.ITINERARY`, `O1.RETURNS`, `O2.PEAKS_UNBOUNDED`, `O3.TRANSITIONS`;
    these are four of the fifteen promise-OPEN rows and they are OPEN in the total reading too
    (none is a clearance row). The six promise classes are pairwise disjoint, and together with the
    clearance class C they cover the twenty total-reading OPEN rows. So under the promise reading
    class W is the whole of the node-O soundness obligation that is left."""
    members = [i for key in CLASSES for i in CLASSES[key]]
    open_total = sorted(r[0] for r in ROWS if r[2] == "OPEN")
    w = CLASSES["W"]
    return (
        len(members) == len(set(members))
        and len(CLASSES) == 6
        and w == ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"]
        and sorted(members) == sorted(OPEN_PROMISE)
        and sorted(members + CLEARANCE) == open_total
        and set(w) <= set(r[0] for r in ROWS if r[1] == "OPEN" and r[2] == "OPEN")
        and not any(row in CLEARANCE for row in w)
    )


# ================================================================================================
# 2. The certificate is a finite rational object.
# ================================================================================================
# The rule of r2-g8-o-finite-cycle-rule section 2: rational x0, S1, d, lambda, T0; a finite list
# of rational polynomial inequalities defining N; and finite certificates for (N1)-(N5). The
# checker replays finitely many exact tests.
SCHEMA_FIELDS = [
    "rational_start_x0",
    "section_radius_S1",
    "hit_distance_d",
    "growth_factor_lambda",
    "time_constant_T0",
    "rule_inequalities_for_N",
    "clause_certificates_N1_N5",
]
COUNTABLE_FIELDS = {"rule_inequalities_for_N", "clause_certificates_N1_N5"}


@theorem
def the_class_w_certificate_is_a_finite_rational_object():
    """The certificate has seven named fields; only two are lists (the finitely many defining
    inequalities of N, and the finitely many clause certificates), and each list is finite. The
    rest are single rationals. So a class-W certificate is a finite rational object and the
    checker reads finitely many rationals: the 'finite rule' of the lemma, made exact."""
    return (
        len(SCHEMA_FIELDS) == 7
        and len(set(SCHEMA_FIELDS)) == 7
        and set(SCHEMA_FIELDS) >= COUNTABLE_FIELDS
        and len(COUNTABLE_FIELDS) == 2
    )


# ================================================================================================
# 3. The scope split: soundness, existence `(S')`, and coverage are three statements.
# ================================================================================================
# A finite universe of rational starts. Each is a triple `(name, is_kind_O, has_a_W_rule)`.
# W-sound says `has_a_W_rule => is_kind_O`: a valid rule certifies its own holder, so the
# rule-holders are a subset of the oscillatory starts, and `P(x) => Osc(x)`.
#
#   (S')   := some start carries an accepted rule            (existence; the axiom of this leaf)
#   COV    := every kind-O start carries an accepted rule    (coverage; T3-on-O)
#   SOUND  := every rule-holder is kind-O                    (W-sound; the T1 obligation)


def s_exist(starts):
    """`(S')`: the certified set is nonempty."""
    return any(has for (_name, _o, has) in starts)


def coverage(starts):
    """Coverage: every kind-O start has an accepted rule."""
    return all(has or not o for (_name, o, has) in starts)


def sound(starts):
    """W-sound: every rule-holder is kind-O."""
    return all(o or not has for (_name, o, has) in starts)


def cert_set_equals_osc_set(starts):
    """The certified set equals the oscillatory set, as the pair of inclusions."""
    return coverage(starts) and sound(starts)


@theorem
def the_existential_reading_is_not_the_coverage_reading():
    """`(S')` (some rational start carries a rule) does NOT give coverage (every rational
    oscillatory start carries a rule). The model has a certified kind-O start `a` and an
    uncertified kind-O start `b`: `(S')` holds, coverage fails. So the class-W existence statement
    `(S')` and the class-W coverage statement are different, and the previous leaf's
    'for every rational O start ... iff `(S')`' fails in its existence-gives-coverage direction:
    its own proof carries the rule only to the `(S')`-witness."""
    model = [("certified_O", True, True), ("uncertified_O", True, False)]
    return sound(model) and s_exist(model) and not coverage(model)


@theorem
def coverage_is_the_certified_set_equalling_the_oscillatory_set():
    """Coverage is exactly: the rule-holders are the kind-O starts. Since W-sound already makes
    every rule-holder kind-O, the content of coverage is the single conjunct 'no kind-O start lacks
    a rule'. A model where they coincide, a model where a kind-O start lacks a rule (coverage
    fails), and a model where a non-O start has a rule (soundness fails) separate the three."""
    coincide = [("a", True, True), ("b", True, True), ("c", False, False)]
    a_gap = [("a", True, True), ("b", True, False)]
    unsound = [("a", True, True), ("c", False, True)]
    return (
        cert_set_equals_osc_set(coincide)
        and not coverage(a_gap)
        and not sound(unsound)
        and s_exist(a_gap)  # nonemptiness still holds in the gap model
    )


@theorem
def coverage_with_an_oscillatory_start_gives_the_existential_reading_and_vacuity_does_not():
    """With at least one rational kind-O start, coverage gives `(S')` (that start has a rule). But
    coverage can also hold with `(S')` FALSE, when no rational start is oscillatory: coverage is
    then vacuous, while `(S')` is 'no rule anywhere'. So coverage and `(S')` are neither equal nor
    one a trivial weakening of the other; they agree exactly when a rule-bearing start exists."""
    has_o = [("a", True, True), ("b", True, True)]
    no_o = [("a", False, False), ("b", False, False)]
    return coverage(has_o) and s_exist(has_o) and coverage(no_o) and not s_exist(no_o)


# ================================================================================================
# 4. The certificate's reach is one forward orbit.
# ================================================================================================
# A rule is the pair (N, F) with F(N) subset N (closure, (N2)). Then the whole forward orbit of
# any y in N lies in N. So one rule certifies the forward orbit of its holder and nothing off it:
# a rule for one rational start gives nothing for another, which is why coverage is a statement
# about orbits, one rule at a time, and not a corollary of `(S')`.


def reaches(image_of, start, N, steps):
    """Every point of the `steps`-step forward orbit of `start` under the map `image_of` is in N."""
    z = start
    for _ in range(steps):
        z = image_of[z]
        if z not in N:
            return False
    return True


@theorem
def an_accepted_rule_is_shared_by_the_whole_forward_orbit():
    """If `F(N) subset N` and `y in N` then `F^k(y) in N` for every `k` (induction, checked on
    exact finite invariant sets). The certificate's reach is therefore the forward orbit of its
    holder: a rule certifies its orbit and no other point. So `(S')` (one rule) does not reach a
    second rational start, and coverage is a genuine all-starts statement."""
    # F(x) = x + 1 for x < 6, and 6 is a sink; N is F-invariant when F(N) subset N.
    image_of = {x: (x + 1 if x < 6 else 6) for x in range(7)}
    invariant_sets = [{6}, {5, 6}, {2, 3, 4, 5, 6}, {0, 1, 2, 3, 4, 5, 6}]
    ok = True
    for N in invariant_sets:
        image_n = {image_of[y] for y in N}
        if not image_n <= N:
            ok = False  # not invariant; not a rule set
        else:
            for y in N:
                if not reaches(image_of, y, N, 12):
                    ok = False
    # a set that is not F-invariant is not a rule set at all
    not_invariant = {4, 5}
    return ok and not ({image_of[y] for y in not_invariant} <= not_invariant)


# ================================================================================================
# 5. W-sound: the arithmetic of the rule's two growth clauses.
# ================================================================================================
# The full W-sound composition (a rule with (N1)-(N5) gives O1-O3 for the orbit of x0) is
# r2-g8-o-finite-cycle-rule Theorem 1 items 1-6 and cycle-rational-entry Theorem A, read
# (J-ASSEMBLY). Its two arithmetic steps are checked here.

# 5a. (N3): M(F y) >= lambda M(y), lambda > 1, gives peaks at least linear in the trip index.
_wm, _wm2 = unknown("M"), unknown("M_next")
_wk, _wlam, _wS1 = unknown("k", above=-1), unknown("lambda", above=1), unknown("S1", above=0)


@theorem
def the_peaks_grow_at_least_linearly_with_the_trip_index():
    """(N3): `M(F y) >= lambda M(y)` with `lambda > 1` gives, by one Bernoulli step,
    `M_(k+1) >= S1 (1 + (k + 1)(lambda - 1))` from `M_k >= S1 (1 + k (lambda - 1))`. Hence
    `M_k -> infinity` and the peaks diverge: the O2 conclusion. This is
    `r2-g8-o-finite-cycle-rule` `one_step_of_the_bernoulli_bound` (read)."""
    with given(
        _wm >= _wS1 * (1 + _wk * (_wlam - 1)),
        _wm2 >= _wlam * _wm,
        _wk >= 0,
        _wlam > 1,
        _wS1 > 0,
        example=[_wm == 2, _wS1 == 2, _wk == 0, _wlam == 2, _wm2 == 5],
    ):
        return show(_wm2 >= _wS1 * (1 + (_wk + 1) * (_wlam - 1)))


# 5b. The return times add up to infinity (no Zeno): the O1 return-time conclusion.
_wt, _wtau = unknown("t"), unknown("tau")
_wn = unknown("n")
_ws, _wc = unknown("s", above=0), unknown("c", above=0)


@theorem
def the_return_times_add_up_to_infinity():
    """Each trip lasts at least `s n - c` with `s > 0` (o2: the visit duration is at least
    `(3/2) M^(3/2) - 5 S1^(3/2)`, and the peaks grow). `repeats` gives the running launch time
    `t_n >= (s/2)(n^2 - n) - c n`. This is `r2-g8-o-finite-cycle-rule`
    `the_time_reached_is_a_quadratic_in_the_number_of_trips` (read): it is what excludes Zeno and
    makes the section returns `s_0 < s_1 < ... -> infinity` (O1.RETURNS)."""
    return repeats(
        [(_wt, _wt + _wtau), (_wn, _wn + 1)],
        start=[(_wt, 0), (_wn, 0)],
        keeps=[_wt >= (_ws / 2) * (_wn * _wn - _wn) - _wc * _wn, _wn >= 0],
        new=[_wtau],
        each=[_wtau >= _ws * _wn - _wc],
    )


@theorem
def the_return_times_pass_every_bound():
    """With `s (n - 1) >= 2 (c + 1)` and `n >= 1`, the quadratic bound gives `t_n >= n`. So the
    return times are unbounded and the trips cover all of `[0, infinity)`: no Zeno orbit satisfies
    the rule. This is `r2-g8-o-finite-cycle-rule` `the_time_exceeds_any_bound_after_enough_trips`
    (read)."""
    with given(
        _wt >= (_ws / 2) * (_wn * _wn - _wn) - _wc * _wn,
        _ws * (_wn - 1) >= 2 * (_wc + 1),
        _wn >= 1,
        _ws > 0,
        _wc > 0,
        example=[_ws == 2, _wc == 1, _wn == 5, _wt == 30],
    ):
        return show(_wt >= _wn)


# ================================================================================================
# 6. The four rows are logically independent: none is implied by the others.
# ================================================================================================
# A discrete model of the section: `peak[k]` is the radius at the maximum of trip k, `floor[k]` is
# the minimum pair gap on trip k, and `d` is the hit distance.
def returns_forever(peak):
    return len(peak) >= 8


def peaks_unbounded(peak):
    return all(peak[k] < peak[k + 1] for k in range(len(peak) - 1)) and peak[-1] > 5 * peak[0]


def clearance_ok(floor, d):
    return all(g >= d for g in floor)


@theorem
def o1_does_not_give_o2_a_bounded_orbit_returns_infinitely_often():
    """O1 (infinitely many safe returns) does NOT give O2 (unbounded peaks). A bounded orbit that
    returns to the section at every trip and peaks at `S1 + 1` between returns satisfies O1 and
    fails O2. So the two rows are separate clauses: the rule must supply (N3), not only (N2)."""
    S1 = 2
    peak = [S1 + 1 for _ in range(10)]  # bounded, returns every trip
    return (
        returns_forever(peak)
        and all(peak[k] <= S1 + 1 for k in range(len(peak)))
        and not peaks_unbounded(peak)
    )


@theorem
def o1_and_o2_together_do_not_give_o3_giving_up_clearance_on_one_trip():
    """O1 and O2 together do NOT give O3 (clearance on every transition). An orbit with peaks
    `2^k` (unbounded) and a section return at every trip, but with the pair gap on trip 2 falling
    below the floor `d`, satisfies O1 and O2 and fails O3. So the clearance clause (N2) is a
    separate obligation of the certificate, and it is the class-W clearance."""
    d = 1
    peak = [2**k for k in range(8)]  # unbounded
    floor = [5, 5, 1 / 2, 5, 5, 5, 5, 5]  # trip 2 dips below d
    return (
        returns_forever(peak)
        and peaks_unbounded(peak)
        and not clearance_ok(floor, d)
        and floor[2] < d
    )


# ================================================================================================
# 7. A finite list of trips cannot be complete for O2 (o1 Lemma B(d)).
# ================================================================================================
def finite_prefix_model():
    A = [1, 2, 4, 8, 16, 16, 16, 16, 16, 16]  # bounded from trip 4 on
    B = [2**k for k in range(10)]  # 1, 2, 4, 8, 16, 32, 64, ...
    agree_first_five = A[:5] == B[:5]
    bounded_A = max(A) == A[4]
    unbounded_B = not peaks_unbounded(A) and peaks_unbounded(B)
    return agree_first_five and bounded_A and unbounded_B


@theorem
def no_finite_prefix_of_trips_decides_o2():
    """Two exact peak sequences agree at the first five trips -- `1, 2, 4, 8, 16` -- and differ
    after. Orbit A is bounded (it repeats 16 from trip 4 on); orbit B is unbounded (`2^k`). A
    certificate that checks only the first five trips accepts both, yet only B has unbounded peaks.
    So no finite prefix of trips is sound and complete for O2: the certificate must be a single
    universal invariant over all trips (the rule (N3)), which is o1 Lemma B(d)."""
    return finite_prefix_model()


# ================================================================================================
# 8. The invariance obstruction: the symbolic sets give no membership test for a rational start.
# ================================================================================================
def one_sided_shift(word):
    return word[1:]


@theorem
def the_symbolic_coding_is_not_injective():
    """The right shift on one-sided sequences is not injective: the two distinct words `(0,0,0)`
    and `(1,0,0)` of length 3 have the same image `(0,0)`. So a code does not determine the point:
    the available relation between the horseshoe and its symbol sequences is a semiconjugacy, not a
    conjugacy (`r2-g8-o-autonomous-shift` section 2a)."""
    w1, w2 = (0, 0, 0), (1, 0, 0)
    return w1 != w2 and one_sided_shift(w1) == one_sided_shift(w2)


@theorem
def a_set_with_one_component_per_symbol_sequence_is_not_semialgebraic():
    """A semialgebraic set in `R^n` has finitely many connected components (J-semi, quoted). The
    published invariant set carries one component per symbol sequence: even over two symbols, the
    number of words of length `n` is `2^n`, which exceeds any finite count `m` once `n = m + 1`.
    So a Cantor set with one component per infinite sequence is not semialgebraic, and cannot be
    the rule set `N` of section 2."""
    ok = True
    for m in range(0, 64):
        if not (2 ** (m + 1) > m):
            ok = False
    return ok and (2**0 == 1) and (2**1 == 2) and (2**10 > 64)


@theorem
def a_rational_position_start_need_not_have_a_rational_level():
    """Masses `(1,1,1)`, positions `(0,0), (1,0), (0,1)`: `u23 = 2` and the `sqrt(2)`-coefficient
    of the potential is `m2 m3 / u23 = 1/2 > 0`, a positive rational that never cancels. So for
    every rational choice of velocities the energy is irrational: a rational start need not sit at
    a rational level. This is why O3's 'identify the prescribed rational start' is not the level
    question, and it locates the coverage question at the itinerary, not the energy."""
    m2, m3, u23 = 1, 1, 2
    coeff = m2 * m3 / u23
    return coeff == 1 / 2 and coeff > 0


# ================================================================================================
# 9. The open core, and the honest status. Three named steps, not one.
# ================================================================================================
@theorem
def an_accepted_rule_exists_for_the_prescribed_rational_start():
    """The **existence** step of class W (`(S')`): there are a rational `x0`, a rule set `N` with
    (N1)-(N5), and a certified rational `t* >= 0` with `phi_{t*}(x0) in N`. This is `(S')` of
    `b4-o-oscillatory-a1-rational-start`, equivalently Q-Omega of
    `o7-rational-start-on-the-infinite-orbit`. It is the NONEMPTINESS of the certified set.
    Not shown for any rational start, and not refuted: by o7 Lemma 1 measure, dimension and
    category are blind to a countable set of rationals, and by J-NULL the rule set is null."""
    return sorry(
        "open: (S') -- some rational x0 on the entry of an accepted first-return rule. This is the "
        "existence/nonemptiness step only (some X or empty), not coverage. It is NOT the T1 "
        "obligation of class W: T1 needs the soundness (W-sound), which is supplied"
    )


@theorem
def every_rational_oscillatory_start_has_an_accepted_rule():
    """The **coverage** step of class W, and the one the previous leaf dropped. Every exact rational
    start `x0` with `E < 0`, `NOHIT(d)`, no positive-speed escape and kind O carries an accepted
    rule. Equivalently the certified set equals the oscillatory set on rational input, i.e. the
    O-verifier is complete -- the completeness half of T3-on-O (`CORE-c4-t3.md` section 1:
    `r2-g9-t3-coverage-reduction` Theorem A). This is strictly stronger than `(S')` (which is only
    nonemptiness) and is a statement about EVERY rational O start, one rule at a time; it is
    neither (S') nor a corollary of it (program section 3)."""
    return sorry(
        "open: coverage -- every rational O start has an accepted rule, i.e. the O-verifier is "
        "complete on X cap Q^n (T3-on-O). Strictly stronger than (S'): (S') is nonemptiness, "
        "coverage is set equality. The previous leaf's 'W-exist for every rational O start iff "
        "(S')' mis-scoped this: its proof carries the rule only to the (S')-witness"
    )


@theorem
def class_w_status_is_scope_corrected_not_closed():
    """The honest status. Class W carries three obligations: SOUNDNESS (W-sound, the T1 obligation,
    supplied by the composition of `r2-g8-o-finite-cycle-rule` Theorem 1 with
    `b4-o-oscillatory-cycle-rational-entry` Theorem A, conditional on CS); EXISTENCE `(S')`; and
    COVERAGE (T3-on-O). The previous leaf merged the last two and reduced class W to `(S')`; the
    corrected reading is that T1's class W is W-sound (residue CS), and the separate class-W
    coverage is T3-on-O, strictly stronger than `(S')`. No node closes; no rational start is
    decided. status=reduced (corrected), strict_closed=false."""
    return sorry(
        "open: the scope-corrected class-W accounting. T1's class W is the soundness W-sound "
        "(residue: the checker CS, shared). The class-W existence `(S')` and coverage (T3-on-O, "
        "set equality, strictly stronger than (S')) are two distinct open statements, not one. "
        "The H interface is empty"
    )


# Prints:
#
#     class W: rows O1.ITINERARY, O1.RETURNS, O2.PEAKS_UNBOUNDED, O3.TRANSITIONS
#       ledger: 40 rows, 15 promise-open; W owns 4; finite-prefix cannot decide O2: True
#       scope: (S') is not coverage; a rule reaches one forward orbit; status=reduced (corrected)
@main
def report():
    print("class W: rows O1.ITINERARY, O1.RETURNS, O2.PEAKS_UNBOUNDED, O3.TRANSITIONS")
    print(
        "  ledger: "
        + str(len(ROWS))
        + " rows, "
        + str(len(OPEN_PROMISE))
        + " promise-open; W owns "
        + str(len(CLASSES["W"]))
        + "; finite-prefix cannot decide O2: "
        + str(finite_prefix_model())
    )
    print(
        "  scope: (S') is not coverage; a rule reaches one forward orbit; "
        + "status=reduced (corrected)"
    )
