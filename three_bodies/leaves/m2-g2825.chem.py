"""Micro-obligation g2825 for child s1-escape-and-return-endpoint-hypotheses (consumer SH-09).

Canonical micro-obligation g2825, serving the child `s1-escape-and-return-endpoint-hypotheses`
(parent S1, LEAF_B row S1, ledger D7) and its consumer SH-09.  Exact hypotheses:

    kappa > 0,  a > 0,  d > 0,  j >= 0,  s2 = kappa*a*(1 - e^2),  s2 >= kappa*d + j.

Exact conclusion:

    1 - e^2 >= d / a.

Single step, as recorded in the micro-obligation: from s2 = kappa*a*(1 - e^2) and
s2 >= kappa*d + j, the chain

    kappa*a*(1 - e^2) = s2 >= kappa*d + j >= kappa*d

gives kappa*a*(1 - e^2) >= kappa*d; dividing by kappa*a > 0 (both factors above zero)
gives 1 - e^2 >= d / a.

What this program checks, exactly, under the stated assumptions:
  * `g2825`: under the antecedents above, the implication 1 - e^2 >= d / a.
  * `g2825_with_the_antecedents_in_the_domains`: the same implication with kappa, a, d
    carried as domain bounds (above=0) and j >= 0 in the given.  Same claim, cross-check
    of the encoding only.

What this program does NOT claim:
  * It does not derive s2 = kappa*a*(1 - e^2) from Kepler dynamics; that definition is an
    antecedent of the micro-implication, and is written as the exact expression here.
  * No `sorry`, no hand join, no cited source, no A06 integral, no A15 trigonometry, no
    wave-integral composition, no float.  Every quantity is a real unknown.

Joins made by reading (no program checks them): none.  The antecedents are exactly the six
listed above; no case is split off, weakened, or dropped.
"""

from chemlean import *


@theorem
def g2825():
    """kappa > 0, a > 0, d > 0, j >= 0, s2 = kappa*a*(1-e^2), s2 >= kappa*d + j
    ==> 1 - e^2 >= d / a.

    With s2 = kappa*a*(1-e^2) put in for s2, the second given reads
    kappa*a*(1-e^2) >= kappa*d + j.  Since j >= 0, the right side is at least kappa*d, so
    kappa*a*(1-e^2) >= kappa*d.  Both kappa and a are above zero, so their product is above
    zero, and dividing the inequality by it gives 1 - e^2 >= d / a.
    """
    kappa, a, d, e, j = [unknown(n) for n in ("kappa", "a", "d", "e", "j")]
    with given(kappa > 0, a > 0, d > 0, j >= 0):
        s2 = kappa * a * (1 - e**2)
        with given(s2 >= kappa * d + j):
            return show(1 - e**2 >= d / a)


@theorem
def g2825_with_the_antecedents_in_the_domains():
    """The same implication, with the positivity of kappa, a, d in the unknown domains.

    This is a cross-check on the encoding, not a different or weaker claim: kappa, a, d are
    declared above 0, and j >= 0, s2 = kappa*a*(1-e^2) and s2 >= kappa*d + j are the same
    antecedents as in `g2825`.
    """
    kappa = unknown("kappa", above=0)
    a = unknown("a", above=0)
    d = unknown("d", above=0)
    e = unknown("e")
    j = unknown("j")
    with given(j >= 0):
        s2 = kappa * a * (1 - e**2)
        with given(s2 >= kappa * d + j):
            return show(1 - e**2 >= d / a)
