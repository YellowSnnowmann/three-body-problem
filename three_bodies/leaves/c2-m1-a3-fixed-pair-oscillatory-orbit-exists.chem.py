"""c2-m1-a3: a fixed-pair oscillatory orbit with NOHIT(d) exists when the pair masses differ (M1 is false).

Joins made by reading, which no program checks (each is a named sorry below):

- `gmps_theorem_1_4_shift`: Guardia, Martin, Paradela, Seara, arXiv:2207.14351 (v1), Theorems 1.3 and 1.4.
  The STATEMENTS were read (abstract, section 1.1). The proofs were NOT read. That for m0 != m1 the
  Poincare map P^M has an invariant set X, conjugate to the shift on N^Z x T, hyperbolic, containing
  orbits with OS^+ and orbits with B^+, at negative energy, with bodies 0 and 1 near circular.
- `gmps_uniform_control`: NOT read. That on all of X, for all t >= 0, the pair {0,1} has width within a
  fixed factor of its Kepler axis, and every gap is at least some d0 > 0. (A1 of c5-s2tail makes the same
  join and also did not read it.)
- `gmps_symbol_size`: NOT read. That the size of an excursion is a function of its symbol that tends to
  infinity with the symbol, so a sequence with unbounded symbols gives limsup R = infinity and a sequence
  with bounded symbols gives a bounded orbit.
- `trip_and_turn_structure`: `the_end_state.chem.py` and `what_staying_rests_on.chem.py`
  (`at_a_turn_the_pair_keeps_back`): docstrings read, not re-proved.
- `scaling_symmetry`: x -> s x, t -> s^(3/2) t with fixed masses and G = 1. By hand.

What is checked here, exactly: the scaling algebra, the margin-to-radius algebra, and the Case II
window algebra: 6 theorems. The Case II one only multiplies a hypothesis already given in the form
2 W d < m_i m_j (1 - e); that this holds on the orbit rests on gmps_uniform_control. No float is used.
"""

from chemlean import *

# --- 1. Scaling puts the gap floor wherever we like -------------------------------------------------


@theorem
def a_large_scale_lifts_the_gap_floor_above_any_d():
    """If every gap at scale 1 is >= d0 > 0 and s * d0 >= d, then every gap at scale s is >= s d0 >= d.
    So NOHIT(d) holds for every d > 0 after rescaling: 'd small relative to the binary' is no loss."""
    d, d0, s, g = (unknown(name) for name in ("d", "d0", "s", "g"))
    with given(d0 > 0, s > 0, g >= d0, s * d0 >= d):
        return show(s * g >= d)


@theorem
def the_scale_keeps_the_energy_negative():
    """Energy scales as E -> E / s for s > 0, so E < 0 stays E/s < 0."""
    E, s = (unknown(name) for name in ("E", "s"))
    with given(E < 0, s > 0):
        return show(E / s < 0)


# --- 2. Case II window: the orbit's gap floor is below the Kepler axis ------------------------------


@theorem
def the_floor_below_the_axis_is_case_II_not_case_I():
    """With a = m_i m_j / (2 W) and d < a (1 - e) (given as 2 W d < m_i m_j (1 - e); the link from the
    gap floor and the pair width to this hypothesis is not proved here), then 2 W d < m_i m_j. So a fixed-pair orbit with a near
    circular pair is in Case II of m2-frozen-reduces-to-M1, never in Case I. (Case I has a margin:
    r2-g3-s2-caseII-restated-trichotomy. No clash.)"""
    W, mi, mj, d, e = (unknown(name) for name in ("W", "mi", "mj", "d", "e"))
    with given(W > 0, mi > 0, mj > 0, e >= 0, e < 1, 2 * W * d < mi * mj * (1 - e)):
        return show(2 * W * d < mi * mj)


# --- 3. Unbounded turn radii kill the margin --------------------------------------------------------


