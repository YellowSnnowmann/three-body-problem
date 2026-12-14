"""Micro-obligation g0219 for h16-action-coordinate-identity (see m2-g0219.md).

Exact hypotheses: Lip > 0, 0 < p <= 1, 0 <= dB, dB <= p**2 * (Lip * p**7).
Exact conclusion: dB / p**2 <= Lip * p**7 and Lip * p**7 <= Lip * p**2.
Single step: divide by p**2 > 0; p**5 <= 1 and Lip > 0 give the second inequality.

Joins made by reading: none.  Every step is exact algebra on the three unknowns, with
p**2 > 0 and p**5 <= 1 derived from 0 < p <= 1.  No source is used, no float is used,
and there is no integral (A06), trigonometry (A15) or composition with another leaf.
"""

from chemlean import *

Lip = unknown("Lip")
p = unknown("p")
dB = unknown("dB")


@theorem
def exponent_identities():
    """p**7 = p**2 * p**5, by the exponent laws."""
    return show(p**7 == p**2 * p**5)


@theorem
def square_of_p_is_positive():
    """From p > 0: p**2 > 0."""
    with given(p > 0):
        return show(p**2 > 0)


@theorem
def fifth_power_of_p_is_at_most_one():
    """From 0 < p <= 1: p**5 <= 1."""
    with given(p > 0, p <= 1):
        return show(p**5 <= 1)


@theorem
def Lip_times_p_squared_is_positive():
    """From Lip > 0 and p > 0: Lip * p**2 > 0."""
    with given(Lip > 0, p > 0):
        return show(Lip * p**2 > 0)


@theorem
def first_inequality():
    """From dB <= p**2 * (Lip * p**7) and p**2 > 0: dB / p**2 <= Lip * p**7."""
    with given(p > 0, dB <= p**2 * (Lip * p**7)):
        return show(dB / p**2 <= Lip * p**7, using=[p**2 > 0])


@theorem
def second_inequality():
    """From p**7 = p**2 * p**5, p**5 <= 1 and Lip * p**2 > 0: Lip * p**7 <= Lip * p**2."""
    with given(Lip > 0, p > 0, p <= 1):
        return show(
            Lip * p**7 <= Lip * p**2,
            using=[p**7 == p**2 * p**5, p**5 <= 1, Lip * p**2 > 0],
        )


@theorem
def g0219():
    """The micro-implication: the four stated hypotheses give both conclusions."""
    with given(Lip > 0, p > 0, p <= 1, dB >= 0, dB <= p**2 * (Lip * p**7)):
        return show(
            dB / p**2 <= Lip * p**7,
            using=[p**2 > 0],
        ) and show(
            Lip * p**7 <= Lip * p**2,
            using=[p**7 == p**2 * p**5, p**5 <= 1, Lip * p**2 > 0],
        )
