"""h5-mech-k3-k7-r-rate: the radial rate r' = (q.u)/r, derived, not declared.

The k3/K7 clock chain uses r' = y/r as a *declared* rate in several places
(h4-k7-clock-first-exit-gapfree `clock_rate_is_minus_two_u_dot_T` passes
`rates += [(r, s/r)]`; the h5-D09 chain lists `r' = y/r` as a rate).  That rate
was never derived from the definition r = |q|.  This leaf derives it:

  plane:  r = sqrt(q1^2 + q2^2), q1' = u1, q2' = u2  =>  r' = (q1 u1 + q2 u2)/r,
  space:  r = sqrt(q1^2 + q2^2 + q3^2), q_i' = u_i  =>  r' = (q.u)/r,

with y = q.u.  Both are exact chain-rule identities: `change(r, rates)` applies
the trusted root rule (sqrt(p))' = p'/(2 sqrt(p)) and the checker compares the
result with y/r as a rational identity.  Nothing is declared here that was not
already the hypothesis q_i' = u_i.

Every number is exact.  No float appears.  No `sorry`, no new rule, no claim bent.

Joins by reading:
  * None beyond the stated hypothesis.  The obligation is exactly "if q_i' = u_i
    and r = |q|, then r' = q.u/r"; both sides are formulas in the same unknowns,
    so the whole implication is one derivative identity and is checked outright.
  * r > 0 is the hypothesis that q is not the origin; it is needed because the
    root rule and the division by r both require the root to have a value.
"""

from chemlean import *

# ---------------------------------------------------------------- plane (q in R^2)


@theorem
def plane_radial_rate_is_y_over_r():
    """r = sqrt(q1^2 + q2^2), q1' = u1, q2' = u2  =>  r' = (q1 u1 + q2 u2)/r.

    `change(r, rates)` is the exact chain rule with sqrt(q1^2+q2^2) as the root
    of q1^2+q2^2: the root rule gives (2 q1 u1 + 2 q2 u2)/(2 r), and that is
    (q1 u1 + q2 u2)/r.  The `show` checks this as a rational identity.
    """
    q1, q2, u1, u2 = (unknown(n) for n in ("q1", "q2", "u1", "u2"))
    with given(q1 * q1 + q2 * q2 > 0):
        r = sqrt(q1 * q1 + q2 * q2)
        y = q1 * u1 + q2 * u2
        rates = [(q1, u1), (q2, u2)]
        return show(change(r, rates) == y / r)


# ---------------------------------------------------------------- space (q in R^3)


@theorem
def space_radial_rate_is_y_over_r():
    """r = sqrt(q1^2 + q2^2 + q3^2), q_i' = u_i  =>  r' = (q1 u1 + q2 u2 + q3 u3)/r.

    The same root rule in three components.  `y = q.u` is exactly
    q1 u1 + q2 u2 + q3 u3, so this is the space version the K7 clock uses.
    """
    q1, q2, q3, u1, u2, u3 = (unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3"))
    with given(q1 * q1 + q2 * q2 + q3 * q3 > 0):
        r = sqrt(q1 * q1 + q2 * q2 + q3 * q3)
        y = q1 * u1 + q2 * u2 + q3 * u3
        rates = [(q1, u1), (q2, u2), (q3, u3)]
        return show(change(r, rates) == y / r)


# ------------------------------------------------- the root rule itself, named


@theorem
def root_rule_gives_the_radial_rate():
    """sqrt(p)' = p'/(2 sqrt(p)) and p = q1^2+q2^2 with p' = 2(q1 u1+q2 u2).

    This states the intermediate step by itself: the checker's root rule applied
    to the square, with p' written out, is exactly the numerator over twice r.
    """
    q1, q2, u1, u2 = (unknown(n) for n in ("q1", "q2", "u1", "u2"))
    p, r = unknown("p"), unknown("r")
    with given(
        p == q1 * q1 + q2 * q2,
        r * r == p,
        r > 0,
        example=[q1 == 2, q2 == 0, u1 == 1, u2 == 0, p == 4, r == 2],
    ):
        pp = change(q1 * q1 + q2 * q2, [(q1, u1), (q2, u2)])
        return show(pp / (2 * r) == (q1 * u1 + q2 * u2) / r)


# Prints:
#
#     h5-mech-k3-k7-r-rate: r' = (q.u)/r derived in the plane and in space
#
@main
def main():
    print("h5-mech-k3-k7-r-rate: r' = (q.u)/r derived in the plane and in space")
