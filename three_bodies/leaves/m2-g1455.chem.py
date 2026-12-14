"""Micro-obligation g1455 for consumers H77R-10 (h77-degenerate-apsidal-cases) and
H77-31 (H77, "handle exact outer apsides for separated spin projections", under parent H7).

The exact claim (m1-extract-h77-degenerate-apsidal-cases.md, row H77R-10; the same row is
m1-extract-h77.md, row H77-31):

    H: K > 0;  T > 0;  rho > 0;  rho * T * (K - T/2) = 0.
    C: T = 2 * K.
    Step: rho * T > 0 forces K - T/2 = 0; multiply by 2.

Those four hypotheses are exactly the antecedents of the micro-implication, no more and no
fewer; the conclusion is exactly its conclusion.  No desired conclusion is among the givens:
neither T = 2*K nor K - T/2 = 0 is assumed.

JOINS MADE BY READING: none.  Every step is carried out by chemlean's existing proof rules:
rho > 0 and T > 0 are multiplied to give rho * T > 0; that nonzero product and the given
rho * T * (K - T/2) = 0 give K - T/2 = 0; multiplying by 2 gives T = 2*K.  The program names
the two intermediate facts in `using=[...]`, so the prover checks each of them from the givens
before it uses them.  No `sorry`, no hand join, no cited source used as a step, no A06/A15 or
wave-integral composition, no float, no weakening, and no case is dropped.

Sources: m1-extract-h77-degenerate-apsidal-cases.md row H77R-10 and m1-extract-h77.md row
H77-31 (read; they state these exact hypotheses, conclusion and step).  The child program
h77-degenerate-apsidal-cases.chem.py contains the same implication as
`apsidal_binding_vanishes_only_at_zero_or_parabolic_speed` (read, not used as a step: this
file re-derives it from the givens).  No outside paper.
"""

from chemlean import *


@theorem
def g1455_zero_binding_forces_twice_the_energy():
    """H77R-10 / H77-31: K > 0, T > 0, rho > 0 and rho*T*(K - T/2) = 0 give T = 2*K.

    The two inner facts are shown first from the same givens and then used, so the single
    cancellation step and the final multiplication by 2 are both checked:
      (i)  rho*T > 0, as the product of the two positive givens rho > 0 and T > 0;
      (ii) K - T/2 = 0, as the nonzero factor rho*T multiplies K - T/2 to the given zero.
    Multiplying (ii) by 2 gives T = 2*K.
    """
    K, T, rho = (unknown(s) for s in ("K", "T", "rho"))
    with given(K > 0, T > 0, rho > 0, rho * T * (K - T / 2) == 0):
        return show(
            T == 2 * K,
            using=[rho * T > 0, K - T / 2 == 0],
        )
