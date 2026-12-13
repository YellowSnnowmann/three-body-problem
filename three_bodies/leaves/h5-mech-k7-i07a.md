# K7-I07a: the checkable halves of `int_0^{2 pi} (1 - e cos t)^2 dt = pi (2 + e^2)`

Program: `three_bodies/leaves/h5-mech-k7-i07a.chem.py`.

Source obligation: K7-I07 in `K7-MICRO-LEDGER.md`, the named sorry
`sorry_integral_of_u_squared_over_a_turn` at `h4-k7-clock-lifted-hit.chem.py` line 242,
with a second copy at `h4-k7-clock-lifted-periapsis.chem.py` line 220. Same data as K7-I06a:
`t` is the angle variable and `e` is a real constant (the eccentricity parameter; the identity
holds for every real `e`, with no bound and no sign needed).

## The claim

    int_0^{2 pi} (1 - e cos t)^2 dt = pi (2 + e^2).

The route is the elementary one. Put

    F2(t) = t - 2 e sin t + e^2 (t/2 + sin t cos t / 2).

Then `F2'(t) = (1 - e cos t)^2` (section 1), so FTC part 2 gives
`int_0^{2 pi} (1 - e cos t)^2 dt = F2(2 pi) - F2(0)`. The endpoint values
`sin 0 = sin 2 pi = 0` then give `F2(2 pi) - F2(0) = pi (2 + e^2)` (section 2).

## Proof

**(1) F2 is an antiderivative of `u(t)^2`, where `u(t) = 1 - e cos t`.** Differentiate term by
term. The product rule gives `(sin t cos t)' = cos^2 t - sin^2 t`, and `e` is constant:

    F2'(t) = 1 - 2 e cos t + e^2 ( 1/2 + (cos^2 t - sin^2 t)/2 ).

Factor `e^2/2` and use `1 - sin^2 t = cos^2 t`, so `1 + cos^2 t - sin^2 t = 2 cos^2 t`:

    F2'(t) = 1 - 2 e cos t + (e^2/2)(2 cos^2 t)
           = 1 - 2 e cos t + e^2 cos^2 t
           = (1 - e cos t)^2.

The only trig input is `sin^2 + cos^2 = 1`, which is K7-A15. The program checks this as the
exact chain-rule identity

    change(F2, [(t, 1), (e, 0), (sin t, cos t), (cos t, -sin t)]) == (1 - e cos t)^2

under `given(cos^2 t + sin^2 t == 1)`: theorem `antiderivative_rate_is_u_squared`.

**(2) The boundary terms.** At a point where `sin t = 0`, the terms `-2 e sin t` and
`e^2 sin t cos t / 2` are both zero, so `F2(t) = t + e^2 t/2 = t (1 + e^2/2)`. Hence, for any
`a`, `b` with `sin a = sin b = 0`,

    F2(b) - F2(a) = (b - a)(1 + e^2/2).

At `a = 0` and `b = 2 pi`, `sin 0 = sin 2 pi = 0` (K7-A15), so

    F2(2 pi) - F2(0) = (2 pi)(1 + e^2/2)
                     = 2 pi + e^2 pi
                     = pi (2 + e^2).

Both are checked as exact polynomial identities:
`antiderivative_boundary_terms_vanish` shows `F2(b) - F2(a) = (b - a)(1 + e^2/2)` from
`sta == 0` and `stb == 0` (the `cos` endpoint values are not even needed, since the `sin`
factor already kills both terms); and `a_full_turn_gives_pi_times_two_plus_e_squared` shows
`(2 p)(1 + e^2/2) == p (2 + e^2)`, where `p` stands for `pi`.

**(3) FTC part 2.** By (1), `F2' = u^2` on `[0, 2 pi]`, and `F2` is `C^1` there (a polynomial in
`t`, `sin t`, `cos t`). By K7-A06,

    int_0^{2 pi} (1 - e cos t)^2 dt = int_0^{2 pi} F2'(t) dt
                                    = F2(2 pi) - F2(0)
                                    = pi (2 + e^2).

That is the claim. The program cannot state this line, because chemlean has no definite-integral
term former; the application of K7-A06 is by hand, between the two checked halves.

## What the program checks

Three `@theorem`s run exactly; all pass. The first two are conditional on the givens named
below (the run reports `resting 2 on assumptions`); the third is unconditional. No float
appears, and there is no `sorry`.

1. `antiderivative_rate_is_u_squared`: `change(F2, rates) == (1 - e ct)^2` under the circle
   identity. `change` is the prover's exact chain rule over the unknowns; the result is a
   rational identity, not a measurement.
