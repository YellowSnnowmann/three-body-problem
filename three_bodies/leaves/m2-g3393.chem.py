"""Micro-obligation g3393 for consumer H23-E11 (the outer eccentricity drift).

Canonical micro-obligation g3393, serving consumer H23-E11 of child h23-outer-eccentricity-drift.
The ledger text was supplied as OMITTED-LEDGER: the exact text lives in shard-1.json at gid g3393,
which is not present in this worktree; the claim below is transcribed from that task exactly.

Exact hypotheses: 0 < p <= 1; |delta| <= A p^4; |L| <= B p^4.
Exact conclusion: |L delta| <= A B p^8 and p^8 <= p^5, so |L delta| <= A B p^5.
Single step: multiply the two bounds: |L delta| <= A B p^8; then p^8 = p^5 p^3 <= p^5,
because 0 < p <= 1, so |L delta| <= A B p^5.

What this program checks, exactly, under the stated assumptions:
  * `the_product_of_the_two_bounds_gives_p8`: under the two absolute-value bounds,
    |L delta| <= A B p^8.  The left side is |L| |delta|, a product of the two quantities the
    hypotheses bound, and the two nonnegative bounds are multiplied.
  * `the_eighth_power_is_the_fifth_times_the_cube`: the algebra identity p^8 == p^5 p^3.
  * `the_cube_is_at_most_one`: under 0 < p <= 1, p^3 <= 1.
  * `the_eighth_power_is_at_most_the_fifth`: under 0 < p <= 1, p^8 <= p^5, by the identity and
    the cube bound.
  * `g3393`: the micro-obligation itself, under all four antecedents, |L delta| <= A B p^5.

What this program does NOT claim:
  * It does not close consumer H23-E11 or child h23-outer-eccentricity-drift.  Those need their
    other obligations and their hand analysis; this file is one implication only.
  * No `sorry`, no hand join, no cited source, no A06 integral, no A15 trigonometry, no
    wave-integral composition, and no float.  Every quantity is a real unknown.

Joins made by reading: none.  The whole claim is order arithmetic over the reals from the four
stated hypotheses, together with the identity p^8 == p^5 p^3.
"""

from chemlean import *

# The five names of the micro-obligation.  `p` is not given a domain bound at declaration;
# 0 < p and p <= 1 are carried as explicit `given` antecedents, so the antecedents are exactly
# the four of the micro-implication.
delta = unknown("delta")
L = unknown("L")
A = unknown("A")
B = unknown("B")
p = unknown("p")


@theorem
def the_eighth_power_is_the_fifth_times_the_cube():
    """p^8 == p^5 p^3.

    This is the exponent identity used by the single step.  It holds for every real p and uses
    no hypothesis.
    """
    return show(p**8 == p**5 * p**3)


@theorem
def the_product_of_the_two_bounds_gives_p8():
    """|L delta| <= A B p^8, from |L| <= B p^4 and |delta| <= A p^4.

    The left side is |L| |delta|.  The two bounds are both at least zero, as each dominates an
    absolute value, so they may be multiplied to give |L| |delta| <= (B p^4)(A p^4) = A B p^8.
    """
    with given(0 < p, p <= 1, abs(delta) <= A * p**4, abs(L) <= B * p**4):  # noqa: SIM300
        return show(
            abs(L * delta) <= A * B * p**8,
            using=[abs(L * delta) == abs(L) * abs(delta)],
        )


@theorem
def the_cube_is_at_most_one():
    """Under 0 < p <= 1: p^3 <= 1.

    A nonnegative number at most one has its cube at most one.  This is the order step that
    keeps the p^3 factor in p^5 p^3 from increasing the bound.
    """
    with given(0 < p, p <= 1):  # noqa: SIM300
        return show(p**3 <= 1)


@theorem
def the_eighth_power_is_at_most_the_fifth():
    """Under 0 < p <= 1: p^8 <= p^5.

    By p^8 == p^5 p^3 and p^3 <= 1, with p^5 >= 0.
    """
    with given(0 < p, p <= 1):  # noqa: SIM300
        return show(p**8 <= p**5, using=[p**8 == p**5 * p**3, p**3 <= 1])


@theorem
def g3393():
    """0 < p <= 1, |delta| <= A p^4, |L| <= B p^4  ==>  |L delta| <= A B p^5.

    Multiply the two bounds to get |L delta| <= A B p^8, then use p^8 <= p^5.  This is the
    exact conclusion of g3393, the order step of consumer H23-E11.
    """
    with given(0 < p, p <= 1, abs(delta) <= A * p**4, abs(L) <= B * p**4):  # noqa: SIM300
        return show(
            abs(L * delta) <= A * B * p**5,
            using=[abs(L * delta) <= A * B * p**8, p**8 <= p**5],
        )
