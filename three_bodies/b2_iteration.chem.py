"""Exact constants and identities in the invariant circle argument of note 22.

Joined by reading. The norm inequalities, exactness of the section, Fourier
estimates and infinite iteration are proved on paper. b2_barrier.py supplies
the bounds at the first step. These scalar checks neither use the old KAM
theorem nor claim the existence of the circle on their own.
"""

from chemlean import *

_DELTA = exact("1/1000")
_ERROR = exact("2e-22")
_QUADRATIC = exact(70_000_000)
_ROOM = exact("3/100")
_LOW = exact("88/100")
_TWIST = exact("6/100")


@theorem
def the_integer_obstruction_is_smaller_than_one():
    """If |kw-p| < 1/(4k), use the two roots of 5t²-5t+1 to bound the integer."""
    root = unknown("root", above=0)
    w, other = (5 + root) / 10, (5 - root) / 10
    return (
        show(5 * w**2 - 5 * w + 1 == (root**2 - 5) / 20)
        and show(w + other == 1)
        and show(5 * w * other - 1 == (5 - root**2) / 20)
        and 5 / 4 * (sqrt(5) / 5 + 1 / 4) < 1
    )


@theorem
def the_fourier_solver_costs_half_over_delta():
    """After Parseval and the spacing sum, square the last comparison."""
    return 4 * pi / (1 + 4 * pi * _DELTA) > 12 and 2 * 16 / 12**2 <= 1 / 4


@theorem
def determinant_one_controls_the_second_diagonal():
    """(1+p)d - q T = 1 implies (1+p)(d-1) = q T - p."""
    p, q, d, t = unknown("p"), unknown("q"), unknown("d"), unknown("T")
    with given((1 + p) * d - q * t == 1):
        return show((1 + p) * (d - 1) == q * t - p)


@theorem
def the_mean_error_is_quadratic_after_integration():
    """Pointwise identity before integrating the exact differential (v E1)'."""
    v, b = unknown("v"), unknown("v rate")
    a, e, f, de = unknown("angle rate"), unknown("E1"), unknown("E2"), unknown("E1 rate")
    difference = (v + f) * (a + de) - v * a
    normal = a * f - b * e
    return show(difference == normal + change(v * e, [(v, b), (e, de)]) + f * de)


@theorem
def frame_and_domain_bounds():
    """Both frame row sums and both inverse row sums are below two."""
    high, slope = exact("1.12"), exact(".75")
    return (
        high + slope < 2
        and slope + 1 / _LOW < 2
        and 1 / 10 / (15 / 100 - 6 / 100) / _LOW**2 < 3
        and 8 / 1000 + 9 / 1000 + _ROOM < 1 / 20
        and 6 / 100 + _ROOM < 15 / 100
        and 2 * _ERROR / _DELTA < 1 / 2
        and (2 + 3 * 2) / (1 / 2) <= 16
    )


@theorem
def both_cohomological_equations_fit():
    """Coefficients of e/delta for W2 and e/delta² for W1, then of the correction."""
    return 1 + (2 * _DELTA + 3) / _TWIST <= 52 and (2 * _DELTA + 3 * 52) / 2 <= 79 and 2 * 79 <= 160


@theorem
def the_new_error_is_quadratic():
    """The constant mode, frame defect and nonlinear remainder, all in e²/delta⁴."""
    remainder = 2 / _ROOM**2
    return (
        160 * _ERROR / _DELTA**2 < _ROOM / 2
        and remainder < 2300
        and 2 * (_DELTA**3 + 18 * 79 * _DELTA) + 2300 * 160**2 < _QUADRATIC
        and _QUADRATIC * _ERROR / _DELTA**4 < 1 / 32
        and 2**4 / 32 < 1
    )


@theorem
def the_strips_and_twist_survive_all_steps():
    """Sum the majorants by their ratios. The twist comparison uses both inverse slopes."""
    total = 160 * _ERROR / _DELTA**3 / (1 - 2**3 / 32)
    twist_loss = total * (4 / _ROOM**2 / _LOW**2 + 2 / _ROOM / _LOW**3)
    return (
        1 / 125 - 3 * _DELTA / (1 - 1 / 2) == 1 / 500
        and total < exact("1e-9")
        and 8 / 1000 + total < 9 / 1000
        and 52 / 1000 + total < 6 / 100
        and 1 / 10 + total < 12 / 100
        and 72 / 100 + total < 75 / 100
        and 67 / 1000 - twist_loss > _TWIST
        and 1 - 6 / 100 > 9 / 10
    )
