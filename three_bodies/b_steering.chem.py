"""Scalar checks for the steering field in note 24.

Hand joins: note 24 supplies the slow-variable reduction, the sign-based
branch choice, and the leading-field coefficient ranges. J is rotation by
+90 degrees; deriving rdot = D sin(theta) and thetadot = -C + D cos(theta)/r
from that vector field is not checked here. The trig bounds on cos(2 theta)
are used as scalar inputs below. These claims check the resulting estimates
for L = r + sin(2 theta)/1000 on 5 <= r <= 7.
"""

from chemlean import *

_FACTOR = exact("1/500")


@theorem
def cosine_over_radius_is_small():
    """For r>=5 and |cos(theta)|<=1, q=cos(theta)/r lies in [-1/5,1/5]."""
    co, r = unknown("cos theta"), unknown("r", above=0)
    q = co / r
    with given(co >= -1, co <= 1, r >= 5):
        return show(q >= exact("-1/5")) and show(q <= exact("1/5"))


@theorem
def branch_zero_small_sine_has_negative_angular_rate():
    """On branch 0, q=cos(theta)/r and D<0 imply thetadot<-3/5."""
    c, d, q = unknown("C"), unknown("D"), unknown("q equals cos theta over r")
    with given(c > 20, c < 30, d > -23, d < -15, q >= exact("-1/5"), q <= exact("1/5")):
        return show(-c + d * q < exact("-3/5"))


@theorem
def branch_pi_small_sine_has_negative_angular_rate():
    """On branch pi, q=cos(theta)/r and D>0 imply thetadot<=-3/5."""
    c, d, q = unknown("C"), unknown("D"), unknown("q equals cos theta over r")
    with given(
        c > 1,
        c < 3,
        d > exact("1/2"),
        d < 2,
        q >= exact("-1/5"),
        q <= exact("1/5"),
    ):
        return show(-c + d * q <= exact("-3/5"))


@theorem
def branch_zero_large_sine_has_bounded_angular_rate():
    """On branch 0, the full angular rate lies strictly between -35 and 35."""
    c, d, q = unknown("C"), unknown("D"), unknown("q equals cos theta over r")
    with given(c > 20, c < 30, d > -23, d < -15, q >= exact("-1/5"), q <= exact("1/5")):
        rate = -c + d * q
        return show(rate > -35) and show(rate < 35)


@theorem
def branch_pi_large_sine_has_bounded_angular_rate():
    """On branch pi, the full angular rate lies strictly between -35 and 35."""
    c, d, q = unknown("C"), unknown("D"), unknown("q equals cos theta over r")
    with given(
        c > 1,
        c < 3,
        d > exact("1/2"),
        d < 2,
        q >= exact("-1/5"),
        q <= exact("1/5"),
    ):
        rate = -c + d * q
        return show(rate > -35) and show(rate < 35)


@theorem
def the_small_sine_trig_bound_is_positive():
    """If |sin(theta)|<=1/2, then cos(2 theta)>=1/2."""
    s = unknown("sin theta")
    with given(s**2 <= exact("1/4")):
        return show(1 - 2 * s**2 >= exact("1/2"))


@theorem
def the_small_sine_radial_component_is_nonpositive():
    """The sign-selected branches have D sin(theta)<=0 throughout the small-sine region."""
    s, d = unknown("sin theta"), unknown("D")
    with given(s >= 0, d < 0, example=[s == 0, d == -1]):
        branch_zero = show(d * s <= 0)
    with given(s < 0, d > 0, example=[s == -1, d == 1]):
        branch_pi = show(d * s <= 0)
    return branch_zero and branch_pi


@theorem
def the_small_sine_branch_decreases_l():
    """If rdot<=0, cos(2theta)>=1/2 and thetadot<=-3/5, then L'<=-3/5000."""
    radial, twice_cos, angular = (
        unknown("rdot"),
        unknown("cos 2 theta"),
        unknown("thetadot"),
    )
    with given(radial <= 0, twice_cos >= exact("1/2"), angular <= exact("-3/5")):
        return show(radial + _FACTOR * twice_cos * angular <= -exact("3/5000"))


@theorem
def the_large_sine_radial_loss_is_at_least_a_quarter():
    """For the selected branch and |sin(theta)|>=1/2, D sin(theta)<=-1/4."""
    s, d = unknown("sin theta"), unknown("D")
    with given(
        s >= exact("1/2"),
        d < -15,
        example=[s == exact("1/2"), d == -20],
    ):
        branch_zero = show(d * s <= exact("-1/4"))
    with given(
        s <= exact("-1/2"),
        d > exact("1/2"),
        example=[s == exact("-1/2"), d == 1],
    ):
        branch_pi = show(d * s <= exact("-1/4"))
    return branch_zero and branch_pi


@theorem
def the_large_sine_trig_product_is_bounded():
    """The product cos(2theta)*thetadot is <=35 when both factors have modulus <=1 and <=35."""
    twice_cos, angular = unknown("cos 2 theta"), unknown("thetadot")
    with given(
        twice_cos >= -1,
        twice_cos <= 1,
        angular >= -35,
        angular <= 35,
    ):
        return show(twice_cos * angular <= 35)


@theorem
def the_large_sine_branch_decreases_l():
    """rdot<=-1/4 and the angular bounds imply L'<0."""
    radial, product = unknown("rdot"), unknown("cos 2theta times thetadot")
    with given(radial <= exact("-1/4"), product <= 35):
        return show(radial + _FACTOR * product <= -exact("9/50"))
