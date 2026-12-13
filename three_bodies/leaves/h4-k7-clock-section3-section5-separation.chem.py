"""Scope of note 89 (2)/section 3 and section 5's general a-bound, relative to the (3)/(b')
core (leaf h4-k7-clock-section3-section5-separation).

This program checks scalar algebra only. It does NOT check which leaf uses which note-89
clause; that audit is by reading the leaves and is written out in the .md. What is checked:

  A. The constants 157 * 16 = 2512 and 8 * 2512 * 16 = 321536.

  B. Co-regionality at zero tide. Note 89 (2)'s conclusion is
     (|s0| + 29 lam)^2 < d (2 - (1 + 15 lam) d) and note 89 (3)'s conclusion is
     1 - sqrt(1 - |s0|^2) + 157 lam < d. At lam = 0 the two cut the spin at the SAME place:
     both reduce to s0^2 < d (2 - d), because d (2 - d) = 1 - (1 - d)^2. So (2) is the
     small-floor refinement of (3), not a different object at zero tide.

  C. Inapplicability. On the chain the hit distance is d = 1/a with 1/2 <= a <= 2, so
     d <= 1/2 holds if and only if a = 2. Hence (2)'s hypothesis d <= 1/2 fails on the whole
     chain range except the single slice a = 2.

  D. The floor clause is the only obstruction. At lam = 0, d = 3/4, s0 = 3/5,
     (2)'s conclusion s0^2 < d (2 - d) HOLDS (9/25 < 15/16) while its hypothesis d <= 1/2
     FAILS (3/4 > 1/2). The same datum is certified by (3) (1/5 < 3/4). So dropping the
     floor, (2) would certify there too; the floor clause alone excludes it.

  E. Section 3's e > 1 - rho d > .49 needs d <= 1/2: at rho = 1.015 it is .4925 at d = 1/2
     and .23875 at d = 3/4. So the section-3 clock cannot be reused when d > 1/2.

  F. Section 5's displayed periapsis inequality is (3) multiplied by a:
     a (1 - e0 + 157 lam) = a (1 - e0) + 2512 gamma a^4/R^3 with lam = 16 gamma a^3/R^3.

  G. (NEW, decisive) Strict incomparability of the two tests above zero tide. At d = 1/2,
     s0 = 4/5, lam = 1/1000, (2) certifies a hit ((829/1000)^2 < 597/800) while (3) does NOT
     (1 - 3/5 + 157/1000 = 557/1000 >= 1/2 = d); and at d = 3/4, s0 = 3/5, lam = 0, (3)
     certifies while (2)'s hypothesis fails (D). So neither sufficient condition implies the
     other, and a proof of the core (which uses only (3)) cannot substitute for (2): the
     separation is substantive, not a relabelling.

Joins by reading, not checked here: the enumeration of the chain and of the consumer set, the
absence of (2), section 3 and section 5's general bound from every leaf, and the fact that the
Strategy-2 lifted leaves use section 3's clock. No float is used; every number is an exact
rational or a polynomial identity.
"""

from chemlean import *

RHO = exact("1015/1000")  # upper bound on the inverse axis rho = 2/r - |u|^2, note 89 s.2


@theorem
def periapsis_constant_is_157_times_16():
    """157 * 16 = 2512."""
    return 157 * 16 == 2512


@theorem
def cubic_constant_is_8_times_2512_times_16():
    """8 * 2512 * 16 = 321536."""
    return 8 * 2512 * 16 == 321536


@theorem
def two_and_three_cut_at_the_same_place():
    """At zero tide, (2)'s conclusion and (3)'s conclusion are the same inequality.

    (2) at lam = 0 is s0^2 < d (2 - d); (3) at lam = 0 is 1 - sqrt(1 - s0^2) < d, which is
    sqrt(1 - s0^2) > 1 - d and (for d <= 1) squares to s0^2 < 1 - (1 - d)^2. The two agree
    because d (2 - d) = 1 - (1 - d)^2 for every d.
    """
    d = unknown("d")
    return show(d * (2 - d) == 1 - (1 - d) ** 2)


@theorem
def chain_floor_is_inverse_axis():
    """d = 1/a with 0 < a <= 2 gives d >= 1/2."""
    a = unknown("a")
    with given(a > 0, a <= 2):
        return show(2 * (1 / a) >= 1)


@theorem
def chain_floor_at_three_halves():
    """At a = 3/2 the chain's hit distance is d = 2/3 > 1/2, so (2)'s hypothesis fails."""
    return 1 / exact("3/2") == exact("2/3") and exact("2/3") > exact("1/2")


