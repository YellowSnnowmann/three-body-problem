"""The velocities of a way of states that keeps the energy and the spin, written down.

A part of `what_staying_rests_on.chem.py`. With the theorems there on the shape number, it stands
for the `sorry` of `energy_and_spin_wall_in_no_start`: "the pieces make one way without a jump".
It has no `sorry`. It is not read in a source.

**The words.** Places x_i and velocities v_i are seen from the common centre. I = the sum of
m_i |x_i|^2, J the inertia of the places (J w = the sum of m_i x_i x (w x x_i)), c the spin,
T the energy of motion, U the stored energy, and W = -E > 0, so that T = U - W.

**The velocities.** At places x, take

    v_i = w x x_i + a x_i,    with J w = c and a^2 = (2 T - c.w) / I.

It has the spin c and the momentum 0, and its energy of motion is T. It is there when c.w <= 2 T.
If the places lie in the plane across c, then w = c / I.

**The way, piece by piece.** S: shown here or in `what_staying_rests_on`. W: in words.

- 1. *At the start.* The velocities with spin c and energy T at fixed places are w x x + u, with u
  a velocity with no momentum and no spin, and c.w + |u|^2 = 2 T, where |u|^2 is the sum of
  m_i |u_i|^2: S, `the_turning_part_and_the_rest_do_not_mix`. That is a sphere or a point, and u
  has at least three free numbers in a plane or in space, so the sphere is in one piece: W. So go on
  it from v to the velocities above, as u = a x is one such u.
- 2. *Turn the places until they lie flat across the spin.* Seen from the places, c points along a
  unit arrow n, and c.w = |c|^2 (n1^2 / J1 + n2^2 / J2 + n3^2 / J3), with n3 across the plane of
  the three, so J3 = J1 + J2. Shrink n1 and n2 to 0 in the same share: c.w only falls, so the
  velocities are there all along: S, `turning_flat_needs_less_motion`. Turning keeps U, and so T.
- 3. *In the plane.* The velocities above have the spin and the energy: S,
  `the_velocities_have_the_spin_and_the_energy`. They are there where the shape fits at its size.
- 4. *Change the shape and the size.* The theorems of `what_staying_rests_on`: go to the scale
  U1 / (2 W); shrink the shortest side, and U^2 I rises; on a line go the way that rises; the size
  passes any bound before two meet.

**Joined by reading.** No program checks these.

1. A sphere with at least two dimensions is in one piece, and so the first piece is a way.
2. Each formula is without a jump where it is used: J w = c has one w for three bodies not on a
   line, and on a line across c the same w = c / I x c-hat. No two bodies meet on the way.
3. Where one piece ends the next begins, at the same places and velocities.
4. On a line, a body's spin has no part along the line, so n1 = 0 there, with n1 along the line.
5. The joins of `energy_and_spin_wall_in_no_start` with the theorems of its file.

    uv run chemlean --evidence three_bodies/fact_a_way_of_states.chem.py
"""

from chemlean import *

_m = [unknown(f"m{i}", above=0) for i in (1, 2, 3)]


def _dot(one, other):
    return sum(a * b for a, b in zip(one, other, strict=True))


def _across(one, other):
    (a, b, c), (x, y, z) = one, other
    return [b * z - c * y, c * x - a * z, a * y - b * x]


