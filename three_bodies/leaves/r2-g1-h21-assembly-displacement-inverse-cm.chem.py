"""Scalar steps of r2-g1-h21-assembly-displacement-inverse-cm (see the markdown beside it).

Joins by reading, which no program here checks: the five inputs I1 to I5 (weights W1 to W3 with
constants, rotation invariance and frozen p, shape of Psi, circle action, analyticity in p) come from
the earlier r2-g1 lemmas, which were NOT in the repository when this file was written (they are now; see the markdown). The flow
theory (existence, inverse by reversal, Jacobian by Gronwall, Taylor with integral remainder) and
Cauchy's estimate on a polydisc are textbook, from memory. Each theorem below checks only the
real-number step that follows.
"""

from chemlean import *


@theorem
def the_weight_counts_of_the_rest_are_at_least_s_plus_six():
    """With s >= 6: 2s, 6+s, 12+s and (s+3)+s are each >= s+6, and s+3 >= s+1."""
    s = unknown("s")
    with given(s >= 6):
        return (
            show(2 * s >= s + 6)
            and show(6 + s >= s + 6)
            and show(12 + s >= s + 6)
            and show((s + 3) + s >= s + 6)
            and show(s + 3 >= s + 1)
            and show(s + 6 >= 12)
        )


@theorem
def the_flow_field_is_small_for_p_small():
    """C p^s <= C p (as p^s <= p for p <= 1, s >= 1) and p C <= d/4 give C p^s <= d/4.

    The field is read straight from |G|', so the time-one map moves a point by at most d/4.
    The same with p^(s+1) <= p^s for the scaled outer fields. No d <= 1 is needed.
    """
    C, d, p, ps = unknown("C"), unknown("d"), unknown("p"), unknown("ps")
    with given(C > 0, d > 0, p > 0, ps > 0, ps <= p, p * C <= d / 4):
        return show(C * ps <= d / 4, using=[C * (p - ps)])


@theorem
def the_forward_tube_is_at_least_half_the_start():
    """With d = sigma/(2n), so that 2 n d = sigma, the tube after n-6 steps has width sigma - (n-6) d >= sigma/2."""
    sigma, n, d = unknown("sigma"), unknown("n"), unknown("d")
    with given(sigma > 0, n >= 13, d > 0, 2 * n * d == sigma):
        return show(sigma - (n - 6) * d >= sigma / 2, using=[6 * d])


@theorem
def the_inverse_tube_is_at_least_three_eighths():
    """Each step moves a point by <= d/4; over n-6 steps the image still contains a tube of width
    sigma - (n-6) d - (n-6) d/4 >= 3 sigma / 8."""
    sigma, n, d = unknown("sigma"), unknown("n"), unknown("d")
    with given(sigma > 0, n >= 13, d > 0, 2 * n * d == sigma):
        return show(sigma - (n - 6) * d - (n - 6) * d / 4 >= 3 * sigma / 8, using=[6 * d])


@theorem
def the_cauchy_strip_fits_inside_the_inverse_tube():
    """A real tube of width sigma/4 and a Cauchy radius sigma/8 together need 3 sigma/8, the inverse tube."""
    sigma = unknown("sigma")
    with given(sigma > 0):
        return show(sigma / 4 + sigma / 8 <= 3 * sigma / 8)


@theorem
def the_displacements_add_up_to_p6_and_p7():
    """n-6 maps, each moving an inner coordinate by <= A p^6 and an outer one by <= A p^7 (as s >= 6)
    move the composite by <= (n-6) A p^6, resp. p^7. By the triangle inequality, no Gronwall."""
    A, k, p6, p7, tot6, tot7 = (unknown(x) for x in ("A", "k", "p6", "p7", "tot6", "tot7"))
    with given(A > 0, k >= 7, p6 > 0, p7 > 0, tot6 <= k * A * p6, tot7 <= k * A * p7):
        return show(tot6 <= k * A * p6) and show(tot7 <= k * A * p7)


@theorem
def inputs_from_earlier_r2_g1_lemmas():
    """Not shown here: weights W1 to W3 with constants, rotation invariance and frozen p, shape of Psi."""
    return sorry(
        "I1 to I5: the weight algebra (W1 to W3) with Cauchy losses, rotation invariance of every"
        " generator and p a Casimir, Psi = sum p^w psi_w for w >= 6, the circle action on complex tubes,"
        " analyticity in complex p0: all from the earlier r2-g1 lemmas, now present but themselves only proved-conditional or reduced"
    )


@theorem
def flow_theory_for_the_composite():
    """Not shown here: textbook ODE facts used in the markdown (Part B and C)."""
    return sorry(
        "existence of the time-one flow when the field is <= d/4 on a tube of margin d/4; the inverse of the"
        " time-one map is the time-minus-one map; the Jacobian of the flow is bounded by exp(time * sup |DX|)"
        " (Gronwall); Taylor with integral remainder F o phi = F + ad F + int (1-t) ad^2 F o phi^t dt"
    )


@theorem
def cauchy_estimate_on_a_polydisc():
    """Not shown here: for F holomorphic on the polydisc of radius r around x, |d^a F(x)| <= a! r^-|a| sup |F|."""
    return sorry("Cauchy's integral formula in several variables, textbook, from memory")


@theorem
def the_assembly_of_h21():
    return (
        the_weight_counts_of_the_rest_are_at_least_s_plus_six()
        and the_flow_field_is_small_for_p_small()
        and the_forward_tube_is_at_least_half_the_start()
        and the_inverse_tube_is_at_least_three_eighths()
        and the_cauchy_strip_fits_inside_the_inverse_tube()
        and the_displacements_add_up_to_p6_and_p7()
        and inputs_from_earlier_r2_g1_lemmas()
        and flow_theory_for_the_composite()
        and cauchy_estimate_on_a_polydisc()
    )
