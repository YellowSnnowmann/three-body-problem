# h5-mech-k4-ss-01: the squared section amplitude, as a symbolic identity

Obligation, from section 2 of
[h4-k4-cnew-exact-section-ripple](h4-k4-cnew-exact-section-ripple.totum.py) and its markdown
section 7, where the old gap is a point check only:

> With `A0' = -2 (1 + c^2) x y`, `B0' = 2 c (y^2 - x^2)`, and `x^2 + y^2 = 1`,
> `A0'^2 + B0'^2 = 4 [c^2 + x^2 y^2 (1 - c^2)^2]`,
> as a symbolic polynomial identity, not only at points.

Dependency named by the task: **x^2 + y^2 = 1** (the band coordinate), used once, as a `given`.

Status: **proved.** The identity is shown for every value of the unknowns `x, y, c` that satisfy
the one stated hypothesis. There is no `sorry`, no named join and no new rule. The companion
program [h5-mech-k4-ss-01.totum.py](h5-mech-k4-ss-01.totum.py) checks every line in exact rational
arithmetic; `uv run totum` says "ok (4 theorems; resting 2 on assumptions)". The two are the
theorems that carry the same one assumption `x^2 + y^2 = 1` (the vanishing of the defect, and the
obligation itself); the other two theorems rest on nothing. `--sorries` lists nothing.

## 1. What the source checked, and what changes

The source theorem
`the_squared_amplitude_is_four_times_c2_plus_t_times_one_minus_c2_squared` evaluated both sides
at 24 exact rational points of the circle (`c` in four values, `s = tan(theta/2)` in six, with
`x = (1 - s^2)/(1 + s^2)`, `y = 2s/(1 + s^2)`). Twenty-four points are finitely many; the
identity could still fail at a point not sampled. The markdown called it a "two-line symbolic
identity" but the program did not show it symbolically.

This leaf shows it for the free unknowns. The larger statement is true, so nothing is weakened:
the point check is now a corollary, and the source theorem could be replaced by a call to this
one.

## 2. The proof

Write `t = x^2 y^2`. Expanding the two definitions,

    A0'^2 = 4 (1 + c^2)^2 x^2 y^2 = 4 (1 + c^2)^2 t,
    B0'^2 = 4 c^2 (y^2 - x^2)^2.

Using `(y^2 - x^2)^2 = (x^2 + y^2)^2 - 4 x^2 y^2 = (x^2 + y^2)^2 - 4 t`, the sum is

    A0'^2 + B0'^2 = 4 (1 + c^2)^2 t + 4 c^2 [ (x^2 + y^2)^2 - 4 t ]
                  = 4 c^2 (x^2 + y^2)^2 + 4 t [ (1 + c^2)^2 - 4 c^2 ]
                  = 4 c^2 (x^2 + y^2)^2 + 4 t (1 - c^2)^2,

because `(1 + c^2)^2 - 4 c^2 = (1 - c^2)^2`. That is theorem
`the_amplitude_identity_off_the_circle`: an identity in `x, y, c`, with no hypothesis. It shows
that the squared amplitude does not depend on the sign of `x y` or on the quadrant, and that the
`c^2` part is tied to `(x^2 + y^2)^2`, not to `1`.

Subtracting the target's right side from this,

    A0'^2 + B0'^2 - 4 [ c^2 + t (1 - c^2)^2 ]
        = 4 c^2 [ (x^2 + y^2)^2 - 1 ]
        = 4 c^2 (x^2 + y^2 - 1) (x^2 + y^2 + 1).

That is theorem `the_defect_from_the_circle_is_four_c_squared_times_it`, exact for every
`x, y, c`. It is the whole content of the constraint: the two sides agree off the circle only
where `c = 0` or `x^2 + y^2 = 1`. Since `x = cos theta` and `y = sin theta` give `x^2 + y^2 = 1`,
the defect is zero (theorem `the_defect_vanishes_on_the_circle`), and the target follows
(theorem `the_squared_amplitude_is_four_times_c2_plus_t_times_one_minus_c2_squared`, shown both
in two steps and in one).

The exponent bookkeeping is unchanged: `sqrt(A0'^2 + B0'^2) = 2 sqrt(c^2 + t (1 - c^2)^2)`, and
`0 <= t <= 1/4` on the circle because `x^2 + y^2 = 1` and `(x^2 - y^2)^2 >= 0`. That bound is the
next source theorem, not this obligation; it is not used here and is not re-proved here.

## 3. What a float would and would not say

Nothing here is a float. The identity was also evaluated numerically while reading the source,
but that only suggests it; the proof is theorem 1, whose certificate is exact polynomial
arithmetic. No number in this leaf is a guess.

## 4. Sources, with read status

- [h4-k4-cnew-exact-section-ripple](h4-k4-cnew-exact-section-ripple.md) section 7 and the program
  section 2. **Read.** The definitions `A0' = -2(1+c^2)xy`, `B0' = 2c(y^2-x^2)`, the identity, and
  the 24-point check it replaces.
- [Note 183](../notes/183-b-polar-torque.md) sections 1 to 3, read in the parent leaf. **Read.**
  The frame, `N = x f + y g`, `c = k.m`, and the section amplitude. Nothing beyond the
  definitions of `A0'`, `B0'` is used here.
- No outside paper. No float run.

## 5. Joins made by reading

None. `x^2 + y^2 = 1` is the definition of the band coordinates `x = cos theta`, `y = sin theta`,
and is the task's named dependency; it enters as a `given`, and the program uses it in exactly
the step that needs it. Nothing else is taken on trust.
