"""Lemma h5-mech-k4-ss-01: the squared section amplitude, as a symbolic identity.

What this program checks (exact arithmetic in the unknowns x, y, c; no floats, no points):

  1. `the_amplitude_identity_off_the_circle`: for every x, y, c,
         A0'^2 + B0'^2 = 4 [ c^2 (x^2 + y^2)^2 + x^2 y^2 (1 - c^2)^2 ],
     with A0' = -2 (1 + c^2) x y and B0' = 2 c (y^2 - x^2).  This is a polynomial identity in the
     three unknowns, so it holds for every value of them, not only on the circle.
  2. `the_defect_from_the_circle_is_four_c_squared_times_it`: the same two sides differ by
         A0'^2 + B0'^2 - 4 [ c^2 + x^2 y^2 (1 - c^2)^2 ] = 4 c^2 (x^2 + y^2 - 1) (x^2 + y^2 + 1),
     again for every x, y, c.  This writes out exactly where the constraint enters.
  3. `the_defect_vanishes_on_the_circle`: under the band coordinate x^2 + y^2 = 1, that defect is
     0.
  4. `the_squared_amplitude_is_four_times_c2_plus_t_times_one_minus_c2_squared`: the obligation,
         A0'^2 + B0'^2 = 4 [ c^2 + x^2 y^2 (1 - c^2)^2 ]   whenever x^2 + y^2 = 1,
     shown directly inside `given(x^2 + y^2 == 1)`, and also in the two steps of 1 and the
     constraint.

The source leaf checked the same equality at 24 exact rational points of the circle
(`the_squared_amplitude_is_four_times_c2_plus_t_times_one_minus_c2_squared` in
h4-k4-cnew-exact-section-ripple.chem.py).  This program replaces that point check with the
identity for every value: the unknowns are free, and only the last step uses the constraint.

No `sorry`. No named join. No new rule. No float. The one hypothesis is the band-coordinate
identity x^2 + y^2 = 1 that the task names as an existing dependency; it is used exactly once, in
theorems 3 and the second step of 4, and nowhere else.

Sources: three_bodies/leaves/h4-k4-cnew-exact-section-ripple.chem.py section 2 (read) and its
markdown section 7 (read), where A0' and B0' are defined and the point check is made; note 183
sections 1 to 3 (read, in the parent leaf) for the frame and the section amplitude. No outside
paper. No float run.
"""

from chemlean import *


@theorem
def the_amplitude_identity_off_the_circle():
    """A0'^2 + B0'^2 = 4 [c^2 (x^2 + y^2)^2 + x^2 y^2 (1 - c^2)^2] for every x, y, c, with
    A0' = -2 (1 + c^2) x y and B0' = 2 c (y^2 - x^2)."""
    x, y, c = unknown("x"), unknown("y"), unknown("c")
    a0 = -2 * (1 + c**2) * x * y
    b0 = 2 * c * (y**2 - x**2)
    return show(a0**2 + b0**2 == 4 * (c**2 * (x**2 + y**2) ** 2 + x**2 * y**2 * (1 - c**2) ** 2))


@theorem
def the_defect_from_the_circle_is_four_c_squared_times_it():
    """A0'^2 + B0'^2 - 4 [c^2 + x^2 y^2 (1 - c^2)^2]
    = 4 c^2 (x^2 + y^2 - 1) (x^2 + y^2 + 1) for every x, y, c."""
    x, y, c = unknown("x"), unknown("y"), unknown("c")
    a0 = -2 * (1 + c**2) * x * y
    b0 = 2 * c * (y**2 - x**2)
    return show(
        a0**2 + b0**2 - 4 * (c**2 + x**2 * y**2 * (1 - c**2) ** 2)
        == 4 * c**2 * (x**2 + y**2 - 1) * (x**2 + y**2 + 1)
    )


@theorem
def the_defect_vanishes_on_the_circle():
    """Under x^2 + y^2 = 1, the defect 4 c^2 (x^2 + y^2 - 1) (x^2 + y^2 + 1) is 0, for every x, y,
    c that satisfy the constraint."""
    x, y, c = unknown("x"), unknown("y"), unknown("c")
    with given(x * x + y * y == 1):
        return show(4 * c**2 * (x**2 + y**2 - 1) * (x**2 + y**2 + 1) == 0)


@theorem
def the_squared_amplitude_is_four_times_c2_plus_t_times_one_minus_c2_squared():
    """A0'^2 + B0'^2 = 4 [c^2 + t (1 - c^2)^2] with t = x^2 y^2, on x^2 + y^2 = 1.  Shown for
    every value of the unknowns under the constraint, first via the off-circle identity and then by
    the constraint, and also in one step."""
    x, y, c = unknown("x"), unknown("y"), unknown("c")
    a0 = -2 * (1 + c**2) * x * y
    b0 = 2 * c * (y**2 - x**2)
    with given(x * x + y * y == 1):
        off_circle = show(
            a0**2 + b0**2 == 4 * (c**2 * (x**2 + y**2) ** 2 + x**2 * y**2 * (1 - c**2) ** 2)
        )
        reduced = show(
            4 * (c**2 * (x**2 + y**2) ** 2 + x**2 * y**2 * (1 - c**2) ** 2)
            == 4 * (c**2 + x**2 * y**2 * (1 - c**2) ** 2)
        )
        direct = show(a0**2 + b0**2 == 4 * (c**2 + x**2 * y**2 * (1 - c**2) ** 2))
    return off_circle and reduced and direct
