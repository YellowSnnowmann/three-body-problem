"""Leaf b4-x-integration-source-halting: the halting-reduction sorries, re-audited.

Group x-integration of the non-H fleet. Inventory residual x-integration-r92 (notes 23-26
and 39). This leaf re-audits the six `sorry`s of the lemma t3-rational-halting-reduction
after reading notes 23, 24, 25, 26, 27 and 39 in full, and records the note-39 `2^171` Lam
constant as a witness of computability, not of use.

What this pass changes from the first pass (which only stated the six):
  * `count_upper_bound` is DISCHARGED, in the order form the notes need: the number of
    admissible children per symbol is at most 2 (eps u)^(-3/2). The integer count is one
    named hand join (J-band, distinct integers in a band); the band endpoint facts and the
    arithmetic are exact theorems here.
  * `alekseev_measure_zero` is REMOVED from the load-bearing set: no proposition and no step
    of the reduction uses it. Its one use, t3 Remark 5, has a follow-on step separately
    corrected as invalid ([r2-g9-t3-rational-points-on-thin-sets]); the name stays only for
    the record.
  * The measure-zero remark is sharpened: the nullity of a FIXED code needs only note 27's
    relative-length bound (a hand join), NOT the count; the nullity of the WHOLE limit set
    needs "kept fraction < 1", a condition on the single constant B of note 23 section 5.

The four load-bearing `sorry`s left are J1, H27, EX, TAIL. J1 is reduced to the companion
leaf r2-g9-t3-flow-computable; H27 is the hand proof of note 27; EX and TAIL are the open
cores. `--sorries` lists exactly these four.

JOINS THAT NO PROGRAM CHECKS (the .md lists them with sources):
  J1. (sorry) size(x,t) computable for rational x in X; companion leaf r2-g9-t3-flow-computable.
  H27. (sorry) note 27 sections 1-4, a hand proof resting on notes 23-26; not re-derived.
  J-mod. children <-> integers k with 2 pi k (eps u)^(3/2) in the range of 2P on s in [3/5,4/5]
        (note 27 section 2), and that range / (2 pi) sits inside (0,1).
  J-band. distinct integers in a half-open band of width w number at most w + 1 (a hand
        pigeonhole, elementary).
  J-null. a fixed code's interval shrinks by note 27's relative length < 1/2 (hand).
  J-EX, J-TAIL. the two open cores.
  J-39. the note-39 estimate-1 constant and flux argument (sibling r2-g8-o-n39-explicit-const).

No float run is used anywhere. No chemlean rule was changed.

Prints:
    b4-x-integration-source-halting: re-audited; count discharged.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The four load-bearing sorries.
# ---------------------------------------------------------------------------


@theorem
def flow_computable_on_X():
    """J1: size(x,t) is a computable real for a rational x in X, uniformly in the start.

    Reduced (companion leaf r2-g9-t3-flow-computable) to a finder over validated Taylor
    chains, resting on six textbook sorries: Taylor recurrence, Picard containment, interval
    enclosure, blow-up alternative, linear uniqueness, a width recursion. Notes 23-26 do not
    bear on it.
    """
    return sorry(
        "flow_computable_on_X: J1. A computable-analysis fact, untouched by notes 23-26; "
        "reduced to a validated-chain finder on six textbook sorries in "
        "r2-g9-t3-flow-computable. Not re-derived here"
    )


@theorem
def note27_tower():
    """H27: note 27 sections 1 to 4: the graph tower, the two-sided derivative bound (1),
    and two children per symbol. Read this session against notes 23-26; a long hand proof,
    not re-derived.
    """
    return sorry(
        "note27_tower: H27. Note 24 sections 5-6 (graph, two children), note 26 sections 1-4 "
        "(uniform (1) and two-sided (4) as M -> infinity), note 23 section 6 (escape branch). "
        "Read, matches the t3 statement; the hand estimates are not re-derived"
    )


@theorem
def rational_point_on_the_limit_set():
    """(EX): some rational start in X is in O. The core, open. Necessary for (RED) by
    t3 Prop 3(a): the reduction sends non-halting M to rational points of O.
    """
    return sorry(
        "rational_point_on_the_limit_set: (EX). Open. Note 5 section 2b: no reason known for "
        "or against a rational point of O; notes 23-27 give only real (program-input) starts"
    )


@theorem
def programmable_rational_tails():
    """(TAIL = UM): the flow itself runs M from finite rational data after the total
    computable f stops. Open. The 'machine, not a tape' obstruction (t3 Remark 3).
    """
    return sorry(
        "programmable_rational_tails: (TAIL = UM). Open. Notes 23-26 shift along a code supplied "
        "by an input program; a rational has no such supply, so the flow would have to BE a "
        "universal machine driven by finite rational data. t3 Remark 3; "
        "r2-g9-t3-hardness-or-collapse section 2"
    )


# ---------------------------------------------------------------------------
# 2. count_upper_bound, DISCHARGED. The band of one symbol.
#
# note 27 section 2: the matching condition is Q = 2 pi k (eps u)^(3/2), with Q = 2P(s) + o(1)
# and s in [3/5,4/5]. Each integer k with the right side in the range of 2P gives one child.
# So the children are the integers k with 2 pi k x in J, x = (eps u)^(3/2), J inside the range
# of 2P. Divide by 2 pi: k x lies in the range of P/(1/1), i.e. in
# ((5/8)^(3/2), (5/6)^(3/2)) inside (0,1). (Reading join J-mod.)
# ---------------------------------------------------------------------------


@theorem
def the_range_of_two_P_lies_in_the_unit_band():
    """2P(s) = 2 pi (2s)^(-3/2) on 3/5 <= s <= 4/5: the image divided by 2 pi is
    [(5/8)^(3/2), (5/6)^(3/2)], inside (0,1). Checked: 0 < (5/8)^(3/2) < (5/6)^(3/2) < 5/6 < 1.

    Monotonicity of 2P in s (so the range is that interval) is a reading of note 27 section 2;
    the endpoint facts are exact here.
    """
    lo = sqrt(exact("5/8") ** 3)
    hi = sqrt(exact("5/6") ** 3)
    return lo > 0 and lo < hi and hi < exact("5/6") and exact("5/6") < 1


@theorem
def the_count_constant_A_is_below_two():
    """A = (5/6)^(3/2) - (5/8)^(3/2) + 1 < 2: the constant of the order bound, once the +1 is
    folded in (1 <= 1/x for x <= 1). Since (5/6)^(3/2) < 5/6 < 1.
    """
    hi = sqrt(exact("5/6") ** 3)
    lo = sqrt(exact("5/8") ** 3)
    return hi - lo + 1 < 2


n_children = unknown("n_children", above=0)
k_lo = unknown("k_lo")
k_hi = unknown("k_hi")
x_band = unknown("x", above=0)


@theorem
def the_child_count_is_at_most_two_over_the_band_width():
    """The children of one symbol are distinct integers k with k x in (0,1), x = (eps u)^(3/2) <= 1.
    Then n_children * x < 2, i.e. the count is at most 2 (eps u)^(-3/2).

    The spread of n distinct integers is at least n - 1; scaled by x it is below the band width
    1, because both endpoints have k x in (0,1). So (n - 1) x < 1 and n x < 1 + x <= 2.
    Hand join J-band: distinct integers in a band of width 1. Band from J-mod.
    """
    with given(
        k_hi - k_lo >= n_children - 1,
        k_hi * x_band < 1,
        k_lo * x_band > 0,
        x_band > 0,
        x_band <= 1,
    ):
        return show(n_children * x_band < 2)


@theorem
def the_count_is_at_most_two_over_x_in_a_case():
    """Finite exact model of the order bound: with x = 1/4, n x < 2 holds exactly for n <= 7;
    the count is at most 2/x = 8. (Two over x, no float.)
    """
    return all(((n * exact("1/4") < 2) == (n < 8)) for n in range(0, 40))


# ---------------------------------------------------------------------------
# 3. The finite-prefix obstruction behind (TAIL): a finite object cannot commit the running
#    bit. Exact finite model (a code 1^N 0 halts, 1^(N+1) runs on; equal on the first N
#    symbols, opposite fate). The reading join behind t3 Remark 3.
# ---------------------------------------------------------------------------


@theorem
def two_codes_agreeing_on_a_finite_prefix_can_differ_later():
    """For every N there are two codes equal on the first N symbols with different fate.

    The running bit ('some later symbol is 0') is not a function of any finite prefix, so a
    rational (a finite object) cannot encode it. This is the finite model of the t3
    obstruction that (TAIL) must overcome with a machine inside the flow.
    """
    for N in range(1, 200):
        a = [1] * N + [0]
        b = [1] * (N + 1)
        if a[:N] != b[:N]:
            return False
        if a == b:
            return False
    return True


# ---------------------------------------------------------------------------
# 4. The note-39 Lam constant: 2^171 shows computability, not use.
#
# The Lam covector is bounded by C(E,L,d) (r2-g8-o-n39-explicit-const, note 39). Its
# region-II part freezes K_xi = K_zeta = 2^171. This is an exact rational (a computable bound)
# and an astronomical one: e^111 <= 2^161 by a crude Gronwall step, 2^171 ~ 3e51. No O
# validator can run with it, and the O3 chain still needs the Kepler constants (item S2) of
# r2-g8-o-n39-explicit-const section 6. The sibling b4-o-oscillatory-cycle-n39 replaces the
# crude freeze by a variable-coefficient bound (exponent 13797/3125, e^... < 83) giving
# K_xi < 2^25, K_zeta < 2^20 (its looser round-up is 2^26, 2^21), still not runnable without S2.
# ---------------------------------------------------------------------------


@theorem
def the_two_to_the_171_constant_is_exact():
    """K_xi = K_zeta = 2^171 is an exact integer, about 3e51: a witness of computability only."""
    K = 2**171
    return (
        K == 2993155353253689176481146537402947624255349848014848
        and K > 10**51
        and K < 10**52
        and K > 2**26
    )


@theorem
def the_crude_freeze_scalar_steps():
    """The scalar steps that give K_xi = K_zeta = 2^171 (sibling r2-g8-o-n39-explicit-const).

    a = (41/20) 16^3 = 41984/5 <= 8400; omega = 92 with omega^2 = 8464 >= 8400; omega s =
    92 (6/5) = 552/5; the comparison factors give 512 u_fac <= 1024 and 8 w_fac <= 1024.
    """
    a = exact("41/20") * 4096
    om = 92
    u_fac = 1 + exact("7/2") / om + exact("1024") / exact("8400")
    w_fac = om + exact("7/2") + exact("1024") / om
    return (
        a == exact("41984/5")
        and a <= 8400
        and om**2 >= 8400
        and om * exact("6/5") == exact("552/5")
        and 512 * u_fac <= 1024
        and 8 * w_fac <= 1024
    )


@theorem
def the_improved_bound_arithmetic():
    """The variable-coefficient replacement (sibling b4-o-oscillatory-cycle-n39): exponent
    13797/3125 = 4.41504 < 4.42, and K_xi < 2^25, K_zeta < 2^20.

    (36/25)(73/100)(21/5) = 55188/12500 = 13797/3125. u_fac = 18562/25, w_fac = 12323/10;
    u_fac 83 < 2^16, w_fac 83 < 2^17, so K_xi = 512 (u_fac 83) < 2^25 and
    K_zeta = 8 (w_fac 83) < 2^20. Still not runnable without the Kepler constant S2.
    """
    u_fac = 1 + exact("7/2") * exact("6/5") + 512 * exact("6/5") ** 2
    w_fac = exact("7/2") + 1024 * exact("6/5")
    u_bar = u_fac * 83
    w_bar = w_fac * 83
    return (
        36 * 73 * 21 == 55188
        and 25 * 100 * 5 == 12500
        and exact("55188/12500") == exact("13797/3125")
        and exact("13797/3125") < exact("4.42")
        and u_fac == exact("18562/25")
        and w_fac == exact("12323/10")
        and u_bar < 2**16
        and w_bar < 2**17
        and 512 * u_bar < 2**25
        and 8 * w_bar < 2**20
    )


# ---------------------------------------------------------------------------
# 5. A finite model of the t3 Prop 2 (no computable modulus for the halting orbits): the toy
#    obeys a computable bound, and that is exactly why it is a toy.
# ---------------------------------------------------------------------------


def _size(h, t):
    """Toy orbit size at time t: t + 1 if the machine never halts, min(t, h) + 1 otherwise."""
    return t + 1 if h is None else min(t, h) + 1


def _decide(h, beta):
    """Run the machine and the orbit side by side; decide halting if the bound holds."""
    s = 0
    while True:
        if h is not None and h <= s:
            return True
        if _size(h, s) > beta:
            return False
        s += 1


_machines = [None, 0, 1, 5, 17, 40, None, 3]


@theorem
def toy_modulus_decides():
    """In the toy, a computable bound on halting orbits decides halting: the shape of t3 Prop 2."""
    return all(_decide(h, (h + 1) if h is not None else 3) == (h is not None) for h in _machines)


# Prints:
#
#     b4-x-integration-source-halting: re-audited; count discharged.
@main
def run():
    print("b4-x-integration-source-halting: re-audited; count discharged.")
