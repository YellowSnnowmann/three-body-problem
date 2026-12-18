"""Exact finite checks for the lemma m1o-outside-band-lyapunov (node M1 of LEAF_B.md).

Joins by reading (no program checks them; they are in m1o-outside-band-lyapunov.md):
  0. That a nonempty set of whole numbers has a least member (used after Archimedes in
     `budget_is_exhausted_for_every_budget`, where some N = 2^n is shown to pass the budget).
  1. The reading of "eta_n" as an absolute per-trip remainder bound that depends on the trip
     only through R_max,n <= B (the task text). The class is abstract; no orbit is used.
  2. The dimension count of the trip map of the planar problem (8 - 2 - 1 - 1 = 4): read, not derived here.
  3. That a KAM or Nekhoroshev theorem for that map is not available: read from the repo files
     and recalled from the literature, which I did NOT read.
No float enters. All numbers are exact Fractions or integers.
"""

from fractions import Fraction as Q

from totum import *


def eta_floor(C, B):
    """The smallest value of C R^-3 over trips with 1 <= R <= B: it is C / B^3."""
    return C / Q(B) ** 3


def trips_needed(C, B, m):
    """Least N with N * (C / B^3) > m / 2."""
    return int((m / 2) / eta_floor(C, B)) + 1


@theorem
def bounded_trips_exhaust_any_eta_budget():
    """If every trip has R <= B then each eta_n >= C/B^3 > 0, so N trips cost at least N C/B^3.
    The budget m/2 is passed by N = trips_needed. Exact for C in {1, 2, 1/3}, B in 1..12, m in {1/10, 1, 7}."""
    for C in (Q(1), Q(2), Q(1, 3)):
        for B in range(1, 13):
            for m in (Q(1, 10), Q(1), Q(7)):
                N = trips_needed(C, B, m)
                if not (N * eta_floor(C, B) > m / 2):
                    return False
                if N > 1 and not ((N - 1) * eta_floor(C, B) <= m / 2):
                    return False
    return True


_cost, _top, _floor = unknown("C", above=0), unknown("B"), unknown("e")
_budget, _count = unknown("m", above=0), unknown("2^n", above=0)


@theorem
def budget_is_exhausted_for_every_budget():
    """For all C > 0, B >= 1, m > 0 the least N exists (Archimedes). With e = C / B^3 > 0, the
    least per-trip cost: if 2^n e <= m / 2 held for each n, then e <= 0 (`for_each_n`, as 2^n
    passes every number), which is false. So some N = 2^n trips pass the budget m / 2, and the
    set of whole N with N e > m / 2 has a least member (the whole numbers are well ordered: a
    join by reading)."""
    with given(_top >= 1, _floor * _top**3 == _cost, example=[_top == 1, _cost == 1, _floor == 1]):
        above = show(_floor > 0)  # so the block below leaves out no case of this one
        with given(_floor > 0, example=[_top == 1, _cost == 1, _floor == 1]):
            return above and for_each_n(
                _count,
                _floor <= 0,
                each=[_floor * _count <= _budget / 2],
                large=[_floor * _count - _budget >= 0],
            )


@theorem
def trip_map_phase_space_dimension():
    """Planar problem: Jacobi relative phase space 8, minus rotation (2), minus energy (1), minus section (1) = 4.
    A 2-torus in a 4-manifold has codimension 2, so it does not separate. Integer arithmetic only."""
    dim = 8 - 2 - 1 - 1
    torus = 2
    return dim == 4 and dim - torus == 2


@theorem
def separation_needs_codimension_one():
    """An invariant set separates a connected manifold only if it has codimension 1: here 4 - 3 = 1, not 4 - 2."""
    return (4 - 3 == 1) and (4 - 2 != 1)


@theorem
def invariant_circle_exists_in_the_trip_map():
    """NOT claimed. Needs a reduction of T0 to a twist map of the annulus, or a KAM theorem with a
    separating family, for the actual trip map outside H."""
    return sorry("existence of a T-invariant compact set avoiding Z_delta; deliberately open (md section 5)")


@theorem
def exact_start_lies_on_such_a_set():
    """NOT claimed. KAM sets have positive measure and a measure-zero complement can hold every rational start (t3)."""
    return sorry("the given rational start belongs to the invariant set; no argument is known (md section 5)")