@theorem
def floor_half_meets_the_chain_only_at_axis_two():
    """On the chain, d = 1/a <= 1/2 and a <= 2 force a = 2 (given a > 0).

    d <= 1/2 is 2 <= a (multiply 1/a <= 1/2 by 2a > 0); with a <= 2 this is a = 2.
    """
    a, d = unknown("a"), unknown("d")
    with given(a > 0, a <= 2, a * d == 1, d <= 1 / 2):
        return show(a == 2)


@theorem
def the_floor_is_the_only_obstruction_at_three_quarters():
    """(2)'s conclusion holds at d = 3/4, s0 = 3/5; only its hypothesis d <= 1/2 fails.

    (2) at lam = 0: s0^2 = 9/25 < d (2 - d) = 15/16. (3) at lam = 0: 1 - sqrt(1 - s0^2) =
    1/5 < 3/4, and (4/5)^2 = 1 - (3/5)^2. The floor d = 3/4 > 1/2 fails. This is the datum
    where (3) certifies and (2) is inapplicable (witness for one half of G).
    """
    s0 = exact("3/5")
    d = exact("3/4")
    return (
        exact("4/5") ** 2 == 1 - s0**2
        and s0**2 < d * (2 - d)
        and 1 - exact("4/5") < d
        and d > exact("1/2")
    )


@theorem
def both_tests_apply_at_the_meeting_axis():
    """At a = 2 (d = 1/2, s0 = 0) both (2)'s and (3)'s conclusions hold at zero tide.

    (2): s0^2 = 0 < d (2 - d) = 3/4. (3): 1 - sqrt(1 - 0) = 0 < d = 1/2. The chain could have
    used (2) at this single slice, and does not need to.
    """
    d = exact("1/2")
    return 1 / exact("2") == d and d * (2 - d) == exact("3/4") and d > 0


@theorem
def section_three_holds_beyond_half_floor():
    """(3) at s0 = 3/5, lam = 0, d = 3/4 is 1/5 < 3/4, with d > 1/2."""
    s0 = exact("3/5")
    return (
        exact("4/5") ** 2 == 1 - s0**2
        and 1 - exact("4/5") == exact("1/5")
        and exact("1/5") < exact("3/4")
        and exact("3/4") > exact("1/2")
    )


@theorem
def section_three_needs_half_floor():
    """Section 3's e > 1 - rho d > .49 uses d <= 1/2; at d = 3/4 it is .23875 < .49."""
    return (
        1 - RHO * exact("1/2") == exact("4925/10000")
        and exact("4925/10000") > exact("49/100")
        and 1 - RHO * exact("3/4") == exact("23875/100000")
        and exact("23875/100000") < exact("49/100")
    )


@theorem
def section_five_inequality_is_section_three_times_a():
    """a (1 - e0 + 157 lam) = a (1 - e0) + 2512 gamma a^4/R^3 with lam = 16 gamma a^3/R^3.

    Note 89 section 5 writes p >= d_phys - 2512 gamma a^4/R^3. It is (3) times a; section 5's
    general a-bound is not used.
    """
    a, e0, g, R = (unknown(n) for n in ("a", "e0", "g", "R"))
    with given(a > 0, R > 0):
        lam = 16 * g * a**3 / R**3
        return show(a * (1 - e0 + 157 * lam) == a * (1 - e0) + 2512 * g * a**4 / R**3)


@theorem
def the_three_side_constant_exceeds_the_two_side_constant():
    """157 > 29: at equal data (3) is the stricter test, which is why (2) is not redundant."""
    return 157 > 29


@theorem
def two_certifies_where_three_fails_at_half_floor():
    """(G) At d = 1/2, s0 = 4/5, lam = 1/1000: (2) certifies a hit, (3) does not.

    (2): (4/5 + 29/1000)^2 = (829/1000)^2 = 687241/1000000 < (1/2)(2 - (1015/1000)(1/2))
         = 597/800 = 746250/1000000.
    (3): 1 - sqrt(1 - (4/5)^2) + 157/1000 = 1 - 3/5 + 157/1000 = 557/1000 >= 1/2 = d.
    So (3) fails at exactly the data (2) certifies, within (2)'s own floor range d <= 1/2.
    """
    s0 = exact("4/5")
    d = exact("1/2")
    lam = exact("1/1000")
    return (
        exact("3/5") ** 2 == 1 - s0**2
        and (s0 + 29 * lam) ** 2 == exact("687241/1000000")
        and d * (2 - (1 + 15 * lam) * d) == exact("597/800")
        and (s0 + 29 * lam) ** 2 < d * (2 - (1 + 15 * lam) * d)
        and 1 - exact("3/5") + 157 * lam == exact("557/1000")
        and 1 - exact("3/5") + 157 * lam >= d
    )
