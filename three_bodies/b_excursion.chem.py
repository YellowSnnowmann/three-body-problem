"""A bound on spin loss independent of the duration of a distant excursion.

Read with notes/15-b-excursion.md. Joins by reading are the energy and angular momentum
decompositions, geometry in b_radial, the integral along the segment of the pair, conversion
to dimensionless variables, continuation up to the first boundary, and applying the scalar
inequalities successively to the same orbit. No assumption about a later trip is verified here.
"""

from chemlean import *

_radial = use("b_radial")


@theorem
def the_pair_has_to_bind():
    """W is a positive lower bound on -E. D bounds both far distances from below."""
    W, B, D = (unknown(q, above=0) for q in ("W", "B", "D"))
    ep = unknown("pair energy")
    with given(ep <= -W + B / D, W * D > 2 * B):
        return show(ep < -W / 2)


@theorem
def binding_bounds_size_and_spin():
    """Use y = W r/A and scaled = W s^2/(n A^2). Then scaled <= 2 y - y^2."""
    y, scaled = unknown("scaled distance", above=0), unknown("scaled spin squared")
    with given(scaled >= 0, scaled < 2 * y - y**2):
        return show(y < 2) and show(scaled <= 1, using=[(y - 1) ** 2 >= 0])


@theorem
def the_tide_perpendicular_to_the_pair():
    """For the derivative of X/|X|^3 along the pair, c and b are cosine and sine
    of the angle to X. Crossing with the pair leaves a factor 3 |c b|."""
    c, b = unknown("absolute cosine"), unknown("sine")
    with given(c**2 + b**2 == 1):
        return show(3 * c * b <= 3 / 2, using=[(c - b) ** 2 >= 0])


@theorem
def the_integral_on_one_side_of_the_centre():
    """At fraction t along either side the distance is at least R(1-t/4).
    The average of 3/2 (1-t/4)^-3 from 0 to 1 is 7/3."""
    t = unknown("fraction along the segment")
    with given(t >= 0, t <= 1):
        return show(change(3 / (1 - t / 4) ** 2, [(t, 1)]) == 3 / (2 * (1 - t / 4) ** 3)) and (
            3 / (1 - 1 / 4) ** 2 - 3 == 7 / 3
        )


# Distance unit S, time unit sqrt(S^3/K), spin unit Q = n G m3 a^2/(S sqrt(K S)).
_x, _v, _acc = unknown("R over S", above=0), unknown("radial speed"), unknown("radial acceleration")
_z, _tau = unknown("spin component"), unknown("component of torque")
_flow = [(_x, _v), (_v, _acc), (_z, _tau)]
_credit = _z - 14 * _v / 3
_initial = unknown("initial credit")


@theorem
def loss_is_paid_for_by_the_fall_in_radial_speed():
    """For any fixed unit direction, z' >= -7/(3 x^3) and v' <= -1/(2 x^2)."""
    with given(_x >= 1, _tau >= -7 / (3 * _x**3), _acc <= -1 / (2 * _x**2)):
        return show(change(_credit, _flow) >= 0, using=[-7 / (3 * _x**3) >= -7 / (3 * _x**2)])


@theorem
def the_credit_lasts():
    """Apply the preceding derivative test throughout the part outside S."""
    return lasts(
        _flow, always=[], never_falls=[_credit >= _initial], throughout=[_tau >= 14 * _acc / 3]
    )


@theorem
def the_inward_speed_is_bounded():
    """On descent v^2 - 4/x cannot rise. It starts negative at the turn."""
    with given(_x >= 1, _v <= 0, _acc >= -2 / _x**2):
        return show(change(_v**2 - 4 / _x, _flow) <= 0)


@theorem
def the_loss_from_a_turn_of_known_radius():
    """If T bounds R_turn/S and c^2 >= 1-1/T, then v >= -2c on descent.
    Use the axis along the spin at the turn. The same holds in reverse time."""
    turn = unknown("spin at the turn", above=0)
    inv = unknown("lower bound for S over R_turn")
    c = unknown("speed factor", above=0)
    with given(_x >= 1, _v**2 - 4 / _x <= -4 * inv, c**2 >= 1 - inv, _credit >= turn):
        return show(_z >= turn - 28 * c / 3, using=[_v**2 <= 4 * c**2, _v >= -2 * c])


