# K7-I06a: the derivative half of `int_0^{2 pi} (1 - e cos t) dt = 2 pi`

Program: `three_bodies/leaves/h5-mech-k7-i06a.chem.py`.

Source obligation: K7-I06 in `K7-MICRO-LEDGER.md`, the named sorry
`sorry_integral_of_u_over_a_turn` at `h4-k7-clock-lifted-hit.chem.py` line 236.

## The claim

Let `e`, `t`, `st`, `ct` be real and declare the rates

  - `dt = 1`,
  - `de = 0`,
  - `dst = ct`,
  - `dct = -st`.

Then

  `d/dt (t - e st) = 1 - e ct`.

The derivative identity does not need the circle condition `st^2 + ct^2 = 1`; the
identity is pure ring algebra in the declared rates. The circle condition earns its
place at the next step: it makes the tangent speed squared
`dst^2 + dct^2 = ct^2 + st^2` equal to `1`, so `t` is a unit-speed angle and a full
turn of `t` has length `2 pi`. That is the reading behind `int_0^{2 pi} dt = 2 pi`.

With `F(t) = t - e st`, FTC part 2 (K7-A06) and the endpoint values
`st(0) = st(2 pi k) = 0` (K7-A15) give

  `int_0^{2 pi} (1 - e cos t) dt = F(2 pi) - F(0) = 2 pi`.

The general-turn form is `F(2 pi k) - F(0) = 2 pi k`; the leaf uses `k = 1`.

## What the program checks

Nine `@theorem`s run exactly; all pass. No float is used. Four rest on their `given`,
by construction, and each such `given` is load-bearing (below).

1. `d_dt_t_minus_e_sin_is_one_minus_e_cos`. This is the exact check requested.
   Inside `given(ct*ct + st*st == 1)` it runs

       show(change(t - e*st, [(t,1),(e,0),(st,ct),(ct,-st)]) == 1 - e*ct)

   `change` is the prover's exact chain rule over the unknowns. The left side is
   `(partial wrt t) * 1 + (partial wrt st) * ct = 1 - e ct`, the `de = 0` term
   contributing nothing. This is the complete derivative obligation.

2. `d_dt_t_minus_e_sin_without_circle_identity`. The same `show` with no `given`.
   The derivative identity is unconditional; the theorem is strictly stronger, and
   it shows the `given` in item 1 is carried for the stated setup, not needed by the
   algebra. This answers the earlier review note that the circle hypothesis was
   unused in the derivative theorem: it is indeed unused there, and the identity is
   now proved without it.

3. `unit_tangent_speed_is_one`. Inside `given(ct*ct + st*st == 1)`,

       show(change(st, rates)**2 + change(ct, rates)**2 == 1)

   The squared tangent speed is `ct^2 + (-st)^2 = ct^2 + st^2 = 1`. This is where
   the circle identity is used. Dropping the `given` makes the claim false (it then
   reads `st^2 + ct^2 == 1` with no hypothesis), so the assumption is not idle.

4. `circle_radius_is_constant_along_rates`. `change(st*st + ct*ct, rates) == 0`,
   exactly, with no assumption. With the start value `st^2 + ct^2 = 1` this is the
   ODE face of A15's circle invariance.

5. `boundary_difference_decomposes`. Exact algebra with no assumption:

       (b - e st(b)) - (a - e st(a)) = (b - a) - e (st(b) - st(a))

   This separates the two boundary surpluses whose vanishing gives the FTC-2 value.

6. `antiderivative_boundary_terms_vanish`. Inside `given(sta == 0, stb == 0)`, the
   exact subtraction `(tb - e stb) - (ta - e sta) == tb - ta`. At `a = 0` and
   `b = 2 pi k` this is `F(2 pi k) - F(0) = 2 pi k`.

7. `antiderivative_at_zero_is_zero`. Inside `given(sta == 0)`,
   `0 - e sta == 0`. The lower boundary value at `a = 0`.

8. `endpoint_sine_is_zero_at_whole_turns`. For `k in {0, 1, 2, 7, -1, -5}`,
   `turn(k) == 1`, `turn(k).re == 1`, `turn(k).im == 0`, exactly. `turn` is
   chemlean's exact algebraic point of the unit circle at a rational share, not a
   numeric error ball. Read as `(cos 2 pi k, sin 2 pi k)`, this is the endpoint
   value `sin(2 pi k) = 0`, `cos(2 pi k) = 1` of A15, checked exactly at those whole
   turns. The identification of `turn(k)` with the trigonometric point is the A15
   join, not derived here. This narrows the hand join: the endpoint value is no
   longer only an assumption at whole turns.

