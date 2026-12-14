"""The width of the unresolved outward speeds on one distant section.

Read with note 16. The joins by reading are Newton's equations in Jacobi coordinates,
the Kepler flow over a period and its compact derivative bounds, transport in the angle,
norm estimates, integration, the continuation of the cone, and the shooting argument.
These scalar claims check the constants in that argument. They make no assumption
that later passages through the middle avoid the critical speed.
"""

from chemlean import *

_cone = use("b_cone")
_clock = use("b_parabolic_clock")
_spin = use("b_low_spin")


@theorem
def the_integral_of_inverse_radius_squared_is_small():
    """K=1. Integrate -R'' >= 1/(2 R^2) up to any time on an unresolved ascent."""
    root = unknown("sqrt S", above=0)
    v0, v, integral = (unknown(name) for name in ("initial speed", "speed", "integral"))
    with given(v >= 0, v0 <= 2 / root, integral <= 2 * (v0 - v)):
        return show(integral <= 4 / root)


@theorem
def the_force_sees_nearly_the_initial_axis():
    """Every point of every interpolated far vector is within relative error
    1/512 of a positive multiple of the initial unit vector e. Normalization
    costs at most a factor two by the reverse triangle inequality."""
    scale = unknown("positive multiple", above=0)
    distance, length_error = unknown("vector error"), unknown("length error")
    with given(distance <= scale / 512, length_error <= distance):
        return show((distance + length_error) / scale <= 1 / 256)


@theorem
def the_angular_speed_does_not_magnify_the_phase_error():
    """If f/n <= J, the energy decomposition bounds the inner specific energy
    difference. V <= 3/sqrt(S), |delta V| <= 5w/4, and f/n times the far
    potential error is bounded using the derivative of the inverse distance."""
    w0, w, root, J, m = (unknown(n, above=0) for n in ("w0", "w", "sqrt S", "J", "m"))
    z, d = unknown("z", above=0), unknown("lift difference")
    total, kinetic, potential = (unknown(n) for n in ("total", "kinetic", "potential"))
    with given(
        d >= 0,
        total <= 2 * w0 / root,
        kinetic <= 3 / root * 5 * w / 4,
        potential <= 4 * (5 * z / 4 + d) / m**2,
    ):
        return show(J * (total + kinetic + potential) <= 5 * J * ((w0 + w) / root + (z + d) / m**2))


@theorem
def integrated_transport_controls_the_inner_difference():
    """With the same initial pair, integrate the transported difference.
    z is nondecreasing. int w = z, w0 t <= 2z, int 1/min(R1,R2)^2 <= 8/sqrt(S).
    C includes the compact Kepler bounds. D denotes the running maximum."""
    z, C, root = (unknown(name, above=0) for name in ("z", "C", "sqrt S"))
    D = unknown("D")
    with given(D >= 0, root >= 20000 * C, C * (3 * z + 8 * (z + D)) / root >= D):
        return show(z >= 1000 * D, using=[C * (11 * z + 8 * D) >= 20000 * C * D])


@theorem
def the_two_errors_fit_in_the_cone():
    """3 times the projector difference costs at most 6/256, the operator
    norm of the force derivative after scaling is 2. Allow inner offsets too."""
    z = unknown("longitudinal difference", above=0)
    separation, offset = unknown("outer difference"), unknown("inner offset difference")
    with given(separation <= 5 * z / 4, offset <= z / 1000):
        return show(6 * separation / 256 + 2 * offset <= z / 16)


@theorem
def no_two_widely_separated_speeds_remain_unresolved():
    """K=1 gives the growth clock c=3. At t>=S^(3/2)/3 a surviving
    pair of shots therefore has (delta speed)^3 t <= 288."""
    t, w, z = (unknown(name, above=0) for name in ("time", "speed gap", "separation"))
    with given(z >= w * t, z**3 <= 288 * t**2):
        return show(w**3 * t <= 288, using=[(w * t) ** 3 <= z**3])


@theorem
def a_uniform_gap_bounds_every_turn():
    """Take t at least S^(3/2)/3 with t gap^3 > 288. The ascent must
    have ended earlier. The scaled radial clock gives the cubed size bound."""
    a, time, turn, X = (
        unknown(n, above=0) for n in ("S^ 3 over 2", "deadline", "turn time", "radius")
    )
    with given(turn <= time, (a + 3 * turn) ** 2 >= X**3):
        return show((a + 3 * time) ** 2 >= X**3, using=[(a + 3 * turn) ** 2 <= (a + 3 * time) ** 2])


@theorem
def along_the_moving_angle():
    """At angle speed -omega1 the first drift cancels. The second
    contributes only a frequency difference, even after many periods."""
    t1, t2, w1, w2, f1, f2 = (
        unknown(n)
        for n in (
            "angle slope 1",
            "angle slope 2",
            "frequency 1",
            "frequency 2",
            "forcing 1",
            "forcing 2",
        )
    )
    first = w1 * t1 + f1
    second = w2 * t2 + f2
    return show(second - first - w1 * (t2 - t1) == (w2 - w1) * t2 + f2 - f1)


@theorem
def transport_integrand():
    """B bounds the derivative of frequency, the angle slope, and the
    norm and Lipschitz constant of the differential of the Kepler flow."""
    B, J, root, m = (unknown(n, above=0) for n in ("B", "J", "sqrt S", "m"))
    d, z, w = (unknown(n) for n in ("lift gap", "position gap", "sum of speeds"))
    E, tide, difference = (unknown(n) for n in ("energy gap", "tide size", "tide gap"))
    term = w / root + (z + d) / m**2
    with given(
        B >= 1,
        J >= 1,
        d >= 0,
        z >= 0,
        w >= 0,
        5 * J * term >= E,
        tide <= 8 / m**2,
        difference <= 40 * (z + d) / m**2,
    ):
        return show(
            B**2 * E + B * d * tide + B * difference <= 64 * J * B**2 * term,
            using=[
                5 * J * B**2 * term >= B**2 * E,
                B * d * tide <= 8 * B * d / m**2,
                B * difference <= 40 * B * (z + d) / m**2,
                B <= J * B**2,
            ],
        )


@theorem
def the_graph_tolerates_a_change_of_inner_state():
    """Section 9. D is now allowed a constant term from the change of base."""
    D, z, root, C, base = (unknown(n, above=0) for n in ("D", "z", "sqrt S", "C", "base"))
    with given(root >= 40000 * C, base + z / 10000 + C * (12 * z + 8 * D) / root >= D):
        return show(
            2 * base + z / 1000 >= D,
            using=[
                (D - base - z / 10000) * root <= C * (12 * z + 8 * D),
                C * (12 * z + 8 * D) / root <= (12 * z + 8 * D) / 40000,
            ],
        )


@theorem
def the_integrated_error_preserves_the_cone():
    """I is the integral of beta z and the additive force error costs <= w0/100."""
    w0, w, p, integral = (
        unknown(n) for n in ("initial speed gap", "speed gap", "transverse speed gap", "integral")
    )
    with given(
        w0 > 0,
        integral >= 0,
        w >= 99 * w0 / 100 + 31 * integral / 16,
        p <= 11 * w0 / 100 + 5 * integral / 16,
    ):
        return show(w > w0 / 2) and show(p < w / 4)
