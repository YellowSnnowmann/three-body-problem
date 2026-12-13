"""c1-c2: finite-horizon rules are defeated near a horseshoe (corrected statement, second pass).

Joins made by reading, which no program checks (each is a named sorry below):

- `gmps_conjugacy_is_a_homeomorphism_onto_the_subspace` (J-top): GMPS arXiv:2207.14351 Thm 1.4, statement read as
  text: X subset Pi is homeomorphic to N^Z x T and P^M|X is conjugate to (omega, theta) -> (sigma omega, theta + f).
  Read as the subspace topology of the section.
- `bounded_symbols_give_a_margin` (J-sym-b) and `unbounded_symbols_give_far_turns_of_small_margin` (J-sym-u):
  c2-m1-a4 J-sym + J-G + K6 Theorem S, all named sorries there.
- `a_far_turn_persists_under_small_perturbation` (J-cont): a far apocentre has R'' < 0, so it moves continuously
  with the start over a finite time, and so does its margin. Hand join (implicit function theorem).
- `bounded_symbols_up_to_j_give_a_compact_collision_free_stretch` (H1), `a_large_symbol_is_a_long_excursion` (H2),
  `a_limit_of_ever_later_returns_escapes_or_is_parabolic` (H3): the GMPS structure, sections 2 to 12 not read.
- `chazy_escape_criterion` (E): far, outgoing, outer energy above zero, inner pair bound: the motion is HE^+.
  Classical (Chazy 1922, quoted in GMPS Thm 1.1; the criterion itself not read).
- `rational_fate_O_in_every_cell_meeting_X` (S-Q): open, carries nothing, marks the claim not shown.

The use principle of Type-2 computation (a halting rule is locally constant) is shown here, not assumed.
No float is used. A real number below is either an unknown or an exact Fraction.
"""

from fractions import Fraction as Q

from chemlean import *

# --- 1. Symbol windows (as in c2-m1-a4) ---------------------------------------------------------------------------


@theorem
def a_window_has_a_bounded_extension():
    """Symbols in N (>= 1). The extension equal to the window inside and 1 outside has every symbol at most the window max."""
    wmax, s = (unknown(name) for name in ("wmax", "s"))
    with given(wmax >= 1, s >= 1, s <= wmax):
        return show(s <= wmax)


@theorem
def a_window_has_an_unbounded_extension_past_every_bound():
    """The extension with symbol k at every index k >= j: for every B >= 0 the index j + B + 1 is past the window and carries a symbol above B."""
    j, B, k = (unknown(name) for name in ("j", "B", "k"))
    with given(j >= 1, B >= 0, k == j + B + 1):
        return show(k >= j) and show(k > B)


@theorem
def the_extensions_agree_on_the_window():
    """Concrete window: the bounded extension, the unbounded one, and the family with symbol M at index j all equal w on
    |k| < j, so all lie in one basic open set J_j. The family's symbols before j stay at most max(w, 1) for every M."""
    w = {-2: 3, -1: 1, 0: 2, 1: 5, 2: 1}
    j = 3

    def ext(k, tail):
        return w[k] if abs(k) < j else tail(k)

    bounded = {k: ext(k, lambda k: 1) for k in range(-10, 11)}
    unbounded = {k: ext(k, lambda k: k if k >= j else 1) for k in range(-10, 11)}
    family = [{k: ext(k, lambda k, M=M: M if k == j else 1) for k in range(-10, 11)} for M in (1, 10, 1000)]
    window = range(-j + 1, j)
    same = all(bounded[k] == unbounded[k] == f[k] for f in family for k in window)
    before = all(f[k] <= 5 for f in family for k in range(-10, j))
    return same and before and max(bounded.values()) == 5 and max(unbounded.values()) == 10


# --- 2. The use principle: a halting rule on a real input is locally constant --------------------------------------
# A name of a real x is a list of rationals q_1, q_2, ... with |q_i - x| < 2^-i. A rule halts after reading q_1..q_n.
# Every y with |q_i - y| < 2^-i for i <= n has a name that begins q_1..q_n, so the rule halts on it with the same verdict.
# The set of such y is an intersection of n open intervals that holds x, so a neighbourhood of x.