2. `antiderivative_boundary_terms_vanish`:
   `(F2(tb) - F2(ta)) == (tb - ta)(1 + e^2/2)` from `sta == 0`, `stb == 0`.
3. `a_full_turn_gives_pi_times_two_plus_e_squared`: `(2 p)(1 + e^2/2) == p (2 + e^2)`.

Check output (exact):

```
h5-mech-k7-i07a: derivative identity and FTC2 boundary arithmetic checked
three_bodies/leaves/h5-mech-k7-i07a.chem.py: ok (3 theorems; resting 2 on assumptions)
```

`--sorries` lists nothing. `ruff check` and `ruff format --check` pass on the file.

## What is not checked, and why

The integral equality itself is not checked, because it cannot be written. chemlean has no
definite-integral term former: `from chemlean import *` exports `change` but no `int`, and
`docs/specs/language.md` has no noun for an integral. A program cannot state `int_a^b f`, so it
cannot prove `int_0^{2 pi} (1 - e cos t)^2 dt = pi (2 + e^2)` here.

**The precise missing certificate** is one definite-integral term former with the fundamental
theorem of calculus in the FTC-part-2 direction,

    int_a^b F' = F(b) - F(a)   for C1 F,

plus the named bounds the other I-rows need (by parts, substitution, periodicity). With it, the
three theorems above already contain everything a checker would need: an exhibited
antiderivative with a checked rate identity, and exact boundary arithmetic. This is the tool
blocker recorded in `MECHANICAL-PROGRESS.md` section 6, item 1, and marked BLOCKER for K7-A06 in
`K7-MICRO-LEDGER.md`. It is a chemlean change, with its part in `certificates.py`, tests and an
ADR, and goes there as a pull request. It is not a leaf.

The second missing certificate is the endpoint value `sin(0) = sin(2 pi) = 0`. That is K7-A15,
the trig-circle certificate. chemlean's `sin` and `cos` are inexact error-balls, so comparing
them to exact numbers is an error; the program therefore takes `sta == 0` and `stb == 0` as
`given`, which is exactly the endpoint fact A15 supplies. This is a declared dependency, not a
hidden step.

Neither certificate is local. With both supplied, the theorems above are the whole rest of the
proof of I07: the derivative identity, then one FTC-2 application, then the exact boundary
arithmetic. There is no third obligation between them, so I07 depends on no other unproved
micro-obligation.

## Joins by reading

These are assumed, not checked by this program:

- K7-A15: `st' = ct`, `ct' = -st`, the circle identity `st^2 + ct^2 = 1`, and the endpoint
  value `sin(0) = sin(2 pi) = 0`. Declared as rates and as the two endpoint equalities. The
  trig-circle certificate does not exist in chemlean.
- K7-A06: FTC part 2, `int_a^b F' = F(b) - F(a)`. Applied between the theorems by hand, because
  no integral term former exists.
- The reading of `t` as the eccentric-anomaly angle, `e` as the eccentricity, and `st`, `ct` as
  `sin t`, `cos t`, is the lifted-hit leaf's setup. It is not re-derived here.
- `p = pi`: the third theorem is checked for an arbitrary unknown `p`, not for chemlean's `pi`
  (which is an inexact error-ball, so no exact identity with it can be stated). Reading `p` as
  the constant `pi` is a naming convention; the identity holds for every `p`, so nothing rests
  on the name, but it is a join by reading and not checked.

## Sources

- `three_bodies/leaves/K7-MICRO-LEDGER.md` rows K7-A06, K7-A15, K7-I07 (read).
- `three_bodies/leaves/MECHANICAL-PROGRESS.md` section 6 (read).
- `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` lines 236-248 and
  `h4-k7-clock-lifted-hit.md` section 6 (read).
- `three_bodies/leaves/h5-mech-k7-i06a.md` and `h5-mech-k7-i06a.chem.py` (read; the sibling
  I06a route this leaf follows).
- `chemlean/docs/specs/language.md` and `chemlean/docs/specs/every-case.md` (read).

## Status

The derivative half is proved exactly from the declared rates and the circle identity. The
boundary arithmetic is proved exactly from the endpoint values. The full I07 equality is not
closed: it is blocked at the tool boundary by the definite-integral certificate (FTC part 2) and
by the trig-circle certificate for `sin(2 pi) = 0`. The obligation stays open, reduced to exactly
those two named dependencies. No claim was weakened, no axiom added, no float used as proof.