9. `the_surface_has_no_integral_term_former`. None of `integral`, `Integral`,
   `integrate`, `antiderivative`, `primitive`, `quadrature`, `integral_between` is
   in `chemlean.__all__`, and calling `integral` raises `NameError`. This
   machine-witnesses that the integral equality cannot even be stated, rather than
   only asserting it in prose. The closed step and rule surface is checked in
   `h5-mech-k7-a06.chem.py`.

Check output (exact):

```
h5-mech-k7-i06a: derivative identity and FTC2 boundary arithmetic checked
h5-mech-k7-i06a.chem.py: ok (9 theorems; resting 4 on assumptions)
```

`--sorries` lists nothing: this leaf carries no `sorry` of its own. The open steps
it relies on are owned by its dependency leaves, each of which names its own sorry:
K7-A06 (`sorry_fundamental_theorem_of_calculus`) and K7-A15
(`sorry_angle_addition_and_polar_parametrization`). `ruff check` passes and
`ruff format --check` passes.

## What is not checked, and why

The integral equality itself is not checked, because it cannot be written.
chemlean has no definite-integral term former; theorem 9 checks the absence.
A program cannot state `int_a^b f`, so it cannot prove `int_0^{2 pi} (1 - e cos t)
dt = 2 pi` here.

The precise missing certificate is one definite-integral term former with the
fundamental theorem of calculus in the FTC-part-2 direction,

  `int_a^b F' = F(b) - F(a)` for C1 `F`,

plus the named bounds the other I-rows need (by parts, substitution, periodicity).
This is the tool blocker recorded in `MECHANICAL-PROGRESS.md` section 6, item 1,
and marked BLOCKER for K7-A06 and K7-I06 in `K7-MICRO-LEDGER.md`. It is a chemlean
change, with its part in `certificates.py`, tests and an ADR, and goes there as a
pull request. It is not a leaf.

The second missing certificate is the endpoint value `sin(2 pi k) = 0` at a
symbolic angle. That is K7-A15, the trig-circle certificate. chemlean's `sin` and
`cos` are inexact error-balls, so comparing them to exact numbers at a symbolic
angle is an error. The program therefore takes `sta == 0` and `stb == 0` as
`given` in the boundary theorems, and separately checks the whole-turn endpoint
exactly through `turn` (theorem 8). At a symbolic non-whole angle the certificate
is still missing; that is A15's obligation, not this leaf's.

Neither certificate is local. With both supplied, the theorems above are the rest
of the proof of I06: the derivative identity, the unit-speed reading of the turn,
one hand application of FTC-2, and the exact boundary arithmetic. There is no
further unproved micro-obligation between them.

## Joins by reading

These are assumed, not checked by this program:

- K7-A15: `st' = ct`, `ct' = -st` and the circle identity `st^2 + ct^2 = 1`,
  declared as rates and as the `given` in theorems 1, 3. The endpoint value
  `sin(2 pi k) = 0` is checked exactly at whole turns through `turn`; the reading
  of `turn(k)` as `(cos 2 pi k, sin 2 pi k)` is the join. The symbolic-angle
  trig-circle certificate does not exist in chemlean.
- K7-A06: FTC part 2, `int_a^b F' = F(b) - F(a)`. Applied between theorem 4 and
  the boundary theorems by hand, because no integral term former exists.
- The reading of `t` as the eccentric-anomaly angle, `e` as the eccentricity, and
  `st`, `ct` as `sin t`, `cos t`, is the lifted-hit leaf's setup. It is not
  re-derived here.
- The step `a = 0`, `b = 2 pi k`, `k = 1` is a specialisation by hand; the
  boundary theorems are stated for arbitrary `ta`, `tb`.

## Status

The derivative identity is proved exactly, with and without the circle
hypothesis. The circle identity is used where it belongs: unit tangent speed and
constant radius, which give the `2 pi` length of a full turn. The boundary
arithmetic is proved exactly, including `F(0) = 0`, and the whole-turn endpoint is
checked exactly through `turn`.

The full I06 equality is not closed: it is blocked at the tool boundary by the
definite-integral certificate (FTC part 2) and, at a symbolic angle, by the
trig-circle certificate for `sin(2 pi k) = 0`. The obligation stays open, reduced
to exactly those two named dependencies, both of which are themselves open leaves.
No claim was weakened, no axiom added, no float used as proof.

## Sources

- `three_bodies/leaves/K7-MICRO-LEDGER.md` rows K7-A06, K7-A15, K7-I06 (read).
- `three_bodies/leaves/MECHANICAL-PROGRESS.md` sections 2, 3.4, 6 (read).
- `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` lines 229-236 (read).
- `three_bodies/leaves/h5-mech-k7-a06.md` and `h5-mech-k7-a15.md` (read).
- `chemlean/docs/specs/language.md` and `docs/specs/every-case.md` (read).
- `chemlean/src/chemlean/prover.py`, `Unknown.change` and `change` (read).
- `chemlean/src/chemlean/turns.py`, the exact `Algebraic` behind `turn` (read).
