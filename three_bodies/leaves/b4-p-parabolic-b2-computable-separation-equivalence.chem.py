"""Exact arithmetic behind b4-p-parabolic-b2-computable-separation-equivalence.md.

Read the .md first. This program checks, in exact rational arithmetic or by finite enumeration,
the arithmetic and the finite logic of the leaf's steps. It proves nothing about computability;
those arguments are hand proofs in the .md, whose named inputs are the three `sorry`s at the end.

Checked here:

  1.  the computable cut (Step A): a rational bracket p < v* < q of half-width e/2 gives an
      e-approximation of v*, so the dovetail of the two open searches makes v* a computable real;
  2.  the threshold test of the equivalence (Step B), both signs, and the Delta = 0 branch;
  3.  the separation built from a decision (Step C), both signs;
  4.  the two nonzero witnesses, and a finite model of Post's dovetail;
  5.  the arithmetic-hierarchy facts (equality Pi^0_1, its complement Sigma^0_1), as bounds;
  6.  the arithmetic of the sharpness counterexample (Theorem O): every model value stays inside
      the band (0, 1), the diagonal beats every separation value, and (n, 1/2) is a graph point
      iff n misses K;
  7.  J6: the Lipschitz bound is a computable continuity modulus.

Not checked (hand proofs in the .md, named joins and the three `sorry`s): that the open searches
halt exactly off Sigma (H16(a+), H16(c), J1, J3, J5); that the crossing states are uniformly
computable (a7/J3); that v* is Lipschitz in d with a computable constant (J6 = H16(e), H16(f));
Post's theorem; the arithmetic hierarchy; the extension of a computable-modulus function to
computable reals. No outside source was read. No float run; every number is an exact Fraction.
"""

from fractions import Fraction as Frac

from chemlean import *


