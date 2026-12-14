"""Machine-checked scalar composition for the three H-I action packages.

Only reciprocal-bound packages and fixed scalar constants enter.  No vector,
averaging, normal-form, source-identification, or consumer statement is used.
"""

from chemlean import *

# Generic scalar package.
gy_, gK_, gp_ = unknown("generic_action"), unknown("generic_K"), unknown("generic_p")

# The three actual scalar packages.  These names are shared by the route and
# common-threshold theorems, so `.where([])` performs no hidden renaming.
Iphys_, Ichanged_, Iinf_ = unknown("Iphys"), unknown("I"), unknown("Iinf")
Kphys_, Kchanged_, eta_, p_ = unknown("Kphys"), unknown("Kchanged"), unknown("eta"), unknown("p")


@theorem
def the_generic_reciprocal_package_gives_both_action_bounds():
    """Give p<=1, 80*K*p^2<=1, and both one-sided forms of both action bounds."""
    ex = [gy_ == 1, gK_ == 0, gp_ == exact("1/2")]
    with given(gy_ > 0, gK_ >= 0, gp_ > 0, gp_ * (1 + 80 * gK_) <= 1, example=ex):
        reciprocal_error = 1 / (2 * gy_**2) - exact("1/2")
        with given(
            reciprocal_error <= gK_ * gp_**2,
            -reciprocal_error <= gK_ * gp_**2,
            example=ex,
        ):
            return (
                show(gp_ <= 1)
                and show(80 * gK_ * gp_**2 <= 1)
                and show(gy_ - 1 <= 4 * gK_ * gp_**2)
                and show(1 - gy_ <= 4 * gK_ * gp_**2)
                and show(gy_ - 1 <= exact("1/20"))
                and show(1 - gy_ <= exact("1/20"))
            )


def _generic_instance(action, constant):
    """Instantiate the generic theorem; its givens remain to be checked by `show`."""
    return the_generic_reciprocal_package_gives_both_action_bounds.where(
        [(gy_, action), (gK_, constant), (gp_, p_)]
    )


def _route_claims(action, constant):
    """The two threshold facts and all four one-sided action inequalities."""
    return [
        p_ <= 1,
        80 * constant * p_**2 <= 1,
        action - 1 <= 4 * constant * p_**2,
        1 - action <= 4 * constant * p_**2,
        action - 1 <= exact("1/20"),
        1 - action <= exact("1/20"),
    ]


def _action_claims(action, constant):
    """The four one-sided action inequalities, which need the reciprocal package."""
    return [
        action - 1 <= 4 * constant * p_**2,
        1 - action <= 4 * constant * p_**2,
        action - 1 <= exact("1/20"),
        1 - action <= exact("1/20"),
    ]


@theorem
def the_physical_scalar_package_composite():
    """Compose the actual I_phys reciprocal package, without a prose instantiation."""
    ex = [Iphys_ == 1, Kphys_ == 0, p_ == exact("1/2")]
    with given(Iphys_ > 0, Kphys_ >= 0, p_ > 0, p_ * (1 + 80 * Kphys_) <= 1, example=ex):
        reciprocal_error = 1 / (2 * Iphys_**2) - exact("1/2")
        with given(
            reciprocal_error <= Kphys_ * p_**2,
            -reciprocal_error <= Kphys_ * p_**2,
            example=ex,
        ):
            instance = _generic_instance(Iphys_, Kphys_)
            return all(show(claim, using=[instance]) for claim in _route_claims(Iphys_, Kphys_))


@theorem
def the_changed_scalar_package_composite():
    """Compose the actual changed-I reciprocal package, preserving both O(p^2) sides."""
    ex = [Ichanged_ == 1, Kchanged_ == 0, p_ == exact("1/2")]
    with given(Ichanged_ > 0, Kchanged_ >= 0, p_ > 0, p_ * (1 + 80 * Kchanged_) <= 1, example=ex):
        reciprocal_error = 1 / (2 * Ichanged_**2) - exact("1/2")
        with given(
            reciprocal_error <= Kchanged_ * p_**2,
            -reciprocal_error <= Kchanged_ * p_**2,
            example=ex,
        ):
            instance = _generic_instance(Ichanged_, Kchanged_)
            return all(
                show(claim, using=[instance]) for claim in _route_claims(Ichanged_, Kchanged_)
            )


