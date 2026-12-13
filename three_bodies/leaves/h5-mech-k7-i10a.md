# h5-mech K7-I10a: the sign-split primitive of cos^2 t |sin t|

Lemma `h5-mech-k7-i10a`, row K7-I10 of the [K7 micro ledger](K7-MICRO-LEDGER.md). It supplies
the last integral input to **(6.3b)** of [h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md):
for a window `W` inside `[0, 2 pi]`,

    int_W cos^2 theta |sin theta| dtheta <= 4/3.

Checks: [h5-mech-k7-i10a.chem.py](h5-mech-k7-i10a.chem.py).

**Status: reduced, not closed.** `strict_closed = false`. The integral statements themselves are
open. chemlean has no term former for an integral, so no theorem in it can say `int_a^b f`. The
program checks the derivative half of FTC (the two sign-split antiderivative identities and the
seam), the nonnegativity of the integrand, the exact endpoint values of cos and the endpoint
arithmetic, and the final "part at most whole = 4/3" step. The two statements that need an
integral are named `sorry`.

**What this leaf does not claim.** The checked facts and the two `sorry`s are not joined by any
chemlean step; the integral that would join them cannot be written. The two `sorry`s are the
whole integral obligations, not a decomposition of them into checked pieces. This is a tool
boundary, and the obligation is left open at it.

## 1. The obligation

Exact statement, from the task and from `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py`
line 274:

> Where `st >= 0`, `d/dt(-ct^3/3) = ct^2 st = ct^2 |st|`; where `st <= 0`,
> `d/dt(ct^3/3) = ct^2 |st|`. By the symmetry `t -> 2 pi - t` and FTC2/additivity,
> `int_0^{2 pi} cos^2 t |sin t| dt = 2 int_0^pi cos^2 t sin t dt = 2 [-cos^3 t/3]_0^pi = 4/3`,
> hence `<= 4/3` on any subinterval.

The old `sorry` is `sorry_integral_of_cos_squared_times_abs_sin`.

## 2. What is checked

All numbers are exact. No float is used.

| theorem | exact statement |
| --- | --- |
| `positive_half_has_the_stated_primitive` | `st >= 0` gives `change(-ct^3/3, rates) = ct^2 |st|` |
| `negative_half_has_the_stated_primitive` | `st <= 0` gives `change(ct^3/3, rates) = ct^2 |st|` |
| `the_two_halves_meet_in_derivative_at_the_seam` | `st = 0` gives `change(-ct^3/3) = change(ct^3/3) = ct^2 |st| = 0` (both halves) |
| `the_integrand_is_not_below_zero` | `ct^2 |st| >= 0` for every `ct`, `st` |
| `the_endpoint_values_of_cos_are_exact` | `turn(1/2).re = -1` and `turn(0).re = 1`, exact chemlean algebraics |
| `the_primitive_takes_the_endpoint_values` | given `cos pi = -1`, `cos 0 = 1`: `-cos^3 t/3` is `1/3` at `pi` and `-1/3` at `0` |
| `the_endpoint_difference_is_two_thirds` | given the same values: `1/3 - (-1/3) = 2/3` |
| `twice_the_half_period_is_four_thirds` | `2 * 2/3 = 4/3` |
| `a_nonnegative_remainder_leaves_the_part_at_most_the_whole` | `whole = part + rest`, `rest >= 0`, `whole = 4/3` give `part <= 4/3` |

The rates below `change` are `[(st, ct), (ct, -st)]`, that is `st' = ct` and `ct' = -st`.
`change` is the exact chain rule for a polynomial in unknowns (`src/chemlean/prover.py`); it is
not a derivative of a function. With `st >= 0`, `abs(st)` is `sqrt(st^2)` and the checker
rewrites it to `st`; with `st <= 0` it rewrites it to `-st`. The algebra is

    d/dt(-ct^3/3) = -ct^2 ct' = -ct^2 (-st) = ct^2 st = ct^2 |st|   (st >= 0),
    d/dt( ct^3/3) =  ct^2 ct' =  ct^2 (-st) = ct^2 |st|             (st <= 0).

The sign halves do not carry the circle hypothesis `ct^2 + st^2 = 1`: the derivative identity is
algebraic in `ct` and `st` alone, so the hypothesis was removed rather than kept unused. The seam
theorem now checks both primitives, as its docstring says.

