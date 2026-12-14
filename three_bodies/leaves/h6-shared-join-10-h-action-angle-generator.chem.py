"""Scalar checks for the shared join h6-shared-join-10-h-action-angle-generator
(see the .md beside this file).

The join is the action-angle generator chain

    H = -mu^3/(2 I^2)  =>  dH/dI = mu^3/I^3 = omega  =>  dI/dH = 1/omega,
    X_I = (dI/dH) X_H = (1/omega) X_H,

and, in an action-angle chart (lambda, I) with the standard orientation
`{lambda, I} = 1` (form dlambda ^ dI), the field of the action is `X_I = d/dlambda`.

The hand proof (the .md) is the standard action-angle argument over the stated base
(section B): Kepler's energy and semimajor-axis relation and third law, the chain rule for
differentials, and the existence of the Delaunay chart.  This program checks
only the finite exact algebra of that chain:

  * `H = -mu^3/(2 I^2)` follows from `I^2 = mu^2 a` and `H = -mu/(2a)`, at exact rationals and
    symbolically;
  * `d/dI(-mu^3/(2 I^2)) = mu^3/I^3` by exact symbolic differentiation;
  * the reciprocal `dI/dH = I^3/mu^3 = 1/omega` multiplies back to one;
  * `X_{f(H)} = f'(H) X_H` on a general quadratic `f` in the plane, so `X_I = (1/omega) X_H`;
  * the Fourier-mode action of `X_I = d/dlambda`: mode `k` gains the exact factor `i k`, and
    the primitive coefficient `1/(i k omega)` times the generator coefficient `i k omega` is
    one, with `i^2 = -1` and `1/i = -i`;
  * sharpness: a critical point (`h' = 0`) admits two action branches for one energy, so `I` is
    not a function of `H`; an independent second action is not a function of `H` and violates
    the identity; the opposite orientation flips the sign of `X_I`.

It proves no inverse-function theorem, no existence of action-angle coordinates, no Kepler
orbit theory, and no statement about flows or limits.  Those are the hand proof's base
(section B of the .md).  No float is used, and there is no sorry.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------- exact complex arithmetic

IU = (Fraction(0), Fraction(1))  # the exact imaginary unit i


def cx(re, im=0):
    return (Fraction(re), Fraction(im))


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cdiv(a, b):
    den = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / den, (a[1] * b[0] - a[0] * b[1]) / den)


# ---------------------------------------------------------------- the Delaunay chain


@theorem
def the_delaunay_energy_is_minus_mu_cubed_over_two_I_squared():
    """The Delaunay action is `I = mu sqrt(a)`, so `I^2 = mu^2 a`; the Kepler energy is
    `H = -mu/(2a)`.  Substituting `a = I^2/mu^2` gives `H = -mu^3/(2 I^2)`.  Exact symbolic
    identity; the next theorem evaluates the exact instance `mu = 2`, `a = 9/4`."""
    act = unknown("I", above=0)
    mu = unknown("mu", above=0)
    a = act * act / (mu * mu)
    return show(-mu / (2 * a) == -(mu**3) / (2 * act * act))


@theorem
def the_delaunay_energy_instance_is_exact():
    """At `mu = 2`, `a = 9/4`: `I^2 = mu^2 a = 9`, `H = -mu/(2a) = -4/9`, and
    `-mu^3/(2 I^2) = -8/18 = -4/9`.  Exact rationals, no float."""
    mu = Fraction(2)
    a = Fraction(9, 4)
    I2 = mu * mu * a
    return (
        show(Fraction(9) == I2)
        and show(-mu / (2 * a) == Fraction(-4, 9))
        and show(-(mu**3) / (2 * I2) == Fraction(-4, 9))
    )


@theorem
def the_mean_motion_is_the_derivative_of_the_energy():
    """`d/dI(-mu^3/(2 I^2)) = mu^3/I^3`, which is `omega = a^(-3/2) = mu^3/I^3` for the
    Delaunay action.  Exact symbolic differentiation in `I`."""
    act = unknown("I", above=0)
    mu = unknown("mu", above=0)
    energy = -(mu**3) / (2 * act * act)
    d_energy = change(energy, [(act, 1)])
    return show(d_energy == mu**3 / act**3)


@theorem
def the_inverse_frequency_is_the_reciprocal_of_the_mean_motion():
    """The one-variable inverse-function step: with `omega = mu^3/I^3 > 0`, the derivative of
    the inverse is `dI/dH = 1/omega = I^3/mu^3`, and `(1/omega) * omega = 1`, so
    `X_I = (1/omega) X_H` has the same direction and no missing factor."""
    act = unknown("I", above=0)
    mu = unknown("mu", above=0)
    omega = mu**3 / act**3
    return show(1 / omega == act**3 / mu**3) and show((1 / omega) * omega == 1)


@theorem
def the_field_of_a_function_of_H_chains():
    """In the plane with `{x,y} = 1` and `X_F = (F_y, -F_x)`, take `H = x^2 + y^2` and a
    general quadratic `f(H) = a1 H + a2 H^2`.  Then `X_{f(H)} = f'(H) X_H` with
    `f'(H) = a1 + 2 a2 H`, component by component.  The consumer's `I = f(H)` with
    `f' = 1/omega` is this identity, not a chain of separate facts."""
    x = unknown("x")
    y = unknown("y")
    a1, a2 = unknown("a1"), unknown("a2")
    H = x * x + y * y
    F = a1 * H + a2 * H * H
    H_x = change(H, [(x, 1)])
    H_y = change(H, [(y, 1)])
    F_x = change(F, [(x, 1)])
    F_y = change(F, [(y, 1)])
    f_prime = a1 + 2 * a2 * H
    return show(F_y == f_prime * H_y) and show(F_x == f_prime * H_x)


# ---------------------------------------------------------------- the action-angle chart


def bracket(u, v, pairs):
    """The Poisson bracket `{u,v} = sum_j (u_{q_j} v_{p_j} - u_{p_j} v_{q_j})` of a Darboux
    chart with conjugate pairs `(q_j, p_j)`."""
    total = Fraction(0)
    for q, p in pairs:
        total = (
            total
            + change(u, [(q, 1)]) * change(v, [(p, 1)])
            - change(u, [(p, 1)]) * change(v, [(q, 1)])
        )
    return total


@theorem
def the_action_field_is_the_angle_derivative():
    """In a Darboux chart `(lambda, I)` with `{lambda, I} = 1`, compute the bracket of a general
    quadratic `u` with `I`: `{u, I} = u_lambda`.  So `X_I u = {u, I} = d u/d lambda` for every
    quadratic `u`, and the two coordinate values `{lambda, I} = 1`, `{I, I} = 0` show the field
    has only the `lambda` direction with coefficient one."""
    lam = unknown("lam")
    act = unknown("act")
    u0, u1, u2, u3, u4 = (unknown(n) for n in ("u0", "u1", "u2", "u3", "u4"))
    u = u0 + u1 * lam + u2 * act + u3 * lam * act + u4 * lam * lam
    pairs = [(lam, act)]
    lam_act = bracket(lam, act, pairs)
    act_act = bracket(act, act, pairs)
    x_i_u = bracket(u, act, pairs)
    d_lambda_u = change(u, [(lam, 1)])
    return (
        show(lam_act == Fraction(1)) and show(act_act == Fraction(0)) and show(x_i_u == d_lambda_u)
    )


@theorem
def the_opposite_orientation_flips_the_sign():
    """With the opposite form `dI ^ dlambda` every bracket changes sign, so `{lambda, I} = -1`
    and `X_I u = {u, I} = -d u/d lambda`.  The orientation is part of the statement, not a
    convention that may drift; the sign is fixed by `{lambda, I} = 1`, the convention SA4 states
    and the consumer's mode reconstruction uses."""
    lam = unknown("lam")
    act = unknown("act")
    u0, u1, u2, u3, u4 = (unknown(n) for n in ("u0", "u1", "u2", "u3", "u4"))
    u = u0 + u1 * lam + u2 * act + u3 * lam * act + u4 * lam * lam
    opposite = -bracket(u, act, [(lam, act)])
    opposite_coordinate = -bracket(lam, act, [(lam, act)])
    return show(opposite_coordinate == Fraction(-1)) and show(opposite == -change(u, [(lam, 1)]))