@theorem
def the_turning_part_and_the_rest_do_not_mix():
    """Let u have no spin, sum m x x u = 0. Then sum m (w x x).u = w.(sum m x x u) = 0. So with
    v = w x x + u the energy of motion is that of w x x, which is c.w / 2, and that of u. And the
    spin of v is J w = c.
    """
    w = [unknown("w" + k) for k in "xyz"]
    places = [[unknown(f"n68_25{k}") for k in "xyz"] for i in (1, 2, 3)]
    rest = [[unknown(f"u{k}{i}") for k in "xyz"] for i in (1, 2, 3)]
    turned = [_across(w, x) for x in places]
    mixed = sum(m * _dot(t, u) for m, t, u in zip(_m, turned, rest, strict=True))
    turns = [_across(x, u) for x, u in zip(places, rest, strict=True)]
    spin = [sum(m * one[k] for m, one in zip(_m, turns, strict=True)) for k in range(3)]
    inertia = [_across(x, t) for x, t in zip(places, turned, strict=True)]
    jw = [sum(m * one[k] for m, one in zip(_m, inertia, strict=True)) for k in range(3)]
    turning = sum(m * _dot(t, t) for m, t in zip(_m, turned, strict=True))
    return show(mixed == _dot(w, spin)) and show(turning == _dot(w, jw))


@theorem
def turning_flat_needs_less_motion():
    """With J3 = J1 + J2, and s the share left of n1 and n2: n3^2 = 1 - s^2 (n1^2 + n2^2), and
    n1^2 s^2 / J1 + n2^2 s^2 / J2 + n3^2 / J3 is 1 / J3 + s^2 times what is not below 0. So it is
    at most what it is at s = 1, and it is 1 / J3 at s = 0.
    """
    one, two = unknown("J1", above=0), unknown("J2", above=0)
    n1, n2 = unknown("n1"), unknown("n2")
    share = unknown("s")
    three = one + two

    def number(s):
        flat = 1 - s**2 * (n1**2 + n2**2)
        return (s * n1) ** 2 / one + (s * n2) ** 2 / two + flat / three

    gain = n1**2 * (1 / one - 1 / three) + n2**2 * (1 / two - 1 / three)
    same = show(number(share) == 1 / three + share**2 * gain)
    with given(share >= 0, share <= 1):
        first = show(1 / one - 1 / three >= 0) and show(1 / two - 1 / three >= 0)
        more = show(
            gain >= 0,
            using=[
                n1**2 * (1 / one - 1 / three) >= 0,
                n2**2 * (1 / two - 1 / three) >= 0,
            ],
        )
        less = show(share**2 * gain <= gain, using=[(1 - share**2) * gain >= 0, more])
    return same and first and more and less


@theorem
def the_velocities_have_the_spin_and_the_energy():
    """In the plane across c, with I = sum m |x|^2 about the centre, w = c / I, and
    a^2 I = 2 T - c^2 / I: the momentum is 0, the spin is c, and the energy of motion is T.
    """
    m1, m2, m3 = _m
    x1, y1, x2, y2 = (unknown(n) for n in ("x1", "y1", "x2", "y2"))
    x = [x1, x2, -(m1 * x1 + m2 * x2) / m3]
    y = [y1, y2, -(m1 * y1 + m2 * y2) / m3]
    size = sum(m * (a**2 + b**2) for m, a, b in zip(_m, x, y, strict=True))
    w, a = unknown("w"), unknown("a")
    vx = [w * -b + a * p for p, b in zip(x, y, strict=True)]
    vy = [w * p + a * b for p, b in zip(x, y, strict=True)]
    momentum = show(sum(m * v for m, v in zip(_m, vx, strict=True)) == 0) and show(
        sum(m * v for m, v in zip(_m, vy, strict=True)) == 0
    )
    spin = sum(m * (p * v - b * u) for m, p, b, u, v in zip(_m, x, y, vx, vy, strict=True))
    moving = sum(m * (u**2 + v**2) for m, u, v in zip(_m, vx, vy, strict=True)) / 2
    turns = show(spin == w * size)
    energy = show(moving == (w**2 + a**2) * size / 2)
    c, whole, kinetic = unknown("c"), unknown("I", above=0), unknown("T")
    with given(w * whole == c, a**2 * whole == 2 * kinetic - c * w):
        right = show((w**2 + a**2) * whole / 2 == kinetic, using=[w * (w * whole) == w * c])
    return momentum and turns and energy and right
