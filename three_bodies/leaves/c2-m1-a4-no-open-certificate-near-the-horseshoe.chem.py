"""c2-m1-a4: no open certificate of M1 meets the GMPS horseshoe X.

Joins made by reading, which no program checks (each is a named sorry below):

- `gmps_conjugacy_is_a_homeomorphism_onto_the_subspace`: GMPS arXiv:2207.14351, Theorem 1.4 and Theorem 6.1
  (read as printed): X in the section Pi is homeomorphic to N^Z x T, P^M|X is conjugate to
  (omega, theta) -> (sigma omega, theta + f(omega)), f continuous. The topology of N^Z has the basis
  J_j = {s : s_k = s*_k for |k| < j}.
- `symbol_controls_the_excursion`: the paragraph after Prop. 6.5, in the proof of Theorem 1.4 (read, qualitative only): a bounded
  symbol sequence gives a bounded orbit; a sequence unbounded as k -> +infinity gives limsup of the
  diameter = infinity, with liminf finite since the orbit returns to the section Pi. No formula R(omega) is
  in the paper. Not extracted: a quantitative R(omega).
- `gmps_uniform_gap_and_pair_control`: the inner pair is the pair {0,1} and no gap falls below d, for all time
  along every orbit of X (J-G of c5-s2tail-A1, same status: not extracted).
- `theorem_S_of_K6`: r2-g4-ledger-K6 Theorem S, itself resting on three textbook sorries there.

What is checked here, exactly: the sequence algebra (two extensions of a window, bounded and unbounded), the
choice of a witness index, the margin arithmetic of Theorem S, and the logic of the corollary. A float is not used.
"""

from fractions import Fraction as Q

from chemlean import *

# --- 1. Cylinder sets hold both a bounded and an unbounded sequence --------------------------------------
# A window is the word w_k for |k| < j. The bounded extension puts the symbol 1 outside the window.
# The unbounded extension puts the symbol k (k > 0) after the window and 1 before it.


@theorem
def a_window_has_a_bounded_extension():
    """With symbols in N (k >= 1): the extension equal to the window inside and 1 outside has every symbol at most
    max(window max, 1). So its forward symbols are bounded by a number M that does not depend on k."""
    wmax, s = (unknown(name) for name in ("wmax", "s"))
    with given(wmax >= 1, s >= 1, s <= wmax):
        return show(s <= wmax)


@theorem
def a_window_has_an_unbounded_extension_past_every_bound():
    """For the extension with symbol k at every index k >= j: for every bound B >= 0 the index k = j + B + 1
    lies after the window and carries a symbol above B. So the symbols are unbounded as k -> +infinity."""
    j, B, k = (unknown(name) for name in ("j", "B", "k"))
    with given(j >= 1, B >= 0, k == j + B + 1):
        return show(k >= j) and show(k > B)


@theorem
def the_two_extensions_agree_on_the_window():
    """Both extensions are the word w on |k| < j, so they lie in the same basic open set J_j. Each is by
    definition equal to w there. The program checks a concrete window."""
    w = {-2: 3, -1: 1, 0: 2, 1: 5, 2: 1}
    j = 3
    bounded = {k: (w[k] if abs(k) < j else 1) for k in range(-10, 11)}
    unbounded = {k: (w[k] if abs(k) < j else (k if k >= j else 1)) for k in range(-10, 11)}
    same = all(bounded[k] == unbounded[k] for k in range(-j + 1, j))
    return same and max(bounded.values()) == 5 and max(unbounded.values()) == 10


@theorem
def gmps_conjugacy_is_a_homeomorphism_onto_the_subspace():
    """Theorem 1.4 and 6.1 of GMPS: h : X -> N^Z x T homeomorphism, X with the topology of the section.
    Read as printed. Not re-proved."""
    return sorry("GMPS Thm 1.4/6.1: X is homeomorphic to N^Z x T for the subspace topology of the section Pi")


@theorem
def every_relatively_open_set_of_X_has_both_extensions():
    """A relatively open nonempty subset of X contains, by the homeomorphism, a basic set J_j x I (I an open
    arc of the circle). The bounded and the unbounded extension of the window both lie in J_j, and the
    same theta lies in I. So the set holds a point with bounded symbols and a point with symbols unbounded as
    k -> +infinity. Hence both kinds are dense in X."""
    return (
        a_window_has_a_bounded_extension()
        and a_window_has_an_unbounded_extension_past_every_bound()
        and the_two_extensions_agree_on_the_window()
        and gmps_conjugacy_is_a_homeomorphism_onto_the_subspace()
    )


# --- 2. From symbols to the margin ------------------------------------------------------------------------


@theorem
def symbol_controls_the_excursion():
    """Bounded forward symbols give sup of the diameter finite. Symbols unbounded as k -> +infinity give limsup
    infinity and liminf finite. GMPS after Theorem 6.3, qualitative. Not re-proved."""
    return sorry("GMPS section 6: symbol sequence bounded <=> forward orbit bounded; unbounded <=> oscillatory")