@theorem
def the_infinity_scalar_package_composite():
    """Compose the actual I_inf reciprocal package with constant eta."""
    ex = [Iinf_ == 1, eta_ == 0, p_ == exact("1/2")]
    with given(Iinf_ > 0, eta_ >= 0, p_ > 0, p_ * (1 + 80 * eta_) <= 1, example=ex):
        reciprocal_error = 1 / (2 * Iinf_**2) - exact("1/2")
        with given(
            reciprocal_error <= eta_ * p_**2,
            -reciprocal_error <= eta_ * p_**2,
            example=ex,
        ):
            instance = _generic_instance(Iinf_, eta_)
            return all(show(claim, using=[instance]) for claim in _route_claims(Iinf_, eta_))


def _common_threshold_claims(p0):
    """Positivity and all three upper-bound facts for the selected minimum."""
    return [
        p0 > 0,
        p0 <= 1,
        p0 * (1 + 80 * Kphys_) <= 1,
        p0 * (1 + 80 * Kchanged_) <= 1,
        p0 * (1 + 80 * eta_) <= 1,
    ]


@theorem
def the_exact_minimum_p0_gives_all_three_action_packages():
    """Use p0=min(1/(1+80Kphys),1/(1+80Kchanged),1/(1+80eta)) explicitly.

    The ordering of the fixed constants is taken first, while only their
    nonnegativity is given, so each path names the minimum by one explicit
    reciprocal and every later search runs on that explicit expression.  No
    route, endpoint, or ordering case is left to a prose join.
    """
    action_example = [
        Iphys_ == 1,
        Ichanged_ == 1,
        Iinf_ == 1,
        Kphys_ == 0,
        Kchanged_ == 0,
        eta_ == 0,
    ]
    with given(
        Iphys_ > 0,
        Ichanged_ > 0,
        Iinf_ > 0,
        Kphys_ >= 0,
        Kchanged_ >= 0,
        eta_ >= 0,
        example=action_example,
    ):
        largest = max(Kphys_, Kchanged_, eta_)
        p0 = 1 / (1 + 80 * largest)
        if Kchanged_ > Kphys_:
            changed_example = 1
            eta_example = 2 if eta_ > Kchanged_ else 0
        else:
            changed_example = 0
            eta_example = 1 if eta_ > Kphys_ else 0
        branch_example = [
            Iphys_ == 1,
            Ichanged_ == 1,
            Iinf_ == 1,
            Kphys_ == 0,
            Kchanged_ == changed_example,
            eta_ == eta_example,
            p_ == exact("1/1000"),
        ]
        physical_error = 1 / (2 * Iphys_**2) - exact("1/2")
        changed_error = 1 / (2 * Ichanged_**2) - exact("1/2")
        infinity_error = 1 / (2 * Iinf_**2) - exact("1/2")
        with given(p_ > 0, p_ <= p0, example=branch_example):
            threshold = all(show(claim) for claim in _common_threshold_claims(p0))
            with given(
                physical_error <= Kphys_ * p_**2,
                -physical_error <= Kphys_ * p_**2,
                changed_error <= Kchanged_ * p_**2,
                -changed_error <= Kchanged_ * p_**2,
                infinity_error <= eta_ * p_**2,
                -infinity_error <= eta_ * p_**2,
                example=branch_example,
            ):

                def _vehicle(action, constant, threshold_claims):
                    """Both route threshold facts, then the four action facts."""
                    return all(show(claim) for claim in threshold_claims) and all(
                        show(claim, using=[p_ * (1 + 80 * constant) <= 1])
                        for claim in _action_claims(action, constant)
                    )

                physical = _vehicle(Iphys_, Kphys_, _route_claims(Iphys_, Kphys_)[:2])
                changed = _vehicle(Ichanged_, Kchanged_, _route_claims(Ichanged_, Kchanged_)[:2])
                infinity = _vehicle(Iinf_, eta_, _route_claims(Iinf_, eta_)[:2])
                return threshold and physical and changed and infinity


# Prints:
#
#     three scalar packages compose at their exact common minimum threshold
#
@main
def summary():
    print("three scalar packages compose at their exact common minimum threshold")
