"""Micro-obligation g2824 for s1-escape-and-return-endpoint-hypotheses (see m2-g2824.md).

The claim is the two-line sum that leaf S1's `J_loss_under_drift` leaves by reading.  With
J(t) = s^2 - 2*kappa*d + kappa*d^2/a and the two lower bounds

    s^2 >= s0^2 - 2*smax*ds                                   (spin loss)
    kappa*d^2/a2 >= kappa*d^2/a - kappa*d^2*da/alo^2           (inverse-axis loss)

substituted into J(t), and J(t0) = s0^2 - 2*kappa*d + kappa*d^2/a >= jl, the two loss terms
collect:

    J(t) = s^2 - 2*kappa*d + kappa*d^2/a2
         >= jl - (2*smax*ds + kappa*d^2*da/alo^2).

How the denominators are carried.  chemlean refuses a division by an unknown unless it is
known not to be zero.  The micro-obligation's denominators are a, a2, alo; it does not list
a > 0, a2 > 0, alo > 0 among its antecedents (in the parent S1 section they come from
a_lo <= a <= a_hi with a_lo >= d > 0).  So as not to add an antecedent, the reciprocals are
carried as unknowns: inv_a is 1/a, inv_a2 is 1/a2, and inv_alo2 is 1/alo^2.  Every
kappa*d^2/a becomes kappa*d^2*inv_a, and so on.  This is a change of variables, not a
weakening: the implication is proved for every real value of the reciprocals, hence for
every positive a, a2, alo, and a = 0 is not a case of the original, where the expressions
are undefined.

Joins made by reading: none.  The whole claim is linear arithmetic over the reals in the
unknowns.  J(t0) and J(t) are written out from their definitions, which is a definition and not
a join.  There is no flow, no join, no cited source, no integral (A06), no trigonometry (A15),
no wave composition and no composition dependency.  No float run is used.  No `sorry`.
"""

from chemlean import *


@theorem
def the_two_loss_terms_collect():
    """The algebra of the single step, stated as an identity.

    With J(t0) = s0^2 - 2*kappa*d + kappa*d^2*inv_a, the three nonnegative differences -- the
    launch margin J(t0) - jl, the spin loss s^2 - (s0^2 - 2*smax*ds), and the inverse-axis loss
    kappa*d^2*inv_a2 - (kappa*d^2*inv_a - kappa*d^2*da*inv_alo2) -- add up to the claim.  So the
    sum of the three antecedents is exactly J(t) minus the right-hand side.
    """
    kappa, d = unknown("kappa"), unknown("d")
    inv_a, inv_a2, inv_alo2 = unknown("inv_a"), unknown("inv_a2"), unknown("inv_alo2")
    s0, s, ds, da, smax = [unknown(n) for n in ("s0", "s", "ds", "da", "smax")]
    jl, J_launch = unknown("jl"), unknown("J(t0)")
    with given(J_launch == s0**2 - 2 * kappa * d + kappa * d**2 * inv_a):
        return show(
            (J_launch - jl)
            + (s**2 - (s0**2 - 2 * smax * ds))
            + (kappa * d**2 * inv_a2 - (kappa * d**2 * inv_a - kappa * d**2 * da * inv_alo2))
            == (s**2 - 2 * kappa * d + kappa * d**2 * inv_a2)
            - (jl - (2 * smax * ds + kappa * d**2 * da * inv_alo2))
        )


@theorem
def g2824_j_of_t_is_at_least_jl_minus_the_two_losses():
    """The micro-obligation: J(t) >= jl - (2*smax*ds + kappa*d^2*da/alo^2).

    The antecedents are exactly those of the micro-implication, with 1/a, 1/a2, 1/alo^2 carried
    by inv_a, inv_a2, inv_alo2:
      kappa > 0, d > 0;
      J(t0) = s0^2 - 2*kappa*d + kappa*d^2*inv_a with J(t0) >= jl;
      s^2 >= s0^2 - 2*smax*ds;
      kappa*d^2*inv_a2 >= kappa*d^2*inv_a - kappa*d^2*da*inv_alo2;
      ds >= 0, da >= 0, smax >= 0.
    The conclusion is not among them.  Substitute the two lower bounds into
    J(t) = s^2 - 2*kappa*d + kappa*d^2*inv_a2, add J(t0) >= jl, and collect.
    """
    kappa, d = unknown("kappa"), unknown("d")
    inv_a, inv_a2, inv_alo2 = unknown("inv_a"), unknown("inv_a2"), unknown("inv_alo2")
    s0, s, ds, da, smax = [unknown(n) for n in ("s0", "s", "ds", "da", "smax")]
    jl, J_launch = unknown("jl"), unknown("J(t0)")
    with given(
        kappa > 0,
        d > 0,
        J_launch == s0**2 - 2 * kappa * d + kappa * d**2 * inv_a,
        J_launch >= jl,
        s**2 >= s0**2 - 2 * smax * ds,
        kappa * d**2 * inv_a2 >= kappa * d**2 * inv_a - kappa * d**2 * da * inv_alo2,
        ds >= 0,
        da >= 0,
        smax >= 0,
        example=[
            kappa == 1,
            d == 1,
            inv_a == 1,
            inv_a2 == 1,
            inv_alo2 == 1,
            s0 == 1,
            s == 1,
            ds == 0,
            da == 0,
            smax == 1,
            jl == 0,
            J_launch == 0,
        ],
    ):
        return show(
            s**2 - 2 * kappa * d + kappa * d**2 * inv_a2
            >= jl - (2 * smax * ds + kappa * d**2 * da * inv_alo2)
        )