@theorem
def one_query_leaves_room_around_the_input():
    """Query i says lo < x < hi (lo = q_i - 2^-i, hi = q_i + 2^-i). Any d > 0 with d <= x - lo and d <= hi - x works: every
    y with |y - x| < d also satisfies the query. Take d = the least of these over the n queries read."""
    x, y, lo, hi, d = (unknown(name) for name in ("x", "y", "lo", "hi", "d"))
    with given(lo < x, x < hi, d > 0, d <= x - lo, d <= hi - x, y > x - d, y < x + d):
        return show(lo < y) and show(y < hi)


@theorem
def a_concrete_run_is_constant_on_a_neighbourhood():
    """Concrete check: x = 1/3 read through q_i = round(x * 2^(i+1)) / 2^(i+1) for i = 1..6. delta = least slack.
    Every rational y on a grid within delta of x passes all six queries, so the rule sees the same prefix."""
    x = Q(1, 3)
    qs = [(Q(round(x * 2 ** (i + 1)), 2 ** (i + 1)), Q(1, 2**i)) for i in range(1, 7)]
    if not all(abs(q - x) < e for q, e in qs):
        return False
    delta = min(e - abs(q - x) for q, e in qs)
    grid = [x + delta * Q(t, 100) for t in range(-99, 100)]
    return delta > 0 and all(abs(q - y) < e for y in grid for q, e in qs)


# --- 3. Named joins --------------------------------------------------------------------------------------------------


@theorem
def gmps_conjugacy_is_a_homeomorphism_onto_the_subspace():
    """GMPS Thm 1.4 as printed, read as the subspace topology. Not re-proved."""
    return sorry("J-top: GMPS Thm 1.4, X homeomorphic to N^Z x T for the subspace topology of the section Pi")


@theorem
def bounded_symbols_give_a_margin():
    """Forward symbols bounded: bounded orbit, same pair, common margin (c2-m1-a4 item 1, via J-sym, J-G, K3, K6)."""
    return sorry("J-sym-b: a point of X with bounded forward symbols has inf_n u_n > 0")


@theorem
def unbounded_symbols_give_far_turns_of_small_margin():
    """Forward symbols unbounded: for every m > 0 and every time T0 there is a far apocentre after T0 with u < m
    (c2-m1-a4 item 2, via J-sym, J-G, K6 Theorem S)."""
    return sorry("J-sym-u: a point of X with unbounded forward symbols has far turns, arbitrarily late, of margin below any m > 0")


@theorem
def a_far_turn_persists_under_small_perturbation():
    """A far apocentre at time t has R' = 0 and R'' < 0 (near-Kepler outer motion). By the implicit function theorem
    every start near enough has an apocentre near t, and the margin there is near the old one."""
    return sorry("J-cont: a far turn with R'' < 0 and its margin depend continuously on the start over a finite time")


@theorem
def bounded_symbols_up_to_j_give_a_compact_collision_free_stretch():
    """For points of X whose symbols at indices 0..j-1 are at most B: the time to reach P^(Mj) is at most T(B, j), the
    orbit up to then stays in a compact set K free of collisions, and its crossings of Pi are uniformly transverse."""
    return sorry("H1: bounded symbols on a finite stretch give bounded time, a compact collision-free region and transverse crossings")


@theorem
def a_large_symbol_is_a_long_excursion():
    """The time from the point P^(Mj)(x) to its next return grows without bound as the symbol at index j grows."""
    return sorry("H2: the return time after a block with symbol s tends to infinity as s does")


@theorem
def a_limit_of_ever_later_returns_escapes_or_is_parabolic():
    """If w_n -> w in Pi and the return times of w_n tend to infinity, then w is in HE^+ or PE^+ (Chazy's list at
    negative energy is OS, B, PE, HE; w cannot return, so it is not OS or B; collision is excluded near X)."""
    return sorry("H3: a limit of points whose returns come ever later has final motion HE^+ or PE^+")


@theorem
def chazy_escape_criterion():
    """An open set G of phase space (third body far, moving out, outer two-body energy above zero, inner pair bound
    with room) lies in HE^+, and every HE^+ or PE^+ motion enters G, or its closure, at late times."""
    return sorry("E: far, outgoing, positive outer energy and bound inner pair imply hyperbolic escape; HE^+ and PE^+ reach G or its boundary")


# --- 4. The logic ----------------------------------------------------------------------------------------------------


