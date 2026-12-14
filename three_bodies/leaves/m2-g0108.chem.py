"""Micro-obligation g0108: the big-stable-node envelope bound, row HMS-09.

Consumer `h5-hyperbolic-max-step`, row HMS-09 of
three_bodies/leaves/m1-extract-h5-hyperbolic-max-step.md.  The ledger entry for this shard is
undefined; the row is quoted in the `.md`.

Exact hypotheses:
    c > 1;  r0 > 0;  Mj >= 0;  M0 >= c^j*Mj;  M0 <= r0.
Exact conclusion:
    Mj <= r0*c^(-j).
Single step:
    Mj <= M0*c^(-j);  substitute M0 <= r0.

How the integer power is written.  Chemlean's `Unknown.__pow__` takes only a literal whole
number as an exponent, and `exp`/`log` of an unknown are not in the language.  The positive
power c^j is therefore carried as the named positive real `P = unknown("c^j", above=0)`; its
positivity is the notation's own positivity, not an antecedent of the row, and is checked for
every whole j by the running-product induction below.  With P = c^j the conclusion's factor
c^(-j) is 1/P, so the exact conclusion is `Mj <= r0 / P`.  The identification of P with c^j is
the definition of the integer power, as in m2-g0410 and m2-g0647; it is not an imported fact.

The main theorem `g0108` has exactly the five row antecedents as its `given`; `--evidence`
reports it resting on exactly those five.  The algebra of the single step is split into the
two links `the_given_divided_by_the_positive_power` and
`the_upper_bound_survives_the_positive_reciprocal`.

JOINS MADE BY READING (no program checks them): the one identification P = c^j, i.e. reading
the named positive c^j as the value of the running product R after j steps.  This is the
definition of the integer power, not a join between two proved claims.  Everything else is
exact real algebra or an induction checked by chemlean.  No source supplies a bound, no float
is used, there is no A06 (definite integral), no A15 (trigonometry), no wave-integral
composition, and no `sorry`.
"""

from chemlean import *

# The four row quantities.  c, r0, Mj and M0 are plain reals; each bound on them is a `given`
# of `g0108`, so the explicit antecedents stay exactly the row's.
c = unknown("c")
r0 = unknown("r0")
Mj = unknown("Mj")
M0 = unknown("M0")

# P = c^j, the positive power.  `above=0` records the positivity of the power, which the row
# does not list because it is a property of the notation c^j for c > 1 and whole j >= 0.  It is
# machine-checked for every whole j by the running-product induction below.
P = unknown("c^j", above=0)


@theorem
def the_power_is_positive_and_its_reciprocal_inverts_it():
    """For every whole j >= 0: c^j > 0, c^j >= 1, c^(-j) > 0, c^(-j) <= 1, c^j*c^(-j) = 1.

    The running power R starts at R = 1 = c^0 and one step makes R' = R*c, so R = c^k after k
    steps.  The running reciprocal S starts at S = 1 = c^0 and one step makes S' = S/c, so
    S = c^(-k).  Each kept claim holds at the start and is kept by one step:

        R > 0, R >= 1:  1 > 0 and 1 >= 1; R*c > 0 and R*c >= R >= 1 because c > 1;
        S > 0, S <= 1:  1 > 0 and 1 <= 1; S/c > 0 and S/c <= S <= 1 because c > 1;
        R*S = 1:        1*1 = 1;  (R*c)*(S/c) = R*S = 1.

    `repeats` is proof by induction over the number of steps, so these hold for every whole
    k >= 0, in particular for k = j.  This machine-checks the positivity carried by the name
    `c^j` and the exponent law c^j*c^(-j) = 1.
    """
    R = unknown("R")
    S = unknown("S")
    with given(c > 1):
        return repeats(
            [(R, R * c), (S, S / c)],
            start=[(R, 1), (S, 1)],
            keeps=[R > 0, R >= 1, S > 0, S <= 1, R * S == 1],
        )


