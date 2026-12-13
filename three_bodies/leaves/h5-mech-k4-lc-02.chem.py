"""Lemma h5-mech-k4-lc-02: the Jordan factor 2/pi >= 1/2 in Prop D(ii).

Claim (LC-02). Let pi > 0 with pi <= 4, in particular the upper bound PI-UP,
pi < 31416/10000 < 4. Then 2/pi >= 1/2. With s = X Y1, r2 = |A|^2,
delta = phi - pi n and |delta| <= pi/4, Jordan's inequality
|sin 2 delta| >= 4 |delta| / pi gives

    |s| = (r2/2) |sin 2 delta|
        >= (r2/2) (4 |delta| / pi)
         = 2 r2 |delta| / pi
        >= r2 |delta| / 2,

and with the threshold (T), |delta| >= 4 M p / (Lambda r2), the parent's step
Lambda |s| >= 2 M p follows.

The proof is exact arithmetic over Q: rational comparisons and multiplication
by nonnegative factors. No float is used and no `sorry`.

PI-UP is machine-checked here, not quoted: `pi` is chemlean's certified pi and
the program asks whether the certified enclosure lies below 31416/10000 and
below 4. The factor 2/pi >= 1/2 is also checked at the one real pi, with no
hypothesis at all. What remains read, and enters as an explicit `given`
hypothesis, is Jordan's inequality JM (on its stated range |delta| <= pi/4) and
the trig reduction JT (s = (r2/2) sin 2 delta); the program reports which
theorems rest on them.
"""

from chemlean import *


@theorem
def the_quoted_pi_bound_is_below_four():
    """31416/10000 < 4, exactly: 31416 < 40000."""
    return show(exact("31416/10000") < 4) and show(31416 < 40000)


@theorem
def two_over_pi_at_the_quoted_bound_is_at_least_one_half():
    """2/(31416/10000) >= 1/2, equivalently 40000 >= 31416."""
    return show(2 / exact("31416/10000") >= exact("1/2")) and show(40000 >= 31416)


@theorem
def the_certified_pi_is_positive_and_below_the_quoted_bound():
    """PI-UP, machine-checked: 0 < pi < 31416/10000 < 4, from chemlean's certified pi."""
    return pi > 0 and pi < exact("31416/10000") and pi < 4


@theorem
def two_over_the_certified_pi_is_at_least_one_half():
    """2/pi >= 1/2 and 4/pi >= 1 at the one real pi, unconditionally."""
    return 2 / pi >= exact("1/2") and 4 / pi >= 1


@theorem
def two_over_pi_is_at_least_one_half_when_pi_is_at_most_four():
    """For every pi > 0 with pi <= 4, 2/pi >= 1/2."""
    pp = unknown("pi", above=0)
    with given(pp <= 4):
        step = show(2 / pp >= 1 / 2)
        return step and show(4 / pp >= 1)


@theorem
def two_over_pi_is_at_least_one_half_from_the_quoted_bound():
    """For every pi > 0 with pi <= 31416/10000, 2/pi >= 1/2."""
    pp = unknown("pi", above=0)
    with given(pp <= exact("31416/10000")):
        below_four = show(pp <= 4)
        factor = show(2 / pp >= 1 / 2)
        return below_four and factor


@theorem
def the_jordan_factor_identity():
    """(r2/2)(4|delta|/pi) = 2 r2 |delta|/pi = (2/pi) r2 |delta|."""
    pp = unknown("pi", above=0)
    r2 = unknown("r2")
    d = unknown("delta_abs")
    with given(r2 >= 0, d >= 0):
        first = show((r2 / 2) * (4 * d / pp) == 2 * r2 * d / pp)
        second = show(2 * r2 * d / pp == (2 / pp) * r2 * d)
        return first and second


@theorem
def the_jordan_factor_gives_the_squared_A_bound():
    """Jordan on |delta| <= pi/4 and 2/pi >= 1/2 give |s| >= r2 |delta| / 2."""
    pp = unknown("pi", above=0)
    r2 = unknown("r2")
    d = unknown("delta_abs")
    q = unknown("sin2delta_abs")
    a = unknown("s_abs")
    with given(
        pp <= 4,
        r2 >= 0,
        d >= 0,
        d <= pp / 4,
        q >= 0,
        q >= 4 * d / pp,
        a == (r2 / 2) * q,
    ):
        step1 = show(a >= (r2 / 2) * (4 * d / pp))
        step2 = show((r2 / 2) * (4 * d / pp) == 2 * r2 * d / pp)
        step3 = show(2 * r2 * d / pp >= r2 * d / 2)
        return step1 and step2 and step3 and show(a >= r2 * d / 2)


@theorem
def the_threshold_step_follows_with_the_jordan_factor_discharged():
    """|s| >= r2 |delta| / 2 and (T) give Lambda |s| >= 2 M p."""
    pp = unknown("pi", above=0)
    r2 = unknown("r2")
    d = unknown("delta_abs")
    q = unknown("sin2delta_abs")
    a = unknown("s_abs")
    lam = unknown("Lambda")
    mass = unknown("M")
    p = unknown("p")
    with given(
        pp <= 4,
        r2 >= 0,
        d >= 0,
        d <= pp / 4,
        q >= 4 * d / pp,
        a == (r2 / 2) * q,
        lam > 0,
        mass > 0,
        p > 0,
        lam * r2 * d >= 4 * mass * p,
        example=[pp == 4, r2 == 1, d == 1, q == 2, a == 1, lam == 4, mass == 1, p == 1],
    ):
        bound = show(a >= r2 * d / 2)
        scaled = show(lam * a >= lam * (r2 * d / 2), using=[bound])
        identity = show(lam * (r2 * d / 2) == lam * r2 * d / 2)
        threshold = show(lam * r2 * d / 2 >= 2 * mass * p)
        return bound and scaled and identity and threshold and show(lam * a >= 2 * mass * p)