@theorem
def a_locally_constant_sound_rule_rejects_every_cell_that_holds_an_unsound_point():
    """Finite model. Points 0..5 in cells {0,1,2}, {3,4,5}. Points 2 and 5 have no margin. A locally constant rule is a
    verdict per cell. The only rule that is sound rejects both cells."""
    cells = [{0, 1, 2}, {3, 4, 5}]
    no_margin = {2, 5}
    rules = [(a, b) for a in (False, True) for b in (False, True)]

    def sound(rule):
        return all(not accepted or not (cell & no_margin) for accepted, cell in zip(rule, cells))

    return [r for r in rules if sound(r)] == [(False, False)]


@theorem
def a_named_margin_is_beaten_near_a_far_turn():
    """Part B, the arithmetic. At a far turn of x_u, u(x_u) < m / 2. For y near x_u the turn persists with
    |u(y) - u(x_u)| < m / 2 (J-cont). Then u(y) < m, so y breaks the claim 'every turn has margin >= m'."""
    m, ux, uy = (unknown(name) for name in ("m", "u(x_u)", "u(y)"))
    with given(m > 0, ux >= 0, ux < m / 2, uy - ux < m / 2):
        return show(uy < m)


@theorem
def a_rule_sound_on_real_starts_misses_the_closure_of_X():
    """Theorem F, part A. Open acceptance set (use principle), a cell meeting X holds x_u of no margin (window, J-top,
    J-sym-u), so the cell is rejected; it also holds x_b with a margin (J-sym-b), so the rule is incomplete."""
    return (
        one_query_leaves_room_around_the_input()
        and a_concrete_run_is_constant_on_a_neighbourhood()
        and a_window_has_a_bounded_extension()
        and a_window_has_an_unbounded_extension_past_every_bound()
        and the_extensions_agree_on_the_window()
        and gmps_conjugacy_is_a_homeomorphism_onto_the_subspace()
        and unbounded_symbols_give_far_turns_of_small_margin()
        and bounded_symbols_give_a_margin()
        and a_locally_constant_sound_rule_rejects_every_cell_that_holds_an_unsound_point()
    )


@theorem
def a_rule_that_names_its_margin_is_refuted_by_rational_starts():
    """Theorem F, part B. A rule sound only on rational starts, reading them through names, that accepts z with a named
    margin m accepts every rational y of the cell with the same m. The cell holds x_u; a far turn of x_u has u < m / 2;
    an open set of starts near x_u keeps a turn with u < m (J-cont); it holds rationals. So the rule is wrong on a
    rational start. No rational point of fate O is used."""
    return (
        a_rule_sound_on_real_starts_misses_the_closure_of_X()
        and a_far_turn_persists_under_small_perturbation()
        and a_named_margin_is_beaten_near_a_far_turn()
    )


@theorem
def every_cell_meeting_X_holds_rational_starts_that_leave_with_positive_speed():
    """Theorem F, part C. q_M = h^-1(w, M at j, 1 elsewhere; theta) lie in a closed ball inside the cell; a subsequence
    converges to q; the times to P^(Mj) converge (H1); w_M = P^(Mj)(q_M) converge to w = Phi_t(q) (flow continuity on
    the compact collision-free stretch); return times of w_M blow up (H2); so w is HE^+ or PE^+ (H3); w is in the
    closure of G subset HE^+ (E); pull back by Phi_-t into the cell; HE^+ is open (E), so the cell holds an open set of
    HE^+ starts, hence rational ones."""
    return (
        the_extensions_agree_on_the_window()
        and gmps_conjugacy_is_a_homeomorphism_onto_the_subspace()
        and bounded_symbols_up_to_j_give_a_compact_collision_free_stretch()
        and a_large_symbol_is_a_long_excursion()
        and a_limit_of_ever_later_returns_escapes_or_is_parabolic()
        and chazy_escape_criterion()
    )


@theorem
def finite_horizon_rules_are_defeated_near_a_horseshoe():
    """The corrected lemma: parts A, B, C together."""
    return (
        a_rule_sound_on_real_starts_misses_the_closure_of_X()
        and a_rule_that_names_its_margin_is_refuted_by_rational_starts()
        and every_cell_meeting_X_holds_rational_starts_that_leave_with_positive_speed()
    )


@theorem
def rational_fate_O_in_every_cell_meeting_X():
    """The statement as posed asks for RATIONAL starts of fate O with the same data. No rational point of the
    oscillatory set is known. Part B replaces it for rules that name a margin. Not shown, and not claimed."""
    return sorry("S-Q: every cell meeting X holds a rational start of fate O; rational point on a measure-zero set, open")