**Endpoint values.** `COS_AT_PI` and `COS_AT_ZERO` are `turn(exact("1/2")).re` and `turn(0).re`,
which chemlean computes as exact algebraic numbers. `the_endpoint_values_of_cos_are_exact` checks
that they equal `-1` and `1` exactly. They are not quoted decimals and not Python `Fraction`s.
The three endpoint-arithmetic theorems are `show` steps of the prover over unknowns pinned to
those exact values; they are not comparisons of Python floats. What they rest on, and do not
prove, is that the real part of a turn is the cosine; that is join J3.

**The `part <= whole` step.** The theorem is stated as `whole = part + rest` with `rest >= 0`,
not as a bare `part <= whole`, so that the nonnegativity is used: `rest` is the integral over the
complement of the subinterval, and `rest >= 0` is exactly what the integrand's nonnegativity
supplies once additivity is available. The earlier bare `part <= whole` did not use the
nonnegativity at all; this form does.

**Non-vacuity.** Every hypothesis and bound is used. In a scratch copy I asked chemlean for the
wrong versions and each was refused:

* wrong sign in the positive half: `change(-ct^3/3) = -ct^2 st` under `st >= 0` — refused
  (`2 ct^2 st == 0` fails for `ct = -1/2, st = 1/5`);
* wrong sign in the negative half: `change(ct^3/3) = ct^2 st` under `st <= 0` — refused
  (`-2 ct^2 st == 0` fails for `ct = -1000, st = -1`);
* `abs(st) == st` under `st <= 0` — refused (`-st + sqrt(st^2) == 0` fails for `st = -1000`),
  so the prover is not silently reading `abs(st)` as `st`;
* the seam without `st == 0` — refused (`ct^2 st - ct^2 sqrt(st^2) == 0` fails for
  `ct = -1000, st = -1`);
* the endpoint difference without `cos 0 = 1` — refused (fails for `cpi = -100, czero = 1`);
* `part <= 4/3` without `rest >= 0` — refused (fails for `part = 7/3, whole = 4/3, rest = -1`).

## 3. What is open, and the precise missing certificate

**The missing rule.** A definite-integral term former `int_a^b f` for a formula `f` in the
symbols, with

1. FTC part 2: if `F' = f` on `[a, b]` then `int_a^b f = F(b) - F(a)`;
2. additivity: `int_a^b f + int_b^c f = int_a^c f`;
3. monotonicity for a nonnegative integrand: if `f >= 0` on `[a, b]` then `int_a^b f >= 0`,
   hence a subinterval's integral is at most the whole period's;
4. the substitution `t -> 2 pi - t`, with `cos^2(2 pi - t) = cos^2 t` and
   `|sin(2 pi - t)| = |sin t|`.

This is item 1 of section 6 of [MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md), the single
blocker of the lifted branch. Chemlean provably has none of it: `change` differentiates a
formula but cannot form an integral, and `certificates.py` has no integral step. The source
proof [no-integral-rule](h4-k7-clock-no-integral-rule.md) records the same boundary.

**What the two `sorry`s stand for.** They are exactly the two integral statements the obligation
needs, and each stands for the whole of its statement:

| sorry | exact statement | what a certificate would supply |
| --- | --- | --- |
| `sorry_full_period_integral_of_cos_squared_times_abs_sin` | `int_0^{2 pi} cos^2 t |sin t| dt = 4/3` | substitution `t -> 2 pi - t`, FTC2 on `[0, pi]`, then the checked endpoint arithmetic |
| `sorry_subinterval_integral_is_at_most_four_thirds` | `int_a^b cos^2 t |sin t| dt <= 4/3` for `0 <= a <= b <= 2 pi` | additivity, monotonicity for the nonnegative integrand, then the checked `part <= whole = 4/3` step |

No chemlean step connects the derivative identities or the endpoint arithmetic to these two
statements, because the integral in the connection cannot be written. The checked content is
necessary support for a future certificate and is not a substitute for it. Neither `sorry` is a
weakened form of its obligation, and nothing in the three-body argument is weakened: the
consuming bound is still `<= 4/3`.

## 4. Joins by reading

These are the joins that no program checks. They are also listed at the top of the `.chem.py`.