@theorem
def a_margin_bounds_the_turn_radius():
    """At a turn, R u <= B (`at_a_turn_the_pair_keeps_back` read in the converse form R <= B / u).
    So u >= e > 0 gives R <= B / e."""
    R, u, B, e = (unknown(name) for name in ("R", "u", "B", "e"))
    with given(R > 0, u >= e, e > 0, B > 0, R * u <= B):
        return show(R * e <= B)


@theorem
def a_large_turn_radius_forces_a_small_margin():
    """With R u <= B, R > 0, u > 0 and R >= N > 0, the margin satisfies u * N <= B. So if R_n >= N along a
    subsequence for every N, then liminf u_n = 0 (u_n <= B / N for arbitrarily large N)."""
    R, u, B, N = (unknown(name) for name in ("R", "u", "B", "N"))
    with given(R > 0, u > 0, B > 0, N > 0, R >= N, R * u <= B):
        return show(N * u <= B)


@theorem
def no_common_margin_when_the_radii_are_unbounded():
    """If R_n >= N_n with N_n * e > B for some n, then R_n u_n <= B forces u_n < e. So no e > 0 is a
    common margin when sup R_n = infinity (take N_n > B / e)."""
    R, u, B, N, e = (unknown(name) for name in ("R", "u", "B", "N", "e"))
    with given(R > 0, u > 0, B > 0, N > 0, e > 0, R >= N, N * e > B, R * u <= B,
        example=[R == 3, u == 1, B == 4, N == 2, e == 3],
    ):
        return show(R * e >= N * e) and show(R * e > R * u) and show(u < e)


# --- 4. What is not shown ---------------------------------------------------------------------------


@theorem
def gmps_theorem_1_4_shift():
    """GMPS Theorems 1.3, 1.4 (statements read, proofs not): for m0 != m1, X is conjugate to the shift
    on N^Z x T; it holds OS^+ and B^+ orbits, at negative energy, with bodies 0, 1 near circular."""
    return sorry("gmps_oscillatory_motions_m0_ne_m1: arXiv:2207.14351 Thm 1.3 and 1.4, statement read only")


@theorem
def gmps_uniform_control():
    """For all t >= 0 on X: pair {0,1} width within a fixed factor of m0 m1 / (2W), all gaps >= d0 > 0."""
    return sorry("gmps-uniform-control: uniform-in-time pair width and gap floor on X (not read)")


@theorem
def gmps_symbol_size():
    """Excursion size is a function of the symbol, tending to infinity with it; bounded symbols give a
    bounded forward orbit."""
    return sorry("gmps-symbol-size: symbol to excursion-size correspondence (not read)")


@theorem
def trip_and_turn_structure():
    """With S1 as in the_end_state, an orbit with liminf diameter finite and limsup infinite has infinitely
    many trips beyond S1, each ending in a turn, and R is largest at a turn, so limsup R_n = infinity."""
    return sorry("the_end_state trip and turn structure; at_a_turn_the_pair_keeps_back (docstrings read)")


@theorem
def scaling_symmetry():
    """x -> s x, t -> s^(3/2) t maps solutions to solutions with fixed masses; gaps scale by s, W by 1/s."""
    return sorry("scaling symmetry of Newton's equations with G = 1: by hand")


@theorem
def fixed_pair_oscillatory_orbit_exists():
    """The lemma, conditional on the five sorries above. The algebra of sections 1 to 3 is checked."""
    return (
        a_large_scale_lifts_the_gap_floor_above_any_d()
        and the_scale_keeps_the_energy_negative()
        and the_floor_below_the_axis_is_case_II_not_case_I()
        and a_margin_bounds_the_turn_radius()
        and a_large_turn_radius_forces_a_small_margin()
        and no_common_margin_when_the_radii_are_unbounded()
        and gmps_theorem_1_4_shift()
        and gmps_uniform_control()
        and gmps_symbol_size()
        and trip_and_turn_structure()
        and scaling_symmetry()
    )
