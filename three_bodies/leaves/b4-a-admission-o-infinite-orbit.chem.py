"""Lemma b4-a-admission-o-infinite-orbit (second pass): the arithmetic behind the O admission test.

This is the program part of the leaf. The orbit statements (the admission criterion, the
Borel complexity of the oscillatory set, the certificate question) are real analysis and are
proved by hand in the `.md`. What this program checks, in exact arithmetic, is:

* clearing the denominators of two fractions, the `1 / (b q)` gap used by the Liouville test
  (`clearing_the_denominators_is_exact`, `a_zero_cross_difference_means_equal_fractions`,
  `distinct_fractions_are_far_apart`);
* that a matched level and a magnitude separation decide the level test from a finite
  approximation, in the shape of `c3-p2-s2-l1` `Steps B and C`
  (`a_magnitude_test_with_a_separation_decides_the_level_match`,
  `a_matched_level_gives_a_small_approximation`, `a_separation_below_the_gap_is_valid`);
* the nearest-pair gap identity of the energy: `E = T - c/r` gives `(T - E) r = c`, so a
  rational `E` forces a rational gap (`the_nearest_gap_is_recovered_from_the_energy`,
  `rational_energy_forces_a_rational_gap`);
* that the same gap, with `r^2 = D`, puts `T - E` in a quadratic field, `(T - E)^2 D = c^2`
  (`the_energy_lies_in_a_quadratic_field`);
* that matching a prescribed level pins the potential terms of a single-gap state,
  `c = (T - Ep) r`, and forces `c = 0` when the kinetic part already equals the level
  (`a_matched_level_forces_the_gap_terms`, `a_rational_level_with_no_potential_pins_c_to_zero`).

Named `sorry` (one): `a_nonzero_integer_has_square_at_least_one`, the discreteness of the
integers. It is NOT expressible in chemlean: the prover reasons in a real closed field, where
the statement is false (`m = 1/2` is nonzero with `m^2 = 1/4 < 1`) and `Z` is not definable (a
real closed field is o-minimal). It is a textbook fact, proved by hand in
`o7-rational-start-on-the-infinite-orbit.md` and in `b4-o-oscillatory-c7-arithmetic-membership`.

Joins made by reading (the program does not check them; they are listed in the `.md`): the
multiquadratic tower and the Galois fixed-field / square-free-independence condition
(`LEAF_B.md` F1); that note 143 gives no denominator rate for its rational approximants; that
`O` is `Pi-2` relative to the promise set and that `Pi-2` does not entail `not Sigma-1`
(`b4-o-oscillatory-c8-pi2-trichotomy.md`); Post's theorem (textbook). Sources: note 143,
`o1-rational-peak-obstruction.md`, `o7-rational-start-on-the-infinite-orbit.md`,
`b4-o-oscillatory-c8-pi2-trichotomy.md` (all in this repository, read). Nothing outside the
repository is used. A float run is used nowhere.
"""

from chemlean import *

a, b, p, q = (unknown(n, above=0) for n in ("a", "b", "p", "q"))
T, E, c = (unknown(n) for n in ("T", "E", "c"))
r = unknown("r", above=0)
D = unknown("D")


@theorem
def clearing_the_denominators_is_exact():
    """(a/b - p/q) (b q) = a q - b p exactly, for b, q nonzero."""
    with given(b > 0, q > 0, example=[a == 1, b == 2, p == 1, q == 3]):
        return show((a / b - p / q) * (b * q) == a * q - b * p)


@theorem
def a_zero_cross_difference_means_equal_fractions():
    """a q - b p = 0 gives a/b = p/q, for b, q nonzero (contrapositive: distinct)."""
    with given(b > 0, q > 0, a * q - b * p == 0, example=[a == 1, b == 2, p == 1, q == 2]):
        return show(a / b == p / q)


@theorem
def distinct_fractions_are_far_apart():
    """If the cleared integrality (a q - b p)^2 >= 1 holds then ((a/b - p/q)(b q))^2 >= 1."""
    with given(b > 0, q > 0, (a * q - b * p) ** 2 >= 1, example=[a == 1, b == 2, p == 1, q == 3]):
        return show(((a / b - p / q) * (b * q)) ** 2 >= 1)


