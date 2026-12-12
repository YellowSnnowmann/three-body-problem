"""The motion keeps volume, so a bounded region that it never leaves is made of whole motions.

A part of `what_staying_rests_on.chem.py`. It stands for the `sorry` of
`no_wall_is_crossed_one_way_only` (Liouville's theorem, only quoted there, and nothing rests on it).
It has no `sorry`.

**The statement.** Take places x and velocities v seen from the common centre, with x' = v and
v' = g(x), the pull. Let A be closed and bounded, with no two bodies at one place, the closure of
its inside, and never left by a motion from it. Then each point of A comes from A, for all time
back, and the edge of A is made of whole motions.

**The idea.** A step of time k is made of two parts: a *kick*, (x, v) to (x, v + k g(x)), and then a
*drift*, (x, v) to (x + k v, v). Each moves each slice along itself without stretching it, so it
keeps volume exactly. Many small steps come as near as wanted to the true motion.

**The tree.** S: shown here or in the file named. W: in words.

- 1. A kick then a drift is x + k v + k^2 g(x) and v + k g(x): S, `a_kick_then_a_drift`.
- 2. Let e be how far the steps are off from the motion. One step makes of e at most
  e + k ((1 + L) e + Q k): S, `one_step_adds_at_most_this`. Then e <= 2 Q k t while t <= h and
  h (1 + L) <= 1/2: S, `the_steps_stay_near_the_motion`. So e goes to 0 with k, at the time h.
- 3. A kick and a drift keep volume (Cavalieri): W.
- 4. So the motion for a short time h does not shrink the volume of A: W, join 3.
- 5. So it takes A onto all of A: W, join 4.

**Joined by reading.** No program checks these.

1. The motion from each point of A is there and is one, for a time h that is the same for all of A,
   with distances at least d / 2 (`fact_one_step_exists`, `fact_the_motion_goes_on`), and it obeys
   |u(t + k) - u(t) - k F(u(t))| <= C k^2 (`fact_a_motion_exists.the_limit_obeys_the_inequality`).
   Here F(x, v) = (v, g(x)), g is at most G and differs by at most L a unit
   (`fact_one_step_exists`), and e = |x of the steps - x| + |v of the steps - v|. These give the
   line of `each` in 2, with Q = G + 2 C, as long as the steps keep distances at least d / 2,
   which they do for small k since e is small.
2. *Cavalieri* (textbook). Each slice x = const is moved by a kick along v as one piece, and each
   slice v = const by a drift along x. So both keep the volume of each set, and so do n of them in a
   row. The places and velocities seen from the centre are some of these arrows, and the same holds.
3. Let B be the image of A by the motion for the time h: it is closed and bounded, as the motion
   depends on its start without a jump. The image of A by n = h / k steps lies within e of B, by 2,
   and has the volume of A. The volume of the points within e of a closed bounded B comes down to
  the
   volume of B as e goes to 0 (textbook). So the volume of B is at least that of A.
4. B is a part of A. So A without B has no volume. It is open in A. A nonempty part of A that is
   open in A holds points of the inside of A, and then a small ball of them, with volume. So it is
   empty: B = A. The motion run back is a motion too (turn v round), so the motion for the time h
   takes the inside onto the inside and the edge onto the edge. Repeat it.

    uv run chemlean --evidence three_bodies/fact_volume_is_kept.chem.py
"""

from chemlean import *

_x, _v, _g = unknown("x"), unknown("v"), unknown("g")
_k = unknown("k", above=0)


@theorem
def a_kick_then_a_drift():
    """The kick takes v to v + k g, and the drift then takes x to x + k (v + k g)."""
    after = _v + _k * _g
    return show(_x + _k * after == _x + _k * _v + _k**2 * _g)


_a, _b = unknown("a"), unknown("b")  # |x off| and |v off|
_a2, _b2 = unknown("a'"), unknown("b'")
_top, _lip, _err = unknown("G"), unknown("L", above=0), unknown("C", above=0)


@theorem
def one_step_adds_at_most_this():
    """With a' <= a + k b + k^2 (G + C) and b' <= b + k L a + C k^2: a' + b' is at most
    (a + b) + k ((1 + L) (a + b) + (G + 2 C) k).
    """
    with given(
        _a >= 0,
        _b >= 0,
        _a2 <= _a + _k * _b + _k**2 * (_top + _err),
        _b2 <= _b + _k * _lip * _a + _err * _k**2,
    ):
        whole = _a + _b
        return show(
            _a2 + _b2 <= whole + _k * ((1 + _lip) * whole + (_top + 2 * _err) * _k),
            using=[_k * _a >= 0, _k * _lip * _b >= 0],
        )


_gap, _gap2, _passed = unknown("e"), unknown("e'"), unknown("t")
_span, _much = unknown("h", above=0), unknown("Q", above=0)


@theorem
def the_steps_stay_near_the_motion():
    """If e' <= e + k ((1 + L) e + Q k), from e = 0, then e <= 2 Q k t while t <= h, if
    h (1 + L) <= 1/2. `each` is the theorem above, with Q = G + 2 C.
    """
    with given(_span * (1 + _lip) <= exact(1) / 2):
        return repeats(
            [(_gap, _gap2), (_passed, _passed + _k)],
            start=[(_gap, 0), (_passed, 0)],
            keeps=[
                _passed >= 0,
                _gap <= 2 * _much * _k * _passed,
            ],
            new=[_gap2],
            each=[_passed + _k <= _span, _gap2 <= _gap + _k * ((1 + _lip) * _gap + _much * _k)],
            using=[
                (1 + _lip) * _gap <= (1 + _lip) * (2 * _much * _k * _passed),
                _passed <= _span,
                (1 + _lip) * (2 * _much * _k * _passed) <= (1 + _lip) * (2 * _much * _k * _span),
                2 * _much * _k * (_span * (1 + _lip)) <= _much * _k,
                _k * ((1 + _lip) * _gap) <= _k * (_much * _k),
            ],
        )
