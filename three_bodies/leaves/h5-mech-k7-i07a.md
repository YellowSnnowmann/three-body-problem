# K7-I07a: `int_0^{2 pi} (1 - e cos t)^2 dt = pi (2 + e^2)`

Program: `three_bodies/leaves/h5-mech-k7-i07a.chem.py`.

Source obligation: K7-I07 in `K7-MICRO-LEDGER.md`, the named sorry
`sorry_integral_of_u_squared_over_a_turn` at `h4-k7-clock-lifted-hit.chem.py` line 242,
with a second copy at `h4-k7-clock-lifted-periapsis.chem.py` line 220. `t` is the angle
variable and `e` is a real constant (the eccentricity parameter); the identity holds for
every real `e`, with no bound and no sign.

## The claim

    int_0^{2 pi} (1 - e cos t)^2 dt = pi (2 + e^2).

The route is the elementary one. Put

    F2(t) = t - 2 e sin t + e^2 (t/2 + sin t cos t / 2).

Then `F2'(t) = (1 - e cos t)^2` (section 1), so FTC part 2 gives
`int_0^{2 pi} (1 - e cos t)^2 dt = F2(2 pi) - F2(0)`. The endpoint values
`sin(2 pi k) = 0` and `cos(2 pi k) = 1` then give `F2(2 pi k) - F2(0) = 2 pi k (1 + e^2/2)`
(section 2). At `k = 1` that is `2 pi + pi e^2 = pi (2 + e^2)`.

## Proof

**(1) `F2` is an antiderivative of `u(t)^2`, where `u(t) = 1 - e cos t`.** Differentiate
term by term. The product rule gives `(sin t cos t)' = cos^2 t - sin^2 t`, and `e` is
constant:

    F2'(t) = 1 - 2 e cos t + e^2 ( 1/2 + (cos^2 t - sin^2 t)/2 ).

Use `sin^2 t + cos^2 t = 1`, so `1 + cos^2 t - sin^2 t = 2 cos^2 t`:

    F2'(t) = 1 - 2 e cos t + (e^2/2)(2 cos^2 t)
           = 1 - 2 e cos t + e^2 cos^2 t
           = (1 - e cos t)^2.

The trig input is the circle identity and the rates `(sin t)' = cos t`, `(cos t)' = -sin t`.
These are the checker's exact symbolic-wave rules, as merged for K7-A15. The program
states the identity with the exact waves `sin t`, `cos t` and no hypothesis:

    show(change(F2, [(t, 1)]) == (1 - e cos t)^2)

theorem `antiderivative_rate_is_u_squared`. It is unconditional; the old `given` of the
circle identity is gone because the exact wave rule supplies it.

**(2) The boundary terms.** At a point where `sin t = 0`, the terms `-2 e sin t` and
`e^2 sin t cos t / 2` are both zero, so `F2(t) = t + e^2 t/2 = t (1 + e^2/2)`. Hence, at a
whole turn `2 pi k`, where `sin(2 pi k) = 0` and `cos(2 pi k) = 1` exactly,

    F2(2 pi k) - F2(0) = (2 pi k)(1 + e^2/2) - 0.

Both endpoints are checked exactly through the checker's `whole_turn(k)` atom:
`sin(whole_turn(k)) = 0`, `cos(whole_turn(k)) = 1`, `F2(whole_turn(k)) =
whole_turn(k)(1 + e^2/2)`, and `F2(0) = 0`, in theorem
`antiderivative_at_a_whole_turn`.

**(3) FTC part 2.** By (1), `F2' = u^2` on the interval, and `F2` is `C^1` there (a
polynomial in `t`, `sin t`, `cos t`). By K7-A06, now implemented as chemlean's `integral`
certificate,

    int_0^{2 pi} (1 - e cos t)^2 dt = int_0^{2 pi} F2'(t) dt
                                    = F2(2 pi) - F2(0)
                                    = pi (2 + e^2).

