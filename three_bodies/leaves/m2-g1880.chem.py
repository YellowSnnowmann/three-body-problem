"""Leaf m2-g1880: the Lagrange-Jacobi substitution Ipp = 4 E + 2 U, E = T - U.

Canonical micro-obligation g1880 for the consumer `S2CT-01` of child
`s2-compact-tail-omega-limit` under parent S2 (the infinite compact tail and its omega-limit
set).  The ledger row is `three_bodies/leaves/m1-extract-s2-compact-tail-omega-limit.md`,
section S2CT-01, and the shard ledger at gid = g1880.

Exact hypotheses (exactly the antecedents of the micro-implication):

    Ipp = 4*E + 2*U;  E = T - U.

Exact conclusion:

    2*T = Ipp - 2*E.

Single step: substitute E and expand; both sides have one normal form (Lagrange-Jacobi
substitution, section 3).

Joins made by reading (no program checks them): none.  The physical meaning of Ipp, E, T and U
(the second derivative of the moment of inertia, the total energy, and the kinetic and potential
energies) is a read identification and is not used here; this file checks only the scalar
identity.  No source is cited, no float is used, there is no definite integral (A06), no
trigonometry (A15), no wave-integral composition, and no dependency on another leaf.  The
desired conclusion `2*T = Ipp - 2*E` is not an antecedent: the only givens are the two stated
equalities.  No `sorry`.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: four real unknowns and the two equations.
Ipp = unknown("Ipp")
E = unknown("E")
T = unknown("T")
U = unknown("U")


@theorem
def substituting_E_into_Ipp_gives_one_normal_form():
    """Ipp = 4 E + 2 U and E = T - U give Ipp = 4 T - 2 U.

    Substitute E = T - U into Ipp = 4 E + 2 U and expand: 4 (T - U) + 2 U = 4 T - 2 U.  This is
    the single normal form of the left-hand combination, and it is what the final identity is
    read off from.
    """
    with given(Ipp == 4 * E + 2 * U, E == T - U):
        return show(Ipp == 4 * T - 2 * U)


@theorem
def g1880():
    """The full micro-implication: the two antecedents give 2 T = Ipp - 2 E.

    Substitute E = T - U into the right-hand side and expand: Ipp - 2 E = (4 E + 2 U) - 2 E =
    2 E + 2 U = 2 (T - U) + 2 U = 2 T.  Both sides reduce to the same normal form, so the
    equality holds by exact rational algebra, for every choice of the four unknowns.
    """
    with given(Ipp == 4 * E + 2 * U, E == T - U):
        return show(2 * T == Ipp - 2 * E)  # noqa: SIM300 (the obligation's own orientation)


@main
def run():
    print("m2-g1880: Lagrange-Jacobi substitution Ipp = 4 E + 2 U, E = T - U; checked.")