* **J1 (the identification).** `st` and `ct` are `sin t` and `cos t`, and the declared rates
  `st' = ct`, `ct' = -st` are their derivatives. This is K7-A15. Chemlean's `sin` and `cos`
  carry error bounds and cannot appear in an exact symbolic identity, so the link from the
  functions to the unknowns is by reading, not by the prover. What is machine-checked is the
  exact algebraic consequence of those rates.
* **J2 (the case split).** Every real `st` satisfies `st >= 0` or `st <= 0`; at `st = 0` both
  halves give derivative `0 = ct^2 |st|`. The program proves each half and the seam; that the
  two halves cover every `t` is the order of the reals. It is a tautology, not a mathematical
  gap, but it is still a join and is not checked by the program.
* **J3 (the turn values).** `turn(q).re` is `cos(2*pi*q)` — the exact-amplitude reading of
  K7-A15. So `turn(1/2).re` is `cos pi` and `turn(0).re` is `cos 0`. The values `-1` and `1`
  are computed exactly by chemlean; that they are the cosine is the reading.
* **J4 (the missing dependency, not a join).** The definite-integral certificate of section 3.
  It is missing from the prover. It is named as two `sorry`s, not assumed as an axiom and not
  hidden in a hypothesis.

## 5. Sources, and what was read

* [h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) line 274 and
  [h4-k7-clock-lifted-hit.md](h4-k7-clock-lifted-hit.md) sections 6.3a-6.3b: **read**. The
  `sorry` and the use of `<= 4/3` in (6.3b) are from there. The `.md` quotes the bound and does
  not prove it.
* [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md) row K7-I10 and section 3.4 of
  [MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md): **read**. They give the exact statement and
  the classification `NONE: no integral construct`.
* [h5-mech-k7-a15.chem.py](h5-mech-k7-a15.chem.py): **read** for the exact `turn` fragment and
  the reading that `turn(q).re` is the cosine. The endpoint values here use that fragment.
* [h5-k7-correlation-bound.chem.py](h5-k7-correlation-bound.chem.py): **read**. It consumes I10
  in the arithmetic of the sharp bound; it does not prove I10.
* `chemlean/docs/specs/language.md` (the `change` rule, `sin`/`cos` error bounds, `sorry`,
  `given`/`show`, exact amplitudes): **read**.
* `chemlean/src/chemlean/prover.py` (`change`, `Unknown.__abs__`, `square_root`, `show`) and
  `chemlean/src/chemlean/turns.py` (`turn`, `Algebraic`): **read**, to confirm that `change` is
  a chain rule, that `abs(st)` is `sqrt(st^2)`, that `turn(q).re` is an exact algebraic, and
  that `show` of an already-evaluated bool is only a passthrough — which is why the endpoint
  arithmetic is stated over unknowns rather than over evaluated bools.
* No external paper was used. No source rests on an unread work.

## 6. Checks run

```sh
uv run chemlean three_bodies/leaves/h5-mech-k7-i10a.chem.py
# not finished (11 theorems; resting 2 on sorry, 7 on assumptions)

uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i10a.chem.py
# lists exactly the two sorries named in section 3

uv run ruff check three_bodies/leaves/h5-mech-k7-i10a.chem.py
# All checks passed!

uv run ruff format --check three_bodies/leaves/h5-mech-k7-i10a.chem.py
# 1 file already formatted
```

The seven "on assumptions" theorems are the two sign halves, the seam, the three endpoint
arithmetic theorems and the `part <= whole` consequence. Their `given` hypotheses are the
domain hypotheses of the lemma; the `example` in each is a witness that the hypotheses are
satisfiable, not an assumption. The endpoint arithmetic's hypotheses are the two exact values
`cos pi = -1` and `cos 0 = 1`, checked separately in `the_endpoint_values_of_cos_are_exact` and
applied by join J3. No unproved step is hidden in them.

**What a second reader must confirm.** (i) That the declared rates are the trig derivatives
(J1). (ii) That `st >= 0` and `st <= 0` really do cover every `t`, including the seam (J2).
(iii) That `turn(q).re` is the cosine (J3). (iv) That the definite-integral certificate of
section 3 is the only missing rule, and that the two `sorry` statements are exactly the uses of
it (J4). This leaf is not closed, and it does not claim to be.