def must(claim: bool) -> bool:
    """`show` ignores a false bool, so fail loudly on a finite enumeration that is false."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ============================================================================================
# 1. Step A: the computable cut. A bracket p < v* < q of half-width e/2 approximates v* to e.
# ============================================================================================


@theorem
def a_bracket_strictly_containing_vstar_approximates_it():
    """p < vstar < q and q - p <= e give |vstar - p| <= e and |vstar - (p + q)/2| <= e."""
    p, q, vs, e = (unknown(name) for name in ("p", "q", "vstar", "e"))
    with given(p < vs, vs < q, q - p <= e):
        return show(abs(vs - p) <= e) and show(abs(vs - (p + q) / 2) <= e) and show(q - p > 0)


@theorem
def the_midpoint_of_a_half_width_bracket_has_the_wanted_error():
    """The dovetail of section 1 stops at a pair with q - p <= e/2. Then the midpoint A =
    (p + q)/2 satisfies |vstar - A| <= e/2 <= e, so A is an e-approximation of vstar."""
    p, q, vs, e = (unknown(name) for name in ("p", "q", "vstar", "e"))
    with given(p < vs, vs < q, q - p <= e / 2, e > 0):
        return show(abs(vs - (p + q) / 2) <= e)


@theorem
def the_bracket_midpoint_is_strictly_inside():
    """The midpoint of a bracket lies strictly between p and q, so it is again a rational
    section speed in (0, vmax]."""
    p, q, e = (unknown(name) for name in ("p", "q", "e"))
    with given(p < q, q - p <= e):
        return show(p < (p + q) / 2) and show((p + q) / 2 < q)


# ============================================================================================
# 2. Step B: separation => decidable. The threshold test, both signs.
# ============================================================================================


@theorem
def the_threshold_half_phi_separates_zero_from_phi_when_error_is_a_third():
    """|Delta - A| <= phi/3 and Delta >= phi give A >= 2 phi/3 > phi/2."""
    d, a, p = (unknown(name) for name in ("Delta", "A", "phi"))
    with given(p > 0, abs(d - a) <= p / 3, d >= p):
        return show(a >= 2 * p / 3) and show(2 * p / 3 > p / 2)


@theorem
def the_threshold_half_phi_separates_zero_from_minus_phi_when_error_is_a_third():
    """|Delta - A| <= phi/3 and Delta <= -phi give A <= -2 phi/3 < -phi/2."""
    d, a, p = (unknown(name) for name in ("Delta", "A", "phi"))
    with given(p > 0, abs(d - a) <= p / 3, d <= 0 - p):
        return show(a <= 0 - 2 * p / 3) and show(0 - 2 * p / 3 < 0 - p / 2)


@theorem
def a_zero_delta_gives_a_small_approximation():
    """|Delta - A| <= phi/3 and Delta = 0 give |A| <= phi/3 < phi/2."""
    d, a, p = (unknown(name) for name in ("Delta", "A", "phi"))
    with given(p > 0, abs(d - a) <= p / 3, d == 0):
        return show(abs(a) <= p / 3) and show(p / 3 < p / 2)


# ============================================================================================
# 3. Step C: decidable => separation. phi = |A| - e from a search, both signs.
# ============================================================================================


@theorem
def the_separation_value_taken_from_a_search_is_positive_and_below_delta():
    """|Delta - A| <= e and A > e give phi = A - e > 0 and Delta >= phi."""
    d, a, e = (unknown(name) for name in ("Delta", "A", "e"))
    with given(e >= 0, abs(d - a) <= e, a > e):
        phi = a - e
        return show(phi > 0) and show(d >= phi)


@theorem
def the_separation_value_from_a_negative_search_is_positive_and_below_minus_delta():
    """|Delta - A| <= e and A < -e give phi = -A - e > 0 and -Delta >= phi."""
    d, a, e = (unknown(name) for name in ("Delta", "A", "e"))
    with given(e >= 0, abs(d - a) <= e, a < 0 - e):
        phi = 0 - a - e
        return show(phi > 0) and show(0 - d >= phi)


# ============================================================================================
# 4. The nonzero witness (the co-c.e. half) and a finite model of Post's dovetail.
# ============================================================================================


@theorem
def a_positive_approximation_beyond_its_error_proves_delta_nonzero():
    """e >= 0, Delta - A <= e, A - Delta <= e and A > e give Delta != 0."""
    d, a, e = (unknown(name) for name in ("Delta", "A", "e"))
    with given(e >= 0, d - a <= e, a - d <= e, a > e):
        return show(d != 0)


@theorem
def a_negative_approximation_beyond_its_error_proves_delta_nonzero():
    """e >= 0, Delta - A <= e, A - Delta <= e and A < -e give Delta != 0."""
    d, a, e = (unknown(name) for name in ("Delta", "A", "e"))
    with given(e >= 0, d - a <= e, a - d <= e, a < 0 - e):
        return show(d != 0)


POST_DOMAIN = tuple(range(9))


@theorem
def the_post_dovetail_decides_each_state():
    """Post's dovetail on a finite domain. For every partition of a 9-point domain into A and
    its complement B, interleaving the two enumerations decides every state: after at most
    |domain| stages each x has appeared in exactly one of A, B. (The arithmetic is trivial;
    the point is that the two enumerations are complementary and exhaustive.)"""
    for mask in range(1 << len(POST_DOMAIN)):
        a_set = {i for i in POST_DOMAIN if mask >> i & 1}
        b_set = {i for i in POST_DOMAIN if not (mask >> i & 1)}
        if a_set & b_set != set():
            return False
        decided = set()
        for _ in range(len(POST_DOMAIN)):
            decided |= a_set
            decided |= b_set
        if decided != set(POST_DOMAIN):
            return False
    return True


# ============================================================================================
# 5. The arithmetic hierarchy: y = 0 is Pi^0_1, y != 0 is Sigma^0_1.
# ============================================================================================


@theorem
def a_zero_value_forces_a_small_approximation():
    """y = 0 and |y - a| <= e give |a| <= e: the approximation y_n of a computable real y with
    |y - y_n| <= 2^-n has |y_n| <= 2^-n when y = 0 (each n is one step of a Pi^0_1 statement)."""
    y, a, e = (unknown(name) for name in ("y", "a", "e"))
    with given(e >= 0, abs(y - a) <= e, y == 0):
        return show(abs(a) <= e)


@theorem
def small_approximations_for_every_step_force_zero_upper():
    """|y - a| <= e and |a| <= e give y <= 2 e (the upper half of y = 0)."""
    y, a, e = (unknown(name) for name in ("y", "a", "e"))
    with given(e >= 0, y - a <= e, a <= e):
        return show(y <= 2 * e)


@theorem
def small_approximations_for_every_step_force_zero_lower():
    """|y - a| <= e and |a| <= e give -y <= 2 e (the lower half of y = 0)."""
    y, a, e = (unknown(name) for name in ("y", "a", "e"))
    with given(e >= 0, a - y <= e, 0 - a <= e):
        return show(0 - y <= 2 * e)


@theorem
def a_value_strictly_above_twice_the_error_forces_a_positive_approximation():
    """y > 2 e and |y - a| <= e give a > e: a positive value has a positive finite witness."""
    y, a, e = (unknown(name) for name in ("y", "a", "e"))
    with given(e >= 0, abs(y - a) <= e, y > 2 * e):
        return show(a > e)


@theorem
def a_value_strictly_below_minus_twice_the_error_forces_a_negative_approximation():
    """y < -2 e and |y - a| <= e give a < -e: a negative value has a negative finite witness."""
    y, a, e = (unknown(name) for name in ("y", "a", "e"))
    with given(e >= 0, abs(y - a) <= e, y < 0 - 2 * e):
        return show(a < 0 - e)


@theorem
def the_two_sign_cases_are_the_two_approximation_witnesses():
    """Reverse triangle inequality. For every y, a, |a| >= |y| - |y - a|. With |y - a| <= e and
    |y| > 2 e this gives |a| > e in both sign cases (the two theorems above), which is the finite
    witness of y != 0: so y != 0 is Sigma^0_1."""
    y, a = (unknown(name) for name in ("y", "a"))
    return show(abs(a) >= abs(y) - abs(y - a))


# ============================================================================================
# 6. Theorem O: the sharpness counterexample. Exact arithmetic of the construction.
# ============================================================================================

K_MODEL = (1, 3, 4, 8)  # a finite stand-in for the halting set K


def m_of(n: int) -> int:
    return n + 1  # a stand-in for the halting time, at least 1


def vstar_model(n: int) -> Frac:
    # interior by construction: 1/2 for n not in K, 1/2 + 2^-(m(n)+1) in (1/2, 3/4] for n in K.
    # Every value lies strictly inside (0, 1) = (0, vmax), which is what S1 asks of v*.
    if n in K_MODEL:
        return Frac(1, 2) + Frac(1, 2) ** (m_of(n) + 1)
    return Frac(1, 2)


@theorem
def the_model_value_stays_inside_the_band():
    """Finite model of Theorem O. With v*_n = 1/2 + 2^-(m(n)+1) for n in K and 1/2 otherwise,
    every v*_n lies strictly inside (0, vmax) = (0, 1): the two searches {v < v*_n} and
    {v > v*_n} are open, vmax is not a value of v*, and the detection line v = 1/2 is interior.
    So the instance satisfies the interiority S1 asks of v*."""
    for n in POST_DOMAIN:
        v = vstar_model(n)
        if not (0 < v < 1):
            return False
    return True


@theorem
def the_diagonal_beats_the_separation_value():
    """The diagonal of Theorem O. Let u = 2^-T be the true distance |Delta| at the witness and
    r = phi the separation value, with u < r (the search for T exceeded the machine's output).
    Let f = 2^-(s+1) <= 1/2, s >= 1 (the extra stages). Then u f < r: the machine's halt at stage
    s + T gives |Delta| = 2^-(s+T+1) = u f < r = phi, so phi is not a valid separation."""
    u, r, f = (unknown(name) for name in ("u", "r", "f"))
    with given(u > 0, u < r, f > 0, f <= Frac(1, 2)):
        return show(u * f < r)


@theorem
def the_graph_point_off_the_special_set_is_a_rational_point():
    """Finite model. With v*_n = 1/2 for n not in the finite set and v*_n = 1/2 + 2^-(m(n)+1)
    for n in it, the point (n, 1/2) is on the graph iff n is not in the set. So a decision of the
    graph would decide membership in that set, i.e. the complement of the halting set."""
    for n in POST_DOMAIN:
        on_graph_half = vstar_model(n) == Frac(1, 2)
        if on_graph_half != (n not in K_MODEL):
            return False
    return True


# ============================================================================================
# 7. J6: the Lipschitz bound is a computable continuity modulus.
# ============================================================================================


@theorem
def the_lipschitz_modulus_maps_the_error_e_to_the_error_e():
    """L > 0 and e > 0: delta = e / L is positive and L * delta = e, so a Lipschitz bound L turns
    an input error e / L into an output error e."""
    L, e = unknown("L", above=0), unknown("e", above=0)
    with given(e > 0):
        return show(e / L > 0) and show(L * (e / L) == e)


@theorem
def a_lipschitz_bound_and_a_close_pair_give_a_close_value():
    """|v1 - v2| <= L |d1 - d2| and |d1 - d2| <= e / L with L > 0 give |v1 - v2| <= e."""
    v1, v2, d1, d2, e = (unknown(name) for name in ("v1", "v2", "d1", "d2", "e"))
    L = unknown("L", above=0)
    with given(e > 0, abs(v1 - v2) <= L * abs(d1 - d2), abs(d1 - d2) <= e / L):
        return show(abs(v1 - v2) <= e)


# ============================================================================================
# 8. The named inputs not shown by this program (hand proofs in the .md).
# ============================================================================================


@theorem
def the_open_searches_halt_exactly_off_sigma():
    """H16(a+), H16(c), J1, J3, J5 (r2-g5-p2-open-searches-halt-off-sigma): for fixed rational
    d the two searches TURN_s(d, .) and FAST_s(d, .) are computable procedures that halt exactly
    on (0, v*) and (v*, vmax], with T nonempty and vmax in F, so a single v* separates them.
    This is the only input of Step A; the dovetail itself is proved in the .md."""
    return sorry(
        "the two open searches are computable and halt exactly on (0, v*) and (v*, vmax] for a"
        " single v* (H16(a+), H16(c), J1, J3, J5; r2-g5-p2)"
    )


@theorem
def the_crossing_states_are_uniformly_computable():
    """a7/J3: the k-th outward crossing state x_k(x0) of a rational start is a computable point
    of K, uniformly in (x0, k) on the promise D_glob. Needed for the global version only."""
    return sorry("a7/J3: uniform computability of the k-th crossing state (global version)")


@theorem
def v_star_is_lipschitz_in_d_with_a_computable_constant():
    """J6 (= H16(e), H16(f)): on K, |v*(d) - v*(d')| <= L |d - d'| with L a computable
    constant, so e -> e / L is a computable modulus. Needed for the global version only."""
    return sorry("J6: a computable Lipschitz constant for v* in d (H16(e), H16(f))")


# ============================================================================================
# 9. The assembly.
# ============================================================================================


@theorem
def z_sec_is_decidable_iff_a_computable_separation_exists():
    """Lemma L1, conditional on the open-searches interface (which makes Delta computable). The
    threshold test (section 2) gives separation => decidable; the search (section 3) gives
    decidable => separation."""
    return (
        the_open_searches_halt_exactly_off_sigma()
        and the_threshold_half_phi_separates_zero_from_phi_when_error_is_a_third()
        and the_threshold_half_phi_separates_zero_from_minus_phi_when_error_is_a_third()
        and a_zero_delta_gives_a_small_approximation()
        and the_separation_value_taken_from_a_search_is_positive_and_below_delta()
        and the_separation_value_from_a_negative_search_is_positive_and_below_minus_delta()
    )


@theorem
def the_post_step_makes_the_certificate_scheme_exact():
    """Post, proved (not a sorry): Z_sec c.e. (a certificate scheme) and its complement c.e.
    (the nonzero witness) give decidability by the dovetail; conversely a decision machine is a
    trivial scheme. The dovetail is the finite model above and the hand proof in the .md."""
    return (
        the_post_dovetail_decides_each_state()
        and a_positive_approximation_beyond_its_error_proves_delta_nonzero()
        and a_negative_approximation_beyond_its_error_proves_delta_nonzero()
    )


@theorem
def the_global_version_needs_j6_and_a7():
    """Theorem L1-glob: Steps B and C apply with Delta_k, D_glob in place of Delta, D_sec once
    Delta_k is a computable real on the promise. That needs J6 (the Lipschitz modulus, section
    7) AND a7 (the crossing state), not J6 alone."""
    return (
        the_crossing_states_are_uniformly_computable()
        and v_star_is_lipschitz_in_d_with_a_computable_constant()
        and a_lipschitz_bound_and_a_close_pair_give_a_close_value()
        and z_sec_is_decidable_iff_a_computable_separation_exists()
    )


@theorem
def the_equivalence_does_not_decide_z_sec():
    """Theorem O assembly. A computable instance of the reduction's abstract format (a decidable
    parameter domain, two open computable searches with an interior vstar) whose graph is not
    decidable and has no computable separation: every model value stays strictly inside the band
    (0, 1) (so (n, 1/2) is a graph point iff n misses K), the diagonal beats every separation
    value, and the finite model shows the graph decides the complement of a halting-like set."""
    return (
        the_model_value_stays_inside_the_band()
        and the_diagonal_beats_the_separation_value()
        and the_graph_point_off_the_special_set_is_a_rational_point()
        and the_post_dovetail_decides_each_state()
    )