# ---------------------------------------------------------------- Fourier mode algebra


@theorem
def the_imaginary_unit_and_its_reciprocal_are_exact():
    """`i^2 = -1` and `1/i = -i`, the two exact facts the mode coefficient uses."""
    return show(cmul(IU, IU) == cx(-1)) and show(cdiv(cx(1), IU) == cx(0, -1))


@theorem
def the_action_generator_is_the_angle_derivative_on_each_mode():
    """On `e^{i k lambda}` the field `X_I = d/dlambda` multiplies the coefficient by `i k`.
    For `omega = 3/2` the generator `X_H = omega X_I` multiplies by `omega i k`, and the
    primitive coefficient `1/(omega i k)` times that is exactly one for every sampled mode
    `k = 1, -1, 2, -2`.  This is the Fourier algebra the consumer's `chi_D` uses."""
    omega = cx(Fraction(3, 2))
    rates = {}
    primitives = {}
    for k in (1, -1, 2, -2):
        rate = cmul(omega, cmul(IU, cx(k)))
        rates[k] = rate
        primitives[k] = cdiv(cx(1), rate)
    recovered = {k: cmul(rates[k], primitives[k]) for k in rates}
    return show(recovered == {k: cx(1) for k in rates})


# ---------------------------------------------------------------- sharpness


@theorem
def a_critical_point_gives_two_action_branches_for_one_energy():
    """`h(I) = I^2` has `h'(0) = 0`, and `H = 1/4` has the two action solutions `I = +-1/2`.
    So `I` is not a function of `H` at a critical point, and `dI/dH = 1/omega` has no meaning
    there.  The hypothesis `omega != 0` is necessary, not decorative."""
    return (
        show(Fraction(1, 2) * Fraction(1, 2) == Fraction(1, 4))
        and show(Fraction(-1, 2) * Fraction(-1, 2) == Fraction(1, 4))
        and show(Fraction(1, 2) != Fraction(-1, 2))
        and show(2 * Fraction(0) == Fraction(0))
    )


@theorem
def an_independent_second_action_is_not_a_function_of_H():
    """In two action-angle pairs `(lambda_j, I_j)` with `{lambda_j, I_k} = delta_jk`, take
    `H = I_1` (so `omega = 1`) and the independent action `I_2`.  The brackets give
    `X_{I_2} lambda_1 = {lambda_1, I_2} = 0`, while `(1/omega) X_H lambda_1 =
    {lambda_1, I_1} = 1`.  The fields differ, so `X_I = (1/omega) X_H` uses `I = f(H)`; it is
    false for a general action coordinate."""
    lam1, lam2, act1, act2 = (unknown(n) for n in ("lam1", "lam2", "act1", "act2"))
    pairs = [(lam1, act1), (lam2, act2)]
    return (
        show(bracket(lam1, act2, pairs) == Fraction(0))
        and show(bracket(lam1, act1, pairs) == Fraction(1))
        and show(bracket(lam1, act2, pairs) != bracket(lam1, act1, pairs))
    )
