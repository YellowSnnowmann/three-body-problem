"""Micro-obligation g0974, consumer R3G-06 under child r3-grid-approximation (parent R).

Exact hypotheses: R^C >= 2; Q >= R^C; |e| <= 1/(2 Q).
Exact conclusion: |e| < R^-C.
Single step: 1/(2 Q) <= 1/(2 R^C) < 1/R^C, since R^C > 0.

R^C is a single real number here, named R_C.  chemlean has no real power of an
unknown (the exponent of an unknown has to be a whole number), so R^C is carried
as the atom it is in the micro-obligation, exactly as the obligation and its
single step write it.  R^-C is the reciprocal 1/R^C, by the definition of a
negative power; the micro-obligation's own single step uses that same reading.

Joins made by reading, which no program here checks:

- None of proof.  R_C is only a name for the real number R^C, and R^-C = 1/R_C is
  the definition of a negative power, not a theorem about the grid.  Everything
  else is exact order arithmetic over the reals from the three antecedents.
- No `sorry`, no cited source, no A06 integral, no A15 trigonometry, no
  wave-integral composition, no float.
"""

from chemlean import *

# R^C as one real number. The antecedents below say it is at least 2.
R_C = unknown("R^C")
Q = unknown("Q")
e = unknown("e")


@theorem
def the_grid_error_half_bound_survives_the_larger_denominator():
    """Under Q >= R^C and R^C >= 2:  1/(2 Q) <= 1/(2 R^C).

    Q >= R^C > 0, so Q > 0 and reciprocals reverse the order: 1/Q <= 1/R^C.
    Halving both sides keeps the order.  This is the first inequality of the step.
    """
    with given(R_C >= 2, Q >= R_C):
        return show(1 / (2 * Q) <= 1 / (2 * R_C))


@theorem
def one_over_two_R_C_is_strictly_below_one_over_R_C():
    """Under R^C >= 2:  1/(2 R^C) < 1/R^C.

    R^C > 0, so dividing the true inequality 1/2 < 1 by R^C keeps it strict.
    This is the second inequality of the step.
    """
    with given(R_C >= 2):
        return show(1 / (2 * R_C) < 1 / R_C)


@theorem
def the_reciprocal_is_the_negative_power():
    """Under R^C >= 2:  R^-C, written (R^C)^-1, is 1/R^C.

    R^C > 0, so the negative power is the reciprocal.  This pins the reading of
    R^-C that the micro-obligation's one step uses.
    """
    with given(R_C >= 2):
        return show(R_C**-1 == 1 / R_C)


@theorem
def g0974():
    """Under R^C >= 2, Q >= R^C, |e| <= 1/(2 Q):  |e| < R^-C.

    |e| <= 1/(2 Q) <= 1/(2 R^C) < 1/R^C = (R^C)^-1 = R^-C, by the theorems
    above and the transitivity of <= and <.  This is the exact conclusion of
    g0974.
    """
    with given(R_C >= 2, Q >= R_C):  # noqa: SIM117 (the next one divides by Q)
        # Q > 0 is now known, so the third antecedent can be written.
        with given(abs(e) <= 1 / (2 * Q)):
            return show(abs(e) < R_C**-1) and show(abs(e) < 1 / R_C)