@theorem
def the_recurrence_reproduces_the_literal_powers():
    """A cross-check on the encoding, not a different claim.

    With R_0 = 1 and R_{k+1} = R_k*c, the first running products are R_1 = c, R_2 = c^2,
    R_3 = c^3.  This shows the recurrence and chemlean's `**` agree wherever both can be
    written, so reading R_k as c^k is the definition of the power.
    """
    R0 = 1
    R1 = R0 * c
    R2 = R1 * c
    R3 = R2 * c
    with given(c > 1):
        return show(c**1 == R1) and show(c**2 == R2) and show(c**3 == R3) and show(R1 > 0)


@theorem
def the_given_divided_by_the_positive_power():
    """M0 >= P*Mj and P > 0 give Mj <= M0/P: divide the order by the positive P.

    This is the first half of the single step, `Mj <= M0*c^(-j)` with P = c^j.  It holds for
    every real Mj, of either sign; the row's Mj >= 0 is not needed here and is carried in
    `g0108` because the row states it.
    """
    with given(M0 >= P * Mj):  # noqa: SIM300 (as the row states it)
        return show(Mj <= M0 / P)


@theorem
def the_upper_bound_survives_the_positive_reciprocal():
    """M0 <= r0 and P > 0 give M0/P <= r0/P: multiply the order by the positive 1/P.

    This is the substitution half of the single step, `M0 <= r0` after dividing by c^j.
    """
    with given(M0 <= r0):  # noqa: SIM300 (as the row states it)
        return show(M0 / P <= r0 / P)  # noqa: SIM300 (as the row states it)


@theorem
def g0108():
    """c > 1, r0 > 0, Mj >= 0, M0 >= c^j*Mj, M0 <= r0  ==>  Mj <= r0*c^(-j).

    With P = c^j > 0 (the notation's positivity, proved for every whole j by
    `the_power_is_positive_and_its_reciprocal_inverts_it`), the given M0 >= P*Mj divided by
    P is Mj <= M0/P, and M0 <= r0 divided by P is M0/P <= r0/P.  Together,
    Mj <= r0/P = r0*c^(-j).  The `given` list is exactly the five row antecedents; c > 1 is
    what makes P positive, and r0 > 0 and Mj >= 0 are carried as the row states them.  Every
    whole j >= 0 is covered, including j = 0; no case is split off or dropped.
    """
    with given(c > 1, r0 > 0, Mj >= 0, M0 >= P * Mj, M0 <= r0):  # noqa: SIM300 (as stated)
        return show(
            Mj <= r0 / P,
            using=[
                the_given_divided_by_the_positive_power(),
                the_upper_bound_survives_the_positive_reciprocal(),
            ],
        )


@theorem
def the_first_literal_cases_agree_with_the_encoded_bound():
    """j = 0, 1, 2, 3 written with literal powers: the row holds exactly as stated.

    For each literal whole j the antecedent `M0 >= c**j*Mj` and the conclusion
    `Mj <= r0*c**(-j)` are written with chemlean's `**`, so this checks that the encoded bound
    r0/P agrees with the row at the first few exponents.  It is evidence for the encoding, not
    a separate claim; the general statement is `g0108`.
    """
    with given(c > 1, r0 > 0, Mj >= 0):
        with given(M0 >= c**0 * Mj, M0 <= r0):  # noqa: SIM300 (as the row states it)
            case0 = show(Mj <= r0 * c**0)
        with given(M0 >= c**1 * Mj, M0 <= r0):  # noqa: SIM300 (as the row states it)
            case1 = show(Mj <= r0 * c ** (-1))
        with given(M0 >= c**2 * Mj, M0 <= r0):  # noqa: SIM300 (as the row states it)
            case2 = show(Mj <= r0 * c ** (-2))
        with given(M0 >= c**3 * Mj, M0 <= r0):  # noqa: SIM300 (as the row states it)
            case3 = show(Mj <= r0 * c ** (-3))
        return case0 and case1 and case2 and case3