@theorem
def the_outward_speed_gives_a_return_test():
    """On ascent v^2 - 1/x cannot rise. A negative start bounds x."""
    with given(_x >= 1, _v >= 0, _acc <= -1 / (2 * _x**2)):
        return show(change(_v**2 - 1 / _x, _flow) <= 0)


@theorem
def a_negative_ceiling_bounds_the_radius():
    gap = unknown("gap", above=0)
    with given(_v**2 - 1 / _x <= -gap):
        return show(_x * gap <= 1)


@theorem
def a_bounded_ascent_ends():
    top = unknown("upper radius", above=0)
    return happens(
        _v < 0, _flow, counts_down=_v, by=1 / (2 * top**2), throughout=[_acc <= -1 / (2 * top**2)]
    )


@theorem
def one_crossing_protects_both_legs():
    """At x=1 going out require z0 - 14 v0/3 > z_hit + 28/3."""
    hit = unknown("spin floor", above=0)
    with given(_initial > hit + 28 / 3, _credit >= _initial, _v >= -2):
        return show(_z > hit)


@theorem
def escape_with_speed_to_spare():
    """For v positive the lower radial bound makes v^2 - 4/x nondecreasing."""
    with given(_x >= 1, _v >= 0, _acc >= -2 / _x**2):
        return show(change(_v**2 - 4 / _x, _flow) >= 0)


# Work against the departure from the point-mass field. All quantities dimensionless.


@theorem
def field_derivatives_along_the_pair():
    """In coordinates along and perpendicular to a unit direction, X=(p,q).
    Differentiate X/|X|^3 along that direction, with w=1/|X|."""
    p, q, w = unknown("parallel"), unknown("perpendicular"), unknown("inverse length", above=0)
    rates = [(p, 1), (w, -p * w**3)]
    cosine = p * w
    first = change(q * w**3, rates)
    factor = 15 * cosine**2 - 3
    return (
        show(first == -3 * cosine * (q * w) * w**3)
        and show(change(first, rates) == w**4 * factor * q * w)
        and show(change(change(p * w**3, rates), rates) == w**4 * (factor - 6) * cosine)
    )


@theorem
def the_second_derivative_of_the_field():
    """For F(X)=X/|X|^3 and a unit direction u, let c=u.e with e=X/|X|.
    |X|^4 D^2 F[u,u] = (15 c^2 - 3)e - 6 c u. Bound its squared norm by 36."""
    c = unknown("cosine")
    p = 15 * c**2 - 3
    with given(c**2 <= 1):
        return show(
            p**2 + 36 * c**2 - 12 * p * c**2 <= 36, using=[(1 - c**2) * (45 * c**2 + 27) >= 0]
        )


@theorem
def the_weighted_remainder():
    """A Taylor factor of 1/2, weighted squared offsets <= r^2/4, distance >= 3R/4."""
    w = unknown("mass fraction")
    with given(w >= 0, w <= 1):
        return show(3 * w * (1 - w) * (4 / 3) ** 4 <= 3, using=[(w - 1 / 2) ** 2 >= 0])


_e = unknown("outer Kepler energy per reduced mass in units K over S")
_work = unknown("rate of outer Kepler energy")
_b = unknown("3 times a over S ^2", above=0)
_motion = [*_flow, (_e, _work)]
_corrected = _e + _b * (1 / (3 * _x**3) + 5 * _v / 4)


@theorem
def the_work_on_ascent_has_a_primitive_bound():
    """The transverse speed is at most sqrt(3/8)/x < 5/(8x).
    The norm of the force error is at most b/x^4. Use v' to pay for transverse work."""
    with given(
        _x >= 1,
        _acc <= -1 / (2 * _x**2),
        _work <= _b * (_v + 5 / (8 * _x)) / _x**4,
    ):
        return show(change(_corrected, _motion) <= 0, using=[1 / _x**5 <= 1 / _x**2])


@theorem
def the_corrected_energy_stays_below_its_initial_ceiling():
    gap = unknown("energy gap", above=0)
    return lasts(
        _motion,
        always=[_x > 0],
        never_falls=[-_corrected >= gap, _x >= 1],
        throughout=[_v >= 0, _work + _b * (5 * _acc / 4 - _v / _x**4) <= 0],
    )


@theorem
def a_negative_corrected_energy_bounds_the_ascent():
    gap = unknown("energy gap", above=0)
    with given(_v >= 0, _e >= -1 / _x, _corrected <= -gap):
        return show(_x * gap <= 1, using=[_e <= -gap])