The theorem `integral_of_u_squared_over_a_turn` states this for every whole `k`,

    int_0^{whole_turn(k)} (1 - e cos t)^2 dt = whole_turn(k) (1 + e^2/2),

and `integral_over_one_turn` states the `k = 1` case, the parent's `0` to `2 pi` window.

## What the program checks

Four `@theorem`s run exactly; all pass. None rests on an assumption. No float appears, and
there is no `sorry`.

1. `antiderivative_rate_is_u_squared`: `change(F2, [(t, 1)]) == (1 - e cos t)^2`, with the
   exact symbolic waves. `change` is the prover's exact chain rule; the result is a
   rational identity, not a measurement.
2. `antiderivative_at_a_whole_turn`: the exact endpoint values and the resulting boundary
   value, for every whole `k`.
3. `integral_of_u_squared_over_a_turn`: the definite integral by the `integral`
   certificate over `whole_turn(k)`.
4. `integral_over_one_turn`: the same integral over one whole turn, `k = 1`.

Check output (exact):

```
h5-mech-k7-i07a: exact full-turn quadratic integral checked
three_bodies/leaves/h5-mech-k7-i07a.chem.py: ok (4 theorems)
```

`--sorries` lists nothing. `--proofs` rechecks every case from the written proof and
passes. `--evidence` reports each theorem as resting on the trig circle, which is the
checker's exact symbolic-wave rule, not a leaf-level gap. `ruff check` and
`ruff format --check` pass on the file.

## Dependencies

Both former external dependencies are now rules of merged chemlean main, not `sorry`s:

- **K7-A15** (trig rates, circle, endpoint values). chemlean's exact symbolic waves supply
  `(sin t)' = cos t`, `(cos t)' = -sin t`, `sin^2 t + cos^2 t = 1`, and the exact values
  `sin(2 pi k) = 0`, `cos(2 pi k) = 1` at `whole_turn(k)`. This leaf uses those rules and
  does not restate them as hypotheses.
- **K7-A06** (FTC part 2). chemlean's `integral` certificate, `int_a^b F' = F(b) - F(a)`,
  checks the antiderivative's rate and evaluates it at the ends. It is applied directly in
  the two integral theorems.

No other obligation sits between the derivative identity and the value. K7-I07 therefore
depends on no unproved micro-obligation of its own.

## Joins by reading

These are assumed, not checked by this program:

- The physical reading of `t` as the eccentric-anomaly angle, `e` as the eccentricity, and
  `sin t`, `cos t` as the usual trigonometric functions is the lifted-hit leaf's setup. It
  is not re-derived here. The identity itself holds for every real `e`.
- `whole_turn(k)` is the checker's exact angle `2 pi k`, with sine `0` and cosine `1`. At
  `k = 1` that endpoint is `2 pi`; the value `2 pi (1 + e^2/2)` is `pi (2 + e^2)` by exact
  arithmetic. No symbol named `pi` is assumed; the value is computed by the checker.

## Sources

- `three_bodies/leaves/K7-MICRO-LEDGER.md` rows K7-A06, K7-A15, K7-I07 (read).
- `three_bodies/leaves/MECHANICAL-PROGRESS.md` section 6 (read).
- `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` lines 236-248 and
  `h4-k7-clock-lifted-hit.md` section 6 (read).
- `three_bodies/leaves/h5-mech-k7-i06a.md` and `h5-mech-k7-i06a.chem.py` (read; the
  sibling I06a route this leaf follows).
- `chemlean/docs/specs/language.md`, `integrals.md`, and ADRs 0033 and 0035 (read).

## Status

Closed exactly. The derivative half, the endpoint half, and the integral itself are all
proved by the prover, with the exact symbolic waves and the `integral` certificate of
merged chemlean main. There is no `sorry`, no assumption, no open reduction, and no float.
The full I07 equality is checked for every whole turn; `k = 1` is the stated `0` to `2 pi`
case. No claim was weakened.
