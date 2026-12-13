"""K3/K7 spin rate: s' = q x T, the differentiated angular momentum.

Proves the one elementary obligation named in the task: for the planar pair

    q = (q1, q2),  u = (u1, u2),  T = (T1, T2),  s = q1 u2 - q2 u1,

with the declared physical rates

    q_i' = u_i,          u_i' = -q_i / r^3 + T_i,          r = sqrt(q1^2 + q2^2) > 0,

the rate of s is

    s' = q1 T2 - q2 T1 = (q x T)_3,

the out-of-plane component of q x T.  The u x u term cancels and the two
-q q / r^3 terms cancel exactly.  The same is shown componentwise in space:

    s = (s1, s2, s3) = q x u,  s1 = q2 u3 - q3 u2,  s2 = q3 u1 - q1 u3,
    s3 = q1 u2 - q2 u1, with r = sqrt(q1^2 + q2^2 + q3^2),

gives s1' = (q x T)_1, s2' = (q x T)_2, s3' = (q x T)_3.

`change(formula, rates)` is chemlean's exact chain rule and `show` checks the
result as a rational identity, so each theorem is an exact derivative identity
under the declared rates.  The Kepler part `-q/r^3` and the root in `r` are
differentiated by the checker, not by hand; only the two cancellation groups
(u x u and q x q/r^3) are the content, and they cancel symbolically.

Every number is exact.  No float appears.  No `sorry`, no new rule, no axiom,
no claim weakened.

Joins by reading (the declared rates are the physics, not the calculus):
  * q' = u and u' = -q/r^3 + T are the leaf's own hypothesis H3' -- Newton's
    law in the pair frame, the same givens as K7-D01..D04.  This file checks
    the derivative identity conditional on those rates; it does not derive
    Newton's law from the three-body equations.
  * r > 0 is the collision-free hypothesis of the leaf.
  * The plane identity is the (q x T)_3 component of the space identity with
    q3 = u3 = T3 = 0; the two are checked independently below.  No other file
    is a premise.
"""

from chemlean import *

# --------------------------------------------------------- plane: s' = q x T


@theorem
def k3_plane_spin_rate_is_q_cross_T():
    """s = q1 u2 - q2 u1, q_i' = u_i, u_i' = -q_i/r^3 + T_i, r = |q| > 0.
    Then s' = q1 T2 - q2 T1.

    The q_i' u_j terms give u1 u2 - u2 u1 = 0 (u x u cancels); the Kepler terms
    give -q1 q2/r^3 + q2 q1/r^3 = 0; only q1 T2 - q2 T1 remains.
    """
    q1, q2, u1, u2, T1, T2 = (unknown(n) for n in ("q1", "q2", "u1", "u2", "T1", "T2"))
    with given(q1 * q1 + q2 * q2 > 0):
        r = sqrt(q1 * q1 + q2 * q2)
        s = q1 * u2 - q2 * u1
        rates = [(q1, u1), (q2, u2), (u1, -q1 / r**3 + T1), (u2, -q2 / r**3 + T2)]
        return show(change(s, rates) == q1 * T2 - q2 * T1)


# ------------------------------------------- space: s' = q x T, componentwise


@theorem
def k3_space_spin_rate_first_component():
    """s1 = q2 u3 - q3 u2, q_i' = u_i, u_i' = -q_i/r^3 + T_i, r = |q| > 0.
    Then s1' = q2 T3 - q3 T2 = (q x T)_1."""
    q1, q2, q3, u1, u2, u3, T1, T2, T3 = (
        unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3", "T1", "T2", "T3")
    )
    with given(q1 * q1 + q2 * q2 + q3 * q3 > 0):
        r = sqrt(q1 * q1 + q2 * q2 + q3 * q3)
        s1 = q2 * u3 - q3 * u2
        rates = [
            (q1, u1),
            (q2, u2),
            (q3, u3),
            (u1, -q1 / r**3 + T1),
            (u2, -q2 / r**3 + T2),
            (u3, -q3 / r**3 + T3),
        ]
        return show(change(s1, rates) == q2 * T3 - q3 * T2)


@theorem
def k3_space_spin_rate_second_component():
    """s2 = q3 u1 - q1 u3, same rates.  Then s2' = q3 T1 - q1 T3 = (q x T)_2."""
    q1, q2, q3, u1, u2, u3, T1, T2, T3 = (
        unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3", "T1", "T2", "T3")
    )
    with given(q1 * q1 + q2 * q2 + q3 * q3 > 0):
        r = sqrt(q1 * q1 + q2 * q2 + q3 * q3)
        s2 = q3 * u1 - q1 * u3
        rates = [
            (q1, u1),
            (q2, u2),
            (q3, u3),
            (u1, -q1 / r**3 + T1),
            (u2, -q2 / r**3 + T2),
            (u3, -q3 / r**3 + T3),
        ]
        return show(change(s2, rates) == q3 * T1 - q1 * T3)


@theorem
def k3_space_spin_rate_third_component():
    """s3 = q1 u2 - q2 u1, same rates.  Then s3' = q1 T2 - q2 T1 = (q x T)_3."""
    q1, q2, q3, u1, u2, u3, T1, T2, T3 = (
        unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3", "T1", "T2", "T3")
    )
    with given(q1 * q1 + q2 * q2 + q3 * q3 > 0):
        r = sqrt(q1 * q1 + q2 * q2 + q3 * q3)
        s3 = q1 * u2 - q2 * u1
        rates = [
            (q1, u1),
            (q2, u2),
            (q3, u3),
            (u1, -q1 / r**3 + T1),
            (u2, -q2 / r**3 + T2),
            (u3, -q3 / r**3 + T3),
        ]
        return show(change(s3, rates) == q1 * T2 - q2 * T1)


# Prints:
#
#     h5-mech-k3-k7-spin-rate: 4 exact derivative identities checked
#
@main
def main():
    print("h5-mech-k3-k7-spin-rate: 4 exact derivative identities checked")