@theorem
def the_pair_has_a_margin_at_the_turn():
    """Even with a transverse speed, E_pair - E >= B/(2R)."""
    # In units B/R, the far potential magnitude is >= 4/5, kinetic <= 3/16.
    pull, motion = unknown("scaled pull"), unknown("scaled kinetic energy")
    with given(pull >= 4 / 5, motion <= 3 / 16):
        return show(pull - motion >= 1 / 2)


def _example(speed, top):
    # Masses 1, 3, 2. Pair separation 1, tangential speed 2. Third at 100 along
    # the line of centres, moving radially at speed relative to the pair.
    A, B, K, n, f, S, W = 3, 8, 6, 3 / 4, 4 / 3, 100, 9 / 10
    energy = n * 2**2 / 2 - A + f * speed**2 / 2 - 2 / (S + 3 / 4) - 6 / (S - 1 / 4)
    a = 2 * A / W
    spin = 2 * n
    # Upper bounds 3 for sqrt(n A^2/W), 1/14 for the hit floor, and Q for the spin unit.
    Q = n * 2 * a**2 / (S * 24)
    return (
        energy < -W
        and a > 1
        and 4 * a <= S
        and a + 2 * B / W <= S
        and n * A**2 / W < 3**2
        and (spin + 3) ** 2 / f**2 <= 3 * K * S / 8
        and K * S >= 24**2
        and 2 * n * A / 1000 < (1 / 14) ** 2
        and speed**2 * S / K <= top**2
        and spin > 1 / 14 + (14 * top + 28) / 3 * Q
    )


@theorem
def an_outward_start_that_returns_safely():
    """At 3/10 the crude v^2 < 1 test fails. Corrected energy gives R <= 500."""
    speed = 3 / 10
    v2 = speed**2 * 100 / 6
    b = 3 * ((20 / 3) / 100) ** 2
    return (
        _example(speed, 5 / 4) and v2 > 1 and v2 / 2 - 1 + b * (1 / 3 + 5 * (5 / 4) / 4) <= -1 / 5
    )


@theorem
def an_outward_start_that_escapes_safely():
    """At speed 1 the same pair has E < 0 and v^2 - 4 > 0 at x=1."""
    return _example(1, 25 / 6) and 100 / 6 - 4 > 0


@theorem
def a_zero_energy_expansion():
    """Equal masses 2/5 at -q, 0, q. Set u=(1+3t/2)^(1/3), q=u^2."""
    m = 2 / 5
    u = unknown("u", above=0)
    rates = [(u, 1 / (2 * u**2))]
    q = u**2
    speed = change(q, rates)
    return (
        show(change(u**3, rates) == 3 / 2)
        and show(change(speed, rates) == -m / q**2 - m / (2 * q) ** 2)
        and show(m * speed**2 == 2 * m**2 / q + m**2 / (2 * q))
    )


# A necessary window for arbitrarily long returning excursions. Apply the work
# estimate above both to e and to -e. The limiting argument is in note 15.


@theorem
def a_distant_turn_has_small_outer_energy():
    """In scaled units the turn is at X, and h^2/(KS) is at most 3/8."""
    X = unknown("turn radius", above=0)
    spin2 = unknown("scaled specific angular momentum squared")
    with given(X >= 1, spin2 >= 0, spin2 <= 3 / 8, _e == spin2 / (2 * X**2) - 1 / X):
        return show(_e >= -1 / X) and show(_e <= -13 / (16 * X))


@theorem
def a_return_limits_the_energy_at_the_crossing():
    """The change to a turn is at most (17/6)b. Here b = 3(a/S)^2.
    Apply once to each sign of the Kepler energy."""
    start = unknown("signed initial energy")
    end = unknown("signed final energy")
    X = unknown("turn radius", above=0)
    with given(
        _v <= 2,
        end + _b / (3 * X**3) <= start + _b * (1 / 3 + 5 * _v / 4),
    ):
        return show(end - start <= 17 * _b / 6)


@theorem
def returning_speeds_are_small_at_large_radius():
    """Every point on a returning ascent has v^2 < 4/x by time reversal."""
    X = unknown("turn radius", above=0)
    with given(_v**2 - 4 / _x <= -4 / X):
        return show(_v**2 < 4 / _x)
