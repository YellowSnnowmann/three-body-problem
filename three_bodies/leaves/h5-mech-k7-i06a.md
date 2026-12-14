# K7-I06a: the derivative and full-turn integral of `int_0^{2 pi} (1 - e cos t) dt = 2 pi`

Program: `three_bodies/leaves/h5-mech-k7-i06a.chem.py`.

Source obligation: K7-I06 in `K7-MICRO-LEDGER.md`, the named sorry
`sorry_integral_of_u_over_a_turn` at `h4-k7-clock-lifted-hit.chem.py` line 236.

## The claim

Let `e`, `t` be real and declare the rate `dt = 1`. The antiderivative is

  `F(t) = t - e sin t`,

whose derivative is `F'(t) = 1 - e cos t`. FTC part 2 gives

  `int_a^b F' = F(b) - F(a) = (b - e sin b) - (a - e sin a)`.

At `a = 0` and `b = 2 pi k` the endpoint sine is `sin(0) = sin(2 pi k) = 0`, so

  `int_0^{2 pi k} (1 - e cos t) dt = F(2 pi k) - F(0) = 2 pi k`.

Setting `k = 1` is the parent claim

  `int_0^{2 pi} (1 - e cos t) dt = 2 pi`.

The merged chemlean at `0269143d` supplies the two rules this leaf used to lack:
`integral` as FTC part 2 (ADR 33), and exact symbolic `sin`/`cos` with the exact
whole-turn endpoint values `sin = 0`, `cos = 1` (ADR 34), composed into the
integral on the wave-aware path (ADR 35). So the integral is checked, not reduced.

## What the program checks

Ten `@theorem`s run exactly; all pass. Four rest on a `given`, and each such
`given` is load-bearing.

1. `d_dt_t_minus_e_sin_is_one_minus_e_cos`. Inside `given(ct*ct + st*st == 1)`,
   `show(change(t - e*st, [(t,1),(e,0),(st,ct),(ct,-st)]) == 1 - e*ct)`. The left
   side is `(1)(1) + (-e)(ct) = 1 - e ct`, the `de = 0` term contributing nothing.
   The complete derivative obligation of the elementary route.

2. `d_dt_t_minus_e_sin_without_circle_identity`. The same `show` with no `given`.
   The derivative identity is unconditional; the theorem is strictly stronger.

3. `unit_tangent_speed_is_one`. Inside `given(ct*ct + st*st == 1)`,
   `change(st, rates)**2 + change(ct, rates)**2 == 1`, i.e. `ct^2 + st^2 = 1`.
   This is where the circle identity is used; it makes `t` a unit-speed angle.

4. `circle_radius_is_constant_along_rates`. `change(st*st + ct*ct, rates) == 0`,
   exactly, with no assumption.

5. `boundary_difference_decomposes`. Exact algebra with no assumption:

       (b - e st(b)) - (a - e st(a)) = (b - a) - e (st(b) - st(a)).

6. `antiderivative_boundary_terms_vanish`. Inside `given(sta == 0, stb == 0)`, the
   exact subtraction `(tb - e stb) - (ta - e sta) == tb - ta`.

7. `antiderivative_at_zero_is_zero`. Inside `given(sta == 0)`,
   `0 - e sta == 0`.

8. `endpoint_sine_is_zero_at_whole_turns`. For a symbolic `k = integer("k")`,
   `sin(whole_turn(k)) == 0 and cos(whole_turn(k)) == 1`, exactly. `whole_turn(k)`
   is chemlean's exact `2 pi k`; the endpoint value is checked, not assumed.

9. `integral_of_u_over_a_turn`. The exact semantic integral

       integral(t - e*sin(t), [(t, 1)], by=t, start=0, end=whole_turn(k)) == whole_turn(k).

   The exhibited antiderivative is `F(t) = t - e sin t` on the rate `t' = 1`; its
   exact wave-aware derivative is `1 - e cos t`, and the endpoint sine at the
   whole turn is exactly `0`. This is FTC part 2 over every symbolic whole turn.

10. `one_turn_integral_is_two_pi`. The same at `k = 1`, the parent claim itself,

        integral(t - e*sin(t), [(t, 1)], by=t, start=0, end=whole_turn(1)) == whole_turn(1),

    where `whole_turn(1)` is chemlean's exact `2 pi`.

Check output (exact):

```
h5-mech-k7-i06a: derivative identity and full-turn integral checked
h5-mech-k7-i06a.chem.py: ok (10 theorems; resting 4 on assumptions)
```

`--sorries` lists nothing and `--no-sorry` passes: this leaf carries no `sorry`.
`--reductions` lists no reduction. `--evidence` reports the first seven theorems
as resting on their stated `given` or on nothing but their own numbers, and
theorems 8-10 as resting on the trig circle. That trig-circle rule is the merged
A15 certificate (ADR 34) checked by the same run, not a read join or an open
dependency. `--proofs` writes the ten proofs about every case and checks them
again from the file, and passes.

## No join and no open reduction

The integral results are strict. `integral` is a certificate, not an axiom: the
checker recomputes the derivative of the exhibited antiderivative and the endpoint
value, then adds `F(end) - F(start)`. On the wave path it evaluates `sin` and
`cos` exactly at a whole turn. So theorem 9 and theorem 10 need no hand reading of
`turn` as a trigonometric point, no separate FTC application, and no assumed
endpoint value. Nothing is weakened: the general whole-turn form is proved, and
the parent `k = 1` case is proved separately.

The four conditional lemmas above keep their `given` because they state the
elementary route through declared rates `dst = ct`, `dct = -st`; the integral
theorems do not depend on them. The one textual reading left in the file is the
physical meaning of `t` as the eccentric-anomaly angle and `e` as the
eccentricity, which is the lifted-hit leaf's setup and is not re-derived here.

## What is not in this leaf

The remaining K7 integral rows (I03-I05, I07-I18) need other witnesses: other
bounds, substitution, integration by parts, periodicity, and windows. Each is a
separate leaf. This leaf settles exactly `int_0^{2 pi} (1 - e cos t) dt = 2 pi`
and its general whole-turn form.

## Sources

- `three_bodies/leaves/K7-MICRO-LEDGER.md` row K7-I06 and its A05/A06/A15
  dependencies (read).
- `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` lines 229-236 (read).
- `chemlean/docs/specs/language.md`, `chemlean/docs/specs/integrals.md` (read).
- `chemlean/docs/adr/0033-definite-integrals-and-ftc.md`,
  `chemlean/docs/adr/0035-wave-aware-ftc-composition.md` (read). ADR 34 is the
  exact-wave rule cited by ADR 35 and by the merged A15 work; it is referenced,
  not separately read here.
- The parent `h5-mech-k7-i01a` was consulted for the same wave-aware integral
  pattern (read).

No outside paper was read. Every number is exact; no float is used as proof.