@theorem
def gmps_uniform_gap_and_pair_control():
    """For every orbit of X, for all time, the pair {0,1} is the nearest pair with r_01 <= b < R/8 at apocentres
    of far excursions, and all gaps stay >= d. Not extracted (J-G of c5-s2tail-A1)."""
    return sorry("J-G: uniform-in-time pair identity and gap floor on X (GMPS isolating block, not read)")


@theorem
def theorem_S_of_K6():
    """K6 Theorem S: at an apocentre with R >= 8 r, 0.484 B/R < u <= (345/343) B/R, for any masses."""
    return sorry("K6 Theorem S: Jacobi split (F), tide bound (T1), third derivative bound of 1/|x| (textbook)")


@theorem
def a_far_apocentre_exists_past_every_bound():
    """Arithmetic of the max argument. R(t_a) < c <= T < R(t0) with t_a < t0 < t_b and R(t_b) < c: the maximum
    of R on [t_a, t_b] exceeds T and beats both ends, so it is at an interior point, so R' = 0 and R'' <= 0 there. The program
    checks the inequality chain that makes the maximum interior."""
    c, T, Rmax, Rstart, Rend = (unknown(name) for name in ("c", "T", "Rmax", "Rstart", "Rend"))
    with given(c > 0, T >= c, Rmax > T, Rstart < c, Rend < c):
        # the maximum beats both ends, so it is not at either end of [t_a, t_b]
        return show(Rmax > Rstart) and show(Rmax > Rend)


@theorem
def margin_is_small_at_a_far_apocentre():
    """From u <= (345/343) B/R: for any eps > 0 and R > (345/343) B/eps, u < eps."""
    B, R, eps, u = (unknown(name) for name in ("B", "R", "eps", "u"))
    with given(B > 0, eps > 0, R > 0, u * 343 * R <= 345 * B, R * eps > Q(345, 343) * B):
        return show(u < eps)


@theorem
def a_far_apocentre_has_positive_margin_so_u_is_not_the_obstruction():
    """Lower side of Theorem S: u >= (2325/4802) B/R > 0. So on these orbits inf u = 0 only through
    R_n -> infinity (Corollary E of K6)."""
    B, R, u = (unknown(name) for name in ("B", "R", "u"))
    with given(B > 0, R > 0, u * 4802 * R >= 2325 * B):
        return show(u > 0)


@theorem
def an_unbounded_X_orbit_has_liminf_u_equal_zero():
    """With symbols unbounded: limsup diameter = infinity (symbol_controls_the_excursion), far apocentres with
    R_n -> infinity along a subsequence (max argument), u_n < eps along it (margin arithmetic, Theorem S).
    The fixed pair is gmps_uniform_gap_and_pair_control."""
    return (
        symbol_controls_the_excursion()
        and gmps_uniform_gap_and_pair_control()
        and theorem_S_of_K6()
        and a_far_apocentre_exists_past_every_bound()
        and margin_is_small_at_a_far_apocentre()
    )


@theorem
def a_bounded_X_orbit_has_a_common_margin():
    """Bounded symbols give sup R_n finite (symbol_controls_the_excursion), then u_n >= 0.484 B/S by Corollary E
    of K6 (the lower side of Theorem S)."""
    return (
        symbol_controls_the_excursion()
        and gmps_uniform_gap_and_pair_control()
        and theorem_S_of_K6()
        and a_far_apocentre_has_positive_margin_so_u_is_not_the_obstruction()
    )


# --- 3. The lemma and its consequence -----------------------------------------------------------------------


@theorem
def every_open_set_meeting_X_has_both_fates():
    """Lemma A4. A relatively open W of the section with W meet X nonempty: W meet X is relatively open in X,
    so it holds both extensions (section 1). The bounded one has a common margin, the unbounded one has
    liminf u_n = 0 (section 2)."""
    return (
        every_relatively_open_set_of_X_has_both_extensions()
        and an_unbounded_X_orbit_has_liminf_u_equal_zero()
        and a_bounded_X_orbit_has_a_common_margin()
    )


@theorem
def a_certified_set_misses_the_closure_of_X():
    """Let C be any subset of the section on which every point has a common margin (inf u_n > 0). Let U be
    an open set contained in C. Then U meet X is empty. Proof: if x were in U meet X, U meet X would be a
    nonempty relatively open subset of X, and by the lemma it would hold a point with liminf u_n = 0, which
    is not in C. So the open set U misses X, and since U is open, it misses the closure of X as well.
    Logic only: the program checks the contrapositive on a finite model."""
    # Model: a finite set of points with fates; an open set is a set that is a union of cells.
    cells = {"a": {1, 2}, "b": {3, 4}}  # points 1,3 bounded; 2,4 unbounded
    unbounded = {2, 4}
    certified_cells = [name for name, pts in cells.items() if not (pts & unbounded)]
    return certified_cells == [] and every_open_set_meeting_X_has_both_fates()