@theorem
def a_nonzero_integer_has_square_at_least_one():
    """A nonzero whole number m has m^2 >= 1. The discreteness of Z; not expressible here."""
    return sorry("a nonzero whole number has square at least 1 (discreteness of the integers)")


@theorem
def the_nearest_gap_is_recovered_from_the_energy():
    """E = T - c/r and r nonzero give (T - E) r = c: the gap is a rational function of E."""
    with given(r > 0, T - c / r == E, example=[T == 1, c == 1, r == 2, E == 1 - 1 / 2]):
        return show((T - E) * r == c)


@theorem
def rational_energy_forces_a_rational_gap():
    """If (T - E) r = c with c nonzero and T - E nonzero then r = c / (T - E)."""
    with given(c > 0, T - E > 0, (T - E) * r == c, example=[T == 1, E == 1 / 2, c == 1, r == 2]):
        return show(r == c / (T - E))


@theorem
def the_energy_lies_in_a_quadratic_field():
    """E = T - c/r and r^2 = D give (T - E)^2 D = c^2: T - E is a root of D x^2 - c^2."""
    with given(
        r > 0, r**2 == D, T - c / r == E, example=[T == 1, c == 1, r == 2, D == 4, E == 1 - 1 / 2]
    ):
        return show(c**2 == (T - E) ** 2 * D)


@theorem
def a_matched_level_forces_the_gap_terms():
    """T - c/r == Ep and r > 0 give c == (T - Ep) r: matching a level fixes the potential terms."""
    ep = unknown("Ep")
    with given(r > 0, T - c / r == ep, example=[T == 1, c == 1, r == 2, ep == 1 - 1 / 2]):
        return show(c == (T - ep) * r)


@theorem
def a_rational_level_with_no_potential_pins_c_to_zero():
    """T == Ep and T - c/r == Ep with r > 0 give c == 0: a rational level kills the gap term."""
    ep = unknown("Ep")
    with given(r > 0, ep == T, T - c / r == ep, example=[T == 1, r == 2, c == 0, ep == 1]):
        return show(c == 0)


@theorem
def a_magnitude_test_with_a_separation_decides_the_level_match():
    """|Delta - A| <= phi/3 and Delta >= phi give A >= 2 phi/3 > phi/2: threshold phi/2 decides."""
    d, aa, ph = unknown("Delta"), unknown("A"), unknown("phi")
    with given(ph > 0, d - aa <= ph / 3, aa - d <= ph / 3, d >= ph):
        return show(aa >= 2 * ph / 3) and show(2 * ph / 3 > ph / 2)


@theorem
def a_matched_level_gives_a_small_approximation():
    """Delta = 0 and |Delta - A| <= phi/3 give A <= phi/3 < phi/2."""
    d, aa, ph = unknown("Delta"), unknown("A"), unknown("phi")
    with given(ph > 0, d == 0, d - aa <= ph / 3, aa - d <= ph / 3):
        return show(aa <= ph / 3) and show(aa >= 0 - ph / 3) and show(ph / 3 < ph / 2)


@theorem
def a_separation_below_the_gap_is_valid():
    """A search stopping at A > e gives phi := A - e > 0 and Delta >= phi: 'decide => separate'."""
    d, aa, e = unknown("Delta"), unknown("A"), unknown("e")
    with given(e >= 0, d - aa <= e, aa - d <= e, aa > e):
        phi = aa - e
        return show(phi > 0) and show(d >= phi)


@theorem
def the_whole_arithmetic_lemma():
    """Up to the one integrality join, the O admission arithmetic holds."""
    return (
        clearing_the_denominators_is_exact()
        and distinct_fractions_are_far_apart()
        and the_nearest_gap_is_recovered_from_the_energy()
        and the_energy_lies_in_a_quadratic_field()
        and a_matched_level_forces_the_gap_terms()
        and a_matched_level_gives_a_small_approximation()
        and a_magnitude_test_with_a_separation_decides_the_level_match()
        and a_nonzero_integer_has_square_at_least_one()
    )
